# Elements — buttons, navigation, lists, alerts, motion

**Status: archive.** Not evidence, not a decision, not a plan. Consultable for a named element, quotable in a
decision's *Why* with a source, never a reason to add scope (D-195). Companions: `CONTROLS.md` (date, time,
number, option, toggle) and `SURFACES.md` (materials, colour, type, layout, presentation, privacy).

**Provenance.** Compiled 7 Dec 2026 from Apple's HIG `.md` pages, SwiftUI/UIKit reference, and three practitioner
write-ups on the 2026 animation API. Confidence is flagged per section and the gaps are named in §9.

---

## 1. Buttons

**The three attributes.** Style (size, colour, shape), content (symbol, label, or both), and **role** — which is a
system-defined semantic that changes appearance [1].

**The measurement that matters.** A button needs a **hit region of at least 44 × 44 pt** (60 × 60 on visionOS), and
space around it so it is distinguishable from what surrounds it. **A custom button must have a press state** —
without one it reads as unresponsive [1].

**One prominent button per view, at most two.** HIG is explicit that more than that increases cognitive load, and
that **style, not size**, distinguishes the preferred choice: two same-size buttons read as a coherent set, two
different-size ones read as inconsistent [1].

**Roles** [2][6]: `cancel`, `destructive`, `close`, `confirm`. A destructive button carrying the *primary* role is
specifically forbidden — people press primary buttons without reading them. In a custom `ButtonStyle`, the
configuration exposes `role: ButtonRole?` so a style can colour a destructive button red and embolden a cancel
button [6].

**Styles, iOS** [13]: `.automatic`, `.plain` (no decoration at rest, but still shows pressed/focused/disabled),
`.borderless`, `.bordered`, `.borderedProminent`, `.link`, and the 2026 pair `.glass` / `.glassProminent`.
`PrimitiveButtonStyle` is the escape hatch when the standard **interaction** (not just appearance) must change.

**A trap worth writing down**: `.buttonStyle(.plain)` removes the decoration *and* the platform's pressed
feedback, so a `plain` button on a bare background can feel dead unless it draws its own press state.

**The 2026 delta**: `.bordered` and `.borderedProminent` became **capsule-shaped** with no code change, when built
against the iOS 26 SDK [18].

---

## 2. Menus

A menu is the space-efficient way to offer **commands**; a picker is for choosing a **value** (§4 of `CONTROLS.md`)
[8]. A *pull-down* button reveals a menu of options related to its own action; a *context menu* offers a small
number of frequently used actions for the current view or task [8].

**Labels.** A verb or verb phrase (`View`, `Close`, `Select`), title-style capitalised, articles dropped (`View
Settings`, not `View the Settings`), and **an ellipsis when the item needs more input before it can complete** [8].

**Order and grouping.** Familiar or important items first; logically related items grouped, with a separator
between groups, and related items stay together even when one is less used. A long menu is split or moved into a
submenu — except user-generated lists (History, Bookmarks), where scrolling is fine [8].

**Icons** are used sparingly, for the most common actions and for things a word cannot say quickly; **a group is
all-icons or no-icons**, never mixed [8].

**Toggled items.** One item whose label changes (`Show Map` → `Hide Map`), or a checkmark to show which attribute
is in effect; both are better than two items per state [8].

**Layouts on iOS**: small (a row of four symbol-only items above the list), medium (three items, symbol over a short
label), large (a plain list — the default) [8].

**Availability.** An unavailable item is dimmed and inert, but **a menu whose items are all unavailable still
opens**, so people can read what it contains [8].

---

## 3. Navigation and chrome

**`NavigationStack`** shows a root and pushes detail; the stack manages its own state, or is given a `path:`
binding for programmatic navigation, deep links and state restoration. Multiple
`navigationDestination(for:)` modifiers handle multiple data types; a heterogeneous path uses `NavigationPath` [20].

**`NavigationSplitView`** is two or three columns; it **collapses into a stack** on iPhone/Slide Over, showing the
last useful column and drawing disclosure chevrons [10]. Column visibility is a `Binding<NavigationSplitViewVisibility>`;
widths are set per column with `navigationSplitViewColumnWidth(min:ideal:max:)` [10].

**Tab bars (2026)**: the bar became a **floating capsule** with content visible around it, and
`.tabBarMinimizeBehavior(.onScrollDown)` collapses it to the selected tab on scroll [18]. A **prominent tab role**
puts one tab on the bottom trailing edge [26a].

**Toolbars** gained `visibilityPriority(.high)` (keep an item when the bar runs out of room), `ToolbarOverflowMenu`
(items that belong in the overflow), `topBarPinnedTrailing`, and `toolbarMinimizeBehavior(.onScrollDown)` [26a].

