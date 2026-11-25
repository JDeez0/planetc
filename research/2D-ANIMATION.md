# 2D Animated Sprites — Research Notes

**Status: research only. Nothing here is a ratified decision.** No stack is
chosen, no tool is bought, no art is commissioned. This records what the
evidence says, with numbers, so the founder can rule on it later.

Compiled 2026-11-25 from four research runs. Sources cited inline by
`[domain]`; full links at the bottom of each section's source list. Claims
marked **(unverified)** had no substantiating source in the material.

---

## 1. The four ways a 2D animated character actually gets made

These are materially different production pipelines that happen to produce
"an animated character". They differ in who can author them, what they cost,
what they weigh at runtime, and whether the character can react.

### 1.1 Skeletal cutout rig (Rive / Spine / Harmony / Moho)

Art is cut into parts, parented to bones, weighted, then posed on a timeline.
Motion is stored as transforms, not pictures.

- **Duolingo is the reference implementation.** Ten World Characters, 40+
  languages, 100+ courses. They built a viseme factory: generate speech → run
  in-house ASR to get per-word and per-phoneme timings → map phonemes to
  visemes → drive a Rive state machine against the audio clock.
  `[blog.duolingo.com/world-character-visemes]`
- Their stated reasons for Rive: compact file size, clean plug-in to app
  architecture, seamless animator→engineer handoff, and the State Machine
  specifically. `[blog.duolingo.com]`
- Architecture detail (third-party teardown, treat as practitioner
  observation): **layered** state machines — layer 1 body (idle / correct /
  incorrect), layer 2 mouth — so nodding and talking compose instead of
  overriding. **Numeric blend weights 0–100**, not booleans: tween one viseme
  100→0 while the next goes 0→100. **No audio in the file** — the `.riv` is a
  pure state machine; audio and timing JSON are separate payloads fired against
  the audio clock. Lily's Video Call = 8 head × 8 body = 64+ combinations in
  under 1 MB. `[github.com/mostlyerror/learnings]`
- The organisational invention is the **creative technologist** — a role between
  design and engineering, explicitly hired to become a Rive expert, because
  "we don't have the resources of an established game studio with hundreds of
  technical directors." `[rive.app/blog/creative-technologists-duolingo]`
- Handoff is four steps: animators build timelines in Rive → creative
  technologists build state-machine logic beside them → they write **spec
  documentation on inputs** → they hand over the docs and the interactive
  asset and explain the nuances. Documentation is treated as evergreen.

**Rig mechanics (as implemented in Rive):** bones can transform a child, deform
a vector path by weighting vertices *and Bézier handles*, or deform a raster
image via a mesh whose vertices are bound to bones. Weights always total 100%;
vertices near a joint get influence from both neighbours; Auto-Weights exists
but Smooth/Blend/Influences (1–4 bones per vertex) are the manual controls.
`[rive.app/docs/editor/manipulating-shapes/bones]`,
`[rive.app/docs/editor/manipulating-shapes/meshes]`

**Practical rig rules that show up repeatedly:**
- Add a *hide* state and prove it returns to the start pose.
- One-shot pose beats a long loop for static idle.
- Test at full speed, always — that is the only meaningful test.

### 1.2 Frame-by-frame sprite sheet

Pictures, packed into an atlas. The most direct pipeline and still correct for
pixel art and for anything where the drawing *is* the look.

- Cost model is brutal and worth stating plainly: size scales with
  **frames × pixels × bytes-per-pixel**. A 1024×768 RGBA8 sheet is 3 MiB
  decoded; 2048² is 16 MiB; 4096² is 64 MiB. A full mip chain adds ~33%.
  `[framesprite.com/guides/mobile-sprite-texture-memory-budget]`
- Compressed PNG/WebP reduces *download*, not *GPU memory* — the bytes are
  expanded to RGBA at load. Hardware formats (ASTC / ETC2) keep the texture
  compressed in GPU memory: a 2048² atlas lands ~1–4 MB depending on block
  size. Block sizes 4×4→12×12 trade quality against bits per pixel (0.89–8 bpp).
  `[codeandweb.com/texturepacker/documentation/texture-compression]`,
  `[developer.android.com/games/optimize/textures]`
