# App-Wide Motion — Research Notes

**Status: research only. Nothing here is a ratified decision.** Companion to
`2D-ANIMATION.md`, which covers character/sprite production. This file covers
motion *throughout* the interface: the system, the choreography rules, the
platform APIs, the costs, and what can actually be verified.

Compiled 2026-11-25. Sources by `[domain]`. **(unverified)** = no
substantiating source in the material; do not quote as fact.

---

## 1. Motion as a token system

Three primitives compose every animation: **duration**, **easing**, and **the
property being animated**. The failure mode of leaving them uncatalogued is
concrete: one component picks 120 ms, the next 150, the next 200, and the app
loses its rhythm. `[alivedise.github.io/frontend-engineering-essentials]`

### Material 3 — legacy scale (still the fallback everywhere)

**16 duration tokens:**

| Tier | Values | Assigned job |
|---|---|---|
| short1–4 | 50 / 100 / 150 / 200 ms | ripple start; small icon; small state change; checkbox/radio/switch |
| medium1–4 | 250 / 300 / 350 / 400 ms | small expand; **navigation transition**; medium expand; **standard component transition** |
| long1–4 | 450 / 500 / 550 / 600 ms | large expand; complex component; **route/page**; full page |
| extra-long1–4 | 700 / 800 / 900 / 1000 ms | hero; staggered groups; complex orchestration; maximum |

Quick reference: primary easing **Emphasized**, standard duration **300 ms**,
working range **50–1000 ms**. `[designref.ai/design-systems/material-design/motion]`

**Six curves:**
- Emphasized `cubic-bezier(0.2, 0, 0, 1.0)`
- Emphasized Decelerate `cubic-bezier(0.05, 0.7, 0.1, 1.0)`
- Emphasized Accelerate `cubic-bezier(0.3, 0, 0.8, 0.15)`
- Standard `cubic-bezier(0.2, 0, 0, 1.0)`
- Standard Decelerate `cubic-bezier(0, 0, 0, 1.0)`
- Standard Accelerate `cubic-bezier(0.3, 0, 1.0, 1.0)`

Exposed as CSS custom properties in `@layer md.sys.motion` as
`--md-sys-motion-easing-*` and `--md-sys-motion-duration-*`.
`[github.com/material-components/material-web]`

### Material 3 Expressive — springs (May 2025, the current direction)

Physics-based. Two schemes: **expressive** (opinionated default, hero moments and
key interactions) and **standard** (utilitarian, minimal bounce). A spring is
**stiffness, damping, initial velocity** — and one spring can drive transitions,
button effects and gestures, which is what makes it feel consistent.

Two axes:
- **spatial** — x/y, rotation, size, corner radius. *Overshoots and bounces.*
- **effects** — colour, opacity. *Never overshoots.* (damping ratio 1)

Each comes in fast / default / slow. Token names do not carry the scheme
(`md.sys.motion.spring.fast.spatial`), because the scheme is applied at the
product level. Values differ by device class (wearable / phone / tablet) so
"fast" feels fast on the device.

**Standard scheme (damping / stiffness):**

| | spatial | effects |
|---|---|---|
| fast | 0.9 / 1400 | 1 / 3800 |
| default | 0.9 / 700 | 1 / 1600 |
| slow | 0.9 / 300 | 1 / 800 |

**Expressive scheme:** spatial 0.6/800, 0.8/380, 0.8/200; effects 1/3800,
1/1600, 1/800.

**Compose settle estimates:** expressive spatial 420 / 475 / 655 ms, effects
149 / 230 / 326 ms; standard spatial 229 / 324 / 496 ms (same effects).
`[m3e.kyralabs.dev/foundations/motion]`

**Official web fallback table** (curves that mimic the springs, for when you
cannot run real physics):

| Token | cubic-bezier | duration |
|---|---|---|
| expressive fast spatial | 0.42, 1.67, 0.21, 0.90 | 350 ms |
| expressive default spatial | 0.38, 1.21, 0.22, 1.00 | 500 ms |
| expressive slow spatial | 0.39, 1.29, 0.35, 0.98 | 650 ms |
| expressive fast effects | 0.31, 0.94, 0.34, 1.00 | 150 ms |
| expressive default effects | 0.34, 0.80, 0.34, 1.00 | 200 ms |
| expressive slow effects | 0.34, 0.88, 0.34, 1.00 | 300 ms |
| standard fast spatial | 0.27, 1.06, 0.18, 1.00 | 350 ms |
| standard default spatial | same curve | 500 ms |
| standard slow spatial | same curve | 750 ms |
| standard * effects | as expressive | 150 / 200 / 300 ms |

Coverage: 21 Compose Material components use the physics by default; Android
Views support token-level only; **Flutter unavailable**; web compatible.
`[getbook.com/en/book/material-design-3/styles/motion/overview/specs]`

Critical caveat, stated by the design-system implementer: **a CSS curve cannot
carry velocity into an interruption because it restarts.** Gestures, drags and
fast toggles must use real springs, not transitions. And under
`prefers-reduced-motion: reduce`, spatial tokens snap to duration 0 while effects
fall back to the fast-effects curve. `[m3e.kyralabs.dev]`

### The other systems, distilled

- **Carbon** (IBM): two *styles* rather than one scale — **productive**
  (`cubic-bezier(0.2, 0, 0.38, 0.9)`) vs **expressive**
  (`cubic-bezier(0.4, 0.14, 0.3, 1)`). Entrance `(0,0,0.38,0.9)` /
  `(0,0,0.3,1)`, exit `(0.2,0,1,0.9)` / `(0.4,0.14,1,1)`. Six durations:
  **70 / 110 / 150 / 240 / 400 / 700 ms**, where 70 = button/toggle,
  110 = fade, 150 = small expansion, 240 = system communication & toast,
  400 = large expansion & important notifications, **700 = background dimming
  (the modal scrim)**. Durations are explicitly non-linear in distance.
  `[carbondesignsystem.com/elements/motion/overview]`
- **Atlassian**: semantic-first. Rules are *identify behaviour → map to category
  → apply the semantic token*, never invent one. Ladder: **0 / 50 / 100 / 150 /
  200 / 250 / 400 / 600 ms** (0 = focus, 50 = list-item hover, 100 = subtle
  pressed, 150 = emphasized pressed, 400 = page-level, 600 = onboarding /
  full-screen overlay). Easing: `out.practical (0.4,1,0.6,1)`, out.bold,
  in.practical, inout.bold.
  `[atlassian.design/foundations/motion/applying-motion]`
