# API — the declarations, as documented

**Status: archive.** Not evidence, not a decision, not a plan (D-195). This is the *machine* half of the
platform research: the exact declarations, parameter defaults and documented gotchas that
`CONTROLS.md`, `ELEMENTS.md` and `SURFACES.md` refer to by name. Where a page could not be retrieved the entry
says **UNCONFIRMED** — those are absences, not guesses.

**Why this file exists.** Four research passes kept hitting the same wall: Apple's HTML documentation is
JavaScript-gated, and the `.md` endpoints serve real text. This collects what the `.md` endpoints actually said,
so no session has to re-derive it — and so a signature is quoted rather than remembered. §10 lists the fourteen
things four passes could **not** confirm; they are absences, not oversights.

---

## 1. Lists and rows

| Symbol | Declaration / default | Notes |
|---|---|---|
| `ListStyle` | protocol; cases `automatic`, `bordered`, `carousel`, `elliptical`, `grouped`, `inset`, **`insetGrouped`** (type `InsetGroupedListStyle`), `plain` | **No per-case availability** is published on the page — the version each arrived in is UNCONFIRMED |
| `.insetGrouped` | — | Apple's only description: *"a continuous background color that extends from the section header, around both sides of list items in the section, and down to the section footer"*. **Corner radius, section spacing, insets and background are not published** |
| `listSectionSpacing(_:)` | `CGFloat` | **Half above, half below each section**; a section's own value overrides the list's. Apple's example: 10 and 100 adjacent ⇒ **10** then **55** pts |
| `listRowSpacing(_:)` | `CGFloat?` — `nil` = default | vertical gap between rows |
| `listRowInsets(_:)` | `EdgeInsets?` | "change the default padding of the content of list items". **On iOS 18 and earlier row content can grow into the insets** |
| `listRowSeparator(_:edges:)` | `Visibility`, `edges: VerticalEdge.Set = .all` | *"a preference… the list style is the final arbiter"*; the style may already hide the top edge |
| `listRowSeparatorTint(_:edges:)` | `Color?`, `= .all` | iOS 15.0+ / macOS 13.0+ (the one full availability block found) |
| `listRowBackground(_:)` | `<V: View>?` | iOS 13.0+ / watchOS 6.0+ |
| `listSectionSeparator(_:edges:)` | `Visibility`, `= .all` | section-level |
| `swipeActions(edge:allowsFullSwipe:content:)` | **`edge: .trailing`**, **`allowsFullSwipe: true`** | Actions appear in list order from the originating edge; labels/images get the **`fill` symbol variant** automatically; a `ButtonRole` styles the button (destructive = red) and `.tint()` overrides. **Adding swipe actions stops SwiftUI synthesising Delete** — you own it |
| `swipeActionsContainer()` | — | coordinates dismissal/exclusion across rows in a `ScrollView`/`LazyVStack`; **a no-op on `List`**, which already does it |
| `EditMode` | `.active`, `.inactive`, `.transient`; `isEditing` | edit mode read from the environment as an optional binding; `EditButton` toggles it |
| `reorderable()` | on `DynamicViewContent` | pairs with `reorderContainer(for:in:isEnabled:move:)`, whose full signature and the `difference` type are **UNCONFIRMED** |

## 2. Navigation, titles, search

