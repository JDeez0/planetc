# Element ledger — every element, its states, its session

The element-level companion to `WORKPLAN.md`. One row per element, at the zoom level named.
This is the artifact that answers "how much is left?" in one glance, and the one that stops
an element being decided by accident by whoever builds it.

**Status of every row: `O` (open) unless marked.** Vocabulary: **L** locked · **P**
proposed · **O** open · **X** out of scope for v1. A row is `L` only when its session has
closed it — a decided value, rule, string and state. Nothing here is a design decision yet.

**Zoom** (from `WORKPLAN.md` §1): L2 region · L3 element · L4 micro-part · L5 state or
behaviour. Session IDs are `WORKPLAN.md` S0…S16.

**Counts as seeded, 27 Nov** (recomputed, not typed): 172 rows — 10 regions, 61 elements,
44 micro-parts, 57 behaviours. 19 rows are flagged **rule hole**, meaning no decision
answers them.

---

## Launch and shell — session S13

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| LF-01 | Cold-launch fade | L3 | quick fade; does not end before the onboarding flag is known | D-93, D-94 | S13 |
| LF-02 | First frame after the fade | L4 | the first thing drawn; no snapshot story exists | — | S13 |
| LF-03 | Sync-waiting state | L5 | nothing shown, or something — **rule hole** | D-94 | S13 |
| LF-04 | Sync-failed state | L5 | **rule hole** — no behaviour named at all | D-94, SH-03 | S13 |
| LF-05 | No-iCloud state | L5 | **rule hole** — device-only data, dies with the app | D-10, XC-01 | S13 |
| LF-06 | Status bar | L4 | treated how, over near-black | — | S13 |
| LF-07 | Safe areas | L4 | top air under the status bar; bottom under the tab bar | HIG | S13 |
| LF-08 | Tab bar hidden | L5 | all of onboarding runs without it | D-24, D-101 | S13 |
| LF-09 | Orientation | L5 | **rule hole** — locked portrait, or defined behaviour | XC-05 | S13 |
| LF-10 | Dynamic Type cap | L4 | **rule hole** — the cap value | D-48, XC-06 | S13 |

## Tab bar — sessions S2, S14

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| TB-01 | Bar container | L2 | height, top edge, hairline or none, scroll-edge behaviour | D-24 | S2 |
| TB-02 | Tab item ×5 | L3 | selected · unselected · badged? (none exists) | D-24 | S14 |
| TB-03 | Tab glyph ×5 | L4 | Calendar · Plans · System · Shop · Profile | D-24, D-89 | S14 |
| TB-04 | Tab label ×5 | L4 | one word each; C-029…C-033 | D-24 | S15 |
| TB-05 | Selected state | L5 | how selection reads without colour alone | D-24 | S14 |

## Onboarding — nine beats, one shot — session S12

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| ON-01 | Wordmark | L3 | S0 only; typeface decision carries it | D-37, §6 | S12 |
| ON-02 | Premise lines | L3 | fade in, one at a time; C-002…C-005 | §6 | S12 |
| ON-03 | The star | L3 | drawn, then it becomes the sun | §6 | S12 |
| ON-04 | Colourway choice | L3 | five swatches; the only onboarding interaction that writes | D-29, §6 | S12 |
| ON-05 | Counter | L4 | reads 0, then 1 after the first dub | D-28 | S4 |
| ON-06 | `make plans` control | L3 | C-011, C-012 | §6 | S12 |
| ON-07 | Plan-sheet demonstration | L3 | the sheet taught by demonstration; C-013 replaced by C-014 after a beat | §6 | S12 |
| ON-08 | Planet born and orbiting | L5 | birth transition, then the orbit | §6 | S3 |
| ON-09 | The gated-looking throw | L5 | **rule hole** — both gates on teaches three swipes, none teaches two | D-96, D-101, ON-09 | S12 |
| ON-10 | `good luck.` | L3 | C-020; the exit condition | §6 | S12 |
| ON-11 | Per-beat timing | L5 | the durations and the fade between beats | — | S12 |
| ON-12 | End state | L5 | zero planets, 2 points, tab bar arrives | C-051, PLAN §8 | S12 |

