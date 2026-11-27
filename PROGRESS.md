# Progress

**Last updated:** 2026-11-27
**Phase:** planning — documents only, no code (D-23)
**Repo:** `github.com/JDeez0/planetc` (private), branch `master`

## Where we are

**The product model is closed.** Every object, every rule of the loop, the economy
and the object set has a decision behind it: 101 entries, contiguous, none missing —
**100 product rules plus D-100**, which is the design order rather than a rule.

Four entries still defer a *rule* rather than a value, and they are named debt, not
closure: D-62's `0` key, D-88's burst-or-wobble, D-69's time-with-no-date state,
and D-94's slow-or-failed sync resolution. None blocks a wireframe; all four must
be decided before the loop is built.

What does **not** exist: a single designed screen. No layout, no typeface, no
colour values, no spacing scale, no copy beyond the onboarding script the founder
wrote. That is the next phase's entire job — `PROCESS.md` §2d, WP-0…WP-11.

The description itself is `DESCRIPTION.md` — the founder's words, verbatim, with
`[sic]` flags left intact. `PLAN.md` is the derived model: objects, the rules, the
loop, the five surfaces, and the list of what is still undesigned.

An earlier web scaffold was deleted (D-22); `TECH-DECISIONS.md` is stamped **void**
and kept only as archaeology.

## Fixed

| | |
|---|---|
| Platform v1 | iPhone only (D-7) |
| Framework | SwiftUI (D-20) |
| Minimum iOS | 26 (D-21) |
| Oldest device | iPhone 15 — 60 Hz, 16.6 ms (D-8) |
| Build environment | Codemagic, renders fetched back to Linux (D-44) |
| Time base | Local device date, day starts at midnight (D-9, D-50) |
| Sync | iCloud private DB, no accounts (D-10) |
| Out of scope v1 | Monetisation, social, notifications, widgets, EventKit, localisation, accessibility beyond D-48 (D-11…D-17) |
| Haptics and sound | In scope, no work before device testing (D-47) |

## Done

**Research** — `research/SYSTEMS.md`, `MOTION.md`, `2D-ANIMATION.md`, `TIME.md`,
`HAPTICS.md`, `SHIPPING.md`. Roughly 3,000 lines with sources.

**Process** — `PROCESS.md` (gates, artifact set, elicitation protocol, the
perfectionism rule), `AGENTS.md` (planning-phase contract, D-39 specificity rule,
§2b visual handoff).

**Product** — the description, the derived model, and 99 product decisions covering:
the loop · two planet classes · the economy (payout once per day, the 1×/1.5×/2×/3×
ladder, unlimited sun points, halves) · targeting · gates as ritual · the calendar
as plans-with-marks · logs · the 25-planet cap · edition rules · deletion rules.

**Register** — `PLANNING.md` §8 gap register, pass 2, closed against the decisions.

## Next

**The design-phase plan is `PROCESS.md` §2d** — eleven work packages, WP-0…WP-11,
in order, with owners and exit criteria (D-100). Twelve to thirteen sessions.

The order changed on 27 Nov: the **System surface comes before the gate panels**,
because D-99's stalled dub sits at a position that only the System composition can
define.

| | Package | First action |
|---|---|---|
| 0 | WP-0 Method scaffolding | Write the artifact registry (13 surfaces × states, all `todo`), the state-matrix template, the device matrix |
| 1 | WP-1 Inventory | One line per surface per state, including no-iCloud, at-cap, first-launch, camera-denied, reinstall-over-restored-data |
| 2 | WP-2 Flows | Draw cold launch → onboarding → one dub (all three gate branches) → make a plan → review → delete → reinstall |
| 3 | WP-3 System | Box wireframe at N = 0, 1, 6, 12, 25; arc radius, viewport and the stall point as numbers; the orbit curve as a formula; the sky's density and whether it moves; D-88's burst-or-wobble decided |
| 4 | WP-4 Gates | Camera and keypad wireframes against WP-3's stall position, plus the transition between them |
| 5 | WP-5 Card + Plans | Decide what the card shows **at rest** versus **on tap** — it cannot show six things (D-54, D-58, D-60, D-77, D-85) |
| 6 | WP-6 Form + Calendar | Field order; a scheduled slot and a hit mark coexisting at the same hour; `new plan` at the cap |
| 7 | WP-7 Shop, log, score history, empty states | One row shape for photo, score, both, neither, deleted planet, sun day-row; the two deletions and their strings |
| 8 | WP-8 Tokens | Typeface shortlist with licences; the dim token in its three contexts; the icon lexicon |
| 9 | WP-9 State matrix + audit | States × content extremes (longest title, 0 planets, 25) |
| 10 | WP-10 Copy sweep (founder) | One voice across the strings each package already drafted (D-102), plus the four that belong to no surface |
| 11 | WP-11 Readiness review | Check the seven-item bar in `PROCESS.md` §2d row by row |

