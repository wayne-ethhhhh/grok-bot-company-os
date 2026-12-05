# Role table

One bot, one job. Start with work you already know how to do yourself, write down which decisions must come back to you, and add duties only after a role is stable.

Required fields for every role (the checker enforces these):

- `name` — unique, stable.
- `mission` — one or two sentences.
- `owns` — topics this role alone is allowed to change. Two roles must not own the same topic.
- `never` — hard stops (auto-publish, spend, grade own work, invent facts).

Name a `dispatcher` who is also a role in the file. The dispatcher schedules, reviews, and improves the system. It should not do the specialist work.

The example roster in `config/roster.example.json` is a starter, not a claim that every lab needs exactly these five roles. Add a role when a real stream of work appears; do not invent a crowd of idle bots.