| Symbol | Declaration / default | Notes |
|---|---|---|
| `navigationBarTitleDisplayMode(_:)` | `NavigationBarItem.TitleDisplayMode` | cases: `.automatic` (*inherit from the previous item*), `.inline`, `.large`. **What each renders on iOS 26 is UNCONFIRMED** |
| `navigationTitle(_:)` | — | page returned JS-only; **signature UNCONFIRMED** |
| `searchable(text:placement:prompt:)` | `placement = .automatic` | |
| `SearchFieldPlacement` | `.automatic`, `.navigationBarDrawer`, `.navigationBarDrawer(displayMode:)`, `.sidebar`, `.toolbar`, `.toolbarPrincipal` | Apple warns it *may not be able to fulfill* the request. The drawer's `.always`/`.automatic` cases are **UNCONFIRMED** |
| `sidebarAdaptable` | `TabViewStyle` | **iPadOS**: top tab bar that can adapt into a sidebar · **iOS**: bottom tab bar · **macOS/tvOS**: always sidebar · **visionOS**: ornament + sidebar. The adaptation *mechanics* are UNCONFIRMED |
| `draggable(_:)` | `<Item: Transferable & Identifiable>` | preserves the item's **id** in the drag session for `draggedItemIDs(for:)`; a rendering of the view becomes the preview |
| `dropDestination(for:action:isTargeted:)` | `action: ([T], CGPoint) -> Bool` | return `true` for success; `isTargeted` reports in/out; payloads are data, file URLs or file promises |
| `SubmitLabel` | **nine** cases: `continue`, `done`, `go`, `join`, `next`, **`return`**, **`route`**, `search`, `send` | Only the *label text* is documented. **No per-case keyboard behaviour is published** — not `.next` advancing focus, not `.done` dismissing |
| `SubmitTriggers` | `.search`, `.text` | which behaviours fire `onSubmit(of:_:)` |

## 3. Presentation

| Symbol | Declaration / default | Notes |
|---|---|---|
| `sheet(isPresented:onDismiss:content:)` | `onDismiss: (() -> Void)? = nil` | **In a vertically compact environment the sheet becomes a full-screen cover**; override with `presentationCompactAdaptation(_:)`. Passing `.none` for a sheet has no effect |
| `sheet(item:onDismiss:content:)` | `<Item: Identifiable>` | if `item` changes, the sheet is **dismissed and replaced** |
| `fullScreenCover(isPresented:item:…)` | as sheets, both variants | "covers as much of the screen as possible" |
| `popover(isPresented:attachmentAnchor:arrowEdge:content:)` | `attachmentAnchor = .rect(.bounds)`, `arrowEdge: Edge? = nil` | **On iPhone a popover adapts into a sheet.** In vertically compact environments it becomes a **full-screen cover**. The arrow edge was ignored before **iOS 18.1** |
| `presentationDetents(_:)` | `Set<PresentationDetent>` | default is **`.large` only**; more than one detent = drivable. `medium` is **inactive in compact height** |
| `presentationDetents(_:selection:)` | + `Binding<PresentationDetent>` | the binding must match one of the supplied detents |
| `presentationDragIndicator(_:)` | `Visibility` | for when it *"isn't apparent that a sheet can resize or when the sheet can't dismiss interactively"* |
| `presentationCornerRadius(_:)` | `CGFloat?` — `nil` = system | **not supported on watchOS, tvOS, macOS** |
| `presentationBackground(_:)` | `some ShapeStyle` | fills the whole presentation; lets views behind show through translucent styles. **macOS sheet backgrounds are always opaque** |
| `presentationContentInteraction(_:)` | `.automatic`, `.resizes`, `.scrolls` | **default**: swiping up on a scroll view in a resizable sheet *grows the sheet first*, and content scrolls only at the largest detent. `.scrolls` reverses that |
| `PresentationBackgroundInteraction` | `.automatic`, `.disabled`, `.enabled`, `.enabled(upThrough:)` | the *modifier's* declaration is UNCONFIRMED |
| `presentationSizing(_:)` | `.automatic`, `.fitted`, `.form`, `.page` (+ `.fitted(horizontal:vertical:)`, `.sticky(horizontal:vertical:)`) | `sticky` = **grows but does not shrink**. For a `NavigationSplitView` root the proposed width applies to the **detail column only** |
| `PresentationAdaptation` | `.automatic`, `.none`, `.fullScreenCover`, `.popover`, `.sheet` | via `presentationCompactAdaptation(_:)` |
| `interactiveDismissDisabled(_:)` | **`isDisabled: Bool = true`** | *"has no effect on programmatic dismissal"*; on macOS it makes a popover **nontransient** |
| `presentationPriority`, `presentationPreventsAppTermination`, `backgroundCustomization` | — | **UNCONFIRMED** (404 / not retrieved) |