### Who decides what, after D-103

**Every design decision and every string is the founder's.** The assistant produces
the artifact, records the decision verbatim, and names what it leaves uncovered or
what it contradicts. It does not propose a layout or fill a string slot unless asked
for options. So the two tracks through those packages are:

**The inventory (WP-1) is now a list of decisions the founder has to make**, in
dependency order — a surface, then a state, then the slots that state needs filled.
Coverage is the assistant's deliverable: a state nobody thought of is a decision
nobody was asked for.

**The 31 string slots are the assistant's map and the founder's words.** `COPY.md`
enumerates them (17 tier A whose length decides layout, 8 tier B that follow the
matrix, 6 tier C). Tier A must be written before its wireframe, for the reason in
D-102.

### Blocking, and the founder's to decide

**D-23 forbids scaffolds; D-40/D-41/D-43 need a rendered screen to judge.** Under
D-23 as written, no visual decision in WP-3…WP-9 can be judged. Three exits are in
`PROCESS.md` §2d; **A is recommended** — a throwaway specimen scaffold (type
specimen, colour chips, spacing and radius cards, the dim token three ways), no
app surfaces, deleted after the picks. **Nothing else blocks.**

## Open questions, by owner

**The founder's** — the copy, in full. Specifically the two that are load-bearing:
the **cap refusal sentence** (the only refusal in the app, D-79) and the wording
that must stay **kind-neutral** because D-74 forbids calling a planet a task or a
goal. Also: how a broken streak looks (D-51), the five icons as drawn objects, and
**whether the onboarding demonstration planet carries both gates** — D-96 opens a gate
only when the planet has one *and* still owes a payment, so the script's
"gated-looking throw" teaches either the three-swipe or the two-swipe path depending
on two fields nobody has set (D-101).

**The assistant's, to decide when they bite** — the DST skipped-hour policy (and its
repeated-hour twin), the clock-tamper position, the orbit layout for N ≤ 25, the
hold-window duration, and every motion value except the 2-second death. The five
uncertainty classes are listed as readiness-bar item 5 in `PROCESS.md` §2d.

**Resolved, do not re-open:** timezone travel is the device's zone at throw time
(D-9, D-50; `PLANNING.md` §G, A7) — the date-line anomaly is accepted. Month-end and
leap-day rules are moot: `repeat` is `off / daily / weekly` only (D-82), so no
`BYMONTHDAY` case exists.

**No inferences left in the loop.** The last one — where in the sequence a gate
opens — was confirmed by D-95: `swipe · hold · aim · swipe · gate · swipe`. Nothing
in §3 of `PLAN.md` is marked *(inferred)*.

## Known consequences and deliberate oddities

- **Onboarding can only be resolved after sync.** The flag travels with the data
  (D-94), so the app cannot choose its first screen until it knows whether the flag
  exists — and the D-93 fade must not end before then. A device with no iCloud account
  therefore replays onboarding on reinstall; that is the only path left, and it
  follows from D-10.
- **The tab called `Shop` sells nothing** (D-68, D-90). Deliberate; do not correct.
- **The avatar can never be changed** — the sun opens nothing (D-88) and Profile is
  deferred (D-89).
- **`DESCRIPTION.md` still says "buy with points"** where D-36/D-68 say points are
  never spent, and it says Plans lists cards "in order of recency" where D-61 says
  next-due. The founder's text is not to be edited; the decisions carry the meaning.
- **`TECH-DECISIONS.md` is void** (TD-1…TD-8). It describes a web stack that no longer
  exists. Kept as a record only.

## Deferred on purpose — do not raise as gaps

Mis-throw irreversibility (D-46) · Profile (D-89) · haptics and sound until device
testing (D-47) · recurrence semantics beyond daily/weekly · every word of copy.

## How to resume in one minute

1. `DECISIONS.md` — read the **Current truth** table, then D-45 onward.
2. `PLAN.md` §2, §2b, §3 — objects, the rules, the loop.
3. `PLANNING.md` §8 — the gap register and what it cost to find.
4. `PROCESS.md` §2c — how a screen gets specified (five artifacts, three statuses).
5. `PROCESS.md` §2d — the eleven work packages and the readiness bar. The first is
   WP-0.
