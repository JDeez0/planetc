# Workplan — every element, and the session it is decided in

**Status: the plan.** Adopted 27 Nov 2026 as D-106 and amended the same day by D-109: the
founder originates, the assistant compiles, and the instrument values are the assistant's to
choose provisionally. `PROCESS.md` keeps only the method. Companion: `PROCESS-REVIEW.md` (why
the eleven-package plan was replaced).

**The rule this file exists to enforce.** No element of the app may be decided by
accident. Every region, element, micro-part, state and behaviour gets a row, a session,
and an instrument. If something is not on this list, it is not on the app.

---

## 1. Five zoom levels

The vocabulary the rest of the plan uses. A session is only finished when every level it
claims has been closed.

| Level | What it is | Example | Counts as |
|---|---|---|---|
| **L1** | A surface — a tab, a panel, a sheet | the System tab; the keypad sheet | one board set |
| **L2** | A region inside a surface | the sun area; the orbit field; the arc; the bottom sheet body | one board |
| **L3** | An element | the sun, a planet, the counter, a tab item, the dub, an arc segment, a digit key, a log row | one ledger row |
| **L4** | A micro-part | a glyph, a hairline, a corner radius, a hit area, a type step, a colour token, a caret, a tick | one token or one value |
| **L5** | A state or behaviour | at rest · on touch · on cancel · on background · what it says · what it persists · what moves, and for how long | one rule or one motion value |

**L5 is the one that always gets skipped.** A screen can look finished at L3 and still
have four L5 holes: what the tap does at the cap, what a cancelled throw leaves behind,
what the row says when the planet is gone, what happens when the phone is rotated. Those
are not polish. They are the behaviour.

## 2. Seven instruments

Each row in the session tables names one. Nothing gets decided by prose alone — a narration's
output is a compiled transition with a carrier, not a paragraph.

| | Instrument | What it produces | Used for |
|---|---|---|---|
| **Nn** | Narration | the founder's step-by-step account: what is on screen, what is touched, what happens, what is on screen next | everything that connects: flows, transitions, what each surface must carry. **Opened before any other instrument, for every surface** |
| **R** | Rule entry | a `DECISIONS.md` entry, one rule | behaviour that exists nowhere yet |
| **B** | Board | an HTML page in Firefox — two or three coherent *wholes*, one axis between them, plus an open slot | atmosphere, composition, and any structural question with more than two credible answers |
| **Q** | Forced choice | two wordings or two values, each with its cost stated | wording, and a value with exactly two credible answers |
| **W** | Wireframe | ASCII boxes + a numbered values sheet | structure before anything is drawn |
| **T** | Token value | one typed value in the token table | anything the whole app reads from |
| **S** | SwiftUI sample | one Codemagic render, batched 3–6 screens | final confirmation of a value, and anything about feel or motion |

**Nn is the founder's instrument (D-110, D-111), and the only one they author.** The habit is
fixed, not the wording: every question is chosen from what the last answer left open
(`AGENTS.md` §2c), so it asks about *this* screen rather than everything in general. There is no
fixed set of narrations to be got through — the queue in `FLOWS.md` §2 grows, and one opens
whenever the work reaches a surface or a state. The assistant compiles it and hands back only the
gaps; a correction comes back as more narration.

**How a board session actually runs.** I build `samples/NN-topic/index.html` (gitignored,
never imported by the app), serve it at `http://localhost:8765`, and say what the board is
asking. A board shows **wholes**: two or three readings of the same screen at real values, one
axis between them, each tagged, plus a slot that asks what is missing rather than inviting a
rank among my options. You reply in the project's established way — `B2, but the counter is
A4's` — or in prose, or with an idea the board did not contain, which is the point. **The board
is deleted when the question is answered**; what survives is the picked value in
`design/tokens.md`, the chosen structure in the wireframe, and one line in `SESSIONS.md`. A
sample is a probe, never a prototype, and never a thing to point at later as if it were the app.

Boards are free and instant. Renders are not: Codemagic's free tier is 500 M2 minutes a
month, so **one S per batch of three to six screens**, and S is used only where a browser
cannot tell the truth — motion, exact type rendering, and feel.

---

## 3. The sessions

Seventeen. Two need none of your time. Every other founder moment is a narration, a board, a
pick, or a sentence — never a spec.