- Atlas packing controls that matter on mobile: max size (1024 UI / 2048
  default / 4096 hero only, and many budget phones silently downsample 4096),
  **2 px padding** for HD art to stop bleed at fractional UVs, 1 px extrude,
  premultiplied alpha or ReduceBorderArtifacts to kill dark halos, trim ON for
  characters but OFF for uniform tile grids, POT for mipmapping.
  `[codeandweb.com/texturepacker/documentation/texture-settings]`
- Measured payoff of atlasing: a side-scroller going from 74 loose PNGs to
  three atlases dropped draw calls **68 → 14** and cut CPU render time ~4× on a
  Snapdragon 700-class device with identical shaders and node tree.
  `[ilovesprites.com/blog/texture-atlas-mobile-godot-cocos-guide]`
- The failure mode nobody catches: ignoring `spriteSourceSize`/trim metadata
  causes jitter relative to pivots. `[ilovesprites.com]`

### 1.3 Vector / After Effects → Lottie / dotLottie

Linear animation. Excellent for loaders, icons, marketing moments; awkward for
a character that must react.

- **The supported-feature matrix is the whole story.** Per Airbnb's own docs:
  expressions are web-only (Airbnb Android/iOS players ignore them); luma and
  luma-inverted mattes are unsupported on Android/iOS/Windows and unknown on
  web; merge paths work on Android/Windows but not iOS or web; Fill/Stroke/
  Tint/Tritone layer effects are web-only; Gaussian blur is Android-only;
  drop shadows are Android+iOS only; text glyphs unsupported on iOS.
  `[github.com/airbnb/lottie/blob/master/supported-features.md]`
- Size scales with duration and keyframe density, not with authored rules: a
  2 s loop ≈ 2 KB JSON + 46 KB player; a 10 s multi-layer piece reaches
  hundreds of KB and real files pass 1.3 MB before the player.
  `[ae2css.com/guide/lottie-limitations]`
- dotLottie now carries state machines: states, transitions, guards
  (`Equal`/`NotEqual`/`Greater`/…), context variables, pointer and completion
  events. Cost stated as **1–5 KB per machine**, 0.5–2 KB per theme; guidance is
  keep state count under 10; event posting is synchronous so don't loop it.
  `[docs.lottiefiles.com/en/format/dotlottie/interactivity]`
- One renderer for consistency: newer dotLottie players share **ThorVG**, so
  platform output matches better than the old per-platform players.

### 1.4 Hybrid and engine options

- **Vector rig + raster face textures** in one artboard (Rive supports mixing).
  Vector for the body so it stays resolution-independent; raster for texture
  and painterly detail.
- **Runtime-switched fidelity:** ship a vector artboard for capable devices and
  a raster/reduced-motion artboard for low-end. Rive's own best-practice docs
  recommend exactly this and also recommend a reduced-motion artboard path.
  `[rive.app/docs/getting-started/best-practices]`
- **Unity as a Library (UaaL):** a real game engine embedded in a native app.
  Cost is honest and large: string-message bridges are untyped
  (`UnityPlayer.UnitySendMessage("AvatarRoot","SetExpression","happy")`),
  GameObject must be active, structured payloads need a convention, and return
  values need request-ID correlation on both sides — i.e. you are building an
  RPC layer. Base size: an empty Unity project is ~20 MB App Store, ~12 MB with
  code stripping. `[unity.com/features/unity-as-a-library]`,
  `[tech.anotherball.com/en/2026-10-16-uaal-bridge-codegen]`,
  `[docs.unity.com/…/player-size-optimization]`

---

## 2. What each runtime weighs and costs

All figures below are as published by the vendors or by Apple/Android docs;
vendor-sourced numbers are marked.

