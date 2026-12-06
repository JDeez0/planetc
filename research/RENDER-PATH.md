# The graphics library question, asked again — 29 Nov 2026

**Status: research only. Nothing here is a ratified decision.**

The founder asked (28 Nov) for an ultra-depth survey of "a light and versatile
graphics library — everything about it relevant to this app", without naming one.
`2D-ANIMATION.md` (25 Nov) already surveyed the field for *character and sprite*
production. It is not repeated here. What changed since it was written is that
**Tier A arrived** (D-113, D-114): the app's screens are judged as PNGs
rasterised by `ImageRenderer` in a hosted test on Codemagic. That single
constraint reorders the whole field, and this file is the field judged on it.

Sources are inline; every claim about a library's present state is dated.

## 1. What is being drawn, and what the drawing costs

The app's entire graphics surface: a seeded star field, elliptical orbit rings, up
to 25 spheres with limb shading and a terminator, one flight arc, and thirteen
onboarding beats that fade text. There are no rigged characters, no After Effects
compositions, no 3D, no texture atlas, and no content produced by anyone who is
not writing Swift. All of it is already drawn by `SystemScreen.swift` and
`OnboardingScreens.swift` in a few hundred lines of `Canvas`, `Path` and gradient.

That matters to the comparison: every third-party runtime below is being asked to
draw shapes the app already draws, so its cost is **entirely additive**. Apple's
own `Canvas` documentation makes the matching case — immediate-mode drawing
"might provide better performance for a complex drawing that involves dynamic
data", and a `Canvas` exported through `ImageRenderer` is a blessed path
(`developer.apple.com/documentation/swiftui/canvas.md`, retrieved 29 Nov).
`ImageRenderer` is the only rasteriser in the app's CI, and on the founder's own
first mechanical review it costs nothing to keep native.

## 2. Tier A is the discriminator: who can be judged at all

`ImageRenderer` draws only "views that SwiftUI rasterizes directly using its own
drawing primitives… It does not include views whose contents are composited by
Core Animation layers", which render as a placeholder
(`developer.apple.com/documentation/swiftui/imagerenderer.md`). That is a hard
filter, not a preference:

