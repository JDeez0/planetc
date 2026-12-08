# Surfaces — materials, colour, type, layout, presentation, privacy

**Status: archive.** Not evidence, not a decision, not a plan. Consultable for a named element, quotable in a
decision's *Why* with a source, never a reason to add scope (D-195). Companions: `CONTROLS.md`, `ELEMENTS.md`.

**Provenance.** Compiled 7 Dec 2026 from Apple's HIG `.md` pages (Materials, Color, Dark Mode, Typography, SF
Symbols, Layout, Sheets, Popovers, Modality, Progress Indicators, Status Bars, Privacy, Images, Designing for iOS)
and SwiftUI/PhotosUI reference. Gaps are named in §9 and are as important as the findings.

---

## 1. Materials — and where Liquid Glass is allowed

Apple now defines **two kinds of material**: Liquid Glass, and the standard materials (blur, vibrancy, blending
modes) [1].

**Liquid Glass is the navigation layer's material.** It makes controls and navigation — tab bars, sidebars,
toolbars — float above the content layer. **It is not for the content layer.** Use standard materials there to give
structure to what sits beneath the glass [1][19].

- **Variants**: `.regular` (blurs and adjusts background luminosity — the default for most system components,
  alerts, sidebars, popovers) and `.clear` (highly translucent, for floating over media). Over bright content,
  clear glass wants a **35% dark dimming layer**; AVKit's own controls supply theirs [1].
- **Standard materials on iOS**: exactly **four** — ultra-thin, thin, regular (default), thick (SwiftUI:
  `.ultraThinMaterial`, `.thinMaterial`, `.regularMaterial`, `.thickMaterial`). **There is no fifth "ultraThick"
  material in the HIG**; `Material.bar` exists in SwiftUI but is not one of the HIG's four. Vibrancy levels for
  labels are `label`, `secondaryLabel`, `tertiaryLabel`, `quaternaryLabel`; for fills `fill`, `secondaryFill`,
  `tertiaryFill`; separators get one. **Quaternary is too low-contrast on ultra-thin and thin** [1].
- **Thickness buys contrast**: thicker/opaque = better for text and fine detail; thinner = better for keeping
  context visible [1].
- **Pick by semantic name, not by how it looks** — system settings change the appearance [1].
- **Glass effects sparingly**, and only on the most important functional elements; transient content-layer controls
  (sliders, toggles) *do* take glass while active [1].
- **Anti-patterns**: glass on content (list rows, cards, form fields, backgrounds), overlapping glass without a
  container (**glass cannot sample glass** — `GlassEffectContainer` is a requirement, not a nicety), and making
  everything interactive [19].
- **Adaptations are automatic**: Reduce Transparency → more opaque, less lensing; Increase Contrast → stronger
  borders; Reduce Motion → parallax and morphing toned down. Apple explicitly advises **not** overriding these by
  hand [19].

---

## 2. Colour

**Semantic first.** Avoid meaning the same colour two ways; make every colour work in light, dark **and** increased
contrast; supply light/dark/increased-contrast variants for any custom colour — even a single-appearance app should
provide both, because Liquid Glass adapts [3].

**Never hard-code a system colour.** The documented values are reference and **change between releases**; dynamic
system colours are defined by purpose and adapt automatically. **Do not repurpose their semantics** (separator
colour as text, secondary-label colour as a background) [3].

**Glass takes its colour from behind it.** Colour on glass is the *stained-glass* treatment — reserved for drawing
emphasis to a primary action, applied to the **background** rather than to the symbol or label, and **not** to
several controls at once [3][19].

**Semantic families, iOS** [3]: two sets of dynamic backgrounds — *system* (primary/secondary/tertiary, for the
overall view and grouping within it) and *grouped* (for grouped tables) — and dynamic foregrounds: label, secondary,
tertiary, quaternary, placeholder text, separator, opaque separator, link.

**Dark mode is not an inversion.** Backgrounds dim, foregrounds brighten, but not symmetrically. iOS adds **base**
(dimmer, recedes) and **elevated** (brighter, advances) backgrounds so layered dark interfaces have depth; the
system moves a view from base to elevated when it becomes foreground [3].

**Colour is never the only signal** — shape, glyph or text must also differ. This is the single most repeated rule
across the HIG's colour, dark-mode and accessibility pages [3][20].