| Option | App-size impact | License | Notes |
|---|---|---|---|
| **Rive** | iOS +1.67 MB download / +4.66 MB install; Android arm64 +2.40 / +7.03 MB; armv7 +2.32 / +6.00 MB (App Thinning, vendor) `[rive.app/docs/runtimes/runtime-sizes]` | Runtimes MIT, **no royalties or runtime fees** | Editor: Free $0 (splash screen, 50 publishes/mo); Cadet $9/seat/mo annual ($17 monthly), 3 seats; Voyager $32 ($49), 25 seats; Enterprise $120, contractually required above **$10M** annual revenue. CLI build/preview/Test is free and unlimited offline; only publish/push counts. `[rive.app/pricing]` |
| **Spine** | JSON or binary skeleton + texture atlas; runtime is small but not published as a single number in this material | Editor one-time: Essential **$99** ($69 promo), Professional **$449** ($379). Hard gate: **> $500K revenue requires Enterprise**, and exceeding it *terminates* the license. | Runtimes ship with full source; each product's users technically need an editor license. Publicly states runtimes **collect no data**. `[esotericsoftware.com/spine-editor-license]` |
| **Lottie / dotLottie** | Depends on file; player is small, ThorVG shared core | Runtimes free; LottieFiles $9.99/user/mo annual individual, $24.99 team | Downloaded community files are under the Lottie Simple License: commercial use OK, **share-alike on the animation**, no building a competing library `[lottiefiles.com/page/license]` |
| **SpriteKit** | Zero added dependency (system framework) | Free | Batching rules below |
| **SwiftUI Canvas + TimelineView** | Zero | Free | Immediate mode; no built-in accessibility or hit testing |
| **Compose draw/graphicsLayer** | Zero | Free | Draw-phase reads avoid recomposition |
| **Flame (Flutter)** | Impeller is default on iOS and Android API 29+ | Free | Allocation/pooling discipline required |
| **RN Skia / Reanimated** | Adds a graphics dependency | Free | Bridge/JSI is the bottleneck, not Skia |
| **Unity UaaL** | ~12–20 MB before art | Free (Unity terms) | Real engine, real integration cost |

**Rive vs Spine, in their own comparison** `[rive.app/rive-vs-spine]`: Spine
puts animation choice in *your code* (AnimationState API); Rive puts it in the
*file* (State Machine). Spine has a physics constraint for hair/cloth; Rive has
none and expects scripted springs. There is **no Spine importer into Rive** — a
Spine rig must be rebuilt from the original art.

**Authoring tools outside the two runtimes:** Toon Boom Harmony is
subscription ($31/$79/$143 per month; student $6.75+); exports rigged XML
(game bones only, cutters limited to one per sprite, lighter for mobile) or
frame-by-frame JSON sprite sheets (heavier). `[helpcentre.toonboom.com]`
Moho is perpetual ($399 Pro / $59 Debut) with Smart Bones, Vitruvian Bones,
Liquid Shapes, and a new live webcam/gamepad performance mode.
`[moho.lostmarble.com]` Aseprite is $19.99 and is the pixel-art default; the
GPL was replaced by a EULA in Aug 2016 — you may sell art made with it and copy
the binary across your own machines, but redistribution needs a license.
`[aseprite.org/faq]`

---

## 3. Frame budgets — the arithmetic you design against

- 60 Hz = **16.6 ms**; 120 Hz = **8.3 ms**; reserve ~6 ms for compositing, so
  target ~10 ms on ProMotion. `[swiftcrafted.dev]`
- ProMotion rate ladder (iPhone supports all): 120(8ms) 80(12) 60(16) 48(20)
  40(25) 30(33) 24(41) 20(50) 16(62) 15(66) 12(83) 10(100). iPad Pro:
  120/60/40/30/24/10 only. **The app cannot force a refresh rate** — Core
  Animation arbitrates. `[developer.apple.com/…/support-promotion-displays.md]`
- Above 60 Hz on iPhone requires **`CADisableMinimumFrameDurationOnPhone` = YES**
  in Info.plist. Drive motion from `targetTimestamp`, not `timestamp`; working
  time = `targetTimestamp − CACurrentMediaTime()`. Overrunning means the next
  interval gets **no callback at all**. `[same]`
- Apple's own hint table is effectively a power policy: high-impact transitions
  (`80...120, preferred 120`) used *sparingly*; alpha/colour shifts and small
  movements → default; slow primitives (clock, progress bar) → `8...15`,
  `15...24`, or `30...48` with preferred 0.
- Android: 16 ms at 60, 11 ms at 90, 8 ms at 120. A frame 1 ms over is not late,
  it is **discarded** by Choreographer — that is jank. 16–700 ms = slow frame;
  >700 ms = frozen frame; >5 s = ANR. `[developer.android.com/topic/performance/issues/render]`
- Rule of thumb from Apple: fast objects crossing the screen need high refresh;
  a small in-place rotation usually looks fine at 30.

---

## 4. Per-stack rendering, with the costs that actually bite

### iOS