| Path | Judged under `ImageRenderer`? | Evidence |
|---|---|---|
| SwiftUI `Canvas` / `Path` / `Shape` | **Yes** — this is what pass 1–3 already do | `canvas.md` |
| SwiftUI shader effects (`layerEffect` / `colorEffect` / `distortionEffect`) | **Yes**. Shaders are stateless ("no memory of the previous frame, the output relies only on the parameters"), so a fixed elapsed value renders identically every run — feed time in, don't ask the clock | WWDC26 session 322 |
| `CAShapeLayer` / Core Animation | **No** — composited by CA, placeholder | `imagerenderer.md` |
| **Lottie** (lottie-ios 4.6.1, 13 Jun 2026) | **Only via the main-thread engine**; the default Core Animation engine is CA-composited. 4.6.1 added `staticRendering` "for snapshot testing" (PR #2642) | `github.com/airbnb/lottie-ios/releases` |
| **dotLottie** (v0.18.0, 19 Nov 2026) | Unknown; `DotLottieAnimationView` is a player view, not a SwiftUI primitive. Rust core + ThorVG, now **software-only** — WebGPU was removed and took ~6.6 MB with it | `github.com/LottieFiles/dotlottie-ios/releases` |
| **ThorVG Swift** (wrapper over ThorVG v1.1.0) | **Yes**, and by construction: `LottieRenderer(...).render(frameIndex:)` writes into your own buffer — no frame clock, no GPU readback | `github.com/thorvg/thorvg.swift` |
| **Rive** (rive-ios 6.31.0, 24 Nov 2026) | **Undocumented.** No public offscreen-render API in the collected material. Treated as "not proven" | `github.com/rive-app/rive-ios` |
| **Spine** (spine-ios 4.3, Metal) | **Yes**: `SkeletonDrawableWrapper.renderToImage(size:boundsProvider:backgroundColor:scaleFactor:)` renders the current pose synchronously to a `CGImage` | `en.esotericsoftware.com/spine-ios` |

Consequence: any option whose only raster path is a player view cannot be judged,
which under D-41 means it cannot be iterated at all — three passes, then the
screen ships unseen. Lottie as usually deployed, and Rive unproven, both risk that.

## 3. Sizes, prices, and the Linux question

| | Added download size | Licence | Authoring on **Linux** |
|---|---|---|---|
| Native (Canvas + shaders) | **0** | — | n/a — it is Swift and `.metal` source, both text |
| Rive | **+1.88 MiB** download / +4.76 MiB installed, measured on a signed device-thinned minimal app after 6.27.0's symbol hiding (15 Sep 2026) | Runtime MIT, no royalties | **Yes.** CLI runs on Linux x86_64, builds and previews **offline and signed out**; a project is "a folder of text and assets, so it diffs and reviews with the rest of your code" (`rive.app/docs/cli/getting-started`) |
| Lottie | ~8 MB precompiled XCFramework (`lottie-spm` pointer) | Apache-2.0 | No first-party editor; export is After Effects / Sketch |
| Spine | Not published | Editor $69 / $379 one-time; **$500K revenue cliff into Enterprise**; editor stops working at expiry | **Yes**, the editor runs on 64-bit Linux |
| ThorVG | Not published; dotLottie's 6.6 MB WebGPU removal is the nearest proxy | MIT | n/a — renders Lottie files authored elsewhere |

Rive's 1.88 MiB is the only figure in the field expressed as a real app delta, and
it is the number to hold any vendor claim against. Note also that Rive regressed
frame pacing for two releases — ProMotion fell from 120 to ~90 fps between 6.29.0
and 6.31.0, restored 24 Nov 2026 — which is the argument for pinning a version
and tracing on device rather than trusting a category.

**Lazy-loading is closed as an option.** On-Demand Resources are deprecated as of
iOS 27: from early 2027 App Store Connect "will no longer accept uploads
containing On-Demand Resources from new apps or apps that have never used this
feature" (`developer.apple.com/help/app-store-connect/.../on-demand-resources-size-limits`,
retrieved 29 Nov). A runtime cannot be deferred behind an ODR tag.

## 4. What the evidence does not say

- No primary benchmark of `Canvas` vs `CAShapeLayer` vs SpriteKit vs Metal on
  iPhone 15-class hardware was found. No ranking among native paths should be
  asserted on this evidence.
- Rive's offscreen/deterministic rendering path is **not documented** in anything
  retrieved. If Rive is ever a real candidate, that is the first thing to test,
  not the last.
- Apple's "Understanding and improving SwiftUI performance" page is
  JavaScript-gated and returned only its meta-description.

## 5. What this reduces to

Three questions, in the order they bind:

1. **Can it be judged?** If the screen cannot be rasterised deterministically in
   CI, it cannot be reviewed within D-41's three passes. This eliminates more than
   it keeps, and it is why the native path is currently the only one that has
   been *seen*.
2. **Does it earn its megabytes?** Drawing shapes in Swift costs zero; Rive costs
   1.88 MiB and a pinned version; Spine costs a licence and per-seat terms. A
   library has to remove a real task — hand-authored motion, a designer's file,
   physics — and there is no such task on the board.
3. **Who authors?** The founder is on Linux and writes words, not rigs. Rive's
   Linux CLI and Spine's Linux editor are the only two that survive this, and
   only Rive's project is text-diffable.

## Sources

Retrieved 29 Nov 2026. `canvas.md` · `imagerenderer.md` · `uigraphicsimagerenderer.md`
· WWDC26 session 322 "Compose advanced graphics effects with SwiftUI" ·
`github.com/rive-app/rive-ios/releases` (6.25.0–6.31.0) · `rive.app/docs/cli/{overview,getting-started}`
· `rive.app/pricing` · `github.com/airbnb/lottie-ios/{releases,README}` ·
`github.com/LottieFiles/dotlottie-ios/releases` (v0.16.2–v0.18.0) ·
`github.com/thorvg/thorvg.swift` · `en.esotericsoftware.com/spine-ios` ·
`esotericsoftware.com/spine-purchase` · `docs.flutter.dev/perf/app-size` ·
`developer.apple.com/help/app-store-connect/reference/app-uploads/on-demand-resources-size-limits`.
