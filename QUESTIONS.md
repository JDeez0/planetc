# Questions — one register, one home

Every open question in the project, in one table. `PROGRESS.md`, `PLANNING.md` §8 and the
`gap` rows in `INVENTORY.md` point here; none of them keeps its own copy.

**Status:** `open` · `answered` · `deferred` · `waived`. Nothing is `answered` without a
`DECISIONS.md` entry or a value in `design/tokens.md` — a verbal answer is not an answer.

**Session** is the one that cannot proceed without it (`WORKPLAN.md`). A question with no
session is a question nobody owns.

The recommendation column is the assistant's, not a decision. It exists so the question is
never presented as a blank page.

---

## The founder's — meaning, wording, and what the app says

**The voice is not asked about** (D-39, founder: 27 Nov). Nothing here asks the founder to
describe tone, and no draft is produced to react to.

| ID | Question | Session | Status | Recommendation |
|---|---|---|---|---|
| Q-01 | The cap refusal: one sentence, plus its two buttons | S7 | open | Two options at the board, with the cost of each. It is the only refusal in the app |
| Q-02 | The one word a spent planet carries — or nothing at all | S6 | open | Nothing at rest; the dim does the talking. The word exists only in the card |
| Q-03 | Whether the demonstration planet in onboarding carries both gates | S12 | **answered** | No gates at all on the demonstration planet — founder, 14 Dec — D-367 |
| Q-04 | How a broken streak looks, if it is said at all | S6 | **answered** | The multiplier label drops to `1×` and nothing else is said. No "you lost it" — D-367 |
| Q-05 | Whether a spent planet says anything on a whole spent day | S6 | **answered** | Nothing. D-91 already decided silence; this row only confirms it — D-367 |
| Q-07 | Who drafts the strings | S1 | **answered** | The founder writes every string (D-107). The assistant states only what each slot must communicate — never a draft |

## The rules the decisions do not answer

| ID | Question | Session | Status | Recommendation |
|---|---|---|---|---|
| Q-08 | `0` on the score keypad: offered, disabled, or absent | S5 | **reopened** | Answered *absent* by D-198, reopened the same day: the keypad is out of the picture until the founder designs the score's origin. Absent is the assistant's suggestion, nothing more |
| Q-09 | The sun's reaction to a tap: burst, or wobble | S3 | **answered** | **Wobble** — founder, 14 Dec, superseding the burst suggestion; the animation is parked (D-367) |
| Q-10 | Does the sky move | S3 | **answered** | Static, with one slow parallax drift. A moving sky competes with 25 orbiting bodies — D-367 |
| Q-11 | The orbit layout: distribution and scale-down for N = 1…25 | S3 | open | One ellipse per planet, angle from a golden-angle sequence, radius band scaled by √N |
| Q-12 | The hold window — how short "very short" is | S4 | open | 120 ms to open the arc; below 90 ms it fires on a scroll |
| Q-13 | The stall point: where a stopped dub sits | S4 | open | 55% of the flight path — past the hand, short of the planet |
| Q-14 | After the camera shutter: straight to the keypad, or look first | S5 | **reopened** | Straight to the keypad was D-198's answer, but the destination is now undecided, so the step is open. The suggestion stands as a suggestion |
| Q-15 | Camera permission denied: what the screen is | S5 | **answered** | A full-screen line and one button to Settings. It is the only blocking state in the app — D-198 |
| Q-16 | Backspace at one digit | S5 | **reopened** | *Nothing happens* was D-198's answer about a keypad that may not exist. Parked with it |
| Q-17 | Is a title required, and what does save do without one | S8 | **answered** | **Not required** — a planet saves with no inputs at all; there is no save button, swiping down on the create screen (6A) saves and returns home with the planet — founder, 14 Dec — D-365 |
| Q-18 | A time set with the date cleared (D-69) | S8 | **answered** | The time clears with the date. A time with no date has no meaning in a day-keyed app — D-365 |
| Q-19 | Calendar week start: device locale, or pinned | S9 | **answered** | Pinned Monday. The grid is a design object; a moving first column is a different design — D-365 |
| Q-20 | DST: the skipped hour and the repeated hour | S9 | open | `Calendar` matching policy for both, and the slot is shown at the shifted hour. No warning |
| Q-21 | Failed or slow sync resolution (D-94) | S13 | **answered** | Wait up to 3 s behind the fade, then open on local data with no message. Sync is invisible by design — D-367 |
| Q-22 | No iCloud account: what the app is | S13 | **answered** | The app works; one line in the log's empty state says the data is on this phone only — D-367 |
| Q-23 | Clock tampering (EC-TIME-004) | S13 | deferred | Accepted risk. No server exists, and every mitigation costs the honest user |
| Q-24 | Two devices, one offline (EC-DATA-003) | build | deferred | Last writer wins, unverified. Needs a fixture, not a screen |
| Q-25 | Orientation lock | S13 | open | Portrait only. The orbit field is composed for one aspect |
| Q-26 | The Dynamic Type cap value (D-48) | S13 | **answered** | `.large` through `.accessibility1`. Enough to be generous, not enough to break the arc — D-367 |
| Q-27 | Forced dark, stated as a rule (XC-04) | S13 | open | Forced dark, no light appearance in v1 |
| Q-28 | Bundle identifier, iCloud container id, and team (PLANNING §2.5) | build | open | One line from the founder. `com.jdeez0.planetc` is in `project.yml` as a placeholder; a render does not need it, signing and sync do |
| Q-29 | S2's three statements: right-justified (`COPY.md` C-006) or left (every render so far)? | S1 | **answered** | **Left**, at the gutter, like every other screen (D-121). `COPY.md` C-006 corrected |

