# API — the declarations, as documented

**Status: archive.** Not evidence, not a decision, not a plan (D-195). This is the *machine* half of the
platform research: the exact declarations, parameter defaults and documented gotchas that
`CONTROLS.md`, `ELEMENTS.md` and `SURFACES.md` refer to by name. Where a page could not be retrieved the entry
says **UNCONFIRMED** — those are absences, not guesses.

**Why this file exists.** Three research passes kept hitting the same wall: Apple's HTML documentation is
JavaScript-gated, and the `.md` endpoints serve real text. This collects what the `.md` endpoints actually said,
so no session has to re-derive it — and so a signature is quoted rather than remembered.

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

## 4. Text entry

`UIKeyboardType` (all twelve confirmed): `.default`, `.asciiCapable`, `.numbersAndPunctuation`, `.URL`,
**`.numberPad`**, `.phonePad`, `.namePhonePad`, `.emailAddress`, **`.decimalPad`**, `.twitter`, `.webSearch`,
**`.asciiCapableNumberPad`**. Definitions: `.numberPad` is *"a numeric keypad for PIN entry"*, `.decimalPad` is
*"a keyboard with numbers and a decimal point"*, `.asciiCapableNumberPad` outputs *only ASCII digits*.

`UITextContentType` — the values that matter to us: **`.dateTime`** (*"a date, time, or duration"*),
`.telephoneNumber`, `.oneTimeCode`, `.creditCardNumber`, `.creditCardExpirationMonth`,
`.creditCardExpirationYear`, `.birthdate` and family.

`scrollDismissesKeyboard(_:)` — modes `.automatic`, `.immediately`, `.interactively`, `.never`. **Documented
defaults**: a `TextEditor` is interactive, other scrollable content **always dismisses on scroll** when linked
against iOS 16+; `.never` opts out.

SwiftUI-side `keyboardType(_:)`, `textContentType(_:)`, `textInputAutocapitalization(_:)`,
`autocorrectionDisabled(_:)`, `submitLabel(_:)`, `onSubmit(of:_:)`, `FocusState`/`focused(_:)` and **all
keyboard-avoidance behaviour** (automatic avoidance, `.ignoresSafeArea(.keyboard)`, `safeAreaInset` and the
keyboard) are **UNCONFIRMED** — the endpoints 404'd or returned JavaScript shells. The UIKit enums are confirmed;
the SwiftUI modifiers around them are not.

## 5. States and accessibility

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

## 6. What is still open after three passes

Camera and photo APIs (`AVCaptureSession` + `AVCaptureVideoPreviewLayer` + `AVCapturePhotoOutput` in SwiftUI,
`AVCaptureDevice.requestAccess`, `AVAuthorizationStatus`), the **literal Info.plist key strings**, `DataScanner`-class
availability, `UIImagePickerController` vs `PHPickerViewController` vs `PhotosPicker` deprecation status,
`fileImporter`, `UIActivityViewController` vs `ShareLink`; **all DST behaviour** (skipped hour, repeated hour,
`DateComponents` resolution); **Apple's own time-picking conventions** (Clock, Reminders, Calendar, Alarm);
`.monospacedDigit()`/tabular figures; the `.rounded`/`.monospaced` font design cases; a glass-specific symbol
treatment; published safe-area insets for iPhone 17-class devices (**no 16 pt margin is documented anywhere**);
`ultraThickMaterial` at HIG level (four materials, not five); the SwiftUI keyboard/focus modifiers in §4.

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
