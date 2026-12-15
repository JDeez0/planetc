# How the popular calendar apps are designed — and what that means for planetc's Calendar

**Status: research and design plan. Nothing here is a ratified decision; every number
below is the assistant's proposal (D-250) and every value the founder supplies at the
design step.**

Requested by the founder, 15 Dec 2026: an ultra-depth look at how the most popular
calendar apps are designed, then a thorough plan for doing it in this app, based on the
variables that matter here. Researched to depth 3: 2 researchers, 2 rounds, 40 searches,
28 sources analysed. Sources are numbered inline and listed at the foot.

---

## 1. The variables that matter here (from the canon)

Before the market patterns mean anything, what planetc's calendar **is** and **is not**:

| The rule | Source |
|---|---|
| Five tabs: Calendar · Plans · System · Shop · Profile; Calendar is the first tab | D-24 |
| The calendar reads and writes **only the app's own data** — no EventKit, no system calendar, no prompt | D-14 / own-calendar decision |
| The calendar shows **scheduled plans only**, never dubs as separate entries | D-75 |
| A slot that receives a dub is **marked**, and the mark **states when the dub was actually thrown** — which may be a different day | D-75, D-78 |
| The mark **links to the log** | D-75 |
| A **repeating plan's slot recurs**; "marked" is per occurrence, not per planet | D-75 |
| **Undated planets never appear** on the calendar at all | D-75 |
| A scheduled date/time **never restricts a throw** — it places the planet on the calendar and sorts Plans | D-70 |
| A day is the **local calendar date**, starting at midnight; no setting | D-50, D-9 |
| **Monday** is the first day of the week (pinned, not locale) | Q-19 |
| **25 planets** max — at most 25 scheduled plans, and they can all land on one day | D-76 |
| The calendar is a **month view and a day view with hours**; `new plan` sits bottom left | PLAN §5 |
| Type is **17 / 22 / 28 / 64 pt**, baselines on the 4 pt grid, dark ground, five colourways, ten swatches | D-117, D-118, D-291 |
| Screen is **402 × 874**, feet on a 40 pt grid, tab bar 84 pt at the foot | layout/tokens |
| No notifications in v1; no external calendar sync; DST and skipped/repeated hours are named edge cases | D-11–D-17, Q-20 |

So this is **not** a general-purpose calendar: there are no arbitrary timed events, no
attendees, no recurrence editor, no multi-day banners, no invitations, no multiple
calendars. What it *does* have is two layers on one grid — **intent** (scheduled plan
occurrences) and **evidence** (a mark on the due slot saying when the dub was really
thrown) — and a 25-object colour set.

---

## 2. What the market does

### 2.1 The view model: month is orientation, day is execution, list is the complement

- **Google Calendar** names six views (Day, Week, Month, Year, Schedule, 4-day) and its
  own argument is that the right view answers the question being asked: Month finds the
  weeks needing attention, Week balances commitments, Day executes, Schedule lists what
  comes next and hides free space [26].
- **Apple Calendar** (iOS 18, kept in iOS 27): Month has three rendering modes — Compact
  (one bar per day), Stacked (one bar per event), Details (event titles); Day view has a
  multi-day option; a per-day list opens from Month, and a full upcoming list from Day
  [3][5]. iOS 27 redesigned event details and creation (icons, headings, more per screen)
  and then moved add/search to the bottom for reachability and made **Today always show
  the real date** ("Mon 16"), with the current month + year top-centre [1][2].
- **Fantastical**: Mini Window (upcoming list + quick-add field) and Full Window with
  day/week/month/quarter/year plus a sidebar mini-month and event summary [4].
- **BusyCal**: List, Day, Week, Month, Year, Task List; remembers the last view; a
  calendar icon showing today's date returns to today; tap a day in Month for an expanded
  list; swipe to move periods; pinch-zoom in Month (up to 8 weeks) and Day/Week [7].
- **Notion Calendar** (Cron): keyboard-first — arrows move, `t` today, `n` new, `g` go to
  date, `/` command palette — so the interface can omit big buttons and toolbars [6].
- **Amie** blurs tasks into the calendar, with a daily timeline and gridded week view and
  drag-to-schedule tasks [9]; **Rise** puts tasks in the all-day row and a red now-line in
  the week grid [10][20].
- **Outlook** offers Day / Work Week / Week / Month / Schedule, a configurable time
  scale (30 min default, 60/30/15/10/6/5 selectable) and remembers the choice [19]; the
  Outlook mobile design principles are "key context at a glance", fast and focused,
  typography that shrinks on scroll [11].