## System — the loop — sessions S3, S4

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| SY-01 | Sun | L3 | at rest · tapped · hit by a dub | D-88, D-73 | S3 |
| SY-02 | Sun's reaction | L5 | **rule hole** — burst or wobble | D-88 | S3 |
| SY-03 | Sun size and position | L4 | proportion of the screen; relation to the counter | — | S3 |
| SY-04 | Orbit path ×N | L3 | ellipse per planet; in front of the sun · behind it | §4 | S3 |
| SY-05 | Orbit formula | L5 | **rule hole** — distribution at N = 1…25, scale-down law | §4 | S3 |
| SY-06 | Planet body | L3 | one-shot · repeating · dimmed · dying · dead | D-29, D-34, D-49 | S3 |
| SY-07 | Planet size | L4 | one size, or a function of N | — | S3 |
| SY-08 | Planet colourways | L4 | five, user-picked, default blue | D-29 | S1 |
| SY-09 | Dim treatment | L4 | one token, three surfaces (planet · card · arc) | D-86, INV-005 | S1 |
| SY-10 | Streak flash | L5 | on extension and on touch; the glyph and the timing | D-64 | S4 |
| SY-11 | Death sequence | L5 | grey → shrink over 2 s → flash → gone | D-34 | S4 |
| SY-12 | Sky | L2 | density, and whether it moves — **rule hole** (moves?) | §4 | S3 |
| SY-13 | Counter | L3 | lifetime total; the glyph beside it | D-28 | S3 |
| SY-14 | Counter animation | L5 | when a point lands; the no-animation case | D-35 | S4 |
| SY-15 | The dub (`W`) | L3 | rises · held · in flight · stalled · landed | D-95, D-97 | S4 |
| SY-16 | Dub shape and size | L4 | — | — | S4 |
| SY-17 | Hold window | L5 | **rule hole** — how short "very short" is | D-95 | S4 |
| SY-18 | The arc | L2 | closed · open; semicircle below the sun | D-95 | S4 |
| SY-19 | Arc radius and position | L4 | radius, vertical position, relation to the sun | — | S4 |
| SY-20 | Arc segments | L3 | `me` + the nearest few; all 25 in the viewport | D-86 | S4 |
| SY-21 | Segment geometry | L4 | width, gap, how many are visible at N = 25 | — | S4 |
| SY-22 | Segment labels | L4 | `me` (C-018); the planet's name or glyph (C-019) | C-018, C-019 | S4 |
| SY-23 | Spent segment | L5 | dimmed, still selectable, pays 0 | D-86, D-67 | S4 |
| SY-24 | Scroll-to-selection mapping | L5 | thumb travel → which segment is under it; the snap | D-95 | S4 |
| SY-25 | Aim feedback | L5 | what confirms the selection without a second control | — | S4 |
| SY-26 | Launch | L5 | flight path, speed, easing | D-97 | S4 |
| SY-27 | Stall point | L5 | **rule hole as a number** — where a stopped dub sits | D-99 | S4 |
| SY-28 | Stalled state | L5 | what it does while waiting, what resumes it | D-97, D-99 | S4 |
| SY-29 | Impact animation | L5 | shared with D-49's dim; one animation, both cases | D-49 | S4 |
| SY-30 | Empty system | L5 | N = 0: no orbit, or one empty ring | D-91, SY-01 | S3 |
| SY-31 | Tab bar footprint | L4 | what the field does behind it | — | S3 |
| SY-32 | Reduce Motion variants | L5 | what replaces each of the above | D-48 | S4 |
| SY-33 | Haptic points | L5 | throw · gate · impact · death — named now, valued at device testing | D-47 | S4 |

