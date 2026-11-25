# Progress

**Last updated:** 2026-11-25
**Phase:** planning — documents only, no code (D-23)

## Where we are

The founder described the app for the first time on 2026-11-25: onboarding in
nine screens, the core loop, the economy, and the five tabs. That description is
recorded in `DESCRIPTION.md` and is the first real product truth in this
repository.

The apparatus around it also exists: a research corpus with sources, a decision
log with twenty-five founder answers, and a process plan with gates. The scaffold
built early has been deleted (D-22), because it was written against a stack that
turned out to be wrong and it was arguing for itself.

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

1. **Resolve the seven open structural questions** listed at the end of
   `DESCRIPTION.md` §8 — gesture grammar, target set, the `test` planet, the
   `score` type, calendar timestamp, counter meaning, planet appearance.
2. **Write the derived spec** — `PLAN.md` §3–§7 rewritten from `DESCRIPTION.md`,
   with the browser-stack sections removed.
3. Then the rest of the UXUI, as the founder describes it: logs, profile,
   recurrence.
4. Then the visual phase — chrome, tokens, one reference screen.

## Blocked

Nothing. The last three blockers were answered on 2026-11-25.

## Debt / open questions

- **Recurrence** — unspecified by design; must not be pre-designed.
- **iCloud merge semantics** — two devices editing the same day offline.
- **Licensing** — icon sets and SFX terms, three passes have failed to return it.
- **Accessibility** — a chosen exclusion (D-17), not a solved problem.
- **`PLAN.md`** still contains browser-stack sections; stale until revised with
  the founder's product description.
