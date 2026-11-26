# Progress

**Last updated:** 2026-11-26
**Phase:** planning — documents only, no code (D-23)
**Repo:** `github.com/JDeez0/planetc` (private), branch `master`

## Where we are

**The product model is closed.** As of D-93 there is no known semantic hole left in
the product: every object, every rule and every state a screen must obey has a
decision behind it. 93 decisions, contiguous, none missing.

What does **not** exist: a single designed screen. No layout, no typeface, no
colour values, no spacing scale, no copy beyond the onboarding script the founder
wrote. That is the next phase's entire job.

The description itself is `DESCRIPTION.md` — the founder's words, verbatim, with
`[sic]` flags left intact. `PLAN.md` is the derived model: objects, six rules, the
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

**Product** — the description, the derived model, and 93 decisions covering:
the loop · two planet classes · the economy (payout once per day, the 1×/1.5×/2×/3×
ladder, unlimited sun points, halves) · targeting · gates as ritual · the calendar
as plans-with-marks · logs · the 25-planet cap · edition rules · deletion rules.

**Register** — `PLANNING.md` §8 gap register, pass 2, closed against the decisions.

## Next

In order. Each has a named first action, so a session can start without thinking.

**1. Design the first screen — the gate panels.**
The last undefined interaction in the loop. Semantics are complete (D-52, D-56,
D-57, D-62, D-66); only layout, type and values are missing. Two panels: a
full-screen camera that cannot fail, and a keypad for 1–999 that cannot fail.
First action: write the box-wireframe for both plus a content inventory, as
artifacts `todo` in `PLAN.md` §8.

**2. The planet card.**
Now the most crowded object in the app: title, description, attribute symbols, the
score-history button (D-54), day state (D-58) and the streak count with its
variable multiplier label (D-60, D-77, D-85). First action: decide what the card
must show *at rest* versus after a tap, since it cannot show six things.

**3. The visual system, before any screen is built twice.**
The dim treatment is one token rendered in **three** places — planet, card, arc
segment (D-86). It must be designed once. Same for the shared impact animation
(the sun's, reused on every planet hit, D-49). Needs: typeface family and licence,
colour values, 8 px spacing scale, radius family, the five colourways.

**4. The rest of the surfaces** — Plans list, calendar month and day, create-plan
form (opens on today, clearable date per D-69), log rows, score-history sheet,
Shop layout, Profile (deferred, D-89).

## Open questions, by owner

**The founder's** — the copy, in full. Specifically the two that are load-bearing:
the **cap refusal sentence** (the only refusal in the app, D-79) and the wording
that must stay **kind-neutral** because D-74 forbids calling a planet a task or a
goal. Also: how a broken streak looks (D-51) and the five icons as drawn objects.

**The assistant's, to decide when they bite** — the DST skipped-hour policy, the
timezone-travel rule, the clock-tamper position, the orbit layout for N ≤ 25, the
hold-window duration, and every motion value except the 2-second death.

**Unconfirmed inference** — `PLAN.md` §3 step 4. The description states that a gated
planet needs a gate, then a third swipe; and it states that in onboarding a dub flies
on **release**. It never says where in the sequence the gate opens. The inference is
that it opens **after the target is chosen**, i.e. after release. Confirm before
building the gated flow.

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
2. `PLAN.md` §2, §2b, §3 — objects, six rules, the loop.
3. `PLANNING.md` §8 — the gap register and what it cost to find.
4. `PROCESS.md` §2c — how a screen gets specified (five artifacts, three statuses).
5. This file's **Next**, item 1.