## Camera gate — session S5

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| CG-01 | Full-screen camera | L2 | the only full-screen gate | D-98 | S5 |
| CG-02 | Frame guides | L4 | none, or a frame — no decision names one | — | S5 |
| CG-03 | Shutter | L3 | its verb (C-040); its disabled state (none) | D-52 | S5 |
| CG-04 | Exit | L3 | C-041; cancels the whole throw | D-66 | S5 |
| CG-05 | After the shutter | L5 | straight to the keypad: no look-first step, no retake, no judgement of the photo | D-52, D-57, D-198 | S5 |
| CG-06 | Permission denied | L5 | a full-screen state: one line (C-055) and one button to Settings. The app's only blocking state | D-198, EC-THROW-006 | S5 |
| CG-07 | Photo stored | L5 | kept with the dub (D-52); discarded on abandon (D-66) | D-52, D-66 | S5 |

## Keypad gate — session S5 · PAUSED

The founder has put this surface in doubt: the dub's score will *not* be chosen after the throw but
"determined somehow in dub creation". The rows below record what the plan assumed; **none is designed**
and none is built. See `DECISIONS.md`'s process correction, 2026-12-07.


| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| KG-01 | Scrim | L4 | how much of the System dims behind the sheet | D-98 | S5 |
| KG-02 | Sheet | L2 | radius, padding, height, drag handle | D-98 | S5 |
| KG-03 | Instruction line | L3 | C-042 | D-98 | S5 |
| KG-04 | Digit key ×9 | L3 | digits 1–9 and no `0` key, so the score is 1–999 and an empty submit cannot exist | D-62, D-198 | S5 |
| KG-05 | Value display | L3 | 1–999; cannot be empty | D-62 | S5 |
| KG-06 | Backspace | L3 | at one digit it does nothing: the key stays enabled and the value stays | D-198 | S5 |
| KG-07 | Confirm | L3 | C-043; **no disabled state** — the value cannot be empty, so the button has nothing to refuse | D-57, D-198 | S5 |
| KG-08 | Exit / dismiss | L3 | drag-to-dismiss cancels the throw | D-66 | S5 |
| KG-09 | Transition camera → keypad | L5 | D-98 says they are not the same kind of panel; the move between them is undrawn | D-98 | S5 |
| KG-10 | Resume from stall | L5 | the dub resumes from where it stopped | D-99 | S5 |
| KG-11 | Backgrounded mid-gate | L5 | the throw is cancelled; what the screen shows on return | D-97 | S5 |
| KG-12 | Reduce Motion | L5 | what replaces the sheet transition | D-48 | S5 |

## Planet card — session S6

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| PC-01 | Container | L2 | shape, size, anchoring, dismissal — **the six-things problem** | PLAN §8 | S6 |
| PC-02 | Title | L3 | longest title is a content extreme | D-54 | S6 |
| PC-03 | Description | L3 | free text; truncation rule | — | S6 |
| PC-04 | Attribute glyph row | L3 | photo · score · repeat; one meaning each | PLAN §7 | S14 |
| PC-05 | Streak count | L3 | format is C-039; shown only when `streak` is on | D-60, D-82 | S6 |
| PC-06 | Multiplier label | L3 | `1× 1.5× 2× 3×` at each rung; format C-035…038 | D-77, D-81 | S6 |
| PC-07 | History control | L3 | opens the score-history sheet | D-54 | S6 |
| PC-08 | Day state | L3 | spent word — C-050, or nothing | D-58, D-91 | S6 |
| PC-09 | Photo indicator | L4 | that a photo exists; not the photo | D-53 | S6 |
| PC-10 | Broken streak | L5 | **rule hole** — how a reset shows, if at all | D-51, CD-04 | S6 |
| PC-11 | Deleted planet | L5 | unreachable by query | INV-007 | S6 |
| PC-12 | After death | L5 | one-shot dies: the card leaves | D-33 | S6 |

## Plans — session S7

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| PL-01 | List | L2 | order by next due, undated above; 25 max | D-61, D-65 | S7 |
| PL-02 | Card | L3 | mirrors the planet | D-58 | S7 |
| PL-03 | Undated group | L3 | above every dated card | D-65 | S7 |
| PL-04 | Dim state | L4 | the same token as the planet | D-86 | S7 |
| PL-05 | `new plan` | L3 | bottom left; C-011 | §6 | S7 |
| PL-06 | Cap refusal | L3 | **the app's only refusal** — C-034, placed here | D-79 | S7 |
| PL-07 | Edit entry | L3 | the form, prefilled | D-72 | S7 |
| PL-08 | Delete entry | L3 | the confirmation C-046 | D-71 | S7 |
| PL-09 | Empty state | L5 | C-051 | D-91 | S7 |
| PL-10 | 25-card scroll | L5 | scroll behaviour at the cap | — | S7 |

