# Briefs — the founder's description of a surface, then its compile

**Status: brief, not decision.** The founder's words, quoted verbatim, followed by what they compile to —
field by field, section by section — and the questions the words leave open. `DESCRIPTION.md` records the
product; this records **surfaces in the resolution they were described in**, which is finer than the product
needs and coarser than a drawing.

**Why it exists.** The founder describes design continuously and expects **100% of design choices** to come
from them. A brief is the instrument that makes that possible: it transcribes first, compiles second, and
stops at the point where a value would have to be *invented*. Nothing in a compile is a design proposal —
it is a restatement plus the constraints the platform and the canon impose.

**The rule for every brief.** No section may contain a number, a colour, a size or a word the founder did
not give. Where the compile needs one, the item goes to §"open" with the constraint attached.

---

## B1 · The create-plan sheet

### 1. Verbatim

> on the sheet with the planet info fields i want the time card to have a slection on the top that toggles
> between "one time" and "repeat"; the one time side just has a due date toggle when, if turned on, makes
> another line of two buttons appear, the first one for the date (which pops up a month-view date select tool
> defaulting on the current day and providing days into the future) and to the right of that a time select
> tool (defaulting on 11:59 pm). on the gate submenu there should just be a field to add a completion gate
> which when pressed upens up a submenu with three options:camera, comment, and score. camera attaches tha
> 'camera' attribute/gate to the planet so that when the user shoots a dub at it they need to snap a picture
> in order to submit the dub (and the picture will be saved in the history which we have previously mentioned
> but will also be gotten into more detail later. the other two fields will just be ordinary text fields that
> the user is asked to write in before submitting the dub. when one completion gate field is entered another
> empty one will pop up below it up to three completion gates on a planet, all three options selected.
> whatever information/options are selected on the submenu should be properly displayed on the sections of
> the sheetrectangle itself, with proper blanks or suggested/hinted stylizing when empty.

> also to clarify: the box should have five sections. from top to bottom: color, gate, time, charge, and
> title. color will have the color pallets/swatches we have already designed. gate will open the gate submenu
> as previously discussed. time will open those menus/options as prevoiusly discussed. charge will open a
> sliding number menu which the user can choose 1-10 numbers which represents the importance/difficulty of the
> dub and will be multiplied against streak points or just whatever completed state the dub is worth. then
> below that is description and title.

> so the repeat side first /top will have a line saying "Streak" with a toggle on/off, then some fields below
> it which i will describe. the fields below it are a Goal field with a number selector 1-7 and a unit
> selector days, weeks, month, year so that the user can choose how many times a day or week etc they want to
> commit to their dub taking. then below that the next line will be Punishment: and to the right of the text
> will be a menu with three options: all lost, day(s) missed lost, and custom (which allows people to choose a
> number of points lost if they miss turns on their frequency goal. if the streak toggle is switched on
> (which it is by default), the preselected (and when the streak switche is flipped on impossible to change)
> options for all of these input fields are 7 days/week, and punishment All lost.

> whichever is most robust and simple however i want to note that the dub can aso give points multiple times
> per day if the user selects int he 'repeat' menu that they want the dub goal to be more than once a day,
> which is possible. and then once the dub number per day (or per week etc) is met the user wil be able to
> still throw and record dubs on the planet, just not recieve major points from the charge multiplier.

### 2. The box — six sections, and the answer to the count

The founder's list named five and then added description and title below; **the answer taken (8 Dec) is six
in the box**, with description *above* title, which is the order the sheet already draws. So:

| # | Section | What it holds | Opens |
|---|---|---|---|
| 1 | **color** | the swatches already designed (two rows, five then six — `chrome.swatch.*`) | nothing; it *is* the picker |
| 2 | **gate** | up to three completion gates, each `camera`, `comment` or `score` | a submenu (§4) |
| 3 | **time** | the time card: a toggle at the top, `one time` / `repeat` | its own two sides (§5) |
| 4 | **charge** | 1–10 | a sliding number menu |
| 5 | **description** | text | the keyboard |
| 6 | **title** | text | the keyboard |

**Empty state: the label and a faint dash** (founder, 8 Dec). Not a hint sentence — the dash says *empty*
without saying anything, and it costs no copy.

### 3. The gates

- A field to **add** a completion gate; pressing it opens a submenu with **three options: camera, comment, score**.
- **camera** attaches a camera gate: shooting a dub at that planet requires a photo, and **the photo is kept in
  history**.
- **comment** and **score** are **ordinary text fields the user writes in** before submitting the dub.
- When one gate is entered, **another empty field appears below it**, up to **three** gates on a planet, all
  three types selectable.

Two things the words settle that the canon did not: a planet may hold **three** gates rather than one, and two
of the three are *words the user sets*, not system checks. The third is the gate D-52 already decided
(the photo cannot fail).

### 4. Time — one time

- A toggle at the top of the card: **`one time`** / **`repeat`**.
- The **one time** side holds a **due date toggle**. Off = the card is otherwise empty.
- On = **a second line of two buttons appears**:
  - the **date** button opens a **month-view date picker, defaulting on the current day, offering days into
    the future**;
  - the **time** button opens a time picker **defaulting on 11:59 pm**.

### 5. Time — repeat

Top to bottom, when `repeat` is selected:

1. **`Streak`** with a toggle. **On by default.**
2. **Goal** — a number selector **1–7** and a unit selector **days / weeks / month / year**, expressing how many
   times the person commits to taking the dub in that period.
3. **`Punishment:`** with a menu to the right of it, three options: **all lost**, **day(s) missed lost**,
   **custom** (custom lets the person choose how many points are lost for missed turns).

**And a lock:** with **Streak on — the default — all three fields are preselected and impossible to change**:
**7 days/week**, and punishment **All lost**. So the locked state is a *fully specified* state, not an empty
one: the sheet shows the values, and they do not respond.

### 6. Charge, and the change it makes to the economy

- **charge** opens a sliding number menu, **1–10**, "which represents the importance/difficulty of the dub".
- It is "multiplied against streak points or just whatever completed state the dub is worth".

**The founder's addition, which changes a standing rule.** The dub **can pay more than once a day**: if the
repeat goal is more than once per period, each met completion pays. Once the goal number is met for the
period, the person **can still throw and record dubs on that planet** — they simply **stop receiving major
points from the charge multiplier**.

That supersedes the old shape of "a planet pays once per day" (D-63, D-67, INV-001). What replaces it, and
what is left open, is `PLAN.md` §2b and INV-016.

### 7. Compile — what has to exist

**Strings** (`COPY.md`, all found-founder words): `one time`, `repeat`, `Streak`, `Goal`, `Punishment:`,
`all lost`, `day(s) missed lost`, `custom`, `charge`, `camera`, `comment`, `score`, and the units
`days`, `weeks`, `month`, `year`.

**Tokens** (names only; no value is proposed here): the section rows and their dividers already exist as
`chrome.field.*`; new are the **toggle** (a two-word segmented control), the **slider** for charge, the
**number selector**, the **unit selector**, and the **menu** that Punishment opens.

**Drawings that do not exist yet**, and are therefore new variants to the right of S5:

| id | The panel | Title | What it answers |
|---|---|---|---|
| S5c | gate: one gate set, and the field below it | `Gate?` | what a set gate looks like |
| S5d | gate: the three options | **none** | **what can be chosen** — with `camera` lightened, because it is already in force |
| S5e | time: one time, due date off | `Time?` | the card at rest |
| S5f | time: one time, due date on | `Time?` | the values in force |
| S5g | the month view, with its month row and weekday row | **none** | **which day** |
| S5h | the time wheel | `Time?` | **what time** |
| S5i | time: repeat, Streak on | `Time?` | the locked commitment |
| S5j | time: repeat, Streak off | `Time?` | the person's own commitment |
| S5k | the punishment menu | **none** | **what a missed turn costs** |
| S5l | the goal as a value wheel, its period button beside it | **none** | **how many, over what** |
| S5m | the goal's unit menu — four periods | **none** | **which period** |
| S5n | the charge, as a wheel of three | `charge` | the value, 1–10 |

**An option already in force is not offered again.** On the gate menu `camera` is lightened to the form's `.off`
level, because it was chosen on the panel above and cannot be chosen twice — the same "not in force" ink the form
already uses for a disabled line, so the state needs no new treatment and no new word.

**A submenu of a submenu carries no title** (founder, 8 Dec): the gate menu, the punishment menu and the goal's
selectors are opened from a panel that already said what they are, so a title would be the same word twice. The
panels opened straight from the sheet keep theirs. **The charge is one control, not two, and it wears the time wheel's style**: the value in force **centred in the
row** in full ink, the value above it at 0.78, and — because 1 is the foot of the range — **the slot below
empty**, which is what a real wheel does at its end. Its row carries the label **`points`** (C-092), right-aligned
on 160 like every other section's, and the column sits **right of it** with its numerals right-aligned too, so a
value shares the value column's edge as it does in every other row. **The row is one standard section (80)**, not
a taller one: the slots are 24.5 apart, which is what three of them need inside 80.

**The goal is a value wheel, and its period button sits beside it** (founder, 8 Dec). The wheel is the charge's
shape — the value in force centred in full ink, the value above it at 0.78, the slot below empty at the foot of the
range — with the words **`time per`** (C-098) beside the middle value and the period button (**`day ▾`**, C-094) on the
value edge — so the line reads **`1 time per day ▾`** — and it is the button that opens the unit menu (S5m). The
menu's four options are **singular** (`day` · `week` · `month` · `year`), because they complete that phrase. The flat strips that stood here are gone: the same information is read as a value and a menu rather than as
two rows of options, which is what the wheel and the button say more compactly.

**Two menus are centred, and one is not.** The punishment menu (S5k) and the new unit menu (S5m) centre their
options in the row; the gate menu (S5d) still hangs them on the left margin. The unit menu is a **sub-sub menu** —
opened from the goal's selector, not from the sheet — so it carries no title, and it lists the four periods the
way S5k lists the three punishments. **The wheel reads 10 · 11 · 12 downward** — the lower number above the selected 11 and the higher below, reversed
on the founder's call — and **the colon sits between the hour and the minute**, in a 12 pt column of its own:
hour 132.7… · colon 195…207 · minute 207…251 · pm 263…307. The hour column sits **two spaces further left** than the colon
needs, the minute carries **58 above and 1 below** so it reads as a wheel like the hour, and the meridiem carries
**`am` above its `pm`** in the same faded ink as every other neighbour. The minute is drawn **6 pt from the
meridiem** so `59 pm` reads as one value, and because neither the hour nor the meridiem moved, the minute gained exactly that
distance from the hour. The colon's centre lands on **201**, the canvas axis.

**Ordered by the box's own sections** (founder, 8 Dec): colour → gate → time → charge, and every select shows
both its **state** and the **options** it opens. The two are separate variants because they answer different
questions — what it looks like when set, and what can be chosen — which is the same reason S5d/S5e exist as a
pair. Four panels are new on this pass: the gate menu (three options), the punishment menu (three), the goal's
two selectors laid out flat (1–7, and days / weeks / month / year), and the charge range (1–10). Each option
strip spreads its words evenly across what the label leaves, in the row's own type.

   **Three faults in that first pass, fixed 8 Dec:** the menu options were still being right-aligned into the
   label column (so `camera` and `score` sat inside it and `comment` overflowed); the units and charge strips
   were given a 79 pt *empty* label column they did not need, so four words and ten numerals overflowed the
   rail; and the goal's two strips started at different x. Now: **options hang on 81**; a strip with **no label
   takes the whole rail** (232); the charge range is **two rows of five** so each step has room; and the goal's
   word is a **caption row above both strips**, the shape `Color:` already uses over the discs — so its numbers
   and units share one left edge. Boxes: S5k and S5l on 17.00, S5n on 16.00.

**Four rulings of 8 Dec, all applied to every panel:**

1. **Colour follows the swatch.** Each panel takes **both steps of the colour chosen when the planet was made**
   — the plate is the surface step, the rows sit on the box step — exactly as the sheet uses them. The
   demonstration's colour is the red S5b chooses, so the panels are red; changing the swatch changes the panel.
2. **A title section at the top.** Each panel's own name, as a **full-height section** of the panel rather than
   a caption, carrying the section's existing word from the register: `Gate?`, `Date?`, `Time?`, `charge`. No
   new copy.
3. **304 pt wide**, every panel, the same amount narrower on all of them (24 pt less than the sheet's 320 pt
   box; 48 pt margins). `chrome.field.panelWidth`.
4. **Centred in the usable area**, with the title section treated as part of the block: the whole panel —
   title plus rows — is centred on the canvas above the home-indicator band (840 pt, so 420 from the top), not
   on the raw 874.

5. **The surface is the screen's background, not the panel's.** Corrected 8 Dec: the screen keeps
   **S5b's surface** — the same bottom shape, the same two steps of the chosen colour, full width — and the
   panel is **a box on it**, in the **lighter step only**, with **no darker colour inside it**. The title is
   **centred** (the one line in a panel that is not a descriptor/control pair), the rows are all the same
   height as the title's section, and the dividers run the full width of the box.

6. **Every touchable thing is a pill** (founder, 8 Dec): one hairline, one radius (half the height, so
   it is a true pill at every size), one padding, one gap. The height and padding are the **button's** and
   the stroke is the **separator's**, so a pill cannot drift from the rest of the form. The two sides of a
   toggle are two pills in one cluster; `7` and `days` are two pills; `all lost` is one; the date and time
   buttons are two of equal width; a row that is *itself* the target — a gate option, a chosen gate — is one
   full-width pill; and an empty gate field is the same pill, dashed, because it is waiting rather than chosen.

7. **The due line shows the example, right-aligned, in pill style** (founder, 8 Dec): on the one-time
   side with the due toggle on, the bottom line carries **the current day** and **11:59 pm**, both drawn in
   the pills rather than as two equal boxes side by side, and both **muted** because both are defaults.
8. **A pill's padding is its own** (`chrome.pill.padX`, 18 pt against the button's 14), so a word is never
   tight against the edge of the pill that holds it — `one time` and `repeat` were the visible cases.
9. **A pill means *set*.** Corrected 8 Dec: only a **filled** value carries a pill. A default or an
   unchosen option is **plain text in a very slightly lighter ink** — no border, no box — so the pill is what
   says "this is chosen" and the ink difference stays subtle instead of doing the same job twice.
10. **Every row is laid out by the browser.** The pill's width used to be *estimated* in Python
   (`len(text) × size × 0.42`) while the browser drew a proportional font, so the gap between a word and its own
   edge varied by up to 8 pt between pills — the inconsistency visible on 8 Dec. Rows are now flex containers
   with the browser doing the measuring, which is why all 26 rows share one left edge (65), one width (272), one
   height (80) and tops on an exact 80 pt rhythm.
11. **Nothing is left blank.** An unset field shows a **default in the lighter face** — weight 300 and a third
   of the ink gone — which is the form's one way of saying *this is what it will be unless you change it*.
   A dash is what the form used before this ruling and is being replaced wherever a default exists (Q-52).

12. **A row carries the form's own type** (founder, 8 Dec). The rows' spans had no colour, size or
   family of their own, so they inherited the *document's* 14 pt near-white and were invisible on a pale box —
   which is what "practically invisible" was, on every row of every panel and on both sheets. `.prow` now
   declares family, size, leading, weight and ink once, so a row cannot drift from the rest of the form. Audited
   afterwards: every text element in the S5 family is **22 pt** (the sheet's title value 28), in one of exactly
   two inks — the form's `#5E6B77` and a typed value's `#000000` — and nothing is under 20 pt.

13. **A segmented control is one pill with a second inside it** (founder, 8 Dec), **272 pt wide**
   (`chrome.segment.width` — the full content rail, so both halves are wide and the inner pill is exactly
   half of it), **centred on the screen** rather than on the value column: the row drops its right padding so
   the control's centre is the canvas's (201). The inner pill is inset by **half the stroke** on each side, so
   its own edge lands on the outer's and the chosen half reads as *outlined* rather than filled. It appears on
   **both** time panels — the one-time side with `one time` chosen, the repeat side with `repeat` chosen. The outer holds both
   words in two **equal** halves; the inner is **exactly half the outer's width and exactly its height**,
   sitting on the chosen half; each word is centred in its own half, so the inner pill centres a word
   perfectly without knowing which word it is. And the control is **centred in its row** — `margin: 0 auto`
   — not pushed to either side.
14b. **Switching months** (founder, 8 Dec): a chevron on each side of the month, the three reading as one
   control centred on the box's axis (154.85 · Dec · 247.15, centre 201), **at the box's axis ± 88** — fixed, so the row is identical in May and September, not derived from the
   month's length — with the month centred in a **120 pt box** between them, `nowrap`, wide enough for the longest
   name. The month is **`Dec`** — the same three-letter form as the dates below it — and the panel **lost its
   `Date?` title**, because the month row now says where you are. A **weekday row** sits above the grid: `S M T W
   T F S` (C-104, the first half of C-048) in a 40 pt row. The **whole box sits on 17** so that its three
   lines land where they should: the rule above the initials on **15** (274), the one below on **14** (314), the
   month row at 234, and the box 194…582 — the bottom unchanged, so the grid is the thing that got shorter (268, six
   rows of 44.6), each initial on its column's centre — verified identical
   to the day columns beneath it (77.6 · 118.7 · 159.9 · 201 · 242.1 · 283.3 · 324.4).

14. **The month view is a block, not a strip**, and it is **wider than a panel** — 336 × 328 pt
   (`chrome.calendar.width` / `.height`), because seven columns of days need the room. Seven columns across its
   content rail (288 pt → 41.1 each) and six rows (41.3 each), with the example month's five rows **centred in
   the block** so the space above and below is identical. It sits on **y = 17** whatever its section count. The
   time wheel gained the **colon** between hour and minute, so it reads as a time rather than three numbers. Seven columns across the rail, six rows (the most weeks a
   month can need), and the row takes its own height so each cell is square and each numeral is centred in
   its cell.

15. **A box's top sits on the 40 pt grid** (founder, 8 Dec), on the line its own size asks for, and **a
   section is counted including the title** — the title is a section like any other:
   **five sections → y = 18.5**, **four → 17**, **three → 16**, **two → 15.5** (raised 20 pt from 15 on the
   founder's call, 8 Dec — the charge and time boxes). Lines are counted
   up from the page's foot, the way every y in this document is, so a line is 40 pt and `top` is measured
   down from the canvas edge. Verified: every panel box lands on its line to the hundredth and no box
   overruns the canvas — the tallest (five sections) spans 134…534.
16. **One margin, both sides** (`chrome.field.margin`, **32** — raised twice: "semi wide but not overkill", then
   "bigger everywhere") — **except the right, which is 40** (`chrome.field.marginRight`, 8 pt wider) on every box
   but the month view, so a row's values stop a little short of the edge (founder, 8 Dec). Every element in a box starts and ends on the
   same two edges: a label's column starts 24 pt in, a value ends 24 pt out, and the rail *is* that inset
   rather than two absolute x positions — so the two cannot drift apart. The segmented control is the box's
   content width exactly (256 = 304 − 2 × 24), the swatch grid is laid out **from the right** so its last disc
   lands on the margin instead of the box's edge, and the month grid spans the same rail. Audited: rows run
   73…329 in a panel and 64…336 on the sheet, and nothing crosses either edge. `overflow:hidden` came off the
   label span in the same change — it was clipping the longest label rather than moving it.
17. **S5c and S5h were the same surface in two states**, so they became one screen. The gate panel's opening
   state (three options, nothing chosen) and its set state (a gate chosen, and the field below it that opens
   the next) are the same box playing the same role — the S5d/S5e pattern. The founder's call was to keep the
   state that shows a gate set; it now carries the id **S5c**, and the empty menu is one spec entry away if it
   is ever wanted back.

18. **The due line is present in both states, and only its ink changes** (founder, 8 Dec). With the
   due-date toggle **off**, the line still exists — greyed, `opacity .5` — so the card keeps three fields and
   the same box as its neighbour; with it **on**, the values are **black**, because they are the values in
   force. S5d and S5e are therefore the same 4-section box on the same line, one state apart, which is what
   makes the pair judgeable at all.

19. **The colour row keeps its word beside the discs, and its bottom margin** (founder, 8 Dec). Stacking the
   label on its own line cost the row its whole height, so the discs ran to the divider — *"not margined
   correctly from the bottom"*. Side by side the block is two rows tall (62 pt) in a 100 pt row and centres
   with **19 pt above and below**, exactly as it did before. The row stays released from the box margin
   (field inset 16), so the word and the discs share 288 pt: the word takes 70, a 12 pt gap, and the discs divide
   the remaining 204. **The group stops one gap short of the content edge** (founder, 8 Dec) rather than
   dying flush on it — it sits 132…328 in a 56…344 rail, and the word's column gave back 10 pt (70 → 60) so the
   shift costs the label nothing. **Ten discs, five to a row** (founder, 8 Dec: "wider space between each dot"): with the
   half-pitch step (D-181) a five-disc row needs 4½ pitches plus one disc, so the pitch is (206 − 28) / 4.5 =
   **39.6** — a **11.6 pt gap** where eleven discs allowed only 7.6. Removing more would not widen it further;
   4½ pitches is the ceiling while the stagger stays. `Color:`
   takes its own line at the row's left margin; the discs take the **whole content width** beneath it — six
   across, five above them stepped half a pitch (D-181) — with the pitch computed so the six fill the width
   exactly. **The row is released from the box's one margin** (founder, 8 Dec): it uses the narrower field inset
   instead, so eleven discs get 288 pt of width rather than 256 (56…344 in a 40…360 box) and the extra goes into
   spacing rather than into a margin nobody sees. The block is **centred vertically in its row**, and the row keeps the height it had, so the
   sheet's box stays on the line it was approved on; the vertical gap tightened 8 → 6 instead.

20. **A list of choices hangs on the left margin** (founder, 8 Dec). An option is not a label: right-aligning
   them into the 79 pt label column made `comment` overflow it while `camera` and `score` sat inside, so the
   three read as three different alignments. Options now start on **81** — the left margin — whatever their
   length. A gate that *is* set keeps its pill, whose **border** sits on the same 81, and the empty field below
   carries `select` in the same pill, so a gate panel reads as one list down one edge.

21. **Centred means centred on the box** (founder, 8 Dec). Once the right margin became wider than the left,
   the rail's centre fell 4 pt left of the box's (197 against 201), and every title and the segmented control
   with it. A centred row now spans the **box**, not the rail, so all sixteen centred rows land on **201**; the
   control is the rail's width (232) and therefore sits 4 pt inside each margin rather than on them, which is
   what being centred costs when the margins differ.

**Audited, all fourteen figures:** labels end on **160** everywhere; values end on `box right − 40` (**313** in
a panel, **320** on the sheet); centred rows on **201**; rows are 80 pt tall and flex-centred; one type size
(22, the sheet's title value 28); two inks (`#5E6B77` and a typed value's `#000000`); two levels of "not in
force" (`.muted` 0.78 for a default, `.off` 0.5 for a disabled line). **The one deliberate exception** is the
`Color:` label: it is left-aligned on the left margin rather than right-aligned on 160, because the discs need
the space beside it — and it is the only label that heads a picker rather than sitting opposite a value.

**And the alignment rule:** nothing else inside a panel is centred. A descriptor goes **left**, its control goes
**right**; a lone option word goes left. The time wheel was moved to the right on this rule.

**Not drawn yet:** the populated gate section on the sheet itself (blocked by Q-49), `custom` punishment with its
number (blocked by Q-48), and `repeat`'s goal at a value other than the streak lock (blocked by Q-47).

### 8. Open — what the words do not settle

Each is a question in `QUESTIONS.md`; none is answered here, and no drawing may fill it in.

1. **How a gate is removed** once set, and whether the third empty field appears *before* the third is settled.
2. **What the sheet says in the gate section** when a `comment` gate exists — the type only, or the words the
   person wrote? The section has width for one line.
3. **The units**: is 1–7 the range for *every* unit (7 weeks, 7 months, 7 years), or does the range depend on
   the unit? "7 days/week" as the streak default implies per-week.
4. **Punishment, custom**: how many points, what range, and can it be 0.
5. **Charge's effect at 1** — whether a charge-1 planet is worth exactly what a planet is worth today.
6. **Whether `repeat` still has an off state** — the toggle's two sides have no "off", so "no repeat" is
   expressed by `one time` with the due-date toggle off; that needs confirming.

## Passes

- **2026-12-08** — created for the create-plan sheet, from the founder's description given across three
  messages the same day, plus four rulings taken in the same exchange (six sections; the repeat side's
  Streak/Goal/Punishment; charge as the payout multiplier; label-and-dash as the empty state).

---

## B2 · The planet card

### 1. Verbatim

> now when the corresponding planet in the System is clicked on after it has been created through this process (the
> process is finished by the user swiping down for the second time) it will pop up a card with 4 lines of
> left-justified text, title, description, duedate or repeat goal (whichever the planet has) and symbols for the 3
> types of gates(whichever the planet happens to have ) and then the charge in the upper right. all with exactly
> consistent and perfect margins as we have worked on before, but less tall of sections, more compact but still
> spacious and even/consistent

### 2. Compiled

**Four lines, left-justified, in one box:**

| line | What it holds |
|---|---|
| 1 | **title** — and the **charge** in the upper right of the same line |
| 2 | **description** |
| 3 | **the due date** *or* **the repeat goal** — whichever this planet has |
| 4 | **gate marks** — the symbols of the gates it demands, on the left edge |

**A planet is one of two shapes**, so the card is two variants: **`S10`** (due, one gate) and **`S10b`** (repeat,
all three gates). It continues the `S` numbering — every row of screens starts with one (founder, 8 Dec). The fourth line carries whichever gates exist — that is the founder's "whichever the planet happens to
have", and it is why the row has two screens rather than one with toggles.

**The baselines sit on the grid, and the box follows them.** Each of the four lines has its baseline on a
**40 pt gridline** — 15, 14, 13, 12 counting up from the foot — and `chrome.card.padV` (**20**) is measured from the
first line's ascender and the last line's descender, so the border above and below is the same 20 either way. The
box is **191** tall (229.8…420.8) and the lines run **81…320**: the left margin is the form's 32, but the right edge
is the **x = 8 gridline** rather than the form's 40 pt margin, so everything right-aligned on the card — the charge,
the W beside it, the due value, the goal value — nestles against 320 instead of stopping short of it (founder,
8 Dec). The type was not nudged to fit a box; the box was derived from the
type.

**The charge wears the counter's `W`, in the counter's own colour, one step lighter.** The tile is a **solid
colour**, never an opacity — an opacity borrows whatever is behind it, so the same tile would change colour with the
planet. `color.text.faintLight` (`#9A9AA4`) is the counter's `#5F5F6C` lightened 35 % toward white: same colour,
less dark, still solid. The letter is **centred on the tile by the renderer** (`dominant-baseline="central"`),
because cap-height arithmetic cannot know the font's real metrics — and that arithmetic was also why the letter
looked wrong: **its weight and colour were being passed in the other's order**, so the `W` was drawn with
`fill="700"`. And **the counter itself
is on the card's screen**: the card is a popup over the System, so the gold total with its `W` stays in the top
right where the System keeps it.

**Labelled lines, split across the line.** The third line is **two elements on one baseline**: `Due:` or `Goal:`
hangs on the **left margin**, and the value — `8 Dec · 11:59 pm` or `1 time per day` — sits on the **right edge**,
so it lines up with the charge above it and every other right-aligned thing on the card. The label keeps its colon
and nothing else; the trailing spaces that used to separate them are gone, because the separation is now the
column. The fourth begins with **`Gate:`** (C-101) on the left
margin — one space's distance to its marks, no trailing space — and the marks are centred on the **word's optical
middle**, not on the line box's, which is the 1 pt of misalignment that showed. **The description is the card's grey**, not the typed black: only the title keeps
the value's ink.

**The ground is the System's, not the sheet's.** The card draws no surface — the screen behind it is the System,
darkened (a 0.55 scrim here; the blur is the render's). **The box is the same desaturated light colour, derived
from the planet's own** — the two tokens the sheet's surface uses — so a red planet's card is the same light-red
family and an orange planet's is this.

**The gate marks are placeholders.** A camera (rect + lens), a comment (bubble + tail) and a score (three tally
bars) are drawn as simple geometry, because the real lexicon is **S14's** and nobody has designed it. They are
correct in position and size and will be replaced, not moved.

### 3. Open

1. Whether the card is dismissed by tapping outside, by a swipe, or by a close mark — none of it is described.
2. What a card shows for a planet that has been hit today (the dim state, D-49) — the card is the one place the
   dim state could be *said* rather than shown.
3. Whether the four lines ever wrap: a long description has one 232 pt line here.

---

## B3 · The main screen and its bar

### 1. Verbatim

> add a new row of screens s11 that starts on the main system screen with everything included but it also has the
> bottom nav bar with 5 icons as shown in s9 of design-notes, except build it to look ultra perfect within our
> current design language

### 2. Compiled

**`S11` is its own row**, because every other row is a surface *of* the app and this is the app: the System
complete — sun, an orbiting planet, the counter — with the bar beneath it.

**The bar is a rule and five marks**, not a material. D-38 forbids glass that we draw, so there is no blur, no
translucent fill and no shadow: a **hairline the width of the screen** at the bar's top edge, and five glyphs.
`chrome.tabBar.height` (84) sits on the foot band, so the bar occupies 756…840 and the hairline is at 756.

**Everything divides exactly.** Five columns of 402/5 = 80.4, each glyph centred on its column (40.2 · 120.6 ·
201 · 281.4 · 361.8), at `chrome.tabGlyph` (22). The five are Calendar · Plans · **System** · Shop · Profile, left
to right (D-24, with Profile deferred by D-89) — **System live**, the other four at 0.45.

**Above the System, one mark**: an upward chevron with **no base** — two strokes meeting at the apex — and the
word **`gen`** (C-102) beside it. The pair is **centred on the screen's axis (201)** and its feet and baseline sit
on the **y = 20.5 line** (54 from the top), so it belongs to the grid like everything else.

**The marks are placeholders and their language is S14's.** A calendar (rect + header line), two stacked cards, the
sun (circle + dot), a bag (rect + arc handle), and a head (circle + shoulders). They are correct in position, size
and weight and will be **replaced, not moved** — the lexicon is the founder's and nobody has drawn it.

**`S11b` is the bar alone**, with one mark on it: a **circle of blended colour** at the topish left — **80 pt across** (`chrome.mark.diameter`), centre
(80, 250), so its **left edge is on the x = 1 gridline at 40** — filled with a **light saturated purple over a dark blue** (`color.blob.purple` `#A96BFF`,
`color.blob.deep` `#1B3A8F`), so the disc reads dark and the purple passes over it rather than two bright colours
fighting. The blend is **chaotic on purpose**: four blurred radials inside a circular clip, run
through `feTurbulence` + `feDisplacementMap`, so no two points of the disc are the same colour. Beneath it, **80 pt below the circle's bottom** and **left-justified to the same x = 1 edge**, is **`I make plans. You take Ws`** (C-103) in **the intro's own type, exactly**: statement size 22,
the intro's leading (1.27, not a form's 1.41), its −0.2 tracking, its muted ink `#9C9CA8`, weight 400, and the
same 354 pt measure. Verified identical to an S1 line apart from its position.

**Under it, a second line** in the same type, colour and column: **`Swipe down again to make your own or tell me what
you want to do.`** (C-105) — one leading below the first (370 → 397.9). It is the concept's whole thesis in one
sentence: **the app speaking in the first person, offering both paths** — swipe to build it yourself, or say what you
want. Nothing else on any screen in this repo speaks like that, which is the point of drawing it here rather than
arguing it in prose.

### 3. Open

1. Whether the bar is *always* present on the System or only when there are planets (S9 draws it appearing at the
   end of onboarding).
2. What the bar does while a planet card is open (S10) — stay, dim, or leave.

---

## B4 · A theoretical alternative to the plan sheet — the AI create screen

**Status: superseded as a concept, kept as history.** The screen is now **`5A`, Gen's introduction**, and Gen is the app's decided host (`D-285`); the create-path question it raised is still open (`Q-57`). What follows is what the screen was for when it was drawn. It exists to make a counter-proposal
legible: **the same job the plan sheet does, done by talking instead of by choosing.**

### What the picture says

The bar alone, and above it a mark — a circle of blended chartreuse and blue, chaotic rather than tidy — with one
line beneath: **`I make plans. You take Ws`** (C-103). No fields, no sections, no switches. The claim the screen
makes is that a planet can be *described* rather than *assembled*: the user says or types what they intend, and a
model turns it into the title, the description, the time, the charge, the gates — the six sections of B1, inferred
instead of entered.

### Why it is worth drawing at all

1. **It is the only alternative shape anyone has proposed** to D-205's hand-made form. Every other screen in this
   repo is a refinement of the founder's description; this one is a rival description, and rivals are cheaper to
   judge as pictures than as arguments.
2. **It surfaces the questions the current form hides.** A form asks *what are the values*; a conversation asks
   *who is asking, and in whose voice*. Those are different products even when they write the same record.
3. **The mark is doing work the words can't.** A form has no face. If the create path is a conversation, the app
   acquires one — and a face is a commitment that outlives the screen that introduced it.

### What it forces into the open, later

This is where **AI personification and branding** stop being a feature and become a decision. The screen is
deliberately wordless about it, which is the honest state: whether the app speaks in the first person, whether that
voice is the founder's or a character's, whether it has a name, whether the mark above is an avatar, a mood or
just a shape — **none of it is decided, and none of it should be decided now.** The circle is a placeholder for a
face the product has not chosen to have.

**Deliberately not answered here:** whether this path exists at all. It is a late decision with a large blast
radius — model cost, latency, failure modes, moderation, the privacy of a description typed in confidence, and the
product question of whether an app that already refuses to speak aloud (D-91, Q-41) should speak in *this* register.
`Q-57` holds it.

### What it does not change

Nothing in the shipped design. The plan sheet stays as B1 describes it; the six sections, their order, their
defaults and their locks are unchanged. This file records the alternative so that the argument can be had on the
merits rather than from memory.

