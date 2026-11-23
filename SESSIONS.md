# Sessions

Append-only index. One file per session under `sessions/`. Records are immutable
after close; corrections go under an `## Amendments` heading.

| Date | Topic | Record | Outcome |
|---|---|---|---|
<!-- Add one row per session. The Record cell is a markdown link, e.g.
| 2026-01-02 | demo | [demo](sessions/2026-01-02-demo.md) | open | -->

The Record cell must be a markdown link; `check.sh` reads it to verify every file
is indexed.

## Rule
- One file per session: `sessions/YYYY-MM-DD-topic.md`.
- Distilled, not verbatim.
- Link decisions and files touched.
- Update `PROGRESS.md` and this table in the same session.