## Create / edit form — session S8

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| FM-01 | Sheet | L2 | height, scroll, keyboard interaction | — | S8 |
| FM-02 | Title field | L3 | required? — **rule hole** (no validation rule exists) | — | S8 |
| FM-03 | Description field | L3 | optional, multi-line | — | S8 |
| FM-04 | Colour control | L3 | **the control itself is undecided**, not just the five colours | D-29 | S8 |
| FM-05 | Repeat control | L3 | `off · daily · weekly`, three states | D-82 | S8 |
| FM-06 | Streak toggle | L3 | only available when repeat is daily | D-32, D-82 | S8 |
| FM-07 | Date row | L3 | opens on today; clearable | D-69 | S8 |
| FM-08 | Cleared date state | L5 | **rule hole** — what the row reads and what the planet becomes | D-69, FM-02 | S8 |
| FM-09 | Time row | L3 | time with no date is the same hole | D-69 | S8 |
| FM-10 | Save | L3 | C-044; behaviour with an empty title | — | S8 |
| FM-11 | Cancel | L3 | discards; no confirmation decided | — | S8 |
| FM-12 | Keyboard | L4 | focus order, dismissal, what is pushed | — | S8 |
| FM-13 | At the cap | L5 | the form is not reachable; the refusal lives in Plans | D-79 | S8 |
| FM-14 | Editing | L5 | history frozen; what a repeat change does to a live streak | D-72 | S8 |

## Calendar — session S9

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| CA-01 | Month header | L3 | format and weekday initials — C-048 | D-75 | S9 |
| CA-02 | Month navigation | L3 | forward/back; how far | — | S9 |
| CA-03 | Weekday row | L4 | week start — **rule hole** (locale or pinned) | EC-TIME-014 | S9 |
| CA-04 | Day cell ×42 | L3 | empty · scheduled · hit · both · today | D-75 | S9 |
| CA-05 | Scheduled dot | L4 | that a plan is due that day | D-75 | S9 |
| CA-06 | Hit mark | L4 | says *when* the dub was thrown, which may not be the due day — C-049 | D-78 | S9 |
| CA-07 | Mark → log link | L5 | tapping a mark opens the log entry | D-75 | S9 |
| CA-08 | Day view | L2 | hours; a scheduled slot and a hit at another hour coexisting | D-75 | S9 |
| CA-09 | Hour rows | L3 | granularity of the day view | D-75 | S9 |
| CA-10 | `new plan` | L3 | same control as Plans | §6 | S9 |
| CA-11 | Empty month | L5 | nothing said, or a line | D-91 | S9 |
| CA-12 | DST pair | L5 | **rule hole** — skipped hour and repeated hour | EC-TIME-010/011 | S9 |

## Shop and the log — session S10

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| SH-01 | Score total | L3 | the lifetime number; nothing above it | D-68, D-90 | S10 |
| SH-02 | Log section | L2 | at the bottom; nothing between it and the score | D-68 | S10 |
| SH-03 | Log row | L3 | four shapes: photo · score · both · neither | D-53, D-54 | S10 |
| SH-04 | Planet name in a row | L4 | the name as it was, not a live reference | D-71 | S10 |
| SH-05 | Timestamp in a row | L4 | what it states, and in what order | — | S10 |
| SH-06 | Sun day row | L3 | one collapsed row per day — C-060 | D-80 | S10 |
| SH-07 | Expand control | L4 | expands to individual throws | D-84 | S10 |
| SH-08 | Individual throw row | L3 | what one sun throw looks like — C-061 | D-84 | S10 |
| SH-09 | Photo thumbnail | L4 | in the row | D-53 | S10 |
| SH-10 | Full-size photo view | L3 | opens from the row | D-53 | S10 |
| SH-11 | Delete a photo | L3 | the second deletion; C-047 | D-53 | S10 |
| SH-12 | Empty log | L5 | C-053 | — | S10 |
| SH-13 | Row scroll and grouping | L5 | grouping by day, and the scroll behaviour | — | S10 |

