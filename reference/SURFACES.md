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
- **Standard materials on iOS**: **ultra-thin, thin, regular (default), thick**, plus vibrant label/fill/separator
  colours in levels from default (highest contrast) to quaternary (lowest) — and **quaternary over ultra-thin or
  thin is too low-contrast to use** [1].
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

**Tracking** is tabulated per family, per size, for iOS/iPadOS/visionOS (SF Pro, SF Pro Rounded, New York) and
watchOS (SF Compact) — the tables are in the HIG, not here [4].

**Not established in this pass**: numerals and **tabular figures**, and **Large Content Viewer** — §9.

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

**Not established**: a glass-aware symbol treatment in iOS 26/27, and RTL/localisation detail beyond "script
variants adapt automatically" — §9.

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

**Not established**: the commonly quoted **16 pt screen margin**, an **iPhone Duo** device, and the **keyboard-safe
area** — §9.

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

**Not established**: empty states, loading/skeleton states and error states as HIG pages were not retrieved, nor
notification badges — §9.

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

**Not established**: `AVCaptureSession`/`AVCaptureVideoPreviewLayer`, `DataScannerViewController`,
`UIImagePickerController`, `fileImporter`, `UIActivityViewController`, and the literal Info.plist keys
`NSCameraUsageDescription`/`NSPhotoLibraryUsageDescription` — §9. The *conventions* for the strings are solid; the
key names are not quoted here from a primary source.

---

## 9. Gaps — do not quote as established

1. **Materials**: the HIG Materials page gave the iOS four (ultra-thin/thin/regular/thick) but the **full system
   material list** and the vibrancy-level tables were not retrieved in full.
2. **Colour**: the system-colour value tables rendered **empty** — no hex or point values are established here, only
   the semantic names and rules.
3. **Typography**: **numerals, tabular figures and Large Content Viewer** are absent from the retrieved page.
4. **SF Symbols**: no confirmation of a **glass-aware symbol treatment**; RTL detail beyond automatic script
   variants.
5. **Layout**: the widely quoted **16 pt screen margin**, **iPhone Duo** and the **keyboard-safe area** were not
   confirmed — the Layout page was updated 9 Sept 2026 and its spec tables did not survive the fetch.
6. **Presentation**: `fullScreenCover`, `interactiveDismissDisabled`, `presentationBackground` and sheet
   **backgroundCustomization** are named in HIG prose but their API pages were not fetched.
7. **States**: **empty, loading and error states** and **notification badges** have no HIG page in this corpus.
8. **Media**: the camera, scanner, document-picker and activity-view APIs, and the literal Info.plist key names,
   are unconfirmed. The permission *conventions* in §8 are Apple's.
9. **Sheets**: the 2026 inset-corner behaviour is from a practitioner comparison of the same binary on 17.5 vs
   26.3, not from Apple's prose.

## 10. Sources

[1] HIG Materials · [2] HIG Sheets · [3] HIG Color + Dark Mode · [4] HIG Typography · [5] HIG SF Symbols ·
[6] HIG Progress Indicators · [7] HIG Status Bars · [8] HIG Privacy · [9] HIG Images · [10] `NavigationSplitView` ·
[11] `presentationCornerRadius(_:)` · [12] `PresentationDetent` · [13] `ShareLink` · [14] PhotosUI `PhotosPicker` ·
[15] `searchable(text:isPresented:…)` · [16] HIG Designing for iOS · [17] HIG Layout · [18] Sarunw, native controls
17.5 vs 26.3 · [19] SwiftCrafted, Liquid Glass · [20] HIG Accessibility · [26a] WWDC26 session 269.
