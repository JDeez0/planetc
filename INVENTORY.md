# Inventory — every surface, every state

Artifact 1 of `PROCESS.md` §2c. One line per surface per state. This is the **coverage
map**: it exists so that no state gets decided by accident by whoever builds it, and
so incompleteness is visible rather than felt.

**Status:** first pass, 27 Nov. Every row is `todo` for its wireframe and its strings;
nothing here is a design decision. Rows marked **gap** are states the decisions do not
yet answer — they need a decision, not a drawing.

**Two columns mean two different jobs.**

- **Wire** — is there a box wireframe for this state? (`todo` · `done`)
- **Copy** — which `COPY.md` slot fills it, or `—` if it needs no words.

A row is only finished when both are done, and the state matrix (`PROCESS.md` §2d WP-9)
has checked it against the content extremes: longest title, 0 planets, 25 planets.

---

## Shell and launch

| ID | Surface | State | Wire | Copy | Source |
|---|---|---|---|---|---|
| SH-01 | Launch | Cold launch, data already resolved — a quick fade, no assembly | todo | — | D-93 |
| SH-02 | Launch | Cold launch, sync not yet resolved — the fade does not end until the flag is known | todo | — | D-94 |
| SH-03 | Launch | **gap** Sync resolution fails or never returns | todo | C-056 | D-94 names no behaviour |
| SH-04 | Shell | Five tabs, System centre, nothing pushed on top | todo | C-029…C-033 | D-24 |
| SH-05 | Shell | Tab bar hidden — all of onboarding | todo | — | D-24, D-101 |

## Onboarding — nine beats, one shot

Onboarding runs on the **System composition without chrome** (D-101). It is never
replayed over restored data (D-94); a device with no iCloud account replays it.

| ID | Beat | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| ON-01 | S0 | The wordmark | todo | C-001 | §6 |
| ON-02 | S1 | The premise, fading in | todo | C-002…C-005 | §6 |
| ON-03 | S2 | The star, then the colour choice | todo | C-006…C-008 | §6 |
| ON-04 | S3 | First dub: counter reads 1 | todo | C-009, C-010 | §6 |
| ON-05 | S4 | "make plans", the `new plan` button | todo | C-011, C-012 | §6 |
| ON-06 | S5 | The plan sheet taught by demonstration; C-013 replaced by C-014 after a beat | todo | C-013…C-015, C-021…C-028 | §6 |
| ON-07 | S6 | The planet is born and orbits; the arc opens with `me` and the planet | todo | C-016…C-019 | §6 |
| ON-08 | S7 | "good luck." then the app | todo | C-020 | §6 |
| ON-09 | S6 | **gap** The demonstration planet's gate fields — the script says "a gated-looking throw", but D-96 opens a gate only when the planet has one *and* owes payment. Both gates on teaches three swipes; none teaches two | todo | — | D-96, D-101 |
| ON-10 | Post | First real state: zero planets, 2 points | todo | C-051 | §6, PLAN §8 #10 |

## System — the loop

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| SY-01 | Empty | Zero planets: sun, sky, orbits absent or one empty ring, counter at 2 | todo | C-051 | §4, D-91 |
| SY-02 | Populated | N planets on their own ellipses, some in front of the sun and some behind | todo | — | §4 |
| SY-03 | At the cap | 25 planets; the system scaled to its known end | todo | — | D-76 |
| SY-04 | Dimmed | A repeating planet already paid today: less saturated, slightly darker | todo | — | D-49, D-58, D-86 |
| SY-05 | All spent | Every planet dimmed. Nothing is said | todo | — | D-91 |
| SY-06 | Hold | The arc opens: a semicircle below the sun, `me` plus the nearest few | todo | C-018, C-019 | D-95 |
| SY-07 | Aim | The arc scrolls round; the selected segment is under the thumb | todo | — | D-95, D-86 |
| SY-08 | Flight | The dub launched, in the air, part-way to a gated target | todo | — | D-97, D-99 |
| SY-09 | Impact | Burst in the planet's colour, +1 at impact | todo | — | D-35, D-49 |
| SY-10 | Death | One-shot: grey, shrink over 2 s, flash, counter ticks | todo | — | D-34 |
| SY-11 | Second throw | A spent planet hit again: impact plays, nothing added | todo | — | D-67, D-86 |
| SY-12 | Sun throw | Burst in the user's colourway, +1, no state change | todo | — | D-73 |
| SY-13 | Sun tapped | **gap** It reacts — a burst **or** a wobble, undecided | todo | — | D-88 |

## The planet card — tap a planet

Six things on an object described as small and minimal. What shows **at rest** versus
**on tap** is the open question (WP-5).

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| CD-01 | At rest | Title, description, attribute symbols | todo | user text | D-54 |
| CD-02 | Streak on | The count and its variable multiplier label | todo | C-035…C-039 | D-60, D-77, D-85 |
| CD-03 | Paid today | The dimmed day state | todo | C-050 | D-58 |
| CD-04 | Broken streak | **gap** How a break looks | todo | C-057 | D-51, D-64 |
| CD-05 | Open history | Tapping the score-history button | todo | C-059 | D-54 |
| CD-06 | Dismissal | How the card goes away | todo | — | PLAN §8 #2 |