## Score history — session S11

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| HS-01 | Sheet | L3 | what the card's control opens — C-059 | D-54 | S11 |
| HS-02 | Row | L4 | one dub: when and what | D-54 | S11 |
| HS-03 | Empty | L5 | C-054 | D-54 | S11 |
| HS-04 | One-shot | L5 | the history dies with the card | D-55 | S11 |
| HS-05 | Dismissal | L5 | drag · tap-out · close | — | S11 |

## Deletions — sessions S7, S10

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| DL-01 | Delete a planet | L3 | card and planet go, log stays | D-71 | S7 |
| DL-02 | Its confirmation | L3 | C-046: two buttons and a sentence | D-71 | S7 |
| DL-03 | Delete a photo | L3 | the second deletion, from the full-size view | D-53 | S10 |
| DL-04 | Its confirmation | L3 | C-047 | D-53 | S10 |
| DL-05 | Undo | L5 | none exists, for either | D-26, D-46 | S7 |

## Cross-cutting — sessions S13, S2

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| XC-01 | Background colour | L4 | near-black, not `#000` | D-38 | S1 |
| XC-02 | Forced dark | L5 | one rule, stated out loud | D-38, XC-04 | S13 |
| XC-03 | Reduce Motion | L5 | the collapse for every transition | D-48 | S2 |
| XC-04 | Type cap | L4 | the value | D-48, XC-06 | S13 |
| XC-05 | Hit target | L4 | 44 pt, and the exceptions | HIG | S2 |
| XC-06 | Spacing scale | L4 | the steps | — | S2 |
| XC-07 | Radius scale | L4 | the steps | — | S2 |
| XC-08 | Hairline | L4 | width and colour | — | S2 |
| XC-09 | Motion vocabulary | L4 | durations and easings, named once | — | S2 |
| XC-10 | Haptics | L5 | in scope; no work before device testing | D-47 | S4 |
| XC-11 | Sound | L5 | same | D-47 | S4 |
| XC-12 | Reinstall over restored data | L5 | onboarding skipped | D-94 | S13 |
| XC-13 | Reinstall, no iCloud | L5 | onboarding replays — the only path left | D-94 | S13 |

## Lexicon — session S14

| ID | Element | Zoom | States / behaviour | Source | Session |
|---|---|---|---|---|---|
| LX-01 | Photo glyph | L4 | gate + row + card; one meaning | PLAN §7 | S14 |
| LX-02 | Score glyph | L4 | same | PLAN §7 | S14 |
| LX-03 | Repeat-daily glyph | L4 | same | PLAN §7 | S14 |
| LX-04 | Repeat-weekly glyph | L4 | same | PLAN §7 | S14 |
| LX-05 | Streak glyph | L4 | same | PLAN §7 | S14 |
| LX-06 | History control glyph | L4 | same | PLAN §7 | S14 |
| LX-07 | Multiplier glyph | L4 | same | PLAN §7 | S14 |
| LX-08 | Shooting star | L4 | the sun's row and the counter | §4 | S14 |
| LX-09 | Glyph draw | L5 | drawn as shapes, then frozen as one asset set | THIRDPARTY | S14 |

---

## How this file is used

A session changes a row from `O` to `P` when a proposal exists — a wireframe, a compiled
transition in `FLOWS.md`, or the assistant's provisional value — and to `L` in one of two ways
(D-109): **instrument** rows when the value is in the token table at `L`, judged in place and
accepted or overruled by the founder; **authored** rows when the founder's own words have
landed and are quoted beside the value. `scripts/status.sh` prints the counts by status; no
count in this repo is maintained by hand.

**A row that is `X` is out of v1 on purpose** and carries its decision number — Profile
(D-89), monetisation, social, notifications, widgets, EventKit, localisation (D-11…D-17).