**Contrast targets**: WCAG AA as guidance — **4.5:1** up to 17 pt, **3:1** at 18 pt and above, **3:1** for bold at
any size; for custom foreground/background pairs aim at **7:1** [3][20].

**Colour spaces**: sRGB for accuracy on most displays; **Display P3** for wide-colour richness, exported as 16-bit
PNG, with per-space assets in the asset catalogue [3].

**The values themselves** (third pass — the HIG swatches carry RGB descriptions, and they are the closest thing to
published values; still never hard-code them). Light / dark / increased-contrast-light / increased-contrast-dark:

| | light | dark |
|---|---|---|
| red | `255,56,60` | `255,66,69` |
| orange | `255,141,40` | `255,146,48` |
| yellow | `255,204,0` | `255,214,0` |
| green | `52,199,89` | `48,209,88` |
| mint | `0,200,179` | `0,218,195` |
| teal | `0,195,208` | `0,210,224` |
| cyan | `0,192,232` | `60,211,254` |
| blue | `0,136,255` | `0,145,255` |
| indigo | `97,85,245` | `109,124,255` |
| purple | `203,48,224` | `219,52,242` |
| pink | `255,45,85` | `255,55,95` |
| brown | `172,127,94` | `183,138,102` |

**And the increased-contrast pairs** (fourth pass — previously only the grays had them). Each row is
increased-contrast light / increased-contrast dark:

| | increased light | increased dark |
|---|---|---|
| red | `233,21,45` | `255,97,101` |
| orange | `197,83,0` | `255,160,86` |
| yellow | `161,106,0` | `254,223,67` |
| green | `0,137,50` | `74,217,104` |
| mint | `0,133,117` | `84,223,203` |
| teal | `0,129,152` | `59,221,236` |
| cyan | `0,126,174` | `109,217,255` |
| blue | `30,110,244` | `92,184,255` |
| indigo | `86,74,222` | `167,170,255` |
| purple | `176,47,194` | `234,141,255` |
| pink | `231,18,77` | `255,138,196` |
| brown | `149,109,81` | `219,166,121` |

Note the direction: in increased-contrast **light** the hues get *darker*, in increased-contrast **dark** they get
*lighter*. That is what "significantly higher visual differentiation" costs, and it is why a hand-picked accent colour
needs four values, not two. **visionOS uses the default dark values.**

The gray ramp runs `systemGray` `142,142,147` both appearances, then Gray2 `174,174,178`/`99,99,102`,
Gray3 `199,199,204`/`72,72,74`, Gray4 `209,209,214`/`58,58,60`, Gray5 `229,229,234`/`44,44,46`,
Gray6 `242,242,247`/`28,28,30` — each with its own increased-contrast pair. **In SwiftUI `Color.gray` is
`systemGray`.** UIKit's *fixed* colours (`black`, `white`, `red`, `blue`, `green`, …) are **not** adaptable and are
a different family from `systemRed` and friends.

**The background sets**, which the HIG names explicitly: iOS defines **two** — *system* and *grouped* — each with
primary, secondary and tertiary. Use the **grouped** set (`systemGroupedBackground`,
`secondarySystemGroupedBackground`, `tertiarySystemGroupedBackground`) for a grouped table view and the **system**
set otherwise. The nesting rule: primary for the overall view, **secondary for grouping content within the overall
view, tertiary for grouping content within secondary elements**.

**Foreground roles are defined by purpose, not appearance**: `label` (primary content), `secondaryLabel`,
`tertiaryLabel`, `quaternaryLabel`, `placeholderText`, `separator` — *"allows some underlying content to be
visible"* — `opaqueSeparator` — *"doesn't allow any underlying content to be visible"* — and `link`. That is the
answer to which separator to use over something moving.

**Liquid Glass colour rules** (HIG, updated 2025-12-16): the material *"has no inherent color, and instead takes on
colors from the content directly behind it"*; the system applies the app accent colour **to the background** of
prominent buttons such as Done; the guide is to **colour the background, not the symbol or text, when emphasising a
primary action**, and **not to colour the backgrounds of multiple controls**. Over rich content, prefer a
**monochromatic** toolbar or tab bar, or an accent with enough differentiation. And: *"even if your app ships in a
single appearance mode, provide both light and dark colors to support Liquid Glass adaptivity."*

---

## 3. Typography