- **SpriteKit / `SpriteView`** (SwiftUI wrapper, `preferredFramesPerSecond`,
  `shouldRender` closure, `.options`, `.debugOptions`). Batching: nodes sharing
  an `SKTexture` draw in one call; subrects of the same texture batch; nodes
  from one `SKTextureAtlas` batch; **`zPosition` breaks batching** unless
  `ignoresSiblingOrder` is on. `shouldCullNonVisibleNodes` still enumerates
  every node, so manual `removeFromParent()` is the fast cull. Enable
  `showsDrawCount` / `showsNodeCount` / `showsFPS` first, always.
  `[developer.apple.com/documentation/spritekit/maximizing-node-drawing-performance.md]`
- **Canvas + TimelineView.** One draw closure instead of N views: 500 stars as
  `Circle()` views = 500 layout passes; in one Canvas = one closure. Visible
  cost difference appears around **~200 shapes** (iPhone 15 Pro test).
  `[swiftcrafted.dev/article/swiftui-canvas-timelineview-…]`
  - Biggest trap: re-resolving SF Symbols / Images / Text every frame. A shipped
    meditation app doing this dropped to **24 fps on an iPhone 12**. Fix:
    `context.resolveSymbol(id:)` once per draw.
  - `.drawingGroup()` ≈ **3× throughput** on dense scenes, at ~**13 MB** per
    full-screen layer (6.7" at 3×), resident while on screen.
  - Set `context.opacity` once per batch, not per fill; `.plusLighter` fakes
    additive glow without a composited layer.
  - Canvas has **no per-element accessibility and no hit testing** — use
    `.accessibilityRepresentation` and `SpatialTapGesture` + path hit tests.
  - TimelineView in a recycled cell: SwiftUI may not pause it offscreen — gate
    on appear/disappear or scenePhase.
  - `.animation(minimumInterval: 1/60)` on a 120 Hz iPad caps the cadence and
    reads as judder.
- Blurry Canvas on Retina is almost always a 1 pt stroke at a non-integer
  position: offset by 0.5 pt or use `lineCap: .square` at integer coordinates.

### Android

- `Canvas` in Compose is just `Modifier.drawBehind`. The performance distinction
  that matters: reading animated state in `Modifier.background(color)`
  **recomposes every frame**, while `Modifier.drawBehind { drawRect(color) }`
  reads it in the draw phase — compose and layout are skipped entirely.
  `Modifier.graphicsLayer` records draw instructions into a RenderNode that can
  be re-issued without re-running app code; `alpha < 1f` forces an offscreen
  buffer unless `CompositingStrategy.ModulateAlpha`.
  `[developer.android.com/develop/ui/compose/graphics/draw/modifiers]`
- `drawWithCache` caches `Brush`/`Shader`/`Path` while size and read state are
  unchanged — but only use it when there is something to cache, or you pay for
  an extra lambda allocation. Same page.
- Lazy lists: stable `key` and `contentType` or you recompose the whole list;
  `itemsIndexed` not `indexOf`; hoist `LocalContext`/`LocalDensity` reads;
  `cacheWindow` tuning matters when items exceed 50% of the viewport.
  `[developer.android.com/develop/ui/compose/performance/bestpractices]`
- `SurfaceView` composited by SurfaceFlinger, not the app; `TextureView`
  always composites with GLES, so **updating it can force other views to
  redraw**. `[source.android.com/docs/core/graphics/architecture]`
- (unverified) No measured benchmark in this material for AGSL `RuntimeShader`,
  `AnimatedVectorDrawable`, or `MotionLayout` at specific sprite counts.

### Flutter

- **Impeller is the only renderer on iOS** and the default on Android API 29+;
  precompiled shaders, no runtime shader compilation, explicit caching. Skia is
  gone on iOS. `[docs.flutter.dev/perf/impeller]`
- Flame: allocation is the classic killer — one `Vector2` + one `Paint` per
  component × 100 components × 60 fps = **6,000 allocations each per second**.
  Reuse members. `CollisionType.passive` skips pairwise checks entirely.
  `ComponentPool` (LIFO, `acquire()`, auto-release on `removeFromParent()`,
  reset state in `onMount`) for bullets and particles.
  `[docs.flame-engine.org/latest/flame/other/performance.html]`

### React Native

- The bottleneck is the **bridge/JSI**, not Skia. Budget maths: 12 ms JS + 10 ms
  rasterising a blur on a low-end Android = 22 ms, over the 16 ms limit.
  `[ainexusdaily.vercel.app/…-defending-the-16ms-frame]`
- Concrete wins from that case study: `Skia.makeMutable`/`useValue` instead of
  `useState`/`useSharedValue` for frame-rate data; build paths in
  `useComputedValue` so a reference crosses the bridge, not an array; draw
  static background into an `SkPicture` in `useMemo` — **140 → 12 draw calls per
  frame**; CI gate at p95 frame time on a named low-end device.
- Reanimated ceilings: **≤100 animated components on low-end Android, ≤500 on
  iOS**. Never read a `SharedValue` on the JS thread. Prefer
  `ANDROID_SYNCHRONOUSLY_UPDATE_UI_PROPS` /
  `IOS_SYNCHRONOUSLY_UPDATE_UI_PROPS` (4.0/4.2+) for transform/opacity-only
  updates. Debug builds are not representative.
  `[docs.swmansion.com/react-native-reanimated/docs/guides/performance]`

---

## 5. What makes motion read as *smooth* rather than cheap

The evidence splits this into five separate problems, often conflated.

**(a) Resolution and sampling.** Vector output has no resampling. Raster needs
@2x/@3x assets sized to the largest on-screen size (a 128 pt character does not
need 1024 px source frames unless camera zoom or rotation justifies it), and
`filter=nearest` for pixel art vs `linear` for smooth scaling. Half-pixel
alignment is the fix for shimmer; pixel-snapping transforms and vertices, and
quantising camera position to integers, is the Godot version of the same rule.
`[bugnet.io/blog/…-subpixel-flicker]`

**(b) Timing.** Blink vocabulary, in frames, is the most transferable craft
data found: regular blink **2 close / 1 hold / 3 open**; fast blink **2 / 0 / 3**;
long blink **3 / 2 / 4**; eye batting **1 / 2**; eye darts **3 frames**
(start, transition, end); change of point of interest **3–4 frames**.
`[bloopanimation.com/blinking-animation]` Blinks are not random: a fast head
turn almost always produces one, and a blink covers a change of thought.

**(c) Smear frames.** The typology is directly usable: *elongated inbetweens*,
*multiples*, *duplicated smears*, *smear trails*, *blobs*. Purpose is threefold
— fake motion blur without the camera, make fast motion trackable by showing
direction, add impact. Risk is overuse: a smear that looks wrong on one frame
can be perfect at full speed, and vice versa. `[en.wikipedia.org/wiki/Smear_frame]`

**(d) Frame pacing.** Mismatch between animation cadence and display cadence is
what people call "janky" even when every frame renders in time. Hence: drive
from the display clock (`targetTimestamp`, `Choreographer`, Impeller, worklets),
never from a timer, and never request 120 when the work can only hold 60.

**(e) Composition.** Layered, blended, numeric-weight animation is what makes a
character feel alive rather than switched: breathe + blink + head-tilt running
concurrently, mouth blending 100→0 against the audio clock. Booleans produce
popping; the Duolingo architecture is explicitly built to avoid it.

**Not substantiated here:** frame cross-fade / in-between interpolation between
discrete sprite frames as a *measured* technique. The logic is sound (blend two
frames at 50% to double the apparent rate), but no source in this material
tested it. Treat as an experiment, not a fact.

---

## 6. Art production — the half that decides whether it looks professional

### Design for the size it will be seen at

- **Silhouette first.** Fill the character solid black; if it still reads and
  still feels like *that character*, the design works. Workflow: lasso in
  polygon mode, bold shapes, repeat with variations, protect negative space
  between arm and torso, resist detailing. Mental model: an action figure or a
  chess piece. `[pixelsanctuary.com/tutorials/character-design-silhouette]`
- **Shape language:** circles = soft/innocent, squares = solid/strong,
  triangles = aggressive/unstable. The advanced move is deliberate blending — a
  square body with circular features reads "gentle giant".
- **Duolingo's own account** `[blog.duolingo.com/shape-language-duolingos-art-style]`:
  mission-critical shapes get space to silhouette cleanly; the rule is *the
  fewest details needed to get the point across*, because too few confuses and
  too many destroys readability at a glance. Their move from painting
  hi-res raster to mathematically defined vector curves was explicitly a
  **speed** decision — a few designers had to produce hundreds of vocabulary
  illustrations a year.
- Animated skill icons became attention-grabbers "in their own right" because
  the eye prioritises motion and learners watched the whole loop instead of
  glancing at a still. That is the argument for animation in a UI, from the
  people who measured it.

### The two reference artifacts

**Turnaround sheet** — the thing that keeps a character identical across dozens
of animations and several artists. Build order `[ezcharacter.com]`:
1. construction guide (break into circles/ovals/rectangles anyone can rebuild)
2. **8 angles at 45°** (mascots appear at angles, not just front-on)
3. do/don't page (correct proportions beside deliberately wrong ones)
4. brand-colour-only version with Pantone codes — no colour ambiguity, ever
5. signature pose library, 5–8 approved poses
Pro tips that matter: write proportions numerically ("head is 2× body width,
legs are 0.8× head height"), specify a **minimum legible size**, and require the
character to work as a single-colour silhouette.

**Expression sheet** — 8 is standard (neutral, happy, sad, angry, surprised,
fearful, disgusted, confident); 12 adds smug, embarrassed, exhausted,
determined. `[ezcharacter.com/how-to/design-character-expression-sheet]`
- **Neutral is the most important face**, because it is the baseline everything
  interpolates from.
- **Mouth reads more emotion at thumbnail size than eyebrows.** Call the mouth
  state out explicitly.
- Lock the head tilt across the row or the sheet reads as eight different
  characters.

### Rig-first vs cut-up-illustration — the biggest production fork

Spine's asset-cutting doctrine is effectively a rig-first design law, and it
applies whether or not you use Spine
`[esotericsoftware.com/blog/How-to-cut-your-assets-for-animation]`:
- **Draw hidden parts.** If hair is partly behind the head, draw all of it, or
  rotation reveals a gap.
- **Round the ends of overlapping joints** — as close to a circle as possible;
  this is what allows rotation without gaps.
- **Draw parts straight, not bent.** A straight image can bend either way; a
  pre-bent one only bends well in one direction. For always-curved things
  (wavy hair), draw the most relaxed state.
- **No diagonals** — they waste atlas space and break grid generation.
- **One part per layer**, front and back on separate layers with the
  connecting point drawn on both and weighted identically.
- **Include the outline above and below the limb it crosses**, so the forearm
  can overlap the upper arm without merging.
- PSD import + **layer-name tags** is the production-grade pipeline;
  document colour space must be RGB, not CMYK, or exports go dull.

If the character is drawn as an illustration and then cut up, you inherit every
one of these as a defect: gaps at joints, hidden parts missing, wrong bend
direction, diagonal layers that pack badly.

### Faces and mouths

- **Visemes: 8–12 is the standard range.** The VRChat/Oculus set is a fixed 15:
  sil, pp, ff, th, dd, kk, ch, ss, nn, rr, aa, e, i, o, u.
  `[wiki.vrchat.com/wiki/Visemes]`
- Preston Blair shapes remain the practical English library. Rules that read as
  quality: closed-lip sounds need a real seal (an "almost closed" mouth reads as
  mumbling); rounded vowels need forward projection, not just a smaller opening;
  F/V is the easy quality check — upper teeth must meet lower lip.
  `[blog.lunabloomai.com/mouth-shapes-for-lip-sync]`
- Duolingo designed **20+ mouths per character**, each character's shapes
  following their personality, and considered "does it look believable when
  animated" the most critical design question. `[blog.duolingo.com]`
- Timing beats library size: most weak lip-sync fails on dead timing, not a
  wrong mouth. Plosives need the closure to register before release; lips
  should prepare slightly before the audio peak and the jaw settle after.

### Consistency and versioning

- A style guide is a **QC tool** as much as an art document: approval
  checkpoints at concept review, 25% production milestones, and final; version
  control with change logs; quarterly review; visual annotation rather than
  written notes. `[educationalvoice.co.uk/animation-style-guide]`
- **Binaries cannot merge.** One pixel changed in a PSD commits the whole file;
  a 500 MB file committed ten times without LFS grows `.git` by 5 GB. The
  answer is **Git LFS + exclusive locks**, or Perforce/Plastic for bigger
  teams, with a single source of truth so code and assets land in the same
  commit. `[anchorpoint.app/blog/version-control-for-binary-files]`

---

## 7. Team shape and the failure that leaves animation unfinished

The documented role split `[rive.app/blog/creative-technologists-duolingo]`:
animator builds motion → creative technologist builds state-machine logic and
writes the input spec → engineer loads the file and binds inputs. The engineer
should never be re-creating animation in code.

The recurring failure modes in the evidence:
1. **Rig scope creep.** "Don't include things you'll see once in an episode —
   aim for the 90% of stuff seen in 90% of scenes." Rotating rigs specifically
   warn against 50 frames of in-between rotation that will never be used.
   `[learn.toonboom.com/modules/planning-a-rotating-rig]`
2. **Toolchain fragmentation.** Code in git, assets in Dropbox, and the project
   silently drifts out of sync. `[anchorpoint.app]`
3. **Budgeting seats but not publishes** — the Rive CLI allowance is the moment
   work leaves the machine, and hitting 50/month on Free pauses publishing
   until reset.
4. **Polishing the wrong surface.** Animated skill icons in Duolingo came from
   a high-ROI screen, not from "let's animate everything."

**Not substantiated:** how long a 2-second loop actually takes in hours. No
source gives it. Any number quoted elsewhere is invented.

---

## 8. Legal and store compliance

- **App size:** uncompressed iOS/iPadOS max **4 GB**; `__TEXT` executable max
  **500 MB**; watchOS 75 MB. App Clips: **100 MB** on iOS 17+ (digital
  invocations only), 15 MB on iOS 16, 10 MB earlier.
  `[developer.apple.com/help/app-store-connect/reference/app-uploads/maximum-build-file-sizes]`
- **On-Demand Resources are deprecated as of iOS 27** and App Store Connect
  stops accepting new ODR uploads in early 2027; migrate to **Background
  Assets**. ODR limits for reference: 4 GB bundle / 8 GB per pack / 1000 packs /
  70 GB hosted (iOS 18+). `[…/on-demand-resources-size-limits]`
- **Privacy manifest (`PrivacyInfo.xcprivacy`)** is triggered by data
  collection, tracking domains, or required-reason API use — **not** by the
  presence of an animation format. A third-party SDK must ship one if Apple
  lists it or if it collects data / contacts tracking domains.
  `[developer.apple.com/documentation/bundleresources/privacy-manifest-files.md]`
  Spine states its runtimes "do not and shall not collect data of any kind."
  (unverified) Rive makes no equivalent public claim in this material.
- **App Review hooks that touch characters and rewards**
  `[developer.apple.com/app-store/review/guidelines]`:
  - Kids Category: no links out, no purchasing opportunities, no third-party
    analytics or ads without a parental gate; metadata cannot imply
    "for kids" outside the category.
  - Unlocking features or content requires **in-app purchase** — no license
    keys, QR codes, or crypto. Purchased currency may not expire; restorable
    purchases need a restore path.
  - **Loot boxes and randomized paid items must disclose odds before purchase.**
    A celebration animation over a randomized paid unlock is fine; the odds
    obligation attaches to the item.
  - Apps may not download or execute code that changes features — relevant if
    animation content is fetched and interpreted at runtime rather than
    compiled in.

---

## 9. The honest gaps

Named so they don't get mistaken for coverage:

- **No first-party Finch or Headspace art-direction account.** Finch appears
  only as a work credit (`[bellaalfonsi.com/work/finch-character-animation]`);
  Headspace only as "uses Lottie." Duolingo is the only documented first-party
  pipeline.
- **No independent frame-rate benchmarks** for SpriteKit at N sprites, Metal vs
  SpriteKit for 2D, AGSL/AVD/MotionLayout, Flame at N sprites, or Rive-on-Flutter
  memory. Every Rive-vs-Lottie number here is vendor-published.
- **No measured sprite frame cross-fade / interpolation technique.**
- **No production-hour data** per loop.
- **Rive's data-collection posture** is absent from its pricing/docs pages.
- **Duolingo's haptics** remain undocumented (from an earlier pass).
- Rive's own comparison pages are vendor-published and dated Oct 2026; treat
  Lottie characterisations as claims, not measurements.

---

## 10. The three axes that actually decide this

Not a recommendation — the questions the decision reduces to:

1. **Where does the interaction logic live?** In the file (Rive state machine,
   dotLottie manifest) or in app code (Spine `AnimationState`, SpriteKit
   actions, Compose state)? In-file means designers ship behaviour and the
   engineer binds inputs; in-code means every behaviour change is a code change.
2. **Vector or raster at runtime?** Vector is resolution-free and scales to any
   DPR with no resampling, at a per-frame path-math cost; raster is predictable
   and cache-friendly, at a memory cost that scales with pixels × frames.
3. **How many platforms?** One native platform makes the system frameworks
   (SpriteKit, Compose draw, SwiftUI Canvas) free and sufficient. Two or more
   pushes you toward a cross-platform runtime, and that decision costs 1.7–7 MB
   of binary plus a vendor relationship.

The one thing the evidence is unambiguous about, independent of all three:
**layered, numerically blended, display-clock-driven animation is what separates
"professional" from "cheap."** Everything else is a packaging choice.

---

## Sources

Apple / Android / framework docs (primary):
`developer.apple.com/documentation/quartzcore/optimizing-iphone-and-ipad-apps-to-support-promotion-displays.md` ·
`developer.apple.com/documentation/spritekit/maximizing-node-drawing-performance.md` ·
`.../maximizing-texture-performance.md` · `.../spritekit/spriteview.md` ·
`developer.apple.com/documentation/swiftui/canvas.md` ·
`developer.apple.com/documentation/bundleresources/privacy-manifest-files.md` ·
`developer.apple.com/app-store/review/guidelines` ·
`developer.apple.com/help/app-store-connect/reference/app-uploads/{maximum-build-file-sizes,on-demand-resources-size-limits}` ·
`developer.android.com/develop/ui/compose/graphics/draw/modifiers` ·
`developer.android.com/develop/ui/compose/performance/bestpractices` ·
`developer.android.com/topic/performance/issues/render` ·
`developer.android.com/games/optimize/textures` ·
`source.android.com/docs/core/graphics/architecture` ·
`docs.flutter.dev/perf/impeller` ·
`docs.flame-engine.org/latest/flame/other/performance.html` ·
`docs.swmansion.com/react-native-reanimated/docs/guides/performance`

Vendor / tooling:
`rive.app/{pricing,docs/account-admin/pricing,docs/runtimes/runtime-sizes,docs/getting-started/best-practices,docs/editor/manipulating-shapes/{bones,meshes},blog/{creative-technologists-duolingo,rive-as-a-lottie-alternative,vector-raster-or-both},rive-vs-spine}` ·
`esotericsoftware.com/{spine-editor-license,spine-purchase,spine-runtimes,spine-metrics,spine-runtime-architecture,spine-json-format,blog/How-to-cut-your-assets-for-animation}` ·
`docs.lottiefiles.com/en/format/dotlottie/interactivity` ·
`lottiefiles.com/{pricing,page/license}` ·
`github.com/airbnb/lottie/blob/master/supported-features.md` ·
`helpcentre.toonboom.com` · `learn.toonboom.com/modules/planning-a-rotating-rig` ·
`moho.lostmarble.com/products/moho-pro-14` · `aseprite.org/faq` ·
`unity.com/features/unity-as-a-library` · `docs.unity.com/en-us/engine/current/manual/platform-specific/iphone/…` ·
`codeandweb.com/texturepacker/documentation/{texture-settings,texture-compression}`

Craft / practitioner:
`blog.duolingo.com/{world-character-visemes,shape-language-duolingos-art-style}` ·
`github.com/mostlyerror/learnings/blob/main/duolingo-animation-architecture.md` ·
`dev.to/uianimation/{how-duolingo-uses-rive…,building-a-duolingo-style-interactive-mascot-in-rive…}` ·
`swiftcrafted.dev/article/swiftui-canvas-timelineview-custom-drawings-animated-graphics-ios-26` ·
`ainexusdaily.vercel.app/article/2026-10-09-defending-the-16ms-frame…` ·
`bloopanimation.com/blinking-animation` · `en.wikipedia.org/wiki/Smear_frame` ·
`wiki.vrchat.com/wiki/Visemes` · `blog.lunabloomai.com/mouth-shapes-for-lip-sync` ·
`pixelsanctuary.com/tutorials/character-design-silhouette` ·
`ezcharacter.com/how-to/{create-turnaround-sheets-mascot,design-character-expression-sheet}` ·
`educationalvoice.co.uk/animation-style-guide` ·
`anchorpoint.app/blog/version-control-for-binary-files` ·
`ilovesprites.com/blog/texture-atlas-mobile-godot-cocos-guide` ·
`framesprite.com/guides/mobile-sprite-texture-memory-budget` ·
`ae2css.com/guide/lottie-limitations` · `bugnet.io/blog/…-subpixel-flicker` ·
`tech.anotherball.com/en/2026-10-16-uaal-bridge-codegen`
