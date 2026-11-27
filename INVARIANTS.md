# Invariants

Cross-cutting truths that no single screen can see. Status: `open` · `covered` ·
`waived`. A `covered` row names its test.

Write the failing test **when the rule is written**, not after. Every one of these is
invisible from a single screenshot, which is exactly why they are here.

| ID | Invariant | Status | Test or waiver |
|---|---|---|---|
| INV-001 | **A planet pays at most once per day.** Payout is *derived* from stored throws (is there an earlier throw at this planet with this day key), never from a stored "paid" flag | open | — |
| INV-002 | **Nothing runs at midnight.** Every day-derived fact — dim state, streak, payout, the sun's daily count — is recomputed on read from timestamps and the current day key | open | — |
| INV-003 | **Points are integer half-points.** No `Float` accumulation; totals are exact and always end in `.0` or `.5` | open | — |
| INV-004 | **A dub records what it earned and what it hit.** Multiplier, title and colour are snapshotted at throw time, so editing a planet never rewrites history | open | — |
| INV-005 | **One dim treatment, three surfaces.** The planet, the Plans card and the arc segment are rendered from one function, so they can never disagree about "already paid today" | open | — |
| INV-006 | **A cancelled throw writes nothing.** No dub, no photo, no score, no point, no log row — no partial state exists at any moment | open | — |
| INV-007 | **Deleting a planet leaves no dangling reference.** Log rows keep their name as text; the score-history query never sees a dead planet | open | — |
| INV-008 | **The log loses nothing.** Every dub is stored with its time; the per-day sun grouping is presentation only and expands to the same set | open | — |
| INV-009 | **Live planets never exceed 25.** The cap is enforced at creation, and no other path can add one | open | — |
| INV-010 | **The loop lives on one composition only.** Nothing outside the System surface can create a dub or throw it. Onboarding takes its two dubs on that same surface without chrome (the tab bar is hidden for all of onboarding, `PLAN.md` §4/§6) — so onboarding is the System composition, not a second loop | open | — |
| INV-011 | **Streak and multiplier are pure functions** of throw history and the current day — never a running value that could drift out of sync | open | — |
| INV-012 | **The schedule never gates anything.** No path in the app refuses a throw on the basis of the date (the cap refusal is the only refusal anywhere) | open | — |
| INV-013 | **Restored data never contradicts a fresh install.** Onboarding, the cap, the streak ladder and the payout rule give the same answers with 0 planets and with 25 | open | — |

## Adding one

Worth a row only if it spans more than one screen or more than one entry point. One
screen → `EDGE-CASES.md`. One function → a unit test.

When a defect appears that no screen-level test could see, add the row **and** the
regression test in the same change.
