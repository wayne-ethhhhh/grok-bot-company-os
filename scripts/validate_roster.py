#!/usr/bin/env python3
"""Validate a bot-roster JSON file.

Required per role: name, mission, owns (list), never (list).
The dispatcher must be a role name in the file. Names are unique.
"owns" topics must not be claimed by two roles.
"""
from __future__ import annotations

import json
import sys
from typing import Any

REQUIRED = ("name", "mission", "owns", "never")


def validate(data: Any) -> list[str]:
    errors: list[str] = []
    if not isinstance(data, dict):
        return ["roster must be a JSON object"]
    roles = data.get("roles")
    if not isinstance(roles, list) or not roles:
        return ["roles must be a non-empty list"]
    dispatcher = str(data.get("dispatcher") or "").strip()
    if not dispatcher:
        errors.append("dispatcher is required")
    names: list[str] = []
    owners: dict[str, str] = {}
    for i, role in enumerate(roles):
        loc = f"roles[{i}]"
        if not isinstance(role, dict):
            errors.append(f"{loc} must be an object")
            continue
        for key in REQUIRED:
            if key not in role or role[key] in ("", None, []):
                errors.append(f"{loc}.{key} is required")
        name = str(role.get("name") or "").strip()
        if not name:
            continue
        if name in names:
            errors.append(f"duplicate role name: {name}")
        names.append(name)
        for key in ("owns", "never"):
            if key in role and not isinstance(role[key], list):
                errors.append(f"{loc}.{key} must be a list")
        for topic in role.get("owns") or []:
            topic = str(topic).strip()
            if not topic:
                errors.append(f"{loc}.owns contains an empty item")
                continue
            if topic in owners:
                errors.append(f"topic {topic!r} owned by both {owners[topic]} and {name}")
            else:
                owners[topic] = name
    if dispatcher and dispatcher not in names:
        errors.append(f"dispatcher {dispatcher!r} is not a role")
    return errors


def main(argv: list[str]) -> int:
    if len(argv) < 2 or argv[1] in {"-h", "--help"}:
        print("usage: validate_roster.py roster.json", file=sys.stderr)
        return 2
    with open(argv[1], encoding="utf-8") as fh:
        data = json.load(fh)
    errors = validate(data)
    if errors:
        for line in errors:
            print(line, file=sys.stderr)
        return 1
    print("ok")
    return 0


if __name__ == "__main__":
    raise SystemExit(main(sys.argv))