**The 2026 sheet restyle is UNCONFIRMED.** D-242 recorded "inset corners, opaque at full height" as fact; the
third pass could not corroborate it from any Apple source. It stands only as a practitioner comparison of one app
on iOS 17.5 vs 26.3 ([Sarunw][s]).

## 4. Text entry — **all now confirmed**

| Symbol | Declaration / default |
|---|---|
| `keyboardType(_:)` | `nonisolated func keyboardType(_ type: UIKeyboardType) -> some View` |
| `textContentType(_:)` | `nonisolated func textContentType(_ textContentType: UITextContentType?) -> some View` |
| `textInputAutocapitalization(_:)` | `nonisolated func textInputAutocapitalization(_ autocapitalization: TextInputAutocapitalization?) -> some View` — **default is `.sentences`**; passing `nil` *"does not change the autocapitalization behavior"* |
| `autocorrectionDisabled(_:)` | `nonisolated func autocorrectionDisabled(_ disable: Bool = true) -> some View` — **default `true`** |
| `submitLabel(_:)` | `nonisolated func submitLabel(_ submitLabel: SubmitLabel) -> some View` |
| `onSubmit(of:_:)` | `nonisolated func onSubmit(of triggers: SubmitTriggers = .text, _ action: @escaping () -> Void) -> some View` — **`triggers` defaults to `.text`** |
| `submitScope(_:)` | stops a submit trigger propagating to higher `onSubmit` modifiers |
| `focused(_:)` | `nonisolated func focused(_ condition: FocusState.Binding) -> some View` |
| `focused(_:equals:)` | `nonisolated func focused(_ binding: FocusState.Binding, equals value: Value) -> some View where Value : Hashable` |
| `ignoresSafeArea(_:edges:)` | `nonisolated func ignoresSafeArea(_ regions: SafeAreaRegions = .all, edges: Edge.Set = .all) -> some View` — **both default `.all`** |
| `safeAreaInset(edge:alignment:spacing:content:)` | takes a **`VerticalEdge`**, `alignment: HorizontalAlignment = .center`, `spacing: CGFloat? = nil` |

