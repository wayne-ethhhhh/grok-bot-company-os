# Dispatch and acceptance

Adapted from public Grok Bot practice (see the README for sources). This is a template you can paste into a dispatcher bot.

## When you hand off work

Write four things, and stop there:

1. The goal (what is wrong, what "done" looks like).
2. A pass/fail standard. "A bit better" is not a standard.
3. The evidence that must come back (commands, logs, screenshots, or files).
4. Known facts and real limits.

Do not prescribe the exact steps or your guess about the root cause. That shrinks the search. If the work is code or a system design, also paste the five stretch questions in this repository's `ENGINEERING.md` header.

Treat the bot like a sharp new hire who forgets previous chats: put standing rules in skills or instructions, not in a one-off message.

Reversible work can be done and then reported. Irreversible work (publish, spend, delete, message an outsider) waits for the owner.

## When you accept work

Results come in three labels only: verified, unverified, or cannot tell. "Cannot tell" is not a pass. A fix without before-and-after evidence is sent back.

If the same approach fails twice, stop and test the shared premise before a third patch.

The reviewer should be independent of the producer. Ask two models for a second opinion only when you give them the original brief, not the first model's draft.

## After repeated mistakes

Promote a failure to a rule or, better, to an automatic check. A rule that was already written and still broken should move up one level: change the structure so the mistake is hard to make, then add a script, then add a test, and only then add more prose.