## The two gates

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| GT-01 | Camera | Full-screen; the scene behind is gone; the dub in flight is hidden | todo | C-040, C-041 | D-98 |
| GT-02 | Camera | **gap** Permission denied on first use | todo | C-055 | EC-THROW-006 |
| GT-03 | Camera | A photo taken — kept, and read later in the log | todo | — | D-52, D-53 |
| GT-04 | Keypad | Sheet over a scrim; the dub stays faintly legible behind | todo | C-042, C-043 | D-98 |
| GT-05 | Keypad | 1–999, never empty | todo | — | D-62 |
| GT-06 | Keypad | **gap** The `0` key — omitted, or inert | todo | — | D-62 defers it to build |
| GT-07 | Both | Abandon: the whole throw is cancelled and nothing is written | todo | — | D-66, INV-006 |
| GT-08 | Both | Backgrounding mid-gate cancels the throw | todo | — | D-97 |
| GT-09 | Transition | Camera dismissing onto the keypad sheet | todo | — | D-98 |

## Plans

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| PL-01 | Empty | No cards | todo | C-051 | §5 |
| PL-02 | Ordered | Undated above every dated card; the rest by next due time | todo | — | D-61, D-65 |
| PL-03 | Card | Title, attribute symbols, streak, dim state — mirrors the planet | todo | C-050 | D-58, D-60 |
| PL-04 | One-shot leaving | The card leaves after the death, not before | todo | — | D-33, D-55 |
| PL-05 | At the cap | `new plan` refuses — the only refusal in the app | todo | C-034 | D-79 |
| PL-06 | Delete | The card's delete path and its confirmation | todo | C-046 | D-71 |

## Create and edit a plan

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| FM-01 | New | Opens on today, colour defaulted to the new-plan blue | todo | C-021…C-028, C-044 | D-29, D-69 |
| FM-02 | Date cleared | **gap** A time with no date — a state nothing describes | todo | C-045 | D-69 |
| FM-03 | Repeat off | `streak?` is unavailable | todo | C-025 | D-32, D-82 |
| FM-04 | Repeat daily | `streak?` becomes live | todo | C-025 | D-82 |
| FM-05 | Repeat weekly | No streak, ever | todo | C-025 | D-82 |
| FM-06 | Gates | `photo` and `score` — both cannot fail | todo | C-027, C-028 | D-52, D-56 |
| FM-07 | Colour | The picker, default baby blue | todo | — | D-29 |
| FM-08 | Edit | An existing planet, history frozen | todo | — | D-72 |

## Calendar

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| CA-01 | Month, empty | A month with no scheduled plans | todo | C-048, C-051 | §5 |
| CA-02 | Month, planned | Scheduled plans only, never dubs as entries | todo | C-048 | D-75 |
| CA-03 | Month, hit | A due slot marked, the mark stating when the dub was actually thrown — possibly another day | todo | C-049 | D-75, D-78 |
| CA-04 | Day, hours | The day view with hours; a slot and a mark can coexist at the same hour | todo | C-049 | §5, PLAN §8 #4 |
| CA-05 | Mark detail | The mark links to the log | todo | — | D-75 |
| CA-06 | Week start | **gap** Locale-derived or pinned | todo | C-048 | EC-TIME-014 |

## Shop — total, log, nothing between

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| SH-10 | Header | Lifetime points at the top | todo | — | D-28, D-68 |
| SH-11 | Log, empty | No dubs yet | todo | C-053 | §5 |
| SH-12 | Row, bare | A dub with neither photo nor score | todo | C-063 | §2, D-54 |
| SH-13 | Row, photo | Carries a photo; opened from the row | todo | C-063 | D-52, D-53 |
| SH-14 | Row, score | Carries a score | todo | C-063 | D-54 |
| SH-15 | Row, both | Photo and score | todo | C-063 | §2 |
| SH-16 | Row, deleted planet | The name as it was, not a live reference | todo | C-062 | D-71 |
| SH-17 | Sun day-row | One collapsed row per day, no planet name | todo | C-060 | D-80 |
| SH-18 | Sun row expanded | Individual throws; 200 rows is the extreme | todo | C-061 | D-84 |
| SH-19 | Photo, full size | Opened from a row; the delete path lives here | todo | C-047 | D-52 |

## Score-history sheet

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| SC-01 | Populated | The dubs that hit this planet — a query, not a stored record | todo | C-059 | D-54 |
| SC-02 | Empty | No dubs yet at this planet | todo | C-054 | D-54 |
| SC-03 | Planet deleted | Never reachable — the query cannot see a dead planet | n/a | — | INV-007 |

## Cross-cutting states

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| XC-01 | No iCloud account | **gap** Device-only data, and it dies with the app. No designed state exists | todo | C-056 | D-10, PLANNING §5.8 |
| XC-02 | Reinstall over restored data | Onboarding is skipped; the app opens on the real state | todo | — | D-94 |
| XC-03 | Reinstall, no iCloud | Onboarding replays — the only path left | todo | — | D-94 |
| XC-04 | Light appearance | Forced dark, per D-38 — needs one line and a decision | todo | — | PLANNING C5 |
| XC-05 | Orientation | Portrait only? Undecided | todo | — | PLANNING C6 |
| XC-06 | Dynamic Type enlarged | Capped, not supported — needs the cap value | todo | — | D-48 |

## Profile

| ID | State | What it shows | Wire | Copy | Source |
|---|---|---|---|---|---|
| PR-01 | Deferred tab | Nothing designed. The only possible home for the privacy-policy link, credits and a version number — a shipping dependency, not a nice-to-have | todo | C-064 | D-89, PLANNING D3 |

---

## What this pass found

Ten states the decisions do not answer, each needing a **decision, not a drawing**:
SH-03 (sync fails), ON-09 (the demonstration planet's gates), SY-13 (the sun's
reaction), CD-04 (a broken streak), GT-06 (the `0` key), FM-02 (a time with no date),
CA-06 (week start), XC-01 (no iCloud), plus the three appearance lines XC-04…XC-06. Four of them were already known and
unowned; **the inventory is the first place they are counted together**.