**Every session that touches a surface opens with that surface's narration** (`FLOWS.md` §2) before
any other instrument is used; the rest of the session fills what the narration implies. A session
that produces a screen without one is a session that invented content.

### S0 · Instrument, canon repair, ledger — no founder input · ~0.5 session

Build the harness before using it: `samples/` (gitignored) with a board template that
numbers every variant; `design/tokens.md` opened as an empty typed table; `USER-FACING.md`
opened with every L3 element from §4 as an `O` row; `QUESTIONS.md` as the single register
for every open item; `scripts/check.sh` and `scripts/status.sh` for the counts. Then repair
the canon: the six arithmetic defects, the two copy protocols (D-102/D-103), `PROCESS.md:3`'s
stale precedence claim, `C-056` split in two, the readiness bar's circular item.

**Exit:** every L3 element has a ledger row; every open item has exactly one home; the
scripts run clean. **Canon:** D-105…D-110.

### S1 · The loop, step by step — one atmosphere, one render — 1 session · your narration, then ~25 min

**S1 opens with N-01**: the whole loop, once, told step by step. I ask one question at a time,
chosen from what your last answer left open (`AGENTS.md` §2c) — never a recited list — and when
the sequence closes with nothing in doubt I ask the only remaining question: *what should exist on
the screen that isn't there yet?* That narration is this session's input, because the render has to
contain the screen it describes.

| Then | What, and whose |
|---|---|
| Compile | every transition with what it carries, what persists and what is recomputed; one content list per surface; and **the states your telling never reached**, asked back in your terms. Mine; you correct in prose |
| Atmosphere | typeface, weights, five scale steps with line-height and tracking, numerals, base, three text alphas, the sun, five colourways, one dim — **one coherent set, every value `P`, provisional**, chosen by me (D-109) |
| One render | the System at N=0 and N=6 with the arc mid-flight — three screens, one Codemagic run. **The only honest test of type, colour and feel**, and the S1 exit |

Instruments: **Nn** → **T** (provisional) → **S**. No board unless a whole is genuinely in doubt.

**Exit:** N-01 transcribed and compiled, corrected once; `design/tokens.md` complete at `P`; one
render judged; every open cell named with an owner and a cost.
**This is the session that unblocks everything else**, because every later surface copies it.

**Status, 27 Nov:** half done. The atmosphere is one set at `P` (58 tokens), the pipeline is built
and used (D-112…D-116), and **pass 2 is rendered** — the System at four N values and onboarding
S0–S9 as thirteen beats, no S6b (`design-notes/index.html`, D-201). Outstanding: the founder's judgement on
pass 2, **N-01**, and pass 3's seven named faults (listed in `PROGRESS.md`).

### S2 · Chrome, spacing, motion — wireframe + values · 1 session · ~15 min

The chrome pack decided once, as numbers, before the first real screen: tab bar height and
glyph size, top air, header treatment, sheet radius and padding, divider inset and
hairline, control heights, the 44 pt hit target, the spacing scale, the radius scale,
scroll-edge behaviour, and the motion vocabulary — durations and easings for enter, exit,
impact, dim, death (the 2 s is fixed by D-34), with the Reduce Motion collapse for each.

**Exit:** chrome pack + spacing + motion in the token table; the seven-icon lexicon
sketched as shapes to be drawn in S14. Every value here is mine at `P` and yours to overrule
(D-109): you judge them as numbers in a wireframe, then in S1's render, not as a line-up.

### S3 · The System composition — six readings · 1–2 sessions · your pick: ~20 min each

Not "design the screen". Six boards, each a different *reading* of what you described
(`DESCRIPTION.md` Part 1 and 3): where the sun sits, how many orbits, at what angles, what
passes in front, how the field scales from 1 to 25 planets, whether the sky is behind or
between, where the counter and the tab bar sit relative to all of it.

| L2/L3 | Closed here |
|---|---|
| Sun | position, size, the counter's relation to it, what a tap does (D-88: burst or wobble — **R**) |
| Orbit field | count at N=1…25, the ellipse formula, angle distribution, depth rule, the scale-down rule |
| Sky | density, static or moving (**R**), the shooting-star glyph and the counter's glyph |
| Composures | N=0, N=1, N=6, N=12, N=25 as a wireframe each |
| Bottom | where the dub begins, the tab bar's footprint, what the field does behind it |

