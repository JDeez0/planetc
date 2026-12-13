# Progress

**Last updated:** 2026-12-10
**Phase:** planning — documents only, plus the one reference screen and its render pipeline (D-23, D-104)
**Repo:** `github.com/JDeez0/planetc` (private), branch `master`

## Where we are

**The product model is closed apart from one open rule set** — the quest is open, which is the score's origin; D-198 parked the keypad and the scoring model is explicitly not decided. D-238 records this as the largest open item. Every object, every rule of the loop, the economy
and the object set has a decision behind it: 250 entries, contiguous, none missing —
the product rules plus **D-100…D-116**, the method entries (design order, the
onboarding composition, the copy protocol, the roles, the artifacts, the register,
who authors, how the founder is prodded), the render pipeline's five (D-112…D-116),
and the four that came out of the founder's first feedback passes: **D-117** two text
sizes, **D-118** baselines on the 4 pt lines, **D-119** the sun is the user's icon, and
**D-120** the dub's 200 × 120 lozenge. Then the founder judged pass 3 on 6 Dec: **D-121**
S2's statements hang left on the one margin, and **D-122** both crowdings stand as drawn.
The graphics survey closed the same day: **D-123** no third-party runtime, and **D-124** the
ledger is not compressed — thoroughness over throughput, motion still parked. Then the grid's
rows turned to count up from the foot (**D-125**), S0's wordmark was centred (**D-126**), every
hand-placed position moved into one manifest (**D-127**), the words moved into one home (**D-128**),
and the plan sheet's frame joined the manifest (**D-129**); then **D-130** dropped S1 and S2 one cell, **D-131** gave S2's third line, S3's centred phrase and S3's sun rows of their own; **D-132** moved
the origin to the page's bottom edge without moving a single element; **D-133** made `continue` a capsule on the x = 9 line; **D-134** anchored the 4 pt rhythm and the
40 pt cells at the page's own bottom edge and moved the whole composition 6 pt with them; **D-135** raised S2's third line and colourways another 20 pt; **D-136** settled the `continue` capsule at 44 pt with a 1 pt muted outline; **D-137** raised S3's sun another 20 pt; **D-138** dropped S3b's second line and gave all three S3 states the same sun; **D-139** reduced S4 to one sentence over the sun and made one row hold the sun everywhere; **D-140** put `continue` back on a single row, so all three screens agree; **D-141** made the point count a solid `W` badge and a gold number starting on S3c; **D-142** set the `continue` label one point under the statement size; **D-143** made the point
badge a grey tile centred on the digit; **D-144** centred S4's sentence seven cells up; and **D-145**
stopped the token generator hand-listing its enums, and **D-195** gave the craft material one
home in `reference/` as an archive that may inform a session but never adds scope. On 7 Dec the founder
re-ruled D-194's two open questions: **D-196** spreads the sheet's glow (18 → 40 pt, 0.45 → 0.30) so it
reads as light, and **D-197** gives every swatch a hairline edge and paints the first with the sheet's own
gradient — plus the first *colour* measurement in `verify.py`. The four gate rules followed as **D-198** — no `0` key,
straight to the keypad after the shutter, a full-screen denial, an inert backspace at one digit — taken
together because each one removes a state rather than drawing one. **D-199** then delegated the gate's five words
to the assistant inside the register's own rules, retiring C-040's shutter verb: the gate screens could not
compile until a slot held a wording.

Four entries still defer a *rule* rather than a value, and they are named debt, not
closure: D-62's `0` key, D-88's burst-or-wobble, D-69's time-with-no-date state,
and D-94's slow-or-failed sync resolution. None blocks a wireframe; all four must
be decided before the loop is built.

What exists, provisionally: **one atmosphere** (56 tokens, 55 at `P`, one locked), **the
pipeline that renders it** — the Xcode project, the Codemagic workflow, the token generator and
the render test (D-112…D-116) — and **three passes of the screens**: the System at four N values and
onboarding S0–S9 as thirteen beats (no S6b — the arc is S7, D-201), all rendered on a real device by CI from real SwiftUI.
The latest nineteen PNGs are in `design-notes/renders/20261206-170415/` — the first render
since 28 Nov, and the first taken on a **pinned** Xcode (26.6, D-146) — and the page is
`design-notes/index.html`, and `design-notes/wireframes.html` holds box wireframes for Calendar,
Plans, Shop and the planet card — the four surfaces Part 4 names and gives no words for.

