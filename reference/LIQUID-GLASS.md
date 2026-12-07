# Liquid Glass — the 2026 platform material

Everything below is about **someone else's product** (Apple's) as observed and
documented publicly. It is here because planetc is a SwiftUI iPhone app on
iOS 26 minimum (D-20, D-21) and therefore inherits this material whether or not
it asks for it.

Sources: Apple newsroom + HIG + WWDC26 design guide, Conor Luddy's living
reference (fetched 2026-12-06, covering iOS 27.2.1), Apple technology overviews.
See `SOURCES.md`.

## 1. What it is

A translucent material that **lenses** rather than blurs: it bends and
concentrates light from what is behind it in real time. Announced 2025-06-09 at
WWDC25; described by Apple VP of Human Interface Design Alan Dye as the company's
broadest software design update ever. Ships across iOS, iPadOS, macOS Tahoe,
watchOS, tvOS and visionOS — the first time one design has spanned every platform
while keeping per-platform character.

The named behaviours, which are the useful vocabulary:

| Term | Means |
|---|---|
| **Lensing** | bends/concentrates light in real time; not a Gaussian blur |
| **Materialization** | elements appear by modulating the amount of light bending |
| **Fluidity** | gel-like flexibility, immediate touch response |
| **Morphing** | dynamic transformation between control states |
| **Adaptivity** | multi-layer composition that adjusts to content, colour scheme, size |

## 2. The one rule that governs everything

> **Liquid Glass is the navigation layer that floats above content. It is never
> the content layer — not lists, not tables, not media.**

Content stays primary. Controls are a functional overlay that gives way. Every
other rule below is a corollary.

Corollaries that get broken constantly:

- **No glass on glass.** Glass cannot sample glass. Stacking header + content +
  footer glass is the bad pattern; one floating glass layer over non-glass
  content is the good pattern.
- **Concentricity.** Controls and navigation are redrawn to sit concentric with
  the rounded corners of the hardware and the window's own corners. A control
  that is *nearly* concentric reads as a mistake.
- **Judicious colour.** Tint is for primary actions and state. Decorative tint is
  where the "Barbie phone" criticism comes from.

## 3. Variants

| Variant | Use | Constraint |
|---|---|---|
| **Regular** | default, most UI | medium transparency, full adaptivity |
| **Clear** | media-rich backgrounds | high transparency, limited adaptivity — **requires a dimming layer** |
| **Identity** | disabling the effect conditionally | renders no effect |

The Clear variant is only legitimate when all three hold: the element sits over
media-rich content, that content survives a dimming layer, and the content above
the glass is bold and bright. There is no `isEnabled` parameter — conditional
toggling uses `Glass.identity`.

A 35% dark dimming layer is the documented figure under Clear.

## 4. API surface (SwiftUI, iOS 26+)

`glassEffect` · `glassEffectID` · `glassEffectUnion` · `glassEffectTransition` ·
`GlassEffectContainer` · glass button styles (`glass` for secondary,
`glassProminent` for primary) · `Glass.regular` / `.clear` / `.identity` ·
`TabView` accessory + `tabBarMinimizeBehavior` · `matchedTransitionSource` /
`navigationTransition` zoom · UIKit `UIGlassEffect` · AppKit
`NSGlassEffectView` / `NSGlassEffectContainerView`.

Also practical, and easy to miss:

- `GlassEffectContainer` exists to merge multiple glass shapes into one
  composition, share a sampling region (performance), and enable morphing.
  **Always use it for more than one glass element.**
- Spacing inside a container sets the morphing threshold — elements closer than
  it visually blend during transitions.
- `glassEffectUnion` groups glass surfaces too distant for container spacing,
  but every view must carry the same `id`.
- `glassBackgroundEffect` is different: it fills a view's background with glass
  that has real thickness, specularity, blur and shadow, and participates in
  z-axis layout. `glassEffect` = 2-D navigation layer; `glassBackgroundEffect` =
  a container with a glass backing. When wrapping in a `ZStack`, apply it to the
  stack, not a child.
- Toolbars get the material automatically and prefer symbols over text;
  confirmation actions get `glassProminent` automatically.
- Sheets get an inset glass background automatically.

## 5. Accessibility — mostly automatic, and that is the design

Honouring the system settings is not optional decoration: reduced transparency
increases frosting, increased contrast produces starker colours and borders,
reduced motion dampens the glass animations (improved in iOS 26.4). iOS 26.1
added a Tinted mode; 26.2 added Glass/Solid rendering for the Lock Screen clock;
26.4 added Reduce Bright Effects. iOS 27 replaced the Clear/Tinted toggle with a
**continuous slider** from ultra-clear to fully tinted (Settings → Appearance).

