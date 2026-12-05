# Grok Bot Company OS

Templates for running a small company of specialized [Grok Bots](https://grok.com): a role table, dispatch and acceptance rules, and a weekly review routine.

用 [Grok Bot](https://grok.com) 管一组专职 Bot 的模板：岗位表、派活和验收规则、每周复盘定时任务。

## Built with Grok Bot / 哪些部分用了 Grok

This playbook was written and iterated inside Grok Bot, using its skills, memory, and scheduled routines. The ideas are adapted from public writing by [@poteto](https://x.com/poteto) (Grok Bot engineering) and from [The New Science of Managing Agents](https://agent-sciences.org/blog/ams) (Weiyan Shi et al., 2026-12-01). The wording here is a reusable template, not a verbatim copy of those sources.

这套方法是在 Grok Bot 里写出来、跑起来的，用了它的技能、记忆和定时任务。思想来自 [@poteto](https://x.com/poteto) 的公开文章，以及 [Agent 管理学](https://agent-sciences.org/blog/ams)。这里是可复用的模板，不是原文照搬。

Grok is used as the dispatcher, the specialist workers, and the weekly reviewer. A person still approves irreversible actions (publishing, spending, deleting, messaging outsiders).

Grok 同时承担调度、专职执行和每周复盘。对外发布、花钱、删除、给外人发消息，仍然要人点头。

## Architecture / 架构

```mermaid
flowchart TB
    Owner[Owner] --> CEO[Dispatcher / CEO bot]
    CEO --> P[Publisher]
    CEO --> V[Video engineer]
    CEO --> S[Prompt engineer]
    CEO --> R[Reviewer]
    R -->|"accept or reject"| CEO
    CEO -->|"weekly review routine"| Owner
    P -->|"draft card, never auto-send"| Owner
```

Keep producers and reviewers apart. A bot does not grade its own output.

做事的和验收的要分开，Bot 不给自己打分。

## What's in this repo

- `templates/roles.md` — how to fill a roster.
- `config/roster.example.json` — a starter roster you can edit.
- `scripts/validate_roster.py` — checks unique names, required fields, and overlapping ownership.
- `prompts/dispatch-and-acceptance.md` — how to hand off work and how to accept it.
- `prompts/thinking-prompts.md` — short add-ons for repair, review, and retrospectives.
- `routines/weekly-review.md` — a Sunday review template, with metrics that do not invent numbers.
- `ENGINEERING.md` — review notes.

## Run the roster check

```bash
python3 scripts/validate_roster.py config/roster.example.json
python3 -m unittest tests/test_validate_roster.py
```

## Author

WAYNE LAB / [@Wayne_ethhhhh](https://x.com/Wayne_ethhhhh)

MIT License.