**The grid is live on the page** (D-43). Renders are shown **life size** — 402 × 874 CSS px, one
px to the pt — with numbered rulers *outside* the screen, and the numbers are **distances in units
of 40 pt**: the 40 pt grid reads 1 · 2 · 3 …, the 20 pt grid reads 0.5 · 1 · 1.5 …, so the same
number means the same place on either. The rulers print **points**, not rows (D-127): across from
the left edge, and **up** from y = 0 at the page's bottom edge (D-132), so the numbers grow as the eye
goes up and the number on the ruler is the number `design/layout.json` stores. The 4 pt rhythm and
the 40 pt cells start 34 pt above that edge, at the top of the home-indicator band, so a legal y is
`34 + 4k` and the cell lines run 34, 74, 114 … 834. A cell is addressed by
its top-left corner in those same points — `80,640` — which is the number `design/layout.json`
stores. `G` cycles the grid, `B` draws the 4 pt baseline lines, `L` hides the numbers; clicking
a cell copies its address. It is drawn over the PNG, so it costs no render.

**Type is two sizes** (D-117): 17 pt body for every word that is not a mark or a number, 22 pt
statement for the narration lines and card titles, 28 pt wordmark, 64 pt counter. **Baselines sit
only on 4 pt lines** (D-118), so line boxes are 24 / 28 / 32 / 68 pt; `OnGrid` and `Placed` in
`Support.swift` offset by the font's ascender so the baseline lands on the line, and every screen
now places copy by line number rather than by stack spacing.

**Pass 3, measured.** (These are the numbers pass 3 was shot with. The manifest has since moved
every element 6 pt up with the lattice — D-134 — and S2's third line and colourways twice by 20 —
D-131, D-135 — so the PNGs and the manifest no longer agree on those cells.) S0's wordmark on row 12 (400 pt), S1's phrases on 17, 14 and 10, S2's on 17, 14
and 10 with its swatches below on 9, `continue` on 6 with its right edge at 378–380 pt, S3's copy on
17 (and 14 when the second line arrives), S4's sentence on 17 with the pill's label on 14, the sun on
row 12 wherever it stands alone, and the dub at 199.3 × 119.7 pt centred at 201 with its foot 64 pt
off the floor. Two defects found and fixed by measurement: a wrapped paragraph's second baseline sat
32.4 pt down instead of 28 (`lineSpacing` is added to the font's line height, not the type size), and
the rounded lozenge drew 177 × 106 inside a 200 × 120 frame until it was normalised onto its bounds.

What does **not** exist: a judged screen, and a single word of copy outside onboarding. S1's
loop narration (**N-01**) is still owed, and the plan is `WORKPLAN.md` S2…S16 after it.

### Pass 3 — judged 6 Dec, and what I still owe

**Judged (D-122, D-121), nothing to redraw:** S3b's 42 pt of air is right; S4's pill 24 pt above the
sun is intentional; S2's statements hang left and `COPY.md` C-006 was the file that was wrong.

| # | Item | Owner |
|---|---|---|
| 1 | S7: the dub is the same 200 × 120 object and no longer reads as *in flight* under the arc | assistant — needs a composition proposal |
| 2 | The tab bar still shows `sun.max`, a literal sun, against D-119 — placeholder, S14's lexicon | assistant, at S14 |
| 3 | The pass-2 debt table below is still open (sun vs inner orbit, two planets colliding, arc weight, `Te…` truncation) | assistant, S3/S4 |

**Research request, answered 6 Dec** — `research/RENDER-PATH.md`. The founder asked (28 Nov) for an
ultra-depth survey of a *light and versatile graphics library*. The field was judged on the axis that
now binds everything: can it be rasterised under `ImageRenderer` (Tier A) at all? Only the native
path, ThorVG and Spine pass cleanly; Lottie needs its main-thread engine, Rive's offscreen path is
undocumented, and Core Animation-backed players snapshot as placeholders. Rive's Linux CLI (text
project, offline, signed out) is the one genuinely new fact; its measured cost is +1.88 MiB download.
On-Demand Resources are deprecated as of iOS 27, so no runtime can be lazily deferred. The verdict is
the founder's: nothing in the survey removes a task this app actually has.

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

**Process** — `PROCESS.md` (gates, artifact set, the compile and elicitation protocols,
the perfectionism rule), `AGENTS.md` (planning-phase contract, D-39 specificity rule,
§2b visual handoff), `FLOWS.md` (the queue of narrations, the founder's step-by-step words, and the transitions compiled
from them — empty until S1).