## Copy slots the founder has not yet worded

Every `none` row in `COPY.md` is a question, tracked there rather than duplicated here.
The two that are also structural are Q-01 and Q-02.

---

## Rule

- One row per question. No question lives in prose anywhere else.
- **An instrument value is not a question** (D-109). Typeface, scale, numerals, colour,
  spacing, radius and motion are the assistant's provisional set, judged inside a rendered
  screen and overruled by the founder — they never occupy a row here. A row here must be
  something only the founder can answer: meaning, wording, sequence, or a rule the decisions
  left open.
- A question that survives its session becomes a **named debt** in `PROGRESS.md` with an
  owner and a cost — not a line in a backlog.
- `waived` means the question was proved meaningless (see EC-TIME-012/013: no monthly or
  yearly rule exists, so no month-end case does either).
| Q-30 | The sun's one place: the manifest's `sun` element (520 up) or the System's `sun.y` (0.34 of the height, which is 57 pt higher) | S3 | **answered** | The System's. That is the composition that has been rendered and judged; the manifest's element is the one that should move to meet it, so `sun.y` retires into the manifest rather than living beside it. Found when S7 became the first screen to draw both — D-366 |
| Q-31 | Does the sheet take **any** chosen swatch's colour, and if so how is the colour derived | S8 | **answered** | Yes, derived rather than listed: mix the chosen colour toward white in two steps — 0.62 / 0.45 for the surface, 0.74 / 0.70 for the box — which is exactly how the four red values in `design/tokens.json` were made. Today only the red is written down as tokens, as the worked example; the general rule belongs to the session that decides the create form (D-205) — D-365 |
| Q-32 | **Increase Contrast**: declare the debt, or derive a second value per colour | S13 | open | **Declare it**, but note what the debt *is*: v1 is forced dark with one appearance (Q-27) and the dim is **opacity only** — exactly the channel Increase Contrast exists to override, so the affected person sees a paid planet and an unpaid one as the same planet. Deriving doubles the palette and needs a generator change; the cheaper mitigation is a **non-opacity component** in the dim (size, mark, the segment's edge), which costs nothing to decide now and is a redesign later (`DESIGN.md` §6) |
| Q-33 | Is the Dynamic Type cap a **type-scale** cap and never a reflow | S13 | **answered** | **Not answerable as written — it contradicts D-48, and its arithmetic belongs to the wrong size.** D-48 says scaling is *capped, not supported*: *"sizes are pinned per token and the system's largest accessibility sizes are not accommodated"* — which is no scaling at all. The 2.35× in this row is **AX3**; the ramp is 17 → 23 (xxxLarge) → **28 (AX1, 1.65×)** → 33 (AX2) → **40 (AX3)**. So the real choice is **pinned** (D-48 as written: no work, body stays 17 at every setting) or **a chosen cap** (AX1 at 1.65× is the smallest real scaling, and still needs a render at the top of the range on the arc, where vertical space is tightest). Either is defensible; *"yes, and 2.35×"* is not — D-367 |
| Q-34 | Do the planets carry **accessibility labels** on the System | S3 | **answered — minimum** | **Only what makes the screen operable, and nothing else.** The founder's ruling on Q-41 (*minimum to comply, otherwise no voice*) settles this: an interactive element drawn by us must be reachable and activatable by VoiceOver, so each planet and the centre get a label and a trait — **and no new copy is written to supply them**: a planet's label is its own title (already the founder's string), and the centre takes its colourway's name rather than the banned word *sun* (D-119). No announcements, no hint text, no accessibility pass beyond that. D-48 item 3 stands; INV-015 is **waived** back to it |
| Q-35 | Does the chosen typeface have **fixed-width digits** | S11 | open | Test before the counter is judged, with a row of `11111` beside `88888` in the render. `monospacedDigit()` silently does nothing if the face lacks them, and there is no other digit-width control on the platform — so if it fails, the counter is laid out on the grid by hand instead |
| Q-36 | The time field's **minute interval** | S8 | **answered** | Quarter-hours (0/15/30/45). It is the only interval Apple names, and the rule is hard: an interval must divide evenly into 60 — D-365 |
| Q-37 | Does the create form open a **modal** for the time | S8 | **answered** | It does whether or not that is what the founder wants, if the compact style is chosen — the HIG's compact picker *is* a modal that commits on tap-outside. So the choice is **compact (a second surface, glass arriving from the bottom over a paper sheet) vs inline/wheel (everything on the sheet)** — plus a **third option this row has never offered: a wheel of our own**, which D-205's hand-made form already permits and which is the only one that keeps the paper world unbroken (`DESIGN.md` §9) — D-365 |
| Q-39 | Is the gate's **unavailable** state a screen people can reach, or a build fixture that never ships | S5 | open | A screen, and it should be drawn with the care of one. It is the state every render and every simulator produces, so it is the *first* version of S5 anyone sees — drawing it as an error, a shrug or a grey box decides by default what the camera is worth. If it ships, it is also the state a person with no camera meets, which makes it a real surface rather than a test aid |
| Q-40 | Does **D-23's "no product code"** hold until the design is finished, or does `Core` start early | S13 | open | Start `Core` early, and separately from any screen. It draws nothing, so it cannot pre-empt a design; it is pure Swift (day key, points, the log) and it is the only part of the plan that is provable on Linux. The risk is it quietly becoming the product — so the rule would be: `Core` may exist, no surface may | 
| Q-41 | **Does the app speak?** VoiceOver labels at all, and does a payout announce itself | S3 | **answered** | *"Whatever the minimum possible is to comply with Apple, but otherwise no voice, anything."* So: the minimum — every element we draw that responds to touch is reachable and activatable, which needs a label and a trait and nothing more — and **the payout does not announce**. The app stays silent at the moment it was designed to be silent (D-91), which was the tonal objection this question existed to test. It also means no accessibility copy is written: the labels reuse words that already exist |
| Q-42 | Is the app **portrait only**, or does it have a landscape form | S3 | **answered** | **Portrait only, and it is now recorded rather than implied by a JSON file.** One line in the Info.plist plus a decision entry. Landscape has no composition — the insets differ (20/20/62/62 against 62/34/0/0) and the arc's radius and the pinned baseline have no landscape form — so locking says so honestly. It also fixes the canvas: 402 × 874 is the composition, and iPhone Air (420 × 912, 68 pt top) and Pro Max (440 × 956) are **out of scope for v1**, which is a scope fact and belongs in `PLAN.md`, not in `layout.json` |
| Q-43 | What is **behind the first alert** — the screen under the camera permission prompt | S5 | **answered** | **The gate frame, inert.** S5's own composition with the preview area empty and the shutter present but doing nothing, so the first screen anyone sees is recognisably *the gate, waiting* rather than a failure. It reuses the frame S5 must draw anyway, which is why the founder took it over the light field (a state S5 would not otherwise need) and over styled black (which concedes the first screen to the platform). The preview area is the one part that cannot be drawn — it is where the black arrives — so the drawing has to make an empty rectangle look intentional |
| Q-38 | Does the title field autocorrect and autocapitalise | S8 | **answered** | No autocorrect, `.words` capitalisation. The platform defaults are autocorrect **on** and `.sentences`, both of which will fight a planet's name — and `test` is the name the onboarding demonstration uses — D-365 |
| Q-45 | How is a **gate removed** once it is set, and does the third empty field appear before the second is filled | S8 | **answered** | **A ✕ on each set gate.** The pill that marks a gate as set now carries a cross instead of a tick, because a set gate needs a way out and this is it — one mark, no new row, no gesture to discover. The other two options (a fourth `none` row in the menu, or a swipe) are recorded in the question's history and can come back if the cross reads as destructive |
| Q-46 | What does the **due-date toggle** say | S8 | **answered** | The founder described *"a due date toggle"* and did not give the label, so `COPY.md` C-090 is flagged rather than filled. Recommendation would be the founder's own words, `due date`, in the register's lowercase — but this is exactly the kind of value D-250 says is not the assistant's to pick — D-365 |
| Q-47 | Is **1–7** the goal's range for *every* unit, and how is *7 days/week* read | S8 | **answered** | The lock says *"7 days/week"*, which is seven per week — but `days` is offered as a unit, so "7 days" and "7 weeks" and "7 years" are all expressible. Two readings: the count is 1–7 regardless and the unit carries the period, or the count is bounded by the unit (7 days, 52 weeks…). The locked default only makes sense under the first — D-365 |
| Q-48 | What may **`custom`** punishment be | S8 | **answered** | **A percentage slider, 10 %–90 % of the total points earned on that planet**; 6N carries only `all lost` and `custom`, with `day(s) missed lost` under `custom` beside the slider — founder, 14 Dec — D-365 |
| Q-49 | What does the **gate section show** once a comment gate exists — the type, or the words the person wrote | S8 | **answered** | **The type only** — `comment`, not the words the person wrote. The section is one row and three gates may share it, so a fixed-width word keeps it stable; the words themselves live in the card and the log, which is where someone reads them anyway |
| Q-50 | The **month view** as a panel: a grid cannot be left- or right-aligned — does it stay a grid, or become a list of dates | S8 | **answered** | **It stays a grid, and it becomes a block.** The founder asked for "more of a proper square with all the numbers properly spaced out", so the month view is seven columns across the rail and six rows — the most weeks a month can need — in a row that is its own height (`chrome.calendar.height`, 234 pt), which makes every cell square and puts each numeral in the middle of one. The alignment rule applies to lines, and a calendar is not a line |
| Q-51 | The panel is **304 pt wide, which leaves 49 pt margins** — off the 4 pt rhythm and off the grid | S8 | **answered** | The founder asked for "correct/consistent margins" and for every panel to be 24 pt narrower than the 320 pt box. Those two pull against each other: 402 − 304 = 98, so each side is **49**, which is not a multiple of 4 and not a cell. **306 pt** would give exactly **48** a side, on the rhythm; **304** keeps the founder's number and puts the edge between grid lines. Not changed without a ruling — D-366 |
| Q-52 | The **default** that fills each field, so none is left blank | S8 | **answered** | All four named by the founder, 8 Dec: **charge `1`**, **goal `1 days`**, **punishment `all lost`**, and the gate field **`select`** (C-091 — a new copy slot, since the word had to exist). **And they are not boxed**: a pill now means *set*, so a default is plain text in an ink only slightly lighter than a filled value (opacity 0.72 against 1), which is why the difference reads as subtle rather than as two different kinds of field. The sheet's own gate, time and charge sections carry the same defaults. **Title** and **description** stay empty by nature — they are the person's words |
| Q-53 | The **date format** in the due line, and in the form generally | S8 | **answered** | **`Dec 8`** — month first, which matches the American register the app already uses (C-008's `color`). Applied everywhere at once: the card's due line, the plan sheet's example, and the calendar header when it is written |
| Q-54 | The **colour row** cannot follow the two-column rule | S8 | **answered** | Every other section now ends its label on **160** and its value on **310**. The swatches cannot: eleven discs at a 40 pt pitch need **240 pt**, and the column between 160 and 310 is 150. So the colour row keeps its own layout — label left of the grid — until the founder says which way to go: a smaller pitch, a taller two-row block inside the value column, or this row stays the exception — D-366 |
| Q-56 | The longest label, `Punishment:`, is the constraint on the label column | S8 | **answered** | **`Punishment:` becomes `Penalty:`** — the founder's own answer to the question the label raised. Eight characters where there were eleven: it fits the 79 pt column with a real margin, the value column keeps its 153, and no geometry moves. The register's word changed (C-078); the drawing did not |
| Q-57 | **Does an AI-authored create path exist at all** — a planet described in voice or text instead of assembled from fields | build | deferred — planned: Gen fills 6A from natural language; not built (D-367) | Drawn as `5A` (was `S11b`; renumbered by D-285, which also decided **Gen** as the app's named host — so the *voice and face* half of this question is answered and only the *path* half stays open) and recorded in `BRIEFS.md` B4, deliberately **not** as a plan: it is the only rival shape proposed to D-205's hand-made form, and it is the thing that would force AI personification and branding into the open — a voice, a name, a face, and the question of whether an app that refuses to speak aloud (D-91, Q-41) should speak in *this* register. Model cost, latency, moderation and the privacy of a typed description all sit behind it. **A late decision with a large blast radius**, so it is recorded now and decided much later |
| Q-55 | `Description?` and `Title?` are now **section labels** and still carry question marks | S8 | **answered** | **The question marks stay** — `Title?` and `Description?` keep their marks as section labels — founder, 14 Dec — D-365 |
| Q-44 | Which of the three **camera alert sentences** (`C-073`) | S5 | **answered** | **None of them.** The founder's: *"Snap a photo to prove and record your W."* All three drafts were rejected, and the chosen line is better than any of them for a reason worth keeping: it uses **`W`**, the app's own word for a dub (C-011, PLAN §1), so the alert teaches the vocabulary instead of borrowing the assistant's `photo a dub asks for`. It also folds *prove* and *record* into one clause, which is the whole gate — the photo cannot fail (D-52), so it is evidence and keepsake at once, not a check |