- **Timepage** opens on a month heatmap, a timeline and a day view, with expressive
  theming [22][24].
- The **UX Patterns** reference formalises the five parts: header with period and
  navigation, date grid, event cell, selection state, supplementary detail panel; Month
  for overview, Week for operational detail, Agenda hybrid for overview+detail [13].

**Takeaway for planetc:** the month is the map and the day is the page; tapping a day
must lead straight to the day, not to a third view; "Today" must always be one tap and
show the real date. The Plans tab already is the agenda/list partner — the Calendar does
not need to duplicate the list view.

### 2.2 Month view: the phone cell is the whole problem

- A 390 pt logical screen divided into seven columns leaves **≈ 52 pt per day** — enough
  for 6–9 characters of a chip ("Dentist", "NYC Trip") and no more [5].
- Apple's decade-old uniform grey dot made a day with one event look like a day with six;
  iOS 18+ added pinch-to-zoom chips, joining Cloud Calendars, Google and BusyCal, but
  Apple's iPhone Month still *looks* like a dot grid in Compact mode when a list drawer is
  on [5].
- Overflow conventions: Apple truncates at the current zoom; Cloud Calendars and Google
  show an explicit **"+N"** count once the cell fills [5]; BusyCal is configurable [7].
- Multi-day events are continuous banners in all four, but planetc has none.
- Practical advice from the comparison: Month is a **radar** — spot busy weeks and empty
  days; never declare a day free from a cell because "+2/+4" hides events; **front-load
  titles** to 7–10 characters; use high-contrast colours for categories [5].
- Google's Material 3 Expressive pass (Aug 2025) put day cells in rounded containers with
  a solid primary-tone ground ("chocolate bar"), heavier to browse [8]; Notion Calendar
  uses **1 px borders at 9 % opacity** so lines organise rather than decorate, and soft
  colour fills with darker text [6].
- Timepage and BusyCal Year view add a **heatmap** shade by busyness/count and status
  marks for completed/in-progress/overdue [7][23][24] — the closest existing pattern to
  "completion evidence on a calendar".

**Takeaway for planetc:** the month cell already has an established geometry in this
repo — `6J`'s month panel: **7 columns × 6 rows, square day cells, weekday initials
(C-104), today ringed in its cell** (`chrome.calendar.width` 352, height 328, weekday row
40) [layout/tokens]. That panel is the natural parent of the Calendar's month view. What
the cell carries is the design question:
- **lowest density:** one dot/bar per scheduled occurrence, colour = the planet's swatch;
- **evidence mark:** the hit state says *when* the dub was thrown (D-78), which needs more
  than a dot — a small date or a tick-plus-date inside the cell;
- **overflow:** when more than one plan falls on a day (up to 25), the "+N" convention is
  the market answer [5]; `6J`'s square cells have the height for two marks and a count.

### 2.3 Day view with hours

- **Time-grid mechanics** (FullCalendar, DayPilot): a vertical time axis; slot height and
  snap interval are linked (DayPilot: snap interval follows cell duration); there is a
  **now indicator**, an **all-day row**, configurable first/last hour and initial scroll
  position [15][21].
- **Outlook** defaults to 30-minute slots, user-selectable 5–60 [19]. **Notion Calendar**
  uses 15-minute snapping and a monospaced time gutter for vertical alignment [6].
- **Amie/Rise** drag tasks into time slots, with a red current-time line [9][10][20].
- Apple's Day view has a multi-day option and shows event details; reaching a full list
  from Day is one tap [3].

**Takeaway for planetc:** the day view is a **single-day timeline** — no multi-day
columns (402 pt width cannot hold two), no drag-to-create (plans exist only via the sheet,
D-205), no external events. It shows the day's **scheduled occurrences** placed at their
scheduled time, a **now line** on today, and the **evidence** (hit mark / thrown time) on
each occurrence. What a day view shows when the day is empty, or when the hour is a DST
gap/repeat (Q-20), is a state to draw, not a thing to discover at build.

### 2.4 Completion and streak marks

- Streak components (e.g. Trophy Streak Calendar, shadcn/Tailwind) offer week / month /
  year-grid layouts, freeze markers, a Monday-start option, and a day-click callback [16].
- BusyCal's Year view carries task status indicators (completed/in-progress/overdue) and
  a heatmap by event count [7].