**Search**: `.searchable(text:isPresented:placement:prompt:)` with a programmatic presentation binding, and
`searchScopes(_:activation:)` which adds a scope picker below the field, shown on text entry by default on iOS [15][18].

**The rule underneath all of this**: the navigation layer is where **Liquid Glass** lives; the content layer is
not ([`SURFACES.md`](SURFACES.md) §1) [19].

**A correction worth having**: `sidebarAdaptable` is **not** a sidebar that becomes a tab bar — it is a tab bar
that *can adapt into a sidebar on iPadOS*. On iOS it is a bottom tab bar, and on macOS/tvOS it is always a sidebar
(`API.md` §2).

---

## 4. Alerts and action sheets

**Use an alert sparingly** — it interrupts. Use it for critical information, or to confirm an action that destroys
data *and* is uncommon/undoable; do **not** alert about common undoable actions (deleting an email) and **never
alert at launch** [9].

**Anatomy**: title, optional message, **up to three buttons**; on iOS an alert can carry a text field [9].

**Copy rules** [9]: title describes the situation specifically (`Error` alone conveys nothing, and two lines is the
cap); message only if it adds value; button titles one or two words describing the **result** (`View All`, `Reply`,
`Ignore`), `Cancel` always cancels, `OK` only on purely informational alerts.

**Placement** [9]: the most likely button is trailing in a row or at the top of a stack; the default is on the
trailing/top; Cancel is leading or at the bottom. **Do not make a destructive button the default**, and if there is
a destructive choice, include a Cancel.

**An action sheet (`confirmationDialog` in SwiftUI) offers choices related to an action the person initiated**; an
alert tells them something about the situation. Never let an action sheet scroll, and keep it to **four buttons
including Cancel** [10].

---

## 5. Lists

`List` presents rows; `Section` groups them two-dimensionally; `children:` builds a hierarchy. Selection binds to a
single `Identifiable.ID` for one, or a `Set` of them for many — and **multiple selection by tap requires edit mode**
(`EditButton` or the `editMode` environment), except on Mac and iPad with a keyboard/pointer [24a].

`.refreshable { await … }` is the standard pull-to-refresh; the indicator stays for the duration of the await [24a].

`listStyle(_:)` changes the whole list's style; `Form` is the settings-shaped container and applies platform styling
to what it holds [24a][27].

**Now confirmed — see `API.md` §1 for the declarations.** `.insetGrouped` exists (`InsetGroupedListStyle`) and
Apple's only description is a continuous background wrapping the section; **none of its metrics are published**.
`listRowInsets`, `listRowSeparator(Tint)`, `listRowBackground`, `listSectionSeparator`, `listRowSpacing` and
`listSectionSpacing` all exist, and the section-spacing rule is precise: **half above, half below, and a section's
value overrides the list's**. `swipeActions` defaults to **trailing** with **full-swipe allowed**, and adding swipe
actions **stops SwiftUI synthesising Delete** — you own the delete. `swipeActionsContainer()` coordinates rows
outside a `List` and is a no-op inside one.

---

## 6. Sliders, gauges, progress

**`Slider`** binds a value in a range, with `step:` giving increments — and **the step is also what VoiceOver uses**
to adjust it. 2026 adds visible **tick marks** for a stepped slider automatically, and a `SliderTick` API for
labelled ticks [21][18].

**`Gauge`** shows a value against a finite capacity (a fuel gauge), styled with `gaugeStyle(_:)`, tinted with a
colour or gradient. **Labels the visual style does not show are still read by accessibility** — so they are worth
supplying [22].

**`ProgressView`**: determinate (`value:total:`) or indeterminate (`ProgressView()`); `.linear` and `.circular`
styles; `ProgressView(timerInterval:)` fills or empties as a clock runs [23].

**HIG on progress** [6]: prefer determinate (people can decide whether to wait), keep it **moving** (a stationary
indicator reads as a hang), **do not switch** a circular indicator to a bar mid-task, put it in a **consistent
place**, and let people cancel or pause where that is safe.

---

## 7. Gestures

Basic gestures — tap, swipe, drag, pinch-hold, double tap, zoom, rotate — are expected everywhere and **must behave
the way that platform's people expect**; a familiar gesture is never repurposed for an app-unique action, and an
app-unique gesture is never the only way to do a standard thing [11].

**Custom gestures** are for frequent, specialised tasks; they must be discoverable, distinct, easy to learn and
**never the sole path** to an important action. **A shortcut gesture supplements the standard control** — a back
swipe does not replace a Back button [11].

**When a gesture is unavailable, say so** — silence reads as a frozen app [11].