**Product** — the description, the derived model, and the product decisions covering:
the loop · two planet classes · the economy (payout once per day, the 1×/1.5×/2×/3×
ladder, unlimited sun points, halves) · targeting · gates as ritual · the calendar
as plans-with-marks · logs · the 25-planet cap · edition rules · deletion rules.

**Register** — `PLANNING.md` §8 gap register, pass 2, closed against the decisions.

**Render pipeline** (D-112…D-116, PLANNING §2.6, §3.1–3.9, §4.1) — `apps/ios/project.yml`
(XcodeGen; the `.xcodeproj` is never committed) · `codemagic.yaml` (one `ios-render` job,
`mac_mini_m2`, unsigned simulator build) · `scripts/render.sh` (trigger, poll, download the
PNGs to `design-notes/renders/`) · `design/tokens.json` → `Tokens.generated.swift` +
`design-notes/values.md` via `scripts/gen-tokens.py`, with `check.sh` failing on drift ·
the reference screen (`SystemScreen.swift`) and the atmosphere specimen, rendered by
`ImageRenderer` in a hosted test at 402 × 874 × 3 on iPhone 17. What is **not** done:
no run has been triggered, so nothing has been compiled or seen.

## Next

**Amended 2026-12-10, because every item this section listed on 7 Dec had already been finished.**
The 6 Dec render was judged (`D-121`, `D-122`); the graphics research was answered
(`research/RENDER-PATH.md`, `D-123`, `D-124`); and the loop is told in the founder's own words as far
as the create form (`BRIEFS.md` B1, `D-249`). What replaced them, in this order:

1. **The way out of Gen's screen, and then the plan sheet's own fourteen edges.** `5A` is Gen's
   introduction and **leads nowhere** (`D-285`): it has no edge out, and the sheet it precedes —
   `6A…6N` since the renumber — has no edge in. Those two hand-offs are the founder's next narration,
   and the thirteen panels behind them (`6F…6Q`) are the block after it: each opens **over** the
   sheet, which stays whole and dimmed behind it (`D-282`), so every one of them is `6A → panel` and
   `panel → 6A`, never a chain leading away. **17 of 35 screens have no line to them** today (the thirteen sheet panels, `6C`, `6D`, `6E` and the copy at
   the foot), and the canvas's legend prints them from the edges rather than from a list.
2. **The registers, which read 0% while the work does not.** `USER-FACING.md` 0/172 locked,
   `INVENTORY.md` 0/83 wireframes done, `COPY.md` 0 `chosen`, and the current-truth table in
   `DECISIONS.md` still stops at **D-120** — 167 entries have no truth row, including `INV-016`'s
   waiver of `INV-001` and the whole `D-249` economy change. Nothing from 8–10 Dec was written back.
3. **One Codemagic run**, to bring `6B…6Q`, `11A`, `11B` and `12A` into Swift for the first time.
   None of them has ever been rendered, and every precision claim on them was measured against the
   sheet's browser font, which `DESIGN.md` §5 says lies about metrics, colour and glow.

**The commentary boxes are filled** — frames 0–4 carry the founder's own words, tightened
(`D-287`), in `design/graph.json`'s `notes` keyed by each row's first screen. A box is a floor now: prose
longer than the box grows it and pushes the rows below down.

**Every later session opens with its surface's narration; nothing gets proposed before you have
been prodded.**

### Pass 2 — named debt, fixed in pass 3 unless the founder says otherwise

| # | Fault | Owner |
|---|---|---|
| 1 | Sun 132 pt against an inner orbit of 96: planets cross the sun's disc, one hides behind it | assistant — composition, S3 |
| 2 | Two planets collide on the right; even spread needs a second constraint | assistant |
| 3 | The field is crowded between 20% and 55% of the height; the lower half is empty | assistant — composition, S3 |
| 4 | Onboarding's counter reads `1,284 · 2×`; the script says it starts at `1` with the shooting star | assistant |
| 5 | `Test` truncates to `Te…` on the hold arc | assistant |
| 6 | The arc is 22 pt thick and sits directly under the sun; the description puts it above the dub, well below the sun | assistant |
| 7 | The horizon line seams at the sheet's top-left; `test` is centred instead of middle-top | assistant |

Evidence from this pass, now in `PLANNING.md` §1.2: `.blur(radius:)` **does** rasterise in Tier A.
Materials and UIKit-backed controls are still untested and assumed Tier B.

**How to look again:** `cd design-notes && python3 -m http.server 8765` (the server does not
survive between sessions; check the port is not already held by an old one before starting).

