# Controls — the platform's own vocabulary for input

**Status: archive.** Not evidence, not a decision, not a plan. It **may** be consulted when a named control is
being designed — a date picker, a time row, a repeat selector, a toggle, a number field — and it may be quoted in
a decision's *Why* paragraph with a source. It **may not** justify adding scope, be cited as a verdict, or be
treated as a backlog (D-195). Where the evidence is thin it says so rather than filling the gap.

**Provenance.** Compiled 7 Dec 2026 from Apple's Human Interface Guidelines and SwiftUI/UIKit/Foundation
reference, one WWDC26 session summary, one practitioner comparison of the same app on iOS 17.5 and iOS 26.3, and
one working custom-calendar implementation. Every claim names its source. The three lowest-confidence areas are
flagged in §8 so they cannot be quoted as established.

**Why this file exists.** The next pass adds detail to the existing screens: a date, a time, a repeat choice, a
toggle, and a number. Those are exactly the controls Apple has already solved, in four styles each, with
accessibility and localisation built in. The cost of not knowing this material is inventing a worse control. The
cost of knowing it is one read.

---

## 1. Date

**What the platform gives.** `DatePicker` binds a `Date`; `displayedComponents` chooses `.date`,
`.hourAndMinute` or both, and the *order and format follow the user's locale*, not the app's choice [3][5].
Six styles exist: `automatic`, `compact`, `field`, `graphical` (an interactive calendar or clock),
`stepperField` and `wheel` [4]. On iOS the four that matter are:

| style | what it is | when HIG suggests it |
|---|---|---|
| `compact` | a button showing the current value in the accent colour; tapping opens a modal calendar + time editor where several edits can be made before dismissing | **when space is constrained** — Apple names this case explicitly [2] |
| `graphical` | an inline calendar, or a clock face for time | browsing days, or when the look of a clock is apt [2] |
| `wheel` | scrolling columns, keyboard entry also supported | compact fixed-width entry, familiar from Clock |
| `inline` | by date/time mode: wheels for time, an inline calendar for dates | inside a form row that is already the focus |

**Ranges.** `in:` takes a `ClosedRange`; a `.graphical` picker limited to one year is Apple's own example [3].
Two documented traps from UIKit's equivalent apply conceptually: a maximum earlier than the minimum makes **both
be ignored** (any date selectable), and a minute interval that does not divide 60 falls back to 1 [6]. Apple
recommends **less granularity in minutes** — 60 values by default, quarter-hours as the better example [2].

**What HIG says about pickers as a family.** Use a picker for *medium-to-long* lists; for a short list a pull-down
button is better because a picker adds visual weight; for a very long list a list or table is better because it
can carry an index [1][2]. **Values must be predictable and logically ordered** — before interaction most values
are hidden, so an ordered list is what lets someone move quickly [2]. **Avoid switching views to show a picker**:
it belongs in context, below or near the field it edits [2].

**Calendar grid, if we ever draw one.** A 7-column month is `LazyVGrid` over `GridItem(.flexible())` × 7; Apple
notes a lazy grid builds children on demand while `Grid` builds all of them and spaces and aligns better — so
`Grid` unless profiling says otherwise [13]. The date maths that gets this wrong most often: leading blanks are
`(firstOfMonthWeekday − calendar.firstWeekday + 7) % 7`, trailing blanks are
`(calendar.firstWeekday + 6 − lastWeekday + 7) % 7`, and the first-of-month comes from
`calendar.dateInterval(of: .month, for:)` [30]. Weekday symbols are locale-rotated:
`calendar.shortWeekdaySymbols` rotated by `calendar.firstWeekday − 1` [30], and `veryShortWeekdaySymbols` gives
`S M T W T F S` — with Apple's caveat that a `Calendar` has **no locale by default**, so it must be set to
`Locale.autoupdatingCurrent` before the symbols mean anything [32][31]. The working implementation gives each cell
a **40 pt minimum height**; the HIG's floor for a control is 44 × 44 pt (§5), so a drawn calendar cell should be
44, not 40 [30][20].

---

## 2. Time

**What the platform gives.** Time-of-day is `DatePicker(displayedComponents: [.hourAndMinute])` — no separate
control exists, and the **12/24-hour split comes from the locale**, not from any app setting: the same
`Date.FormatStyle` prints `7 PM` for `en_US`, `19` for `sv_SE`, `19` for `en_GB`, `19 h` for `fr_BE` [5][14].
Formatted display is `Date.FormatStyle` (`.hour(_:)`, `.minute(_:)`, `.timeZone`), which is also a
`ParseableFormatStyle` — one type formats and parses the same pattern in the user's locale, with parsing
defaulting to midnight local time unless a zone is given [14][15].