**Exit:** box wireframes at all five N values, plus the orbit formula and the sky rule.
**Canon:** D-88, and one new entry for the orbit rule.

### S4 · The arc, the dub, the stall, the flight — 1–2 sessions · ~20 min

| L3/L4/L5 | Closed here |
|---|---|
| The dub | shape, size, colour, where it rises from, what it looks like held |
| The arc | radius, its vertical position, how many segments are visible at N=25, segment geometry, the `me` segment, spent dimming (one dim token), the scroll mapping from thumb to selection, the snap |
| Hold window | how short "very short" is, in ms (**R**, and the only new number your hand will judge) |
| The stall | where a stopped dub sits, as a percentage of the flight path (**T**), what it does while waiting, what resumes it |
| Flight and impact | arc of flight, speed, hit animation, shared with D-49 so one animation serves the sun and a repeating planet |
| Counter | the animation when a point lands, and the no-animation case |
| Reduce Motion | what replaces each of the above |

**S here, once, batched:** three screens showing the stall at three positions and the arc at
three radii. This is the one place a browser cannot tell the truth about feel.

### S5 · The two gate panels — 2 sessions · ~20 min

| | Camera (full-screen) | Keypad (sheet) |
|---|---|---|
| L2 regions | viewfinder, frame guides, shutter, exit | scrim, sheet, digit grid, instruction line, confirm, backspace, exit |
| L5 rules (**R**) | any photo passes (D-52); permission denied has no state yet — **new rule + string C-055** | `0` key (D-62 — **new rule**), 1–999, cannot submit empty (D-63), backspace at one digit, drag-to-dismiss = cancel (D-66), backgrounding cancels (D-97) |
| L5 transitions | — | the stall resumes from where it stopped (D-99); the transition from camera to keypad (D-98's "not the same kind of panel") |
| Strings | C-040, C-041 | C-042, C-043 |

Both abandon paths drawn, not described. **Exit:** both wireframes, both rules, four strings.

### S6 · The planet card — the six-things problem — 1–2 sessions · ~25 min

The hardest structural question in the app, and the one you asked about. Boards vary the
*split*, not the styling: what shows at rest, what shows on tap, and what shows only in the
card that opens from Plans.

| L3/L4 | Closed here |
|---|---|
| Regions | title, description, the attribute symbol row, the streak count with its multiplier, the score-history control, the day state, the photo indicator |
| Shape | size, radius, anchoring (above the planet? bottom sheet?), dismissal (drag · tap-out · close) |
| L5 | what the card does when the planet is spent, when it is one-shot and just died (D-33), when the planet was deleted, when the log has no dubs for it (C-054), when the title is 40 characters |
| Strings | C-039 (streak format), C-050 (the spent state's word), C-054 |

**Exit:** one decided split, one wireframe, three content extremes checked.

### S7 · Plans list — 1 session · ~15 min

Card list form mirroring the planet; ordering by next due with undated above (D-61, D-65);
the dim state; the `new plan` control bottom left; the at-cap refusal in place
(C-034 — the app's only refusal, and it is decided **here**, not in a copy sweep); edit and
delete entry points; empty state (C-051); a 25-card list's scroll behaviour.

### S8 · The create/edit form — 1–2 sessions · ~25 min

Field order on the sheet, decided once: title, description, colour picker (its own control —
S8, not S1), repeat `off · daily · weekly`, streak toggle (dependent on daily, D-32/D-82),
day and time (opens on today, clearable — **D-69's cleared state is a rule, decided here**),
save. Then the L5 set: what save does with an empty title, keyboard dismissal, the sheet's
scroll, cancel, editing an existing planet (D-72's frozen history), and the form at the cap.

### S9 · Calendar — 1–2 sessions · ~20 min

Month grid: week start — device locale or pinned (**rule**, EC-TIME-014), the 6×7 cell,
month header (C-048), weekday initials, the day cell's dot for a scheduled plan, the hit
mark and the string that states *when* the dub was thrown (C-049, D-78), the link from mark
to log, the empty month, `new plan` bottom left, and the day view with hours where a
scheduled slot and a hit at a different hour coexist (D-75). Plus the DST pair
(EC-TIME-010/011) as two named policies.

### S10 · Shop and the log — 1–2 sessions · ~20 min

Total at the top, log at the bottom, nothing between (D-68, D-90). One row shape for photo,
score, both, neither; the sun's collapsed day row (D-80) and its expansion to individual
throws (D-84); a deleted planet's name as text (D-71); the photo's full-size view (D-53) and
its delete path — the second deletion, with its own confirm and strings (C-047); grouping
and scroll; the empty log (C-053).

### S11 · Score history — 0.5 session · ~10 min

What the card's history control opens, what one dub looks like there, the empty case
(C-054), the one-shot rule that the history dies with the card (D-55), and how it dismisses.

### S12 · Onboarding — nine beats — 1–2 sessions · ~25 min + your script

Each beat wired on the System composition without chrome (D-101): the wordmark, the
premise fading in, the star and the colourway choice, the first dub, `make plans`, the plan
sheet taught by demonstration with one string swapping after a beat, the planet born and
orbiting, the gated-looking throw, `good luck.` Timing per beat, the fade, the tab bar's
arrival, and the end state at zero planets and 2 points.

**One rule is missing and it is yours:** whether the demonstration planet carries both gates
(ON-09) — D-96 opens a gate only when the planet has one *and* still owes payment, so the
script currently teaches either two swipes or three depending on two fields nobody set.

### S13 · Launch, shell and the cross-cutting states — 1 session · ~15 min

| L5 | Rule needed |
|---|---|
| Cold launch | the quick fade (D-93), and **D-94's slow-or-failed sync** — what shows while resolution is unresolved, and what shows if it never resolves |
| No iCloud | **XC-01**: the app works device-only and the data dies with it. Nothing designed exists |
| Reinstall over restored data | onboarding is skipped (D-94); the first frame after the fade |
| Appearance | forced dark (D-38) — one rule, said out loud |
| Orientation | **portrait only, or not** — undecided (XC-05) |
| Dynamic Type | the cap value (D-48) |
| Interruption | already backgrounded mid-gate cancels (D-97); what the screen shows during the gap |
| Chrome bits | status bar treatment, safe areas, back-swipe behaviour, what a drag-dismissed sheet returns to |

### S14 · Symbol lexicon — 0.5 session · ~15 min

Seven glyphs, one meaning each, used everywhere (PLAN §7): photo gate, score gate, repeat
daily, repeat weekly, streak, the history control, the multiplier. Plus the sun's shooting
star and the five tab glyphs. Drawn as shapes on a board first, then frozen as one asset set.

### S15 · Copy sweep — 1 session · your writing time

Every slot in `COPY.md` in one voice, plus the four that belong to no surface, plus the
cap refusal and the broken-streak wording as final. Tiered by length-determinacy, not by
letter: fixed-length labels before their box, sentences in place.

### S16 · Matrix, audit, readiness — no founder input · ~1 session

83 inventory rows × content extremes (longest title, 0 planets, 25 planets); every third
pass reviewed; the 13 invariants each given its test name; the readiness bar checked row by
row — with the lift of D-23 as a separate act, so the bar is satisfiable by definition.

---

## 4. Every element, and where it lands

**The ledger itself is `USER-FACING.md`, seeded 27 Nov: 172 rows** — 10 regions, 61
elements, 44 micro-parts, 57 behaviours — each with its states, its source and the session
that closes it. 19 rows are flagged **rule hole**. The table below is the surface summary;
the ledger is the granular version and is the file a session edits.

Counts are the L3 rows; each will carry a state and a token reference after its session.

| Surface | L3 elements | Session |
|---|---|---|
| Launch & shell | fade · relaunch · sync-waiting state · status bar · safe areas | S13 |
| Onboarding | 9 beats, 12 elements, 1 rule hole | S12 |
| System | sun · orbits · sky · planets ×25 · counter · tab bar · dub · arc · segments · `me` · stall · impact | S3, S4 |
| Camera gate | viewfinder · guides · shutter · exit · denied state | S5 |
| Keypad gate | scrim · sheet · digits ×10 · backspace · confirm · instruction · exit · stall resume | S5 |
| Planet card | title · description · 3 attribute glyphs · streak count · multiplier · history control · day state · photo indicator · shape · dismissal | S6 |
| Plans | card list · ordering · dim · undated group · `new plan` · cap refusal · edit · delete · empty | S7 |
| Form | 2 text fields · colour picker · repeat control · streak toggle · date · time · save · cancel · keyboard | S8 |
| Calendar | month header · weekday row · 42 cells · dot · hit mark · mark string · day view · hour rows · `new plan` · empty | S9 |
| Shop & log | total · counter glyph · row shape ×4 · sun row · expanded throws · photo view · delete photo · empty | S10 |
| Score history | sheet · row · empty · dismissal | S11 |
| Cross-cutting | appearance · orientation · type cap · Reduce Motion · no-iCloud · reinstall · sync failure | S13 |
| Lexicon | 7 attribute glyphs · 5 tab glyphs · shooting star | S14 |

## 5. Every rule hole, and where it is decided

Nothing here may survive S16. **R** means a new `DECISIONS.md` entry, max five per session.

| Hole | What is undecided | Session |
|---|---|---|
| D-88 | the sun's reaction: burst or wobble | S3 |
| orbit rule | ellipse distribution and the scale-down law for N = 1…25 | S3 |
| hold window | how short "very short" is | S4 |
| stall point | where the dub stops, as a percentage | S4 |
| sky | does it move | S3 |
| D-62 | the `0` key | S5 |
| camera denied | EC-THROW-006, no state exists | S5 |
| D-69 | a time set with the date cleared | S8 |
| form validation | is a title required, and what does save do without one | S8 |
| EC-TIME-014 | week start: device locale or pinned | S9 |
| EC-TIME-010/011 | DST skipped hour and repeated hour | S9 |
| ON-09 | does the demonstration planet carry both gates | S12 |
| D-94 | slow or failed sync resolution | S13 |
| XC-01 | no iCloud account, device-only | S13 |
| XC-04 | forced dark, stated as a rule | S13 |
| XC-05 | orientation lock | S13 |
| XC-06 | the Dynamic Type cap value | S13 |
| EC-TIME-004 | clock tampering (accepted risk, or mitigated) | S13 |
| EC-DATA-003 | two devices, one offline (sync merge) | deferred to build, named |
| D-51 | how a broken streak looks | S6 |

## 6. The micro-details nobody has decided

The list that makes this session-based rather than screen-based. Each lands once.

| Micro-detail | Where |
|---|---|
| 44 pt minimum hit target; the exceptions and their sizes | S2 |
| Haptic event points (the throw, the gate, the impact, the death) — **named** now, valued at device testing (D-47) | S4 |
| Tap-versus-hold threshold; the hold's visual feedback | S4 |
| Every transition duration and easing; the Reduce Motion collapse for each | S2, then owned per surface |
| Scroll behaviour: the log, the 25-card Plans list, the form sheet, the month grid | S7, S8, S9, S10 |
| Keyboard: focus order, dismissal, what is pushed when it appears | S8 |
| The colour picker's own control — not the colours, the control | S8 |
| Backspace at one digit; the confirm's disabled state | S5 |
| The counter's animation, and the no-animation case | S4 |
| The tab bar's glyph set and its selected state | S14 |
| First frame after the fade; status bar; safe areas | S13 |
| Drag-dismiss: which sheets cancel, which commit, which ask | S5, S6, S8 |
| Rotation: locked, or a defined behaviour | S13 |
| An interrupted flight after backgrounding | S5 |
| Empty, denied, capped, failed — four words that must exist per surface | S15 |
| Focus appearance on a planet, if any | S3 |

## 7. What "done" means for a session

A session is done when, for every row it claimed: the ledger row is `L`, the token or rule
carries a value, the wireframe or board exists, the strings exist, the content extremes were
checked, and **the narration or the render that covered it said so** — a compiled transition in
`FLOWS.md` is `confirmed` by the founder's own words, not by the assistant's reading. Not when
it looks good, and not when it builds — building is a later phase with its own bar
(`PROCESS.md` §5).

## 8. Cost

| | |
|---|---|
| Sessions | 17 (S0–S16), of which S0 and S16 are mine alone |
| Your time | your narrations, one per surface as the work reaches it (~16, most of them a few minutes each), ~14 one-pass corrections, your words wherever a sentence lands, and your hand on the render that judges feel |
| Render runs | ~8, batched 3–6 screens |
| First thing you can judge | end of S1 — the atmosphere inside the real System, at N=0 and N=6 |

## 9. What this plan does not do

It does not reopen one product rule. Not the loop, not the economy, not the gesture, not the
surface order. It decides the language the rules are expressed in, and every hole the rules
left. The four deferred rules stay deferred only until the session that needs them, which is
the difference between a debt and a decision.