**The typefaces**: **San Francisco** (SF Pro, SF Compact, SF Mono, rounded variants) is the system font; **New York**
is the serif companion. Both ship as **variable fonts** with optical sizing, so text and display sizes are one
continuous design rather than two [4].

**Sizes** [4]: iOS/iPadOS defaults to **17 pt** with an **11 pt minimum**; macOS 13/10; tvOS 29/23; visionOS 17/12;
watchOS 16/12. Thin custom fonts need to go larger than the recommended minimum, and light weights are discouraged
in favour of Regular/Medium/Semibold/Bold.

**Hierarchy** comes from weight, size *and* colour — and must survive Dynamic Type: **keep the relative hierarchy,
minimise the number of typefaces, and enlarge what matters most rather than everything** [4].

**Text styles** are the system's package of weight + size + leading per size, and they are what makes Dynamic Type
work at all. Loose leading helps long passages; tight leading helps constrained heights but **should not be used
for three or more lines** [4].

**Dynamic Type** is a system-level setting: layouts must adapt to **every** size, interface icons should scale with
the text, truncation minimised, and at large sizes rows stack and columns drop — while the information hierarchy
stays recognisable [4].

**The published tables** (third pass). At the **Large** default: largeTitle 34 / title 28 / title2 22 / title3 20 /
headline 17 semibold / body 17 / callout 16 / subhead 15 / footnote 13 / caption 12 / caption2 11, with leading 41,
34, 28, 25, 22, 22, 21, 20, 18, 16, 13. Across xSmall→xxxLarge, **body** runs 14, 15, 16, 17, 19, 21, 23; at the
accessibility sizes **AX1–AX5** body runs 28, 33, 40, 47, 53 and largeTitle 44, 48, 52, 56, 60 — so **AX3 is
already past 200%** and AX5 past 300%.

**Tracking** is published per family and size (1/1000 em and pt): SF Pro at 17 pt is **−26 (−0.43 pt)**, at 20 pt
−23, at 24 pt +3, at 34 pt +12, and 0 from 80 pt up. SF Pro Rounded is much looser at small sizes; New York is
−4 at 17 pt.

**Large Content Viewer** = `UILargeContentViewerInteraction` — for elements *"such as tab bars"* that deliberately do
not scale with Dynamic Type. **Tabular figures / `.monospacedDigit()` and the `.rounded`/`.monospaced` design cases
remain UNCONFIRMED** — §9.

---

## 4. SF Symbols

**Four rendering modes** [5]: **monochrome** (one colour, all layers), **hierarchical** (one colour, opacity per
layer — the mode for *depth*), **palette** (two or more colours, one per layer), **multicolor** (intrinsic colours
that carry meaning — green leaf, red `trash.slash`). SF Symbols 7 adds **gradient rendering** from one source colour.