**Day-boundary questions are answered by `Calendar` and `TimeZone`, never by string manipulation** [14]. DST is
handled by the configured calendar: month and day arithmetic goes through `calendar.date(byAdding:)` and
`calendar.dateInterval(of:)` [30]. No source in this corpus discusses the repeated or skipped hour explicitly —
it is a §8 gap, and it is already ours as **Q-20**.

**Our own open rule, and it lands here.** D-69's *time with no date* is **Q-18**, whose recommendation is that the
time clears with the date. A time row built out of `DatePicker` cannot express "no time" on its own — `Date` is
always an instant — so the cleared state needs its own representation (an optional, or a flag) before the control
is chosen. That is a design question this file can inform but not answer.

---

**The component that would render it, confirmed** (`API.md` §7): `DatePickerComponents` has exactly three members —
`date`, `hourAndMinute`, `hourMinuteAndSecond` — and **no `.dateAndTime`**; the default is `[.hourAndMinute, .date]`,
so a time-only field must say `displayedComponents: .hourAndMinute` explicitly or it shows a date too. Six styles
exist (`automatic`, `compact`, `field`, `graphical`, `stepperField`, `wheel`); Apple steers `.field` toward
`.stepperField` *"unless your app requires hiding the stepper"*. The HIG's four iOS styles are **Compact** (*"a
button that displays editable date and time content in a modal view"*), **Inline**, **Wheels**, **Automatic**, and
its rule for our case is direct: **compact is the style when space is constrained**, and inside it *"people can make
multiple edits… before tapping outside the view to confirm"*. **A minute interval must divide evenly into 60** —
Apple's own example is quarter-hours. And the countdown mode is unavailable in inline and compact.

**The DST rule, now documented** (`API.md` §7): a skipped 2:37 am resolves to **3:00 am** under `.nextTime` (the
default), to **3:37 am** under `.nextTimePreservingSmallerComponents`, to **1:37 am** under
`.previousTimePreservingSmallerComponents`; a repeated fall-back hour is settled by `.first` (default) or `.last`.
But `Calendar.current.date(from:)` takes **no policy parameters at all**, so it cannot express either choice — a
stored wall-clock time that must survive a DST boundary has to go through `nextDate`/`dates(byMatching:)`.

## 3. Number

**What the platform gives.** Three shapes, and the choice between them is the decision:

| shape | what it is | HIG |
|---|---|---|
| `Stepper` | two-segment increment/decrement, **shows no value of its own** — it must sit beside a field that does | pair it with a text field when **large changes are likely**; steppers alone suit a few taps [23] |
| `TextField` + `format:` | binds a non-string through a `FormatStyle`; updates on commit (Return) rather than per keystroke | the same initialiser family that gives a formatted number or date field [1] |
| `TextField` + `.keyboardType` | a text field with a specialised keyboard | Apple's own example is `.emailAddress`; the numeric cases live on `UIKeyboardType` [11] |

`Stepper(value:in:step:)` covers "step by 5 within 1…50" in one initialiser [16]. `TextField(value:format:)` is
the documented way to bind a number rather than a string, and a prompt (`Text("Required")`) is the documented way
to say what is wanted before anything is typed [1]. **Dismissing the keyboard is `FocusState`** — setting the
bound value to `nil` removes focus from every field bound to it, which is the documented keyboard-dismissal
mechanism [12].

**Why an app sometimes builds its own keypad anyway** — and this is squarely our case. A system number keyboard is
locale-dependent, gives no control over digit count, no in-app confirm, and cannot guarantee "no empty value".
The parked keypad of **D-62/D-63** was exactly such a control: digits only, 1–999, no zero, no empty submit. That
design is **out of the picture** until the score's origin is decided (D-198), but the *reason* an app reaches for
a custom keypad is documented here so the next one is a decision rather than a reflex: it is chosen when the app
must guarantee the shape of the value, not when it merely wants a number.

---

## 4. Option select

Five styles, and picking between them is most of the design work [7][17]:

| style | shape | right for |
|---|---|---|
| `menu` | a button that drops a menu; nests as a submenu | a short list, where a picker would carry too much visual weight [2] |
| `segmented` | 2–5 mutually exclusive options, all visible, applied immediately | a fast switch between views of the same thing; **not** navigation, not a long list [33] |
| `inline` | every option laid out in place | a form row that is itself the choice, e.g. two or three options |
| `navigationLink` | pushes a list to choose from | the long-list case, with room for grouping and an index [2] |
| `wheel` | scrolling columns | the familiar Clock idiom, and large sets in a small space |

