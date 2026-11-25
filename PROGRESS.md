# Progress

**Last updated:** 2026-11-25
**Phase:** planning — documents only, no code (D-23)

## Where we are

The product is not yet described. What exists is the surrounding apparatus: a
research corpus with sources, a decision log with twenty-three founder answers,
and a process plan with gates. The scaffold that was built early has been
deleted (D-22), because it was written against a stack that turned out to be
wrong and it was arguing for itself.

## Fixed and no longer open

| | |
|---|---|
| Platform v1 | iPhone only (D-7) |
| Framework | SwiftUI (D-20) |
| Minimum iOS | 26 (D-21) |
| Oldest device | iPhone 15 — 60 Hz, 16.6 ms (D-8) |
| Time base | Local device date (D-9) |
| Sync | iCloud, no accounts (D-10) |
| Out of scope v1 | Monetisation, social, notifications, widgets, EventKit, localisation, accessibility (D-11…D-17) |

## Done

- [x] Four research passes: `research/2D-ANIMATION.md`, `MOTION.md`, `SYSTEMS.md`
- [x] Decision log normalised — open proposals reverted, twenty-three entries
- [x] `PROCESS.md` — the plan for how work gets done, with gates
- [x] `AGENTS.md` rewritten for a planning-phase SwiftUI project
- [x] Web scaffold deleted; `TECH-DECISIONS.md` marked void

## Next

1. **The product model, from the founder** — what a goal is, what a day is, what
   a dub is. Everything downstream waits on this.
2. Then: recurrence semantics (D-18 is decided in principle, unspecified).
3. Then: the visual phase — navigation, chrome, tokens, one reference screen.

## Blocked

Nothing. The last three blockers were answered on 2026-11-25.

## Debt / open questions

- **Recurrence** — unspecified by design; must not be pre-designed.
- **iCloud merge semantics** — two devices editing the same day offline.
- **Licensing** — icon sets and SFX terms, three passes have failed to return it.
- **Accessibility** — a chosen exclusion (D-17), not a solved problem.
- **`PLAN.md`** still contains browser-stack sections; stale until revised with
  the founder's product description.