**Nine weights and three scales** (small, medium, large, relative to San Francisco's cap height), so a symbol can
match adjacent text or be emphasised without changing weight [5].

**Variants**: outline, fill, slash, and enclosures. **Outline for toolbars, lists and places beside text; fill for
tab bars, swipe actions and where accent colour marks selection** — the view decides, not the symbol [5].

**Variable colour** expresses a quantity that changes (speaker waves by volume), by filling layers as a value
crosses thresholds between 0 and 100%. **Use variable colour for change, hierarchical rendering for depth** — the
HIG says this explicitly, because they are easy to confuse [5].

**Animations** (SF Symbols 6/7): Appear, Disappear, Bounce, Scale, Pulse, Variable Color, Replace, **Magic Replace**
(the new default replace, which morphs between symbols with related shapes), Wiggle, Breathe, Rotate, and Draw On /
Draw Off. They must serve a purpose and match the app's tone [5].

**Custom symbols**: export a template, keep paths simple, annotate layers so animations and variable colour work,
**test every animation preset**, and provide an accessibility label [5].

**The four rendering modes**, confirmed as `SymbolRenderingMode`: `.monochrome` (*"a single layer filled with the
foreground style"*), `.hierarchical` (*"multiple layers, with different opacities applied to the foreground style"*),
`.palette` (*"multiple layers, with different styles applied to the layers"*), `.multicolor` (*"multiple layers with
their inherit styles"*). The detail that decides a design: **palette with only two colours on a three-level symbol
makes the secondary and tertiary layers share the second colour.** `.multicolor` carries *intrinsic* meaning —
`leaf` is green because leaves are, `trash.slash` is red because deletion loses data — so it is not decoration.

**No glass treatment is documented.** The SF Symbols HIG page has no 2026 change-log entry, never says "Liquid
Glass", and its newest entry is 2025-07-28 (SF Symbols 7, Draw animations and gradient rendering). **So "iOS 26
gives symbols a glass treatment" is UNCONFIRMED** — four passes, nothing.

**RTL symbol mirroring is rule-based, not list-based.** *"When you use SF Symbols… you get variants for the RTL
context and localized symbols for Arabic and Hebrew"*, and a custom symbol can declare directionality. **Flip**:
icons representing text or reading direction; icons showing forward or backward motion — *"a speaker icon shows sound
waves emanating forward, so waves come from the left in LTR and the icon flips in RTL to show them coming from the
right"*. **Don't flip**: logos and universal marks (the checkmark), anything depicting a real-world object —
*"clocks work the same everywhere"* — or a right-handed tool, because most people are right-handed. **Mixed
components**: SF Symbols keeps the same backslash for prohibition in both directions, while a badge *depicting UI*
must flip if the UI does. **No enumerated auto-mirroring list exists (UNCONFIRMED).**

---

## 5. Layout

**Hierarchy**: important things top and leading (reading order), alignment to make scanning possible, indentation
for subordination, grouping by negative space or container or separator, and **progressive disclosure** (disclosure
controls, menus, nested views, scrolling) instead of dumping everything [17].

**Controls are distinguished from content by the material, not by a painted background.** HIG's own instruction:
use the **scroll edge effect** to elevate controls over content rather than a solid or semi-opaque colour beneath
them, and let full-screen content extend under sidebars, toolbars and tab bars [17].

**Safe areas** are the regions not covered by hardware (Dynamic Island, home indicator) or by system UI (bars); the
layout guides give standard margins and text widths [17].

**Size classes, not device or orientation.** Horizontal compact/regular × vertical compact/regular describe the
*space available*; the same app sees many combinations across multitasking, Slide Over, iPhone Mirroring and
resized windows. **Design for all four combinations, and keep functionality constant** while the layout adapts [17].

**Text-size changes** must be anticipated: horizontally adjacent views may need to stack, rows grow, and anything
that cannot grow truncates — deliberately [17].

**Now settled, four passes in: Apple publishes no iOS layout numbers at all.** The Layout page — updated 2026-09-09,
its change log even claiming specifications were added for iPhone 17 / Air / 17 Pro / Pro Max on 9 Sept 2025 — carries
**no safe-area inset, no status-bar height and no home-indicator height for iOS or iPadOS**, and under Platform
considerations says in emphasis *"No additional considerations for iOS or iPadOS."* **No 16 pt or 20 pt horizontal
margin is prescribed anywhere.** Treat "16 pt" as folklore: it is close to the real margin on a 402 pt screen and it
is not a published rule.

The figures designers quote come from one third-party article (Use Your Loaf, 2025-10-13):

| | points | @3x | portrait t/b/l/r | landscape t/b/l/r |
|---|---|---|---|---|
| iPhone 17 / 17 Pro | 402 × 874 | 1206 × 2622 | 62 / 34 / 0 / 0 | 20 / 20 / 62 / 62 |
| iPhone Air | 420 × 912 | 1260 × 2736 | **68** / 34 / 0 / 0 | 20 / **29** / 68 / 68 |
| iPhone 17 Pro Max | 440 × 956 | 1320 × 2868 | 62 / 34 / 0 / 0 | 20 / 20 / 62 / 62 |

Status bar **54 pt** on all four, and landscape now carries a **20 pt top inset** — the one genuinely surprising
number. A discrete **home-indicator height is UNCONFIRMED**; 34 pt is the portrait bottom inset, not the indicator.
The honest rule is to **read `safeAreaInsets` at runtime** and use this table as a sanity check.

**tvOS grid numbers** (for completeness, since they are the only published grid): 2 columns 860 pt wide, 3 → 560,
4 → 410, 5 → 320, 6 → 260, 7 → 217, 8 → 184, 9 → 160, all with **40 pt horizontal** and **100 pt minimum vertical**
spacing, content inset **60 pt top/bottom and 80 pt sides**.

---

## 6. Presentation

**Sheets** are for a scoped task close to the current context [2]. On iOS/iPadOS a sheet can be **modal or
nonmodal** (Notes' formatting sheet is the example of nonmodal) [2].

- **Buttons**: Cancel/Close (dismiss, no save), Done (dismiss, having completed), Back (previous step — **not** a
  dismiss). **Done must always be paired with Cancel or Back**, and all three should never appear together [2].
- **One sheet at a time.** If something inside a sheet needs another, close the first first [2].
- **Detents**: `large` (full height) and `medium` (~half); custom via `.fraction()`, `.height()`, `.custom()`. A
  sheet with only `medium` cannot expand; a sheet that adds `medium` gives progressive disclosure; a compose sheet
  stays `large` only [2][12].
- **Include a grabber** on a resizable sheet — it shows the sheet can be dragged, cycles detents on tap, and **works
  with VoiceOver** [2].
- **Swipe to dismiss is expected**; if there are unsaved changes, confirm first [2].
- On iPad, prefer the **page or form** presentation styles [2].
- **2026**: a partial-height sheet became **inset from the sides and bottom with rounded corners**, and its glass
  background goes opaque at full height — a custom `presentationBackground` suppresses that [18].

`presentationSizing` chooses the size: `.automatic`, `.fitted` (the content's ideal), `.form`, `.page`, with
`sticky(horizontal:vertical:)` to grow-but-not-shrink [19]. `presentationCornerRadius(_:)` requests a radius
(not supported on watchOS/tvOS/macOS) [11].

**Popovers** [4]: a small amount of information or functionality, arrow pointing at what revealed it, ideally not
covering it. **One at a time, never nested, nothing on top except an alert.** Close on outside tap only if work is
**saved** — discard only on an explicit Cancel. **Never a popover for a warning** (use an alert). On iOS, **avoid
popovers in compact widths** — use a sheet.

**Modality** [5]: only when there is a clear benefit. Keep the task simple, short and streamlined; avoid a modal
that *contains* a hierarchy (people lose their way); always give an obvious way out, following the platform's
convention; and if closing would lose work, confirm — **before** the gesture completes, not after.

---

## 7. States and furniture

**Progress indicators are transient** — they exist only while the work does [6]. Prefer determinate; keep them
moving; do not switch a circular spinner to a bar; label them with something specific ("Converting", not
"Loading"); keep them in the same place; and offer Cancel/Pause where safe [6]. Pull-to-refresh is the iOS idiom for
reloading content, and its title (if any) should say something *about the content*, not how to pull [6].

**Status bar**: transparent by default, so content behind it must not look tappable; prefer the **scroll edge
effect** (a blurred strip) to guarantee legibility. Hide it for full-screen media only, temporarily, and let a tap
bring it back [7].

**Loading has its own HIG page**, and its first line is the brief: *"the best content-loading experience finishes
before people become aware of it."* Show something as soon as possible — placeholder text or graphics, not an empty
screen, because an empty screen reads as a broken app. Let people do something else meanwhile; if it is unavoidably
long, give them something worth looking at.

**Empty, skeleton, "no content" and "search no results" have no HIG page at all** — a *confirmed* absence, three
passes running, so those patterns are ours to design rather than Apple's to follow. **Notification badges** remain
UNCONFIRMED: `UNUserNotificationCenter.setBadgeCount(_:withCompletionHandler:)` and
`UIApplication.applicationIconBadgeNumber` both exist, but both pages were JavaScript shells and the deprecation
status of the latter is not established.

---

## 8. Privacy and system surfaces

**Ask late, ask specific, ask for what you use.** HIG's rule: request permission when the feature is actually
reached, not at launch, unless the app cannot function without it [8].

**Purpose strings** appear in the system alert after the app name and before the buttons. They must be **one brief,
complete, active sentence in sentence case, ending with a period**: *"The app records during the night to detect
snoring sounds."* — not passive ("Microphone access is needed for a better experience"), not imperative ("Turn on
microphone access") [8].

**Pre-alert screens** may exist for legal consent, but must have **one button**, must make clear it opens the system
alert (**Continue/Next, not Allow**), and **must not** imitate the alert, show a picture of it, annotate behind it,
or offer incentives [8].

**Apple's own API surfaces for picking and sharing**: `PhotosPicker` (PhotosUI) with `PHPickerFilter`,
`maxSelectionCount`, `selectionBehavior`, and `loadTransferable(type:)` — failure is real, e.g. an iCloud photo with
no network [14]; `ShareLink(item:)` for the share sheet, taking anything `Transferable`, with optional preview,
subject and message [13].

**Now confirmed** (`API.md` §6 carries the declarations): `AVCaptureSession` + `AVCaptureVideoPreviewLayer` +
`AVCapturePhotoOutput` with the real gotchas — `startRunning()` is blocking and belongs on a serial queue; the
settings object passed to `capturePhoto(with:delegate:)` is copied and **cannot be reused** (a duplicate `uniqueID`
throws); the delegate **must** implement `photoOutput(_:didFinishProcessingPhoto:error:)` or the call raises; and
until permission is granted the system hands back **black frames and silence**. `requestAccess(for:)` is for **video
and audio only**, and creating the first `AVCaptureDeviceInput` **prompts automatically**. `DataScannerViewController`
is confirmed in shape (`isSupported`/`isAvailable`, `startScanning() throws`, `recognizedItems` as an
`AsyncStream`). The four usage-description keys are confirmed literally, with Apple's one real distinction: **read/
write access needs `…UsageDescription`, add-only needs `…AddUsageDescription` instead**.

**Not established**: `DataScannerViewController`'s hardware requirements,
`UIImagePickerController`, `fileImporter`, `UIActivityViewController`, and the literal Info.plist keys
`NSCameraUsageDescription`/`NSPhotoLibraryUsageDescription` — §9. The *conventions* for the strings are solid; the
key names are not quoted here from a primary source.

---

## 9. Gaps — what is still not established after three passes

1. ~~Materials~~ **CLOSED**: four iOS materials, the vibrancy levels, and the rule that quaternary is unusable on
   ultra-thin/thin. `Material.bar` exists in SwiftUI but is not one of HIG's four; there is **no HIG
   `ultraThickMaterial`**.
2. ~~Colour values~~ **CLOSED** — the RGB descriptions are in §2 above. Still open: the **increased-contrast** pairs
   for the twelve hues (only the grays' were captured).
3. ~~Typography~~ **CLOSED** for sizes, leading and tracking. Still open: **tabular figures / `.monospacedDigit()`**
   and whether the `.rounded` / `.monospaced` font designs are documented cases.
4. **SF Symbols**: no *glass-specific* treatment is documented; RTL is now well covered (§4 above), but there is no
   published list of which symbols auto-mirror.
5. **Layout**: **no numeric safe-area insets, home-indicator height or status-bar height for iPhone 17-class
   devices** were retrievable, and **no 16 pt horizontal margin is documented anywhere**. The keyboard-safe area is
   still open.
6. ~~Presentation~~ **CLOSED** for the APIs — see `API.md` §3 for every signature. **The iOS 26 sheet restyle
   (inset corners, opaque at full height) is now explicitly UNCONFIRMED**; D-242 recorded it as fact on the strength
   of one practitioner comparison, and no Apple source corroborates it.
7. **States**: *loading* and *feedback* now have HIG pages; **empty, skeleton and "no results" states have none**.
   Badges are UNCONFIRMED.
8. **Media**: the camera, scanner, document-picker and activity-view APIs and the **literal Info.plist key names**
   are still unconfirmed across three passes. The permission *conventions* in §8 are Apple's.
9. **Date and time**: **all DST behaviour** (skipped hour, repeated hour, `DateComponents` resolution) and **Apple's
   own time-picking conventions** (Clock's wheel, Reminders' chips, Calendar's start/end rows) are unconfirmed, and
   they are the only two open items from `CONTROLS.md`'s §8.

## 10. Sources

[1] HIG Materials · [2] HIG Sheets · [3] HIG Color + Dark Mode · [4] HIG Typography · [5] HIG SF Symbols ·
[6] HIG Progress Indicators · [7] HIG Status Bars · [8] HIG Privacy · [9] HIG Images · [10] `NavigationSplitView` ·
[11] `presentationCornerRadius(_:)` · [12] `PresentationDetent` · [13] `ShareLink` · [14] PhotosUI `PhotosPicker` ·
[15] `searchable(text:isPresented:…)` · [16] HIG Designing for iOS · [17] HIG Layout · [18] Sarunw, native controls
17.5 vs 26.3 · [19] SwiftCrafted, Liquid Glass · [20] HIG Accessibility · [26a] WWDC26 session 269.