- **Colour alone is not enough** — Thunderbird's calendar redesign names the tension
  directly: stronger per-event colour coding is wanted but must not be the only carrier
  of meaning [12]; WCAG AA 4.5:1 applies in dark mode too [14].

**Takeaway for planetc:** the mark for a hit occurrence should pair the **planet's
colour** with a **shape/word** (a tick or the thrown date). A miss (streak penalty) is
the third state; it must be distinguishable from "scheduled, not yet thrown" without
relying on hue alone.

### 2.5 Dark-mode and typographic practice

- Dark surfaces are a **luminance ladder** (base → raised → secondary → overlay, +5–8 %
  each), not shadows; text off-white (#E0E0E0–#F0F0F0), never pure white; accent colours
  need dark-mode variants preserving perceptual weight [14].
- Notion Calendar's numbers: 1 px borders at 9 % opacity, tabular/monospaced numerals in
  the time gutter, primary text at ~90 % (not pure black/white), secondary 54 %,
  tertiary 35 %, small 4–6 px radii, one type family [6].
- Apple's iOS 27 updates: icons and headings to organise event parameters, add/search at
  the bottom for one-handed use, Today shows the date [1][2].

**Takeaway for planetc:** the app already has this language — pure `#000000` base (D-309),
one family, 17/22/28/64 pt, near-black panels with 0.5 pt hairlines and 20 pt radius,
off-white inks (`#A0A0A8` label / `#C9C9D2` ink / `#70707A` muted). The calendar should
inherit those rather than importing a new palette; marks take the ten swatch/planet
colours; the hour gutter takes tabular numerals.

### 2.6 Navigation and week conventions

- Week start: ISO 8601 is Monday; iOS and Google let the device choose, but **plancetc pins
  Monday (Q-19)** — no conflict to resolve, but it should be stated in the screen's header
  row (C-104 initials begin with M) [17].
- Week numbers are an optional, buried setting everywhere (default off in Apple and
  Outlook; absent on Google mobile) [18] — **recommend none** (the app has no week-based
  concept; only streak milestones).
- "Today" must be one tap and show the real date [2][7]; swiping changes period [7];
  double-tapping the Calendar tab returns to today is the BusyCal convention [7].

---

## 3. The plan for planetc's Calendar

### 3.0 The one design this is based on: **Apple Calendar**, with two borrowings

- **Primary — Apple Calendar (iOS 18–27).** Same platform (iOS-only SwiftUI app), same
  user expectations (month grid → tap a day → a day view; a Today control that always
  shows the real date; chevrons either side of the month; a bottom-placed add button);
  the least chrome of the big calendars, which matches the app's black, type-led
  language. Its Month view's compact bar/dot vocabulary is already close to what a plan
  mark needs.
- **Borrowed from Notion Calendar** — the *surface* discipline only: 1 px structural
  borders at low opacity, tabular numerals in the time gutter, one family, small radii,
  no shadows or gradients for hierarchy. Not its keyboard-first interaction model (this
  is a thumb-first iPhone app).
- **Borrowed from streak grids (Trophy / BusyCal status marks)** — the *evidence* grammar:
  a completion mark that can say hit / missed / pending without colour alone.

Google Calendar's Material containers are heavier than this app's tone; Timepage's
heatmap encodes an abstract busyness this app does not have (a crowded day is named,
coloured plans); Fantastical is an event-manager's surface. None of them is the parent.

### 3.0b Drag to create and drag to move (founder, 15 Dec)

- **Drag inside the day timeline to create.** Press in empty timeline space, drag
  vertically: a ghost time indicator follows the thumb (snapped, 15 min) with its time
  read out; releasing opens **the planet create screen (`6A`) with that date and time
  already filled in** (`Time?` set, due date set). Cancelling returns to the day unchanged.
- **A plan has a time, not a duration** — the model holds one scheduled time per
  occurrence (`one time`, default `11:59 pm`). So a create-drag picks a **point**, not a
  range: the ghost is a line with a time label, never a resizable block. Do not import
  the event-block model.
- **Drag-create sets start and duration** (founder, 15 Dec): dragging defines a range,
  release = start + duration, snapped; release opens `6A` with the date, time and
  duration already filled in.
- **Drag an occurrence to move it; drag its edge to resize its duration.** After any
  drag — move or resize — **a prompt asks whether to apply it to just that event or to
  all events in that planet**; a one-shot has one event, a repeating planet's occurrences
  can move/resize individually or together. **Only future scheduled occurrences move** —
  a hit occurrence is logged evidence and stays; moving edits the plan's schedule, never
  the log.
- **No time or duration on the Plans page** (`14A`/`14B`) — that stays title, description,
  charge and gate marks.

Three surfaces, all in the existing language: **`15A` month view**, **`15B` day view**,
and the two or three states each needs as variants. The plan is deliberately small — the
calendar is a *record of scheduled intentions with evidence*, not an event manager.

### 3.1 What the month (`15A`) is made of

Use `6J`'s month panel as the parent geometry (7 columns × 6 rows, square cells, weekday
initials C-104, today ring). In the Calendar tab it fills the screen under the tab
header, above the tab bar:

- **Header** — month + year, top centre (or left, consistent with Plans' header choice);
  chevrons either side as on `6J`; a **Today** control (real date) at one edge; `new
  plan` capsule bottom left (PLAN §5).
- **Weekday row** — `M T W T F S S` from C-104, rotated to Monday start (Q-19).
- **Day cells** — the date numeral; **marks** for that day's scheduled plan occurrences:
  a mark carries the planet's colour and a state — **scheduled** (not yet thrown),
  **hit** (evidence: the day it was actually thrown, D-78), and **missed** (streak
  penalty, D-64/streak rules). `6J`'s cells are 41 × 41; a 7–10 pt mark with a small
  digit fits one per cell; more than one → mark + **`+N`** overflow count [5].
- **Empty month** — a clean grid with the today ring and no marks is the first-launch
  state; no empty-state illustration is needed (the Plans tab already holds the empty
  case).
- **Tap a day** → its day view (`15B`). No separate list drawer (Plans is the list).

### 3.2 What the day (`15B`) is made of

- **Header**: the date (e.g. `Dec 8` — D-53 format `Dec 8`), chevrons or swipe to move
  day, back to month, Today.
- **Timeline**: a vertical 24-hour axis (or a working-hours window — an open question),
  hour labels in **tabular numerals** in a left gutter, 0.5 pt hairlines on the hour; a
  **now line** on today [15][21].
- **Scheduled occurrences** placed at their scheduled time (each is the planet's disc /
  colour with its title), with the **evidence mark** attached: hit with the thrown time if
  hit, otherwise its state.
- **The top slot** — an all-day / unscheduled row? Dated plans always have a time
  (`one time` + `11:59 pm` default, or a due date); **undated planets never appear**
  (D-75) — so no all-day row is needed unless an occurrence has a date but no time; that
  is the `6H` state, and it is a question for the founder.
- **Empty day**: the grid alone.
- **DST days** (Q-20): the skipped hour is absent; the repeated hour is shown once per
  the matching policy.

### 3.3 States to draw (`INVENTORY.md` additions)

| Surface | State |
|---|---|
| Month | empty month · one mark · several marks in a cell + `+N` · today ring · hit vs scheduled vs missed · a day with 25 occurrences (cap) |
| Day | empty day · one scheduled occurrence · hit on the due day · **hit on another day** (mark states when, D-78) · missed · today with now line · DST skipped/repeated hour |
| Both | month with no today (other month) · first launch (zero planets) · day before/after midnight boundary (D-50) |

### 3.4 Values that need the founder (open at design time)

1. **The mark's shape** in a month cell — dot, bar, disc, tick-plus-date — and how a hit
   says *when* in 40 pt of cell (a tiny date, a tick, a doubled mark) (D-78).
2. **The overflow rule** — show `+N` after one mark, or after two.
3. **The missed state** — does a missed occurrence mark the cell at all (D-64 streak /
   broken-streak wording Q-04)?
4. **The day view's hour window** — full 00–23 or a scrolled working window; the slot
   granularity for placement (a scheduled time is to the minute; the grid line is hourly).
5. **How a mark links to the log** (D-75) — tap the mark, tap the occurrence, tap the day?
6. **A date with no time** — does it sit in a top strip on the day, or does every
   scheduled occurrence have a time because the sheet says `one time`?
7. **Week numbers** — recommend none; the app has no week concept.
8. **Header layout** — month header left (like `Plans`) or centred (like `6J`'s month
   panel), and where `new plan` sits relative to the Today control (PLAN says bottom left).

### 3.5 What not to import

- No multiple calendars, invitations, attendees, time zones, week numbers, or external
  sync — out of scope (D-11–D-17, own-calendar rule).
- No multi-day banners, no event durations or resizable blocks; drag creates/moves only
  through the sheet's own model (founder, 15 Dec — §3.0b).
- No heatmap of "busyness" — in this app a crowded day is scheduled *plans*, which are
  named and coloured individually, not an abstract load (Timepage's heatmap is for events
  the user did not make here).
- No pure-white text and no shadow hierarchy — keep the existing luminance steps [14][6].

---

## Sources

[1] 9to5Mac — Apple's Calendar app in iOS 27 has brand new design for key features (3 Sep 2026) — https://9to5mac.com/2026/09/03/apples-calendar-app-in-ios-27-has-brand-new-design-for-key-features
[2] 9to5Mac — iOS 27.3 gives Apple's Calendar app new design updates (16 Nov 2026) — https://9to5mac.com/2026/11/16/ios-27-3-gives-apples-calendar-app-new-design-updates
[3] Apple Support — Change how you view events on iPhone — https://support.apple.com/guide/iphone/change-how-you-view-events-iphfd1054569/ios
[4] Flexibits — Fantastical calendar views — https://flexibits.com/fantastical/help/calendar-views
[5] Cloud Calendars — Month view: event titles vs dots on iPhone calendars — https://www.cloud-calendars.com/compare/month-view-event-titles-vs-dots-iphone-calendars
[6] Blake Crosley — Notion Calendar design guide — https://blakecrosley.com/guides/design/notion-calendar
[7] BusyCal — Calendar views (docs, updated 9 Dec 2026) — https://www.busymac.com/docs/busycalios/70657-calendar-views
[8] 9to5Google — Google Calendar Material 3 Expressive redesign (7 Aug 2025) — https://9to5google.com/2025/08/07/google-calendar-material-3-expressive-redesign
[9] ScreensDesign — Amie: Todos + Calendar — https://screensdesign.com/showcase/amie-todos-calendar
[10] SaaSFrame — Rise calendar screen — https://www.saasframe.io/examples/rise-calendar
[11] Microsoft 365 Blog — Power and simplicity: new Outlook mobile design (5 Dec 2018) — https://www.microsoft.com/en-us/microsoft-365/blog/2018/12/05/power-and-simplicity-new-outlook-mobile-design-helps-you-get-things-done-faster
[12] Thunderbird Blog — Desktop Calendar: a design journey (10 Aug 2026) — https://blog.thunderbird.net/2026/08/desktop-calendar-a-design-journey
[13] UX Patterns — Calendar View — https://uxpatterns.dev/patterns/data-display/calendar
[14] Muzli — Dark-mode design systems: patterns, tokens and hierarchy (2026) — https://muz.li/blog/dark-mode-design-systems-a-complete-guide-to-patterns-tokens-and-hierarchy
[15] FullCalendar — TimeGrid view docs (7.1.5, 12 Nov 2026) — https://fullcalendar.io/docs/timegrid-view
[16] Trophy — Streak Calendar component — https://ui.trophy.so/docs/components/streak-calendar
[17] WeekYear — Week start conventions — https://weekyear.com/week-start-conventions
[18] WeekIsIt — Showing week numbers in Google Calendar, Outlook, iPhone, Android — https://weekisit.com/blog/show-week-numbers-in-google-calendar-outlook-iphone-android
[19] Ablebits — Outlook calendar views — https://www.ablebits.com/office-addins-blog/outlook-calendar-view
[20] Rise — Announcing Rise 2.0 (24 May 2024) — https://risecalendar.com/blog/announcing-rise-2.0
[21] DayPilot — Calendar snap-to-grid — https://doc.daypilot.org/calendar/snap-to-grid
[22] TechRadar — Timepage calendar app review (9 Feb 2022) — https://www.techradar.com/reviews/timepage-calendar-app
[23] ScreensDesign — Timepage Calendar Planner — https://screensdesign.com/showcase/timepage-calendar-planner
[24] Bonobo Labs — Timepage — https://bonobolabs.com/timepage
[25] ScreenCastsOnline — Timepage tip (21 Nov 2023) — https://www.screencastsonline.com/tutorials/productivity/tip-timepage
[26] HoraCal — Google Calendar views: Day, Week, Month, Schedule (5 Jun 2026) — https://horacal.app/blog/2026-06-05-google-calendar-views-day-week-month-schedule
[27] Google Workspace Updates — New look and feel and dark mode for Google Calendar (23 Oct 2024) — https://workspaceupdates.googleblog.com/2024/10/new-look-and-feel-and-dark-mode-google-calendar.html
[28] 9to5Google — Google Calendar Material You redesign and dark theme (23 Oct 2024) — https://9to5google.com/2024/10/23/google-calendar-material-you-redesign-dark-theme