| | Session | What it settles | Founder time |
|---|---|---|---|
| S1 | The loop (N-01), one atmosphere, one render | the flows and transitions; family, scale, numerals, base, five colourways, the dim (provisional); the first three rendered screens | your narration, then ~25 min |
| S2 | Chrome, spacing, motion | bar height, top air, sheet geometry, hit targets, durations | ~15 min |
| S3 | System composition | six readings — sun, orbits, sky, counter, at five N values; D-88 decided | ~20 min |
| S4 | Arc, dub, stall, flight | radius, segments, hold window, stall point, impact; one render | ~20 min |
| S5 | The two gates | camera and keypad; the `0` key, camera-denied, backspace | ~20 min |
| S6 | The planet card | the six-things split, at rest versus on tap | ~25 min |
| S7 | Plans | list, ordering, `new plan`, the cap refusal in place | ~15 min |
| S8 | Form | field order, colour control, the cleared date, save | ~25 min |
| S9 | Calendar | month grid, week start, hit marks, the day view | ~20 min |
| S10 | Shop and log | one row shape for four content cases, sun row, photo deletion | ~20 min |
| S11 | Score history | the sheet and its empty case | ~10 min |
| S12 | Onboarding | nine beats; whether the demonstration planet carries both gates | ~25 min |
| S13 | Launch and cross-cutting | sync states, no iCloud, orientation, type cap, forced dark | ~15 min |
| S14 | Lexicon | seven attribute glyphs, five tab glyphs, the shooting star | ~15 min |
| S15 | Copy sweep | the founder's words across every slot | writing time |
| S16 | Matrix and audit | content extremes, third passes, the readiness bar | none |

### What each session produces

A **story** in your own words, compiled into `FLOWS.md`; a **board** of two or three wholes to
argue with, served at `http://localhost:8765` and deleted when the question is answered; a
**wireframe** with numbered values; or one **SwiftUI render** where a browser cannot tell the
truth (motion, exact type, feel). What survives is a value in `design/tokens.md`, a row locked
in `USER-FACING.md`, and a line in `SESSIONS.md`.

### Strings

`COPY.md` holds **29 empty slots** (14 tier-A rows carrying 17 strings, 8 tier B, 6 tier C,
plus the sync slot split out on 27 Nov). **The founder writes every string** (D-107); the
assistant states only what each slot must communicate, and only when its box exists — except
the fixed-length labels, whose length is the layout constraint. **The first place words arrive
is S1**: a narration is prose, and every sentence inside one is transcribed into
`COPY.md` against its screen (D-109). The copy sweep at S15 is therefore a gap-check, not the
first time you write.

### What is no longer blocking

The D-23/D-40 deadlock is closed by **D-104**: a throwaway spike settles the values, and the
System may be built once as real code to be judged provisionally. What the old plan debated as
a specimen scaffold is now S1's one render of three System screens (D-109).

## Open questions, by owner

**One register: `QUESTIONS.md`** — 26 rows, each with an owner and the session that cannot
proceed without it. `scripts/status.sh` prints the live counts and the next open session.

The founder's are the two load-bearing strings (the cap refusal, Q-01; the one word a spent
planet carries, Q-02), the broken streak (Q-04), and the onboarding demonstration planet's
gates (Q-03) — none of them needed before S6, and all four are answered by a narration
rather than by a choice between options.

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

1. **`AGENTS.md` §2d** — serve the repo, open the master sheet. It is one command.
2. **`design/graph.json`** — the canvas: `nodes` (which screen, which frame), `edges` (which transition, which
   gesture), and five numbers. That is the whole arrangement.
3. **`DECISIONS.md`** — `D-251`→`D-279` are the canvas; read the **last** entry of a superseded pair, since several
   reverse each other (`D-275`→`D-276`→`D-277`, `D-278`→`D-279`).
4. **`scripts/graphview.py`** — placement, arcs, sockets, commentary boxes. No screen ids appear in it.
5. **The rest of the canon** only when a screen needs it: `PLAN.md` §2–3 for the loop, `BRIEFS.md` for frame 5's
   description, `COPY.md` for a string, `tokens.json` for a value.

**What is next: screen flow, designed in the canvas.** The work from here is the *logic and flow* of each screen —
which controls lead where, what each opens, what carries forward — told by the founder and recorded as `edges` plus
`color.route` letters. Not renders, not prose: the drawing is the design.

**Frame 5 is the worked example and it is unblocked apart from its order.** The founder is reordering it; the system is
already built (a navigating control gets a red bold letter, the screen it opens wears that letter as its own label,
states share their screen's letter, and `continue` finally draws). Give the order — screen by screen, which control
leads where — and the letters and the drawing follow without code.