- **Fluent 2 / Windows**: duration balances sluggish vs abrupt, driven by size
  and travel distance. Four families: enter/exit, elevation, **top level**
  ("a quick fade is preferred over sliding large page-level elements"), and
  **container transform**. Hard values: `ControlNormalAnimationDuration` 250 ms,
  `ControlFastAnimationDuration` 167 ms, `ControlFasterAnimationDuration` 83 ms.
  Entrance `cubic-bezier(0,0,0,1)` ("fast out, slow in" — arrives at extreme
  velocity, meets extreme friction); exit `cubic-bezier(1,0,1,1)` ("slow out,
  fast in" — gains momentum to escape velocity).
  `[learn.microsoft.com/…/motion/timing-and-easing]`
- **Spectrum 2** (Adobe): by *meaning* — **directional** (linear = progress to a
  known destination; diagonal = context switch, potentially disruptive;
  clockwise = holding pattern = indeterminate loading), **interaction**, and
  **wayfinding** (in development). Progress bars = determinate; progress circles
  = indeterminate. Flags RTL and cultural meaning of motion.
  `[spectrum.adobe.com/foundations/behavior/motion]`
- **Polaris** (Shopify): plain utility scale — `--p-duration-0…500` in 50 ms
  steps, plus 5000. Easing: linear, ease-in-out `(0.42,0,0.58,1)`,
  ease-out `(0,0,0.58,1)`, ease-in `(0.42,0,1,1)`, ease `(0.25,0.1,0.25,1)`.
- **Salesforce**: the motion page rendered only its framing line — "restrained,
  trustworthy motion that defers to data, where animation serves clarity, never
  spectacle" — with duration/easing/spring/stagger sections present as nav
  labels only. Their docs now steer to **styling hooks**; design tokens stop
  receiving updates after LWC API 61.0. **(unverified: actual values)**
  `[designmd.co/motion/salesforce]`

### Naming and format

Design Tokens Community Group draft (2025.10) formalises `duration` as
`{value, unit: "ms"|"s"}` and `cubicBezier` as a four-number array with x clamped
to 0–1. A `transition` token bundles `duration` + `delay` + `timingFunction`,
each of which may be an alias — so primitives stay reusable and one token
captures the whole intent at the call site.

Rules that are stated as requirements:
1. **Scale duration by distance/size**, not one universal value — "a sheet that
   slides 400 px should not finish in the same time as a chip that fades in
   place."
2. **Name by intent** (`duration.fast`, `easing.productive-standard`), never by
   raw number, so the value can change without renaming references.
`[alivedise.github.io/frontend-engineering-essentials/motion-tokens]`

**Note:** the widely repeated "six transition patterns" is **not** a published
taxonomy in any of these systems. What exists is orthogonal cuts: style
(productive/expressive), easing role (standard/enter/exit), behaviour category,
directional meaning.

---

## 2. Choreography — the published rules

Carbon is the only system that publishes this as rules:

- **Elements dance on the grid** — motion paths trace lines along the grid and
  *never run diagonally*. `[carbondesignsystem.com/building-blocks/foundations/motion/choreography]`
- **Semantic consistency**: same meaning → same motion. Expanding a table row and
  opening a dropdown both reveal hidden content via a chevron, so both use
  productive style + entrance easing, with *slightly different durations* because
  of size difference.
- **Spatial consistency**: visually similar elements may need *different* motion
  to clarify different spatial locations.
- **Intentional inconsistency**: forward motion = affirmation, reversing the
  entrance motion = cancellation.
- **Stagger: 20 ms per element, total under 500 ms.** Staggering table content
  by 20 ms "significantly reduces cognitive load" — but adjust the delay by
  element count so the total stays bounded.
- **Sequence by stability**, five steps: static shell & nav → static body
  (headers, text, images) → dynamic content (table rows, query results) →
  primary action button → animated content (data visualisations).

Fluent adds **hierarchy** and the over-stagger warning: keep offsets short, vary
them programmatically (start with larger gaps, shorten on repeat loads), account
for the parent's animation when a list sits inside an animated parent. For most
scenarios stagger; non-staggered only for very large groups where staggering
makes it take too long. Important elements get more prominent movement and
longer duration; less significant elements are grouped and synchronised —
"moving elements together can create ambiguity."

### Enter/exit asymmetry — the sharpest craft rule found

Atlassian states it as a principle: **entrances and exits are not symmetrical.**
Entrances orient and establish context; exits confirm dismissal and clear the
way. Concretely: exit is **50–100 ms shorter** and uses a practical rather than
bold curve. Worked examples: flag enter 250 ms `out.bold` vs exit 200 ms
`in.practical`; popup enter 150 / exit 100 ms; modal enter 250 `inout.bold`
(scaling 95→100%) / exit 200 `in.practical` (100→95%).

Carbon adds the subtle exception that separates rule-following from craft: use
**exit** easing when the element is *leaving for good* (speeds up as it goes) —
but if the element **stays nearby, ready to be recalled**, use **standard**
easing instead, so it *slows* as it exits and reads as having come to rest just
outside the view. Canonical case: a side panel.

Fluent's top-level rule: because page-level elements are large, **quick fade,
not slide** — sliding large surfaces creates false hierarchy and disorientation.

---

## 3. Micro-interactions — what has numbers and what doesn't

**Documented:**

| Interaction | Value | Source |
|---|---|---|
| Focus state | 0 ms | Atlassian |
| List-item hover | 50 ms, `out.practical` | Atlassian |
| Subtle pressed / quick exit | 100 ms | Atlassian |
| Emphasized hover / pressed | 150 ms | Atlassian |
| Button, toggle | 70 ms | Carbon |
| Fade | 110 ms | Carbon |
| Micro-interaction band | 90–120 ms | Carbon checklist |
| Ripple start | 50 ms | Material |
| Checkbox / radio / switch | 200 ms | Material |
| Popup enter / exit | 150 / 100 ms | Atlassian |
| Flag enter / exit | 250 / 200 ms | Atlassian |
| Modal enter / exit | 250 / 200 ms, 95↔100% scale | Atlassian |
| Toast / system comms | 240 ms | Carbon |
| Background dimming (scrim) | 700 ms | Carbon |
| Button press | scale down on down-state | Spectrum |

At interaction scale, **simplify the property** — colour for hover/selection
state, fade for show/hide — because "at the interaction level simplicity reads as
speed." (Atlassian)

**Never delay feedback.** Atlassian's rule is a hard one: move focus and fire
screen-reader announcements **at the start** of the animation, not after it
finishes; show errors, confirmations and focus indicators without delay; never
gate critical feedback behind a slow entrance. This is the closest any published
system comes to timing for success/error states.

**Undocumented (do not quote numbers):** error shake, success checkmark draw,
like/heart burst, pull-to-refresh physics, skeleton shimmer cycle, number
counter/odometer, chart grow-in, confetti/particle burst. No design system
publishes these. The recipes in §8 come from practitioner write-ups, not
systems.

---

## 4. Reward and celebration

Duolingo's streak-milestone rebuild is the only detailed published case
`[blog.duolingo.com/streak-milestone-design-animation]`:

- The problem was framed in three parts: make the streak **universal**,
  **celebratory**, **shareable**.
- Research found some new learners *didn't understand the streak at all*; the
  hypothesis was that "keeping the flame alive / being on fire" is not a shared
  cultural metaphor. Early sketches were rejected for being unscalable and not
  universal enough.
- The chosen frame: **milestones as video-game power-ups**, with Duo himself
  physically changing on those days. Hardest part: getting Fire Duo right.
- Solved by the **phoenix** — a bird in profile appears in national iconography
  (US Presidential Seal, German coat of arms), so it reads across cultures while
  keeping the fire metaphor.
- Replaced Duo holding **number balloons** — "cute but not celebratory enough,
  energy-wise."
- The transferable craft note: **timing is everything.** Multiple passes of rough
  animation exploring variations on the idea come *before* refining rhythm and
  energy; those variables matter as much as the design. The final animation only
  emerged after that iteration.
- Third move: a **share card** that lets people save/post the achievement without
  leaving the app.
- Outcomes stated qualitatively (more people keeping streaks, positive social
  reception) with an explicit admission that some wins are hard to measure.

**The structural guardrails**, from the systems literature rather than consumer
apps:
- Carbon reserves **expressive** motion for occasional, important moments —
  precisely so it retains attention and offers "a rhythmic break from the
  productive experience." Alerts and notifications are named as strong cases.
- Apple: add motion **purposefully**, supporting the experience without
  overshadowing it, because "gratuitous or excessive animation can distract
  people and make them feel disconnected or physically uncomfortable."
  `[developer.apple.com/design/human-interface-guidelines/motion.md]`

**Undocumented:** a celebration budget, a celebration-fatigue threshold, particle
counts, or how reward moments are rationed. Finch, Headspace, Waterllama and
Forest have no published celebration craft in this material.

---

## 5. Sound and haptics

**Gap:** Apple's Core Haptics page returned only a JS shell; Duolingo's sound
design system and frequency calibration are **not** in this material; SFX
library licensing (Freesound, Artlist, Soundly) is **not** covered; and no source
gives a measured **audio-to-visual sync tolerance in milliseconds.**

What *is* documented — Android's haptics UX foundation, which is unusually good
`[source.android.com/docs/core/interaction/haptics/haptics-ux-foundation]`:

- **Buzzy vs clear vs rich.** Buzzy vibration is legacy pager/feature-phone
  hardware; it "harms haptic UX by delivering low-quality impressions, like a
  cheap broken phone." Clear haptics signal **discrete state changes** — one
  effect per input event, strong and sharp, not mushy. Rich haptics are
  composable and fine-grained.
- **The sliding-texture lesson**: repeating an effect while a finger slides
  requires each repetition to be *crisp and subtle* — a buzzy effect wipes out
  the intervals and the result is one long buzz; insufficiently subtle amplitude
  lets perceived energy **accumulate** through repetition into overwhelming
  haptics at the end. Use `CLOCK_TICK` / `TEXT_HANDLE_MOVE`, or compose
  `PRIMITIVE_CLICK` + `PRIMITIVE_TICK` sequences via `addPrimitive` with scale
  and delay (`CAP_COMPOSE_EFFECTS`).
- **Haptic easing exists**: a long vibration should ease in from 0 to target
  amplitude — "a sudden long vibration can startle users in a quiet environment
  and often produces audible buzzing." Implement with `hasAmplitudeControl`,
  `createWaveform(timings, amplitudes)`, shaped into an ease-in.
- **Audio-coupled haptics**: rhythm is the thing that makes a coupled pattern
  legible. Without rhythm, "users perceive the sensations as random buzzes and
  tend to ignore them."
- **HapticGenerator** (Android 12) generates haptics from audio in real time.
  Defaults worth knowing: resonant frequency **150 Hz**, normalisation power
  **−0.8**, Zero Q **8** / Pole Q **4**, corner frequency **300 Hz**, input gain
  **0.3**, cube threshold **0.1**, output gain **1.5**.

Cross-modal timing, directionally: Apple positions haptics and audio as the
channels that must **carry information when motion is reduced or refused**.

---

## 6. Motion accessibility

### Reduce Motion is substitution, not deletion

MDN's own example replaces a 1 s infinite pulse with a **4 s dissolve** — "a more
muted animation that is not a vestibular motion trigger."
`[developer.mozilla.org/…/@media/prefers-reduced-motion]` Triggers named:
**scaling or panning large objects**.

Material's checklist: keep opacity fades and simple colour transitions; remove
slide, scale, rotation and parallax; replace complex enter/exit with instant
state changes; **preserve essential feedback such as loading indicators and
progress bars**.

Three token-layer strategies `[alivedise.github.io]`:
1. Zero every duration custom property to 0 ms inside the media query, leaving
   component declarations untouched.
2. A scalar multiplier (`--motion-duration-scalar`, default 1 → 0), which doubles
   as a half-speed debug mode.
3. **An essential allowlist** — a spinner or progress timing excluded from the
   override, so the spinner keeps spinning while everything else zeroes.

Basis: **WCAG 2.3.3 Animation from Interactions (AAA)** — interaction-triggered
motion must be disableable unless essential.

### WCAG 2.2.2 Pause, Stop, Hide (Level A)

Moving, blinking, scrolling or auto-updating information that **starts
automatically**, **lasts more than 5 seconds**, and is **presented in parallel
with other content** needs a pause/stop/hide mechanism (unless essential).
`[w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html]`

- "Starts automatically" includes **indirect** starts: focus, hover, scrolling
  an element into view. (Which also potentially fails 2.3.3.)
- A mechanism must not tie up focus — "an animation that stops only while it has
  focus and restarts as soon as focus moves away does not count."
- Per-element controls satisfy the letter; **one global control is recommended**
  because per-element forces users to pause each thing separately.
- Paused content may resume in real time (status content: radar, ticker, auction
  timer) or from where it left off (reading content).
- Preloaders **can** be essential — if no one can interact during that phase and
  not indicating progress would look broken.
- The 5 s figure: long enough to notice, short enough to wait out.

### WCAG 2.3.1 Three Flashes (Level A)

Nothing flashes **more than three times in any one second**, or the flash must be
below threshold. `[…/three-flashes-or-below-threshold.html]`

- General flash = opposing changes in relative luminance ≥ 10% of max, where the
  darker image is below 0.80.
- Passes if ≤3 flashes/second **or** the combined flashing area is **≤ 0.006
  steradians within any 10° visual field** (25% of any 10° field) — estimated as
  **87,296 CSS pixels** (341 × 256).
- Red flash uses R/(R+G+B) ≥ 0.8 and > 0.2 in CIE 1976 UCS.
- **Blinking vs flashing**: blinking is a distraction problem and may be allowed
  briefly; flashing can seize and **cannot** be allowed even for a second,
  because the seizure happens faster than a user could turn it off.

### Apple's vestibular catalogue (visionOS, most specific published)

Avoid motion at the **edges of the field of view** — people are especially
sensitive to peripheral motion. If something must move peripherally, keep its
brightness similar to surrounding content. Large objects that occlude passthrough
are perceived as part of the environment: increase translucency or lower contrast
to make their motion less noticeable — and people can be uncomfortable even when
*they* are moving a large window, so keep windows small. **Fade out before moving,
fade in at the destination**, because people naturally watch movement that
communicates nothing. **Avoid letting people rotate a virtual world** — rotation
upsets stability even when self-controlled; use an instantaneous directional
change during a quick fade instead. Provide a **stationary frame of reference**
(movement contained within a non-moving area is easier than the whole surround
moving). **Avoid sustained oscillation, especially ~0.2 Hz** — people are very
sensitive to that frequency.

---

## 7. Platform APIs — what exists and what bites

> Every `developer.apple.com` HTML page returns a JS stub; the `.md` twin has the
> content. Use the `.md` URLs.

### SwiftUI

**`matchedGeometryEffect(id:in:properties:anchor:isSource:)`** — "defines a group
of views with synchronized geometry." It **only links geometry, never
rendering** — the usual transition mechanisms still govern how each view is
drawn. Documented failure condition, verbatim: *"If the number of
currently-inserted views in the group with `isSource = true` is not exactly one,
results are undefined."* That is the whole documented basis for the namespace /
`isSource` bug class. (Community reports of it breaking inside `List`,
`LazyVStack` and `ScrollView` could not be retrieved — treat as unresolved.)

**Zoom transitions (iOS 18/26):** `NavigationTransition.zoom(sourceID:in:)` on
the destination, plus `.matchedTransitionSource(id:in:configuration:)` on the
source. Modifiers applied inside the configuration closure are **smoothly
interpolated** during the zoom (e.g. `cornerRadius(8)`). Documented caveat:
*"The zoom transition is not supported in tvOS."* Also available:
`.crossFade`, `.automatic`. (The widely repeated "requires NavigationStack"
claim is **not** in any retrieved page.)

**Sheets:** `presentationDetents([.medium, .large])` — multi-detent enables drag
resize; default is `.large`. `presentationCompactAdaptation` controls compact
behaviour (a sheet over a vertically-compact view defaults to full-screen cover).
`presentationBackgroundInteraction(.enabled(upThrough: .height(120)))` lets
people interact with content behind the sheet at small detents only — this is how
"background stays live while the sheet is a small handle" is expressed. There is
no separate morph API; it is a detent set plus scoping.

**`PhaseAnimator`** — cycles a sequence of phases, with a `trigger:` variant that
only advances when a value changes. **`KeyframeAnimator`** — same two modes; has
an explicit performance rule: *"The content closure updates every frame while
animating, so avoid performing any expensive operations directly within
content."*

**`ContentTransition`** — `.identity`, `.interpolate`, `.numericText(countsDown:)`,
`.numericText(value:)` (direction derived from old-vs-new value), `.opacity`,
`.symbolEffect`, `.symbolEffect(_:options:)` (Replace). **Scoping trap, stated
twice:** content transitions only take effect inside a transaction that carries
an `Animation`.

**Custom motion:** `CustomAnimation` protocol — `animate(value:time:context:)`,
`velocity(...)`, `shouldMerge(previous:value:time:context:)`; state via
`context.state`, environment via `context.environment`; wrap as
`Animation(MyAnimation(...))`. `Animatable` + the **`@Animatable` macro**
(inspects every stored property, errors on non-conforming ones unless marked
`@AnimatableIgnored`) — handwritten `animatableData` only when the interpolation
doesn't map 1:1 to a property (normalisation, clamping).

**Scoping:** `Transaction` — *"The root transaction for a state change comes from
the binding that changed, plus any global values set by
`withTransaction`/`withAnimation`."* Also `disablesAnimations`,
`addAnimationCompletion(criteria:_:)`, `tracksVelocity`, `isContinuous`.

**Gestures:** `@GestureState` resets automatically when the gesture ends —
"making it suitable for tracking transient state." (The `predictedEndTranslation`
rubber-band pattern is **unverified** here.)

**Symbol effects:** documented only at the entry level —
`ContentTransition.symbolEffect` / `.symbolEffect(_:options:)` and
`SymbolEffect` as "a presentation effect that you apply to a symbol-based image."
**No per-effect documentation** for appear/bounce/scale/pulse/variableColor/
wiggle/breathe/rotate/drawOn in this material.

### Compose

**Shared elements** `[developer.android.com/develop/ui/compose/animation/shared-elements]`:
`SharedTransitionLayout` → `SharedTransitionScope` →
`Modifier.sharedElement()` (same content, hero transition) or
`Modifier.sharedBounds()` (visually *different* content sharing an area, i.e.
container transform; **preferred for `Text`** because it supports font changes).

Rules and gotchas:
- **Keys must be unique and stable; prefer a data class over a String.** The
  Jetsnack example uses `data class SnackSharedElementKey(snackId, origin, type)`
  because the same card appears in multiple sections. Append the item identifier
  for lists.
- **Modifier order is a first-class failure source.** Modifiers *before* the
  shared element modifier provide constraints used to derive initial/target
  bounds; *after* it, they measure the target. Inconsistent order across matched
  items produces visible jumps. Put size modifiers after, except `requiredSize()`
  which behaves differently on each side.
- `sharedElementWithCallerManagedVisibility` keeps the element in the tree even
  when `visible == false`, and it **starts a transition on any size/position
  change** — remove it once `isTransitionActive` ends.
- **No Views↔Compose interop**: anything wrapping `AndroidView` (Dialog,
  ModalBottomSheet) is unsupported.
- `ContentScale` is **not animated** (snaps to end value). No automatic shape
  morphing (square→circle) — use `sharedBounds()` + `animateEnterExit()`.
- Scopes: keep the scope at the right top-level point; carry via
  `CompositionLocal` (deep hierarchies) or context parameters (risk of nested
  `AnimatedContent` overriding).

**`CapturedAnimatedVisibility`** (new) — snapshots the last frame on `visible =
false`, so you can clear state immediately without flicker or `!!` crashes, and
**exit is 7–8% faster** (frame time) than `AnimatedVisibility`. Use plain
`AnimatedVisibility` only when exiting content must stay operational or you need
`Modifier.animateEnterExit()` on children.

**`MotionScheme`** (material3 1.5.0) — `expressive()` vs `standard()`; six specs:
`fastSpatialSpec`, `defaultSpatialSpec`, `slowSpatialSpec`,
`fastEffectsSpec`, `defaultEffectsSpec`, `slowEffectsSpec`. Spatial = may change
shape or bounds; effects = colour/alpha, "ensures a 'non-spatial' motion."

**Release-notes facts that constrain builds** (Compose 1.13, Nov 2026):
requires **Kotlin 2.2+** and **compileSdk 37.1**; **Material 2 is deprecated**;
**ConstraintLayout and MotionLayout in Compose are deprecated** in favour of the
Shared Element API and modern layout/animation tools; `Modifier.onFocusedBoundsChanged`
has **no effect** (use `FocusTargetModifierNode.getFocusedRect()`); `clickable`
now plays the standard interaction sound automatically; progressive blur via
`Modifier.blur { BlurRadiusSpec.linearGradient(...) }` and AGSL RuntimeShader
blur maps; `MorphPolygonShape` animates shape morphs *at draw time without
recomposition*; Pixel 6 shows **0% jank** on startup and scrolling benchmarks vs
1.12.1.

**Predictive back** — preview the destination while swiping back; integrates with
Shared Element; `PredictiveBackHandler` exposes progress manually. (Manifest
opt-in and cancellation semantics **unverified** here.)

### UIKit

Only metadata survived: `UIViewControllerAnimatedTransitioning` — "a set of
methods for implementing the animations for a custom view controller
transition"; `UIPercentDrivenInteractiveTransition` — "an object that drives an
interactive transition." `UIViewPropertyAnimator` details **unverified**.

### Cross-platform

**Unverified this run** — React Native Reanimated layout/entering-exiting
animations and Shared Element Transitions status, Flutter `Hero` (tag collisions,
`flightShuttleBuilder`) and `PageTransitionsTheme`. Do not assume.

---

## 8. Cost, and the levers that actually matter

### The budget arithmetic

- 60 Hz = **16.67 ms**, 120 Hz = **8.33 ms**; after system overhead the usable
  figure at 120 is closer to **5 ms**.
- Apple's buffered pipeline: three vsync intervals from begin-work to last pixel
  — **50 ms at 60 Hz, 25 ms at 120 Hz** — while each frame is onscreen only one
  third of that. Triple buffering extends the render server's allowance to two
  intervals but **the app still has one**; treat triple buffering as a fallback
  and reason in double-buffered terms (Instruments shows Acceptable Latency
  **33.34 ms** for double-buffered 60 Hz).
- ProMotion steps: 120/80/60/48/40/30/24/20/16/15/12/10 Hz. Low Power Mode caps
  at 60. **Third-party animation is capped at 60 fps on iPhone unless
  `CADisableMinimumFrameDurationOnPhone` is set** — described as the single most
  important configuration for high frame rates on iPhone. iPad Pro does not need
  it; Mac uses `CADisableMinimumFrameDuration`.
- Standard SwiftUI/UIKit/SpriteKit/CA animations get ProMotion automatically
  once the key is present. **Custom `CADisplayLink` drawing, `MTKView`, explicit
  `CAAnimation` above 60, and `TimelineView` + `Canvas` need manual
  configuration.**

### The only quality metric worth gating on

**Hitch time ratio** = hitch ms ÷ interval seconds.
- **≤ 5 ms/s** is the target (WWDC20); 0 is the goal.
- 5–10 = users notice, investigate; > 10 = critical.
- Raw hitch *counts* are not comparable across runs (scroll durations differ,
  and iOS doesn't submit frames when nothing commits) — that is why the ratio
  exists.
- Production: MetricKit `MXAnimationMetric`. CI: XCTest
  `XCTOSSignpostMetric.scrollDecelerationMetric`.
- Xcode Organizer's own bands: ≤10 ms/s good, ≤25 warning, ≤50 critical.

### Offscreen passes — the biggest single lever

Four common triggers, each with a fix:
1. **Dynamic shadow without `shadowPath`** → set `shadowPath` (**50–80%
   improvement**; Apple's demo removed five passes per cell).
2. **`layer.mask` over a subtree** → `masksToBounds` for rect/rounded-rect/
   ellipse, or no mask if sublayers can't exceed bounds.
3. **`CAShapeLayer` squircle mask** (two passes) → `cornerRadius` +
   `cornerCurve = .continuous`.
4. **`UIVisualEffectView` blur/vibrancy** → accept once in nav/tab bars, never
   multiply.

Apple's demo went **36 offscreen passes → 0** with three small changes.
`[appperformancelab.com/core-animation-fixes-ios-ui-performance-in-2026]`

Static debug overlay: **Color Offscreen-Rendered Yellow** (shadows, masks,
cornerRadius+masksToBounds), **Color Blended Layers** (semi-transparent layers),
**Color Misaligned Images**, **Color Copied Images**. Start with Blended Layers +
Offscreen-Rendered Yellow, not everything at once.

Real examples from that material: a social feed with dozens of bordered+
shadowed avatars → massive red until pre-composed into one opaque image →
**+20 fps**. A map with shadowed annotations lit up like a Christmas tree →
bake the shadow into the asset → offscreen rendering eliminated.

### `drawingGroup` vs `compositingGroup`

- `drawingGroup` flattens the subtree into one Metal texture. Good for many
  overlapping layers, CoreImage blends, deep nesting, Metal shader effects.
  **Bad** for simple views (upload cost exceeds saving), views containing UIKit
  elements (won't render), views using `ultraThinMaterial`/blur (**breaks
  blending**), layouts over **16384 × 16384 px** (empty screen), and
  frequently-changing views (whole texture redrawn).
- `compositingGroup` stays in Core Animation, lower overhead, keeps
  interactivity. **Default to `compositingGroup`, escalate only when profiling
  demands.**
- `geometryGroup` (iOS 17) isolates a view's geometry from its parent to stop
  animation coalescing.

### Composite cost when many things animate

- **Overdraw** = same pixel rendered repeatedly. Mitigations: flatten hierarchy,
  combine labels into one attributed string, draw in `draw()` instead of composing
  subviews, hide/remove fully-obscured views. A custom calendar with per-cell
  subviews went **30 → 60 fps** after flattening + cell reuse.
- **`package` is recursive** — deep hierarchies cost more. Shallow trees are a
  performance requirement.
- SwiftUI identity/diffing: small subviews = free diffing boundaries; computed
  properties are **not** boundaries (inlined); `AnyView` ≈ **10% slower** for
  browsing, **17%** with data changes, <50 fps under frequent updates, and it
  forces eager creation inside `List`/`ForEach`. `EquatableView` + `.equatable()`
  skips `body` entirely: 1600 views toggling one element → **10 fps
  (Conditional/AnyView) vs 18 fps (EquatableView)**. Airbnb's `@Equatable` macro
  (compare all stored props except `@State`/`@Environment`, `@SkipEquatable`
  escape hatch, build fails when a non-Equatable prop is added) gave **15% fewer
  scroll hitches** on Search.
- **Conditional modifiers** produce `_ConditionalContent`, tear down the whole
  subgraph, lose `@State`, fire unexpected transitions and both `onAppear`s. Use
  ternaries on the same modifier.
- **500 `Circle()` views in a `ForEach` = 12 fps; the same 500 in a `Canvas` =
  60 fps.** Same construction appears in the earlier sprite pass with a ~200-shape
  threshold.

### Lists and recycling

Measured, iPhone 15 Pro / iOS 18.3.2: scrolling to the bottom of **1000 items**
took **5.53 s in `List`** vs **52.3 s in `LazyVStack`**, with **4.6 vs 78 hangs**
and **128.9 vs 149 MB** after scrolling. `List` recycles like
`UICollectionView`; `LazyVStack` retains offscreen views. `VStack` in a
`ScrollView` loads everything and is unusable past ~100 items.
`[wesleymatlock.com/tuning-lazy-stacks-and-grids-in-swiftui]`

Also: a nested horizontal `ScrollView` inside a `LazyVStack` **forces eager
loading** of all horizontal content; `onAppear` in `ScrollView`+`VStack` fires for
all items immediately; **continuous animations inside lazy stacks must be started
in `onAppear` and stopped in `onDisappear`.**

### Scroll-linked motion is fragile by construction

- `onPreferenceChange` → `withAnimation` on every offset change = a state update
  per offset change. Compute the target and guard redundant updates.
- Scrolling switches the RunLoop mode from `.default` to `.tracking`;
  `CADisplayLink`/`Timer` must be added to `.common` or they stop firing during
  the gesture.
- `GeometryReader` returns the *parent's proposed size* as its own required size,
  and its ideal size is **(10, 10)** — which is why it "doesn't fill a
  `ScrollView`" (ScrollView proposes `nil` in the scroll axis). It cannot obtain
  correct information when layout needs multiple negotiation rounds; correct
  pattern is `.task(id: proxy.size.width)`, and sizes can be **negative** →
  `max(width, 0)`. Reading geometry costs at least one full evaluate+layout+
  render pass.
- Modern replacements: `visualEffect` (iOS 17, post-layout, no ancestor/
  descendant disruption), `onGeometryChange` (Xcode 16, geometry → Equatable
  value), `containerRelativeFrame` (17), `ViewThatFits` (16), the `Layout`
  protocol (gets proposed size and all subview sizes at layout time — but still
  cache, because `sizeThatFits`/`placeSubviews` are called multiple times).

### Android jank taxonomy (Perfetto FrameTimeline, Android 12+)

A frame is janky when its **presented** time doesn't match the **predicted**
present time. `JankInfo.h` types worth knowing:
`AppDeadlineMissed`, **`BufferStuffing`** (app keeps sending frames before the
previous was presented → extra latency, every frame ≥1 vsync late — "more a
state than a jank"), `SurfaceFlingerCpuDeadlineMissed`,
`SurfaceFlingerGpuDeadlineMissed`, `DisplayHAL`, `PredictionError`.
Colours: green good, light-green high-latency-but-smooth, red janky-by-app,
yellow janky-by-SurfaceFlinger, blue dropped. `SurfaceView` **not supported** by
FrameTimeline.

### Reanimated 4 worklet budgets

Documented empirical thresholds: worklet > **~2 ms** blocks UI thread (leaving
14.7 ms for everything else); > **~4 worklet calls/frame**; > **~5 allocations per
worklet** (each allocation forces a UI-thread GC pause); any `runOnJS` inside a
per-frame worklet adds **~3 ms** bridge round trip. CI gate: 95th-percentile
duration parsed from logcat, fail above 2 ms per label, run against both a
flagship and a low-end device.

### Flutter

`saveLayer` is "one of the most expensive methods in the framework" — triggered
implicitly by `Clip.antiAliasWithSaveLayer`, and by applying opacity/clip/shadow
high in the tree. Apply opacity per-widget, not per-parent. Two overlay graphs
(UI thread / raster thread); **Slow Animations** button slows playback 5×, which
is how you tell whether the first frame or the whole animation is slow.

---

## 9. Component recipes (practitioner-sourced, not design-system-sourced)

**Skeleton shimmer.** Use `.redacted(reason: .placeholder)` so the real layout is
drawn as shapes — no spinner, no layout jump. **Placeholder text length *is* the
layout:** a one-word placeholder title makes a short bar and the row jumps when a
two-line headline arrives, so placeholder strings must match typical content;
`.unredacted()` opts chrome (icons, section labels) out. The sweep is a
`LinearGradient` (clear → white@0.5 → clear) offset by a phase, `.plusLighter`,
**`.mask(content)`** so it paints only where content has pixels. The
`repeatForever` version starts a new phase per row, so rows scrolling in are out
of step — driving from `TimelineView(.animation)` puts every instance on the same
wall clock and lets ten rows read as one surface with one highlight passing over.
Rules: don't shimmer loads under **~300 ms** (makes it feel slower); never shimmer
an error state (false hope); crossfade content in over **~300 ms**; wrap in lazy
stacks and stop off-screen; **under Reduce Motion drop the sweep entirely** — the
static redacted shapes still say "loading." Accessibility label + hint are
mandatory.

**Progress ring.** Trim a `Shape` and rotate: background `Circle` +
`.trim(from: 0, to: ...)` gradient stroke round cap + `.rotationEffect(.degrees(-90))`.
`trim` must come before `stroke`; use `.leastNonzeroMagnitude` not 0 so the cap
renders at animation start. `ProgressView` with `.circular` on iOS **draws the
indeterminate spinner and ignores the value** — a custom `ProgressViewStyle`
reading `configuration.fractionCompleted` is required for determinate rings.

**Loading decision rule:** under ~1 s show nothing; known layout → skeleton;
user-initiated action → progress on the control they touched; long task with
known size → determinate bar.

**Status morph.** One stroke spins while loading, then closes into a ring, floods
into a solid block, then draws a check/cross. Concrete parameters: arc length
**0.72** of the circle, **1.1 turns/s**, spin-up constant **0.15 s** ("so a spin
never starts with a jolt"), outcome in **three overlapping beats of 0.16 s**.
Each mark is one `Shape` stroked to a progress value whose **line width thins to
nothing over the first few percent**, so an undrawn check never leaves its round
cap. The block floods via even-odd fill whose centre closes by 80% so a spring
tail never leaves a speck. Under Reduce Motion: no rotation, holds still, breathes
opacity on a **1.2 s** period.

**Odometer counter.** Fixed slots, not text-width animation: each digit column
reserves `1ch` with `overflow: hidden`, rolls a `translateY` strip, container
gets `font-variant-numeric: tabular-nums` so proportional numerals can't jitter.
**Never animate the text node width** — it moves neighbouring labels and becomes
more obvious with more digits. Accessibility: hide the rolling strips, announce
the **committed final value once** in a polite live region. **Reduced-motion trap:**
snapping naively returns each strip to its *first* entry, so the visible digits
disagree with the announcement — an explicit transform to the committed row is
required.

**Particles/confetti without a physics engine.** One view per particle is
explicitly not production-ready. `TimelineView(.animation)` + `Canvas`; define the
particle once as a symbol, pre-render via the `symbols` parameter, resolve with
`context.resolveSymbol` and draw N times. Motion is arithmetic on the date:
`truncatingRemainder` over the movement duration, rise, plus a cosine wave whose
amplitude **shrinks** as it rises; random start rotation and time offset per
particle. `context.opacity` per draw, blurred circle at partial opacity,
`blendMode(.plusLighter)` so overlaps brighten. Final implementation cited:
**200 particles over 3 s, 1.5 rotations, x amplitude ×0.8**.

**Success/error.** A single **phase enum** (idle/saving/saved/failed) beats a pile
of booleans. `.contentTransition(.symbolEffect(.replace))` for the symbol swap,
`.contentTransition(.opacity)` for the label, spring **duration 0.35 / bounce
0.2** on the phase, `.disabled` while saving, and `.sensoryFeedback(.success)` /
`.sensoryFeedback(.error)` firing **on the result, not the tap**. An outcome
abandoned before it lands should still be felt immediately, without pop or shake.

**Error shake.** Keyframes on offset with a decaying sequence: **−d 0.06 s, then
0.75d 0.07, then −0.5d 0.07, then 0.25d 0.06, then spring back 0.12 s** (spring
duration 0.18). Trigger from a **counter**, not a boolean that can flip back
before it fires. Under Reduce Motion set distance to 0 — so it must be paired
with a colour/message change and the error haptic.

**Toast.** `.overlay` is constrained to the view tree, can be hidden behind nav/
tab bars/sheets, and needs a root container. The robust version is a short-lived
transparent `UIWindow` above the main window with a `UIHostingController`, made
pass-through by overriding `hitTest` (checking for iOS 26 Liquid Glass layer
names beginning with `@` and walking to the deepest hit view). Attach to the
active scene, **don't become key window** (breaks first responder/keyboard/focus),
level `.alert + 1`, clear background. Animation: directional transition +
`.blurReplace`, **0.3 s** bouncy spring, cancellable auto-dismiss `Task`,
drag-to-dismiss at **30 pt** threshold, tracking only in the direction away from
the anchored edge.

**Paged list footer.** Four states: idle (nothing), loading (spinner), failed
(message + retry **keeping already-loaded rows**), end (quiet "all caught up").
Correctness: guard on `idle` to prevent double loads; start loading **5 rows
before the end**; drop duplicate ids when pages overlap; a response arriving after
a pull-to-refresh must be **ignored, not appended**; refresh replaces rows only on
success.

---

## 10. Testing feel, and specifying motion so it can be checked

### Deterministic time

- **Compose:** `mainClock.autoAdvance = false`, then `advanceTimeBy` — verifying
  *intermediate* values, and running faster than the animation's real duration.
  `advanceTimeBy` rounds **up** to the nearest frame multiple.
  `runWithoutImplicitWait` (ui-test 1.12.0-alpha03+) suppresses implicit
  synchronisation so manual stepping doesn't pay for a wait per query — must run
  on the UI thread, block contains read-only assertions only.
- **XCTest:** `XCTOSSignpostMetric` with **`.animationBegin`** (not `.begin`)
  collects hitch count, hitch duration, **hitch time ratio**, frame rate, frame
  count. Sub-metrics: `navigationTransitionMetric`,
  `customNavigationTransitionMetric`, `scrollDecelerationMetric`,
  `scrollDraggingMetric`. Use `XCTMeasureOptions.invocationOptions =
  [.manuallyStop]` + `stopMeasuring()` so iterations don't swipe between
  different content. Hygiene: separate test scheme, **Release config, debug
  executable off**, no screenshots/coverage/diagnostics.
- **Macrobenchmark:** `FrameTimingMetric` → `frameOverrunMs` (**positive = dropped
  frame**, negative = finished early; Android 12+) and `frameDurationCpuMs`,
  reported as P50/P90/P95/P99 — **look at P95/P99**, because positive
  `frameOverrunMs` at high percentiles means recomposition is stalling the main
  thread during scroll. `StartupTimingMetric` → focus on **median**.
  `PowerMetric` → Pixel 6+ physical only; lock brightness, normalise temperature,
  close background processes.
- **Flutter:** `traceAction` via `IntegrationTestWidgetsFlutterBinding`; unique
  `reportKey` per call or later results overwrite earlier.
- **Feel review:** record at high frame rate, review slow-motion, compare
  side-by-side. Flutter's **Slow Animations ×5** tells you whether the first
  frame or the whole animation is slow. Instruments 26 adds a SwiftUI instrument
  with Update Groups, **Long View Body Updates** (orange/red), Long Representable
  Updates, and a Cause-and-Effect graph. Never profile on the simulator.
  **Target: view body evaluation < 8 ms for 120 fps.**

### A motion spec that can be verified rather than judged

Five mandatory fields per animation: **element** (what property), **trigger**
(the event), **duration in ms** (never "fast"/"subtle"), **easing** (named or
cubic-bezier, with stiffness/damping for springs — "spring" alone is not a spec),
**intent** (one sentence on why, so an engineer can adapt under constraint).
Plus an **orchestration timeline** with explicit offsets in ms (never "slightly
after"), and a **reduced-motion variant for every row**.

Duration reference from that source: micro-interactions **100–200**, element
enter/exit **200–300**, panel/sheet **300–400**, page-level **400–600**, never
exceed **600 ms** for UI feedback.

The do-not list is effectively a machine-checkable rubric: no adjective
durations; no ease-in for entrances; no linear except continuous motion
(spinners); **never animate layout-triggering properties** (width, height, top,
left) when transform/opacity achieves the same thing; no stagger that pushes a
routine sequence past ~1 s total; no pointing at a design-tool prototype as the
spec (playback speed and curves differ from the export); no shipping without the
reduced-motion variant.
`[github.com/SkillMedev/designer-to-dev-handoff/…/motion-spec/SKILL.md]`

### A production spring tier table worth stealing

From a shipping Swift codebase, with measured overshoot and settle:

| Tier | response | bounce | overshoot | 90% | use |
|---|---|---|---|---|---|
| **tight** | 0.14 s | 0 | none | ~90 ms | press arriving under the finger |
| **responsive** | 0.32 s | 0.25 | ~2.8% | ~140 ms | snapping to a detent, page, segment |
| **elastic** | 0.42 s | 0.38 | ~8.4% | — | release, drag settling home |
| **expressive** | 0.48 s | 0.48 | ~15% | — | a resolved action landing (≤1× per interaction) |
| **calm** | 0.5 s | 0.2 | ~1.5% | — | opening large surfaces, ambient change |

Same codebase: named roles for every moment (**press, release, settle, snap,
value, rebound, morph, reveal, dismiss, success, error, ambient**), each with a
Reduce Motion substitute; **loops/drift/idle breathing/parallax only when ambient
motion is allowed**; flick projection deceleration **0.99** for detents and
**0.998** for a scroll view; velocity capped near the spring's frequency so a hard
flick adds give rather than a slingshot; cascade waits **30 ms per index, capped
at the seventh place**, one-shot entrances only, **exits go together**; Reduce
Motion settles in **0.25 s with no overshoot**.

---

## 11. Gaps

- **No audio-to-visual sync tolerance** in ms, anywhere.
- **Duolingo's sound design / frequency calibration** — not in this material
  (an earlier pass had secondhand notes; no primary source).
- **SFX licensing** (Freesound, Artlist, Soundly) — not covered.
- **Core Haptics** — page returned a JS shell; `CHHapticEngine`, pattern
  composition, sharpness/intensity ranges all unverified.
- **Per-symbol SF effect semantics** — appear/bounce/scale/pulse/variableColor/
  wiggle/breathe/rotate/drawOn have no per-effect docs here.
- **`UIViewPropertyAnimator`**, interactive dismissal, `@Animatable` performance,
  iOS 26 zoom back-swipe regression, `matchedGeometryEffect` in lists — all
  unverified (Cloudflare / JS-gated / 404).
- **React Native Reanimated 4** layout animations, entering/exiting, Shared
  Element Transitions status; **Flutter Hero** tag collisions and
  `PageTransitionsTheme` — unverified this run.
- **No published celebration budget or fatigue threshold**; no Finch/Headspace
  celebration craft.
- **"Six transition patterns"** is folklore, not a published taxonomy.
- **Salesforce motion values** — nav labels only, no numbers.

---

## Sources

Design systems:
`m3.material.io/styles/motion/easing-and-duration/tokens-specs` ·
`m3e.kyralabs.dev/foundations/motion` ·
`getbook.com/en/book/material-design-3/styles/motion/overview/specs` ·
`github.com/material-components/material-web/…/md-motion-tokens-easing.scss` ·
`carbondesignsystem.com/elements/motion/overview` ·
`carbondesignsystem.com/building-blocks/foundations/motion/choreography` ·
`atlassian.design/foundations/motion/applying-motion` ·
`fluent2.microsoft.design/motion` ·
`learn.microsoft.com/en-us/windows/apps/design/motion/timing-and-easing` ·
`spectrum.adobe.com/foundations/behavior/motion` ·
`polaris.shopify.com/design/motion` · `ss-polaris.vercel.app/tokens/motion` ·
`designmd.co/motion/salesforce` ·
`developer.salesforce.com/docs/platform/aura-platform/guide/tokens-intro.html` ·
`alivedise.github.io/frontend-engineering-essentials/motion-tokens` ·
`designref.ai/design-systems/material-design/motion`

Apple:
`developer.apple.com/design/human-interface-guidelines/motion.md` ·
`developer.apple.com/documentation/xcode/understanding-hitches-in-your-app.md` ·
`…/swiftui/view/matchedgeometryeffect(id:in:properties:anchor:issource:).md` ·
`…/swiftui/navigationtransition/zoom(sourceid:in:).md` ·
`…/swiftui/view/matchedtransitionsource(id:in:configuration:).md` ·
`…/swiftui/view/presentationdetents(_:).md` ·
`…/swiftui/view/presentationcompactadaptation(_:).md` ·
`…/swiftui/view/presentationbackgroundinteraction(_:).md` ·
`…/swiftui/phaseanimator.md` · `…/swiftui/keyframeanimator.md` ·
`…/swiftui/contenttransition.md` · `…/swiftui/contenttransition/numerictext(value:).md` ·
`…/swiftui/customanimation.md` · `…/swiftui/animatable.md` ·
`…/swiftui/transaction.md` · `…/swiftui/gesturestate.md` ·
`…/swiftui/navigationtransition.md` · `…/swiftui/view/drawinggroup(opaque:colormode:)` ·
`…/uikit/uiviewcontrolleranimatedtransitioning` ·
`…/uikit/uipercentdriveninteractivetransition` · `…/xctest/xctmetric` ·
`…/corehaptics` (did not render) ·
`wwdcnotes.com/documentation/wwdc20-10077-eliminate-animation-hitches-with-xctest`

Android:
`developer.android.com/develop/ui/compose/animation/shared-elements` ·
`developer.android.com/blog/posts/jetpack-compose-november-2026-release` ·
`developer.android.com/develop/ui/compose/system/predictive-back` ·
`developer.android.com/reference/kotlin/androidx/compose/material3/MotionScheme` ·
`developer.android.com/develop/ui/compose/performance` ·
`developer.android.com/develop/ui/compose/animation/testing` ·
`developer.android.com/topic/performance/benchmarking/macrobenchmark-metrics` ·
`source.android.com/docs/core/interaction/haptics/haptics-ux-foundation` ·
`perfetto.dev/docs/data-sources/frametimeline` ·
`android.googlesource.com/…/compose_benchmarking.md`

Accessibility:
`w3.org/WAI/WCAG21/Understanding/pause-stop-hide.html` ·
`w3.org/WAI/WCAG21/Understanding/three-flashes-or-below-threshold.html` ·
`developer.mozilla.org/en-US/docs/Web/CSS/Reference/At-rules/@media/prefers-reduced-motion` ·
`web.dev/articles/prefers-reduced-motion`

Performance & craft:
`appperformancelab.com/core-animation-fixes-ios-ui-performance-in-2026` ·
`dipendrasharma.com/articles/swiftui-240fps-performance-guide` ·
`swiftui.cc/reference/drawinggroup-performance-effects` ·
`wesleymatlock.com/tuning-lazy-stacks-and-grids-in-swiftui-a-performance-guide` ·
`fatbobman.com/en/posts/geometryreader-blessing-or-curse` ·
`docs.flutter.dev/perf/ui-performance` ·
`api.flutter.dev/…/integration_test/…/traceAction.html` ·
`dev.to/techamit95ch/reanimated-4-worklets-enforcing-a-measurable-performance-budget-10i0` ·
`amitchakraborty.dev/blog/reanimated-4-worklets-the-trade-offs-nobody-documents` ·
`blog.duolingo.com/streak-milestone-design-animation` ·
`github.com/GetStream/accessible-inclusive-ios-animations` ·
`github.com/SkillMedev/designer-to-dev-handoff/…/motion-spec/SKILL.md`

Recipe sources:
`swiftpieces.com/docs/guides/swiftui-loading-states` ·
`swiftpieces.com/docs/components/feedback/status-morph` ·
`karan-pal.com/blog/swiftui-shimmer-loading-animation-complete-implementation-guide` ·
`cindori.com/developer/swiftui-animation-rings` ·
`animationpatterns.art/animations/number-counter-odometer-transition` ·
`nerdyak.tech/development/2024/06/27/particle-effects-with-SwiftUI-Canvas.html` ·
`livsycode.com/swiftui/building-a-toast-component-in-swiftui`