**`UIKeyboardType`** — all twelve: `.default`, `.asciiCapable`, `.numbersAndPunctuation`, `.URL`, **`.numberPad`**
(*"a numeric keypad for PIN entry"*), `.phonePad`, `.namePhonePad`, `.emailAddress`, **`.decimalPad`** (*"numbers and
a decimal point"*), `.twitter`, `.webSearch`, **`.asciiCapableNumberPad`** (*"outputs only ASCII digits"*) — plus a
`static var alphabet` (*"a keyboard for alphabetic entry"*).

**`TextInputAutocapitalization`** — four cases: `.characters`, `.sentences`, `.words`, `.never`.

**`SubmitTriggers`** — `.search`, `.text`.

**`FocusState` is still UNCONFIRMED as a declaration** — that page returned only a cached advisory line. The
`focused(_:)` and `focused(_:equals:)` bodies above are confirmed, including that focus *"is automatically dismissed"*
when the binding is set to `false`/`nil`.

**The `.next` question is settled, and the answer is no.** Nothing in the `submitLabel`, `onSubmit` or `focused`
documentation states that any `SubmitLabel` case advances focus. Apple's own worked login form **assigns the
`FocusState` binding by hand** to move between fields. So `.submitLabel(.next)` changes the key's *label* and
nothing else unless we write the advance ourselves.

**`.numberPad` and the return key**: no Apple source states that a numeric keypad has no return key, or how one
behaves if it does — **UNCONFIRMED**. The only documented rule is the general one: a `TextField` or `SecureField`
fires `onSubmit` *"when the user hits the hardware or software return key"*, with no exception for keyboard types.

**Keyboard avoidance** is documented only as one sentence inside `ignoresSafeArea`: *"the SwiftUI layout system
sizes and positions views to avoid certain safe areas… such as the software keyboard."* The `SafeAreaRegions.keyboard`
member is **not enumerated on that page (UNCONFIRMED)**, and no page states in so many words that a focused field is
lifted above the keyboard, nor how `safeAreaInset(edge: .bottom)` composes with the keyboard's own contribution.
`keyboardShortcut(_:)` and Full Keyboard Access documentation are also **UNCONFIRMED**; `KeyboardShortcut` itself is
confirmed, including `static let cancelAction` (**Escape**, no modifiers) and `static let defaultAction` (**Return**,
no modifiers).

`scrollDismissesKeyboard(_:)` modes: `.automatic`, `.immediately`, `.interactively`, `.never`. **Documented
defaults**: a `TextEditor` is interactive; other scrollable content **always dismisses on scroll** when linked
against iOS 16+; `.never` opts out.

## 5. Typography mechanics

| Symbol | Declaration | Notes |
|---|---|---|
| `monospacedDigit()` | `nonisolated func monospacedDigit() -> Text` | *"fixed-width digits, while leaving other characters proportionally spaced"* — and the caveat that matters: **"If the base font of the text view doesn't support fixed-width digits, the font remains unchanged"** |
| `Font.Design` | `enum Design`: `.default`, `.monospaced`, `.rounded`, `.serif` | all four confirmed |
| `Font.Width` | `struct Width`: `.compressed`, `.condensed`, `.expanded`, `.standard`, `init(CGFloat)` | applied with `fontWidth(_:)`; `nil` removes the effect of a modifier higher in the hierarchy |

**No `Font.numerals` API and no tabular/lining-figures discussion is documented** — the only digit-width mechanism
Apple documents is `monospacedDigit()`. On `Text`, that is, not on `View`: it returns `Text`.

## 6. Media, pickers and permissions

**Capture** — `AVCaptureSession` configures capture and moves data from inputs to outputs; `startRunning()` is
**a blocking call** that Apple says must go on a serial queue; `beginConfiguration()`/`commitConfiguration()` make
changes atomic on a running session; `isMultitaskingCameraAccessSupported` and `hardwareCost` exist as written.
`AVCaptureVideoPreviewLayer` is *"a Core Animation layer that displays video from a camera device"*, set as a view's
**backing layer**. **The SwiftUI `UIViewRepresentable` pattern is not documented anywhere** — UNCONFIRMED; what is
documented is the UIKit `class var layerClass` override.

**Still capture** — `func capturePhoto(with settings: AVCapturePhotoSettings, delegate: any AVCapturePhotoCaptureDelegate)`.
The settings object is **copied**, so later changes have no effect, and it **may not be reused**: calling with a
`uniqueID` already used *throws*. The delegate **must** implement `photoOutput(_:didFinishProcessingPhoto:error:)`
or the call raises. Progress methods fire **exactly once**; result methods may fire many times or not at all.

**Authorisation** — `class func requestAccess(for mediaType: AVMediaType) async -> Bool` (and the completion
variant); media types are **video and audio only**. Default status is `.notDetermined`; **creating the first
`AVCaptureDeviceInput` prompts automatically**, and *"calling this method or attempting to start a capture session
without a usage description raises an exception."* Until granted, the system vends **black frames and silence**.
`AVAuthorizationStatus`: `.notDetermined`, `.restricted`, `.denied`, `.authorized`.

**Info.plist, literal strings** — `NSCameraUsageDescription`, `NSMicrophoneUsageDescription`,
`NSPhotoLibraryUsageDescription`, `NSPhotoLibraryAddUsageDescription`. The one distinction Apple draws:
**read/write access needs `…UsageDescription`; add-only access needs `…AddUsageDescription` instead**. Apple's longer
wording guidance, and any sample sentence text, is **UNCONFIRMED**.

**Pickers** — `DataScannerViewController`: `init(recognizedDataTypes:qualityLevel:recognizesMultipleItems:isHighFrameRateTrackingEnabled:isPinchToZoomEnabled:isGuidanceEnabled:isHighlightingEnabled:)`, checked with `isSupported`/`isAvailable`, started with `startScanning() throws`, plus `capturePhoto() async throws -> UIImage`; it needs a camera usage key and the system prompt. **The TrueDepth / A12-Neural-Engine requirements and any entitlement are UNCONFIRMED.**
`PHPickerViewController` is *"an alternative to the older picker class"* — no deprecation statement for
`UIImagePickerController` appears on its page, so **its deprecation status is UNCONFIRMED**. `PhotosPicker` is the
SwiftUI view; its `Transferable` conformance supports **PNG and JPEG only** — other types need a custom
`Transferable`. **Whether `PhotosPicker` needs any usage key is UNCONFIRMED.**

**`fileImporter(isPresented:allowedContentTypes:onCompletion:)`** — confirmed, including the rule that the URL is
**security-scoped**: call `startAccessingSecurityScopedResource()` and `stopAccessingSecurityScopedResource()`.
Cancelling sets `isPresented` false and **does not** call `onCompletion`.

**`ShareLink`** — confirmed; a preview is **not required** for URLs or unattributed strings, but supplying one
skips the network fetch. `UIActivityViewController`'s relationship to it, or deprecation, is **UNCONFIRMED**.

**Badges** — `func setBadgeCount(_ newBadgeCount: Int, withCompletionHandler: ((any Error)?) -> Void)? = nil` and
`func setBadgeCount(_ newBadgeCount: Int) async throws`; `applicationIconBadgeNumber` is still documented as get/set
with default `0` and set to `0` to hide — **no deprecation notice found**, so a claim that it was deprecated is
**UNCONFIRMED**.

## 7. Dates, times and daylight saving — **now answered**

`Calendar.MatchingPolicy`, four cases, with Apple's own sentences:

| case | what it does to a skipped 2:37 am |
|---|---|
| **`.nextTime`** | *"there may be no 2:37am. The result would then be **3:00am**, if that does exist"* |
| `.nextTimePreservingSmallerComponents` | no 2:37am ⇒ **3:37am** |
| `.previousTimePreservingSmallerComponents` | no 2:37am ⇒ **1:37am** |
| `.strict` | *"travels as far forward or backward as necessary looking for a match"*; ends the search if the request is impossible |

`Calendar.RepeatedTimePolicy` — **`.first`** and **`.last`**, for the hour that happens twice at fall-back.

`func nextDate(after:matching:matchingPolicy:repeatedTimePolicy:direction:) -> Date?` — `repeatedTimePolicy`
defaults to **`.first`**, `direction` to **`.forward`**; the `matchingPolicy` documentation says its default is
`.nextTime`. `dates(byMatching:startingAt:in:matchingPolicy:repeatedTimePolicy:direction:)` defaults to
`.nextTime` / `.first` explicitly in its declaration. Apple warns against looping `nextDate` — use `enumerateDates`.

**The gap that matters:** `date(from:)` takes **no policy parameters at all**, so *"ambiguity handling in
`date(from:)` is not configurable through that signature."* If a time must resolve predictably across a DST
boundary, it has to go through `nextDate`/`dates(byMatching:in:)`, not `Calendar.current.date(from:)`. Also
documented: **a backwards search still defines "first" from the forward point of view**, and result dates carry
integer seconds unless nanoseconds were specified.

`DateComponents` carries `isRepeatedDay` and `isValidDate` (`in:)`); **how the latter evaluates a skipped wall-clock
time is UNCONFIRMED.**

**SwiftUI `DatePicker`** — `DatePickerComponents` has exactly **three** members: `date`, `hourAndMinute`,
`hourMinuteAndSecond`. **There is no `.dateAndTime`** — the combination is the array `[.date, .hourAndMinute]`, and
the default is `[.hourAndMinute, .date]`. Six styles: `.automatic`, `.compact`, `.field`, `.graphical`,
`.stepperField`, `.wheel`; Apple says prefer **`.stepperField` over `.field`** *"unless your app requires hiding the
stepper"*. **Which style `.automatic` resolves to per platform is UNCONFIRMED.**

**HIG pickers** — four iOS styles (Compact, Inline, Wheels, Automatic) and four modes (Date, Time, Date and time,
Countdown timer). Three rules we can use directly: **compact is the style for constrained space** — a button showing
the value in the accent colour that opens a modal where *"people can make multiple edits… before tapping outside the
view to confirm"*; a **minute interval must divide evenly into 60** (*"quarter-hour intervals (0, 15, 30, and 45)"*);
and **the countdown-timer mode is unavailable in the inline and compact styles**.

**Apple's own app conventions** — the Clock alarm wheel, Reminders' chips, Calendar's start/end rows, the specific
behaviour of a compact time field expanding into a wheel — are **UNCONFIRMED**. The HIG prescribes compact *for
constrained space* and wheels as *"a set of scrolling wheels that also supports data entry through built-in or
external keyboards"*, and stops there.

## 8. Layout numbers — Apple publishes none

**This is the correction to make loudly.** The HIG *Layout* page — updated 2026-09-09 — carries **no numeric
safe-area inset, no status-bar height and no home-indicator height for iOS or iPadOS**, and under Platform
considerations says in emphasis *"No additional considerations for iOS or iPadOS."* Its only numbers are tvOS
(60 pt top/bottom, 80 pt sides; the 2–9-column widths) and visionOS (60 pt button centres). **No 16 pt or 20 pt
horizontal margin is prescribed anywhere.**

The commonly quoted figures trace to one third-party article (Use Your Loaf, *iPhone 17 Screen Sizes*, 2025-10-13):

| | points | @3x | portrait insets (t/b/l/r) | landscape (t/b/l/r) |
|---|---|---|---|---|
| iPhone 17 / 17 Pro | 402 × 874 | 1206 × 2622 | 62 / 34 / 0 / 0 | 20 / 20 / 62 / 62 |
| iPhone Air | 420 × 912 | 1260 × 2736 | **68** / 34 / 0 / 0 | 20 / **29** / 68 / 68 |
| iPhone 17 Pro Max | 440 × 956 | 1320 × 2868 | 62 / 34 / 0 / 0 | 20 / 20 / 62 / 62 |

Status bar 54 pt on all four; **landscape now carries a 20 pt top inset**. A discrete **home-indicator height is
UNCONFIRMED** — the 34 pt portrait bottom inset is the nearest published quantity. Treat the table as *strongly
likely, not Apple's*, and prefer reading the value at runtime.

**Runtime** — `UIView.safeAreaInsets: UIEdgeInsets { get }` (*"0 if the view is not installed in a hierarchy or not
yet visible"*); a view entirely inside its superview's safe area reports 0; adjust a child's with
`additionalSafeAreaInsets`, which **isn't accurate until `viewDidAppear`**. `UIScreen.safeAreaInsets` **does not
exist** — the endpoint 404s and it is absent from `UIScreen`'s topic list. A `UIWindow`-level declaration is
**UNCONFIRMED** (it inherits from `UIView`). `UIStatusBarManager.statusBarFrame` is *"in the coordinate space of the
associated `UIWindowScene`"*; `UIApplication.statusBarFrame` is `CGRectZero` when hidden, and **its deprecation status
is UNCONFIRMED**.

## 9. States and accessibility

- **Loading** (HIG page exists): *"the best content-loading experience finishes before people become aware of
  it"* — show something as soon as possible (placeholder text/graphics rather than an empty screen), let people do
  other things, and if it is unavoidably long, show something worth looking at.
- **Empty, skeleton, "no content" and "search no results"**: **no HIG page exists** (confirmed absence in the
  third pass). These are ours to decide.
- **Large Content Viewer** = `UILargeContentViewerInteraction`, for elements *"such as tab bars"* that do not
  scale with Dynamic Type.
- **Larger Text (App Store criterion)**: support means text enlarges to **≥ 200%**. Dynamic Type reaches >200% at
  **AX3** and >300% body at **AX5**; watchOS accessibility sizes are **AX1–AX3**. A full per-size scale factor
  table is UNCONFIRMED (only the point sizes).
- **VoiceOver**: provide alternative labels for every key element, describe meaningful images, give each screen a
  unique title, group elements that are only visually related, and **announce visible changes** — an unexpected
  change invalidates the person's mental map. The trait names (`Adjustable`, `Button`, `Toggle`, `Selected`),
  `accessibilityValue`/`Label`/`Hint` conventions and the numeric contrast ratios are **UNCONFIRMED** in this pass.

## 10. The open register — what four passes could not confirm

Every item below is an **absence**, not a gap in attention. Where Apple's silence is itself the finding, it says so.

1. **A published iOS safe-area table, status-bar height or home-indicator height.** The HIG Layout page states *"No
   additional considerations for iOS or iPadOS"*; the numbers in §8 are third-party.
2. **The `@FocusState` declaration**, any documented `resetFocus`, and focus restoration.
3. **A statement that `.next` advances focus** — Apple documents labels, not behaviour, and its own form moves focus
   by assignment (§4). Treat "`.next` goes to the next field" as our implementation, never as a platform guarantee.
4. **`.numberPad`'s return key** — whether it exists, and what it does.
5. **`SafeAreaRegions.keyboard`** as an enumerated member, and the composition of `safeAreaInset(edge: .bottom)` with
   the keyboard. Correct in practice; not documented.
6. **`keyboardShortcut(_:)`, Full Keyboard Access**, and `UIApplication.statusBarFrame`'s deprecation status.
7. **A glass-specific SF Symbols treatment in iOS 26/27** — the SF Symbols HIG has no 2026 entry and never says
   "Liquid Glass".
8. **An enumerated list of symbols that mirror automatically in RTL.** Apple documents the *rules* and ships
   variants, and publishes no list.
9. **The literal clock-face/reminder-chip/calendar-row conventions** in Apple's own apps, and whether a compact time
   field expands into a wheel.
10. **`UIImagePickerController`'s deprecation status**, `PhotosPicker`'s permission requirements, `DataScannerViewController`'s
    hardware requirements, and `UIActivityViewController`'s relationship to `ShareLink`.
11. **Apple's wording guidance for usage-description strings**, beyond one sentence each.
12. **How `DateComponents.isValidDate` evaluates a skipped wall-clock time**, and whether a `DateComponents.timeZone`
    resolves a repeated fall-back hour and by which rule.
13. **`.insetGrouped`'s metrics** — corner radius, insets, section spacing, background.
14. **The iOS 26 sheet restyle** (inset corners, opaque at full height) — practitioner claim only (§3).

Sources: [1] `liststyle.md`, `insetgrouped.md`, `listsectionspacing(_:).md`, `listrow*.md`, `swipeactions(edge:…)`,
`swipeactionscontainer().md`, `editmode.md`, `reorderable().md` · [2] `navigationbartitledisplaymode(_:).md`,
`searchfieldplacement.md`, `tabviewstyle/sidebaradaptable.md`, `draggable(_:).md`, `dropdestination(…).md`,
`submitlabel.md`, `submittriggers.md` · [3] `sheet(…)`, `sheet(item:…)`, `fullscreencover(…)`, `popover(…)`,
`presentationdetents(…)`, `presentationdragindicator`, `presentationcornerradius`,
`presentationbackground(_:)`, `presentationcontentinteraction(_:)`, `presentationsizing(_:)`,
`presentationadaptation.md`, `interactivedismissdisabled(_:)` · [4] `uikeyboardtype.md`, `uitextcontenttype.md`,
`scrolldismisseskeyboardmode.md` · [5] HIG loading, feedback, status, voiceover, right-to-left;
App Store Connect Larger Text criteria; `uilargecontentviewerinteraction`.

[s]: https://sarunw.com/posts/swiftui-native-controls-ios-26