A `Picker` inside a `List` on iOS renders as **a row: label, selected value, chevron** — tapping the row opens
the choice [17]. That row is the default and needs no code; anything else is a deliberate departure.

Segmented-control detail worth having: **2–5 segments** (six if icon-only), labels of one or two words in sentence
case, **always pre-select one**, equal widths sized to the longest label, press feedback within ~100–150 ms, and
the selected state carried by fill **and** weight **and** contrast — not colour alone [33]. In iOS 26 the selected
segment's shape became rounder and the thin separators disappeared, automatically [18].

---

## 5. Toggle

`Toggle` with `.switch` (a label leading, a switch trailing) or `.button` (the label is the button). HIG is
specific about the difference and it is easy to get wrong [24]:

- **On iOS the switch belongs in a list row and nowhere else** — the row's content is the label, so a switch needs
  none of its own. Outside a list, use a **button that behaves like a toggle** (a filled state change), which is
  what the Phone app's filter does.
- **The default green is fine**; an accent tint is acceptable only if it keeps enough contrast against the off
  state.
- **State must not be carried by colour alone** — fill, shape or an inner mark must change too.
- Avoid a label on a toggle *button*; the icon plus the state change is the label.
- A hierarchy is checkboxes (macOS) or a mini switch per row, not a stack of full-width switches.

**Our own toggle is already decided in outline**: D-32/D-82 make the streak control "only available when repeat
is daily". That is a **dependent** control: it must be disabled (and say why) when the condition fails, which is
the one toggle behaviour HIG does not illustrate and every app gets wrong. It is the first thing to design when
S8's form is built.

---

## 6. Cross-cutting rules that bind all five