Gotcha worth knowing: the Display & Brightness Liquid Glass menu only unlocks
when Reduce Transparency is *off* — the two are mutually exclusive in the UI.

An app should read `accessibilityReduceTransparency` / `accessibilityReduceMotion`
and let the system do the work rather than overriding.

## 6. Measured costs

- **Battery:** early third-party testing on iPhone 16 Pro Max suggested ~13%
  drain attributable to Liquid Glass rendering against ~1% baseline on iOS 18.
  Apple has not confirmed. **(unverified)**
- **Older devices:** lag reported on iPhone 11–13; those devices get a frosted
  fallback with reduced effects.
- Guidance: 60 fps as the target, containers for multiple elements, no
  continuous animations, let glass rest in steady states, test on a three-year-
  old device.

## 7. Reception, and what it means for a product team

- **Most repeated praise:** the phone *feels faster* — fluid morphing and
  touch-point illumination read as responsiveness even when nothing got faster.
  That is a design result, not a performance one.
- **Criticism:** dark-mode legibility, glare on the Lock Screen and Control
  Centre; animation lag on older hardware; battery; a candy-like aesthetic
  inappropriate for productivity; and **mandatory adoption** — no system-wide
  opt-out, only per-surface dials.
- **Gallery pressure.** Apple publishes a Liquid Glass design gallery: 16 apps at
  launch, 35+ by the April 2026 refresh, including AllTrails, CARROT Weather,
  Fantastical, Trello, Monzo, Le Monde, Channel 4, GoodLinks. Twelve apps in a
  store of millions functions as implicit pressure on developers — especially
  cross-platform teams who cannot reproduce a Metal-shader material.
- **Design awards:** four at the 105th ADC Annual Awards (2026-05-14) — Gold Cube
  in Interactive/UX/UI, Silver in Experiential, two Bronze.

## 8. iOS 26 → 27 "Golden Gate" — refinement, not replacement

Shipped 2026-09-14. The continuous tint slider is the headline; the material also
diffuses busy backgrounds more effectively, with darkened edges and brighter
specular highlights for depth separation. macOS 27 restored a uniform window
corner radius, returned colour to sidebar icons, ran toolbars and sidebars
edge-to-edge, and rebuilt first-party icons with extra layers for a near-3-D look.

**For us, the operational fact:** `UIDesignRequiresCompatibility` is sunset — the
system ignores it when building for iOS 27+, and App Store Connect requires the
iOS 27 SDK / Xcode 27 for new uploads **from April 2027**. An existing app keeps
its look until rebuilt against the iOS 27 SDK, at which point it adopts the
material automatically.

## 9. Anti-patterns, collected

**Visual:** overusing glass · glass-on-glass · glass in the content layer ·
tinting everything · breaking concentricity.

**Technical:** custom opacity that bypasses accessibility · ignoring safe areas ·
hard-coded colour schemes · mixing Regular and Clear · multiple separate glass
effects without a container.

**Usability:** busy backgrounds without dimming · insufficient contrast ·
excessive animation · breaking platform conventions · aesthetics over usability.

**Minimums:** 4.5:1 contrast, legible across backgrounds, vibrant text on glass,
subtle borders for definition. Hierarchy: content primary → glass controls
secondary → overlay fills and vibrancy tertiary.

## 10. The web is not the material

Cross-platform teams approximate it with CSS/SVG: physics-based 127-sample radial
displacement maps derived from Snell's Law (kube.io), linear-gradient displacement
maps with blurred masks and chromatic aberration (ekino), Figma-asset + GSAP
tutorials (LogRocket). Libraries exist for React, Flutter (`flutter_liquid_glass`,
`liquid_glass_renderer`), Vue, and Android (`AndroidLiquidGlassView`, real
refraction via custom shader).

These are **stylised approximations**, not Apple APIs, not bound by the HIG, and
not running Metal shaders against the composited framebuffer. Browser support is
Chromium-heavy because SVG filters as `backdrop-filter` are unreliable in Safari
and Firefox. Also: the name is trademark-sensitive; API claims in SEO posts
(things like `liquidGlassUltra`) are frequently invented — verify against Apple's
docs. For planetc this matters only as context: we are native, so we get the real
thing.

## Passes

- **2026-12-06** — created from one research pass (Apple newsroom, HIG, technology
  overview, WWDC26 design guide, Conor Luddy's reference, third-party reception
  coverage). Reception data and the iOS 27 timeline are from Luddy's living
  document; the battery figure is his citation of third-party testing, unverified
  by Apple, and is marked accordingly.