---

## 8. Motion and transitions

**HIG's framing** [12]: motion conveys status, feedback, enrichment. Add it **purposefully**; never make it the only
carrier of important information; match the physics of the gesture that caused it; keep feedback motion **brief and
precise**; avoid motion on frequently repeated interactions; and let people **cancel** motion rather than wait for
it.

**The API ladder** (practitioner, consistent across three write-ups) [17][18][19]:
`withAnimation` wraps a state change; `.animation(_:value:)` scopes to a value (the bare `.animation(_:)` is
deprecated); `PhaseAnimator` steps through phases; `KeyframeAnimator` gives each property its own timeline;
`matchedGeometryEffect(id:in:)` moves one view between two places; `matchedTransitionSource` +
`.navigationTransition(.zoom(sourceID:in:))` does the same across a `NavigationStack` push (iOS 18); and
`@Animatable` (iOS 26 SDK) synthesises `animatableData` for a custom shape.

**Springs, not curves.** The 2026 API is `duration` + `bounce`: `.smooth` (no bounce — layout, sheets),
`.snappy` (small bounce — selection, toggles), `.bouncy` (visible bounce — confirmations, badges). **A spring
retargets mid-flight and carries its velocity; a curve cannot** — which is why a spring feels right when a gesture
is interrupted [17].

**Transitions** need three things to work: the change inside an animated transaction, the view actually leaving the
hierarchy, and — for a *content* change rather than an insertion — `.id(value)` or a `contentTransition`
(`.numericText()` for digits, `.symbolEffect(.replace)` for symbols) [17].

**Reduce Motion** is not "no feedback": swap travel for a fade. Apple's own recipe is `.transition(reduceMotion ?
.opacity : .move(edge: .bottom).combined(with: .opacity))`. What to drop: travel across the screen, parallax, 3D
rotation, zoom, loops. What to keep: opacity, colour, small press scale [17].

**Performance**: animate **render** effects (`scaleEffect`, `offset`, `opacity`, `rotationEffect`), not layout;
scope the animation tightly; stable `ForEach` ids or a moved row becomes a removal plus an insertion [17].

---

## 9. Gaps — what is still open after four passes

1. ~~Lists~~ **CLOSED** (`API.md` §1) — but **the HIG Lists and Tables page is still a stub, four passes running**,
   so there is no HIG prose on row height, grouping or selection feedback.
2. ~~Navigation title display modes~~ **HALF-CLOSED**: all three cases are confirmed (`.automatic` *inherits from the
   previous item*), but **what each renders on iOS 26 is UNCONFIRMED**, and `navigationTitle(_:)`'s own signature
   returned 404.
3. ~~sidebarAdaptable, draggable/dropDestination, submitLabel~~ **CLOSED** (`API.md` §2). `SubmitLabel` has **nine**
   cases including `.route`, and **no per-case behaviour is documented** — in particular **`.next` does not advance
   focus**; Apple moves focus by assigning the `FocusState` binding (`API.md` §4).
4. ~~fullScreenCover, popover, interactiveDismissDisabled, presentationBackground~~ **CLOSED** (`API.md` §3) — and
   the two facts worth carrying: **a popover becomes a sheet on iPhone** and in compact height both sheets and
   popovers become **full-screen covers**; `interactiveDismissDisabled` has **no effect on programmatic dismissal**.
   `presentationPriority` and `presentationPreventsAppTermination` remain **UNCONFIRMED** (404).
5. The button guidance on **activity indicators inside buttons** (label changing from "Checkout" to "Checking
   out…") is quoted from HIG but has no SwiftUI confirmation here [1].
6. Practitioner sources, not Apple: the spring/transition API ladder in §8 [17][18][19].

## 10. Sources

[1] HIG Buttons · [2] `ButtonRole` · [3] `GlassButtonStyle` · [4] `GlassProminentButtonStyle` ·
[5] `PrimitiveButtonStyle.glass` · [6] `ButtonStyleConfiguration.role` · [7] SwiftUI Menus and commands ·
[8] HIG Menus · [9] HIG Alerts · [10] HIG Action sheets / `NavigationSplitView` · [11] HIG Gestures ·
[12] HIG Motion · [13] `PrimitiveButtonStyle` · [15] `searchable(text:isPresented:…)` · [17] SwiftPieces, SwiftUI
animations · [18] SwiftCrafted, animations complete guide · [19] SwiftUI animation skill reference ·
[20] `NavigationStack` · [21] `Slider` · [22] `Gauge` · [23] `ProgressView` · [24a] `List` ·
[26a] WWDC26 session 269 · [27] `Form` · Plus: Sarunw (native controls 17.5 vs 26.3).