**Size.** The minimum control on iOS is **44 × 44 pt** (HIG's floor is 28 for a control, 44 for a *touch target*)
[20]. Apple's spacing guidance: about **12 pt** of padding around elements that have a bezel, **24 pt** around
bezel-less elements, so a miss is not a wrong tap [20].

**Type.** Dynamic Type must survive; text should be enlargeable by at least 200% [20]. The app's own scale is
fixed at five steps (D-117), so this is a known tension and it is already named in the plan rather than solved.

**Contrast.** WCAG AA as HIG's guidance: 4.5:1 up to 17 pt, 3:1 at 18 pt and above, 3:1 for bold at any size [20].
System-defined colours carry accessible variants automatically [20].

**Colour is never the only carrier.** Every control's state must also change shape, weight or a mark [20][24].

**Motion.** With **Reduce Motion** on, automatic and repetitive animations should be dropped — Apple's own recipe
is `.rotationEffect(reduceMotion ? .zero : .degrees(360))` with `.animation(reduceMotion ? nil : …, value:)`, and
preferring `.opacity` over `.scaleEffect`/`.offset` for transitions [25][26]. Read through
`@Environment(\.accessibilityReduceMotion)` [26].

**Transparency.** With **Reduce Transparency** on, glass becomes more opaque and its lensing is reduced with no
code — and Apple explicitly recommends *not* overriding these adaptations by hand [19].

**Haptics.** HIG's rule is that haptics **complement** other feedback, are used consistently, and are not
overused; the system already plays haptics for switches, sliders and pickers on supported iPhones [21]. The
vocabulary: **selection** for values changing; **impact** (light/medium/heavy/soft/rigid) as a physical metaphor;
**notification** (success/warning/error) for the outcome of a task [21]. In SwiftUI the same vocabulary is
`SensoryFeedback`: `.selection`, `.impact(weight:flexibility:)`, `.success`, `.warning`, `.error`, plus
`.increase`/`.decrease` for thresholds, `.alignment` for dragging, `.start`/`.stop` [22]. `UISelectionFeedbackGenerator`
is the UIKit equivalent for discrete value changes [29].

**Accessibility of each control is built in.** A `DatePicker`'s every wheel component is its own accessibility
element with the *adjustable* trait, and VoiceOver reads its value and a hint — Apple's own example is the Clock's
Add Alarm screen [6]. This is the strongest argument for using system controls: they arrive already spoken.

---

## 7. What changed in iOS 26 and 27

From the same app rebuilt against the iOS 26 SDK and run on 17.5 versus 26.3 [18], and from WWDC26's SwiftUI
session [26a]:

- **buttons** with `.bordered` / `.borderedProminent` became **capsule-shaped**; nothing in the code said so;
- **toggle thumbs** became **wider ovals**;
- **segmented selections** became **rounder**, separators gone;
- **stepped sliders** gained **visible tick marks**;
- **toolbar items** gained **glass backgrounds**; the **tab bar floats** as a capsule
  (`.tabBarMinimizeBehavior(.onScrollDown)` to collapse it on scroll);
- **partial-height sheets** became **inset with rounded corners**, and go opaque at full height — a custom
  `presentationBackground` suppresses that;
- Liquid Glass applies to the **navigation layer only** — toolbars, tab bars, floating controls, sheets, menus —
  and **not** to list rows, form fields, cards or content backgrounds [19]. With Reduce Transparency it flattens
  automatically [19];
- `glassEffect(_:in:)`, `.tint()` and `.interactive()` are the API; `GlassEffectContainer` is required when
  several glass elements are near each other, because **glass cannot sample glass** [19].

**The practical rule for us**: a system control gets the 2026 look for free, and a hand-drawn control does not. That
is a cost to weigh every time we replace a system control with our own.

---

## 8. Gaps — what is still open after four passes

1. ~~The numeric keyboard cases~~ **CLOSED** — all twelve `UIKeyboardType` cases are documented with Apple's own
   descriptions (plus a `static var alphabet`), `UITextContentType.dateTime` is the right hint for a time field, and
   **every SwiftUI modifier around them is now confirmed** (`API.md` §4) — including that
   `textInputAutocapitalization` **defaults to `.sentences`** and `autocorrectionDisabled` **defaults to `true`**.
2. ~~`.insetGrouped`, `listRow*`, `submitLabel`, `scrollDismissesKeyboard`, `presentationDetents`~~ **CLOSED.**
3. **`.numberPad`'s return key** — no Apple source states whether it has one, or what it does. The only documented
   rule is general: a `TextField` fires `onSubmit` *"when the user hits the hardware or software return key"*, with
   **no exception for keyboard types**. On a numeric keypad our own commit affordance is therefore not a nicety.
4. **`.next` does not advance focus.** Nothing in `submitLabel`, `onSubmit` or `focused` documents it, and Apple's own
   login form moves focus by **assigning the `FocusState` binding**. D-198's "straight to keypad after shutter" has to
   be implemented, not inherited from a label.
5. **Apple's own time-picking conventions** — Clock's alarm wheel, Reminders' chips, Calendar's start/end rows — and
   **whether a compact time field expands into a wheel** are unconfirmed. The *component* rules in §2 are documented;
   the conventions in Apple's apps are not.
6. The **custom keypad trade-off** in §3 is reasoned from documented APIs, not quoted from Apple. Apple does not say
   "build a keypad"; it says what the system keyboards are.

## 9. Sources

1. HIG — Pickers · 2. HIG — Pickers (`.md`) · 3. SwiftUI `DatePicker` · 4. `DatePickerStyle` ·
5. `DatePickerComponents` · 6. UIKit `UIDatePicker` · 7. `PickerStyle` · 8. `ToggleStyle` · 9–10. `DatePicker` (md) ·
11. `keyboardType(_:)` · 12. `FocusState` (+ failed `presentationDetents` fetch) · 13. `LazyVGrid` ·
14. Foundation `Date.FormatStyle` · 15–16. `Stepper` / `Picker` · 17. `Picker` (md) · 18. Sarunw, *SwiftUI native
controls on iOS 17.5 vs 26.3* · 19. SwiftCrafted, *Mastering Liquid Glass* · 20. HIG — Accessibility ·
21. HIG — Playing haptics · 22. SwiftUI `SensoryFeedback` · 23. HIG — Steppers · 24. HIG — Toggles ·
25–26. Reduce Motion in SwiftUI (createwithswift, tanaschita) · 26a. WWDC26 session 269, *What's new in SwiftUI* ·
27. HIG — Color · 28. SwiftUI `TextField` · 29. `UISelectionFeedbackGenerator` · 30. SwiftUISnippets, *a custom
calendar month view* · 31–32. `Calendar.veryShortStandaloneWeekdaySymbols` / `veryShortWeekdaySymbols` ·
33. Eleken, *segmented control UI* · 34. HIG — `Form` / `List` / `LabeledContent` / `ScrollTargetBehavior`.

Low-confidence, flagged: haptics-per-situation conventions (practitioner inference, §6), the custom-keypad
rationale (§3), and the segmented-control numbers from a design-agency article rather than Apple (§4).
