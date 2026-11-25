# Planetc — Planning Register

**What this is.** Everything that must be *correctly* planned before it is built,
ordered by when it becomes expensive to get wrong. Product and design decisions
belong to the founder; technical ones to the assistant. Each row names its owner
and its status.

**Status:** planning. No code (D-23). Updated 2026-11-25 after two research passes.

---

## 1. The three real dangers

Everything else in this file is bookkeeping. These three can cost a rewrite.

### 1.1 The schema is add-only, and the product is still being described

CloudKit production schemas are **additive only**. Once a record type and its
fields are deployed you may add fields and add record types; you may **not**
rename, delete, or change a field's type. A rename is read by CloudKit as a
delete plus an add: the old data is stranded, and older app versions keep reading
a field that is no longer written.

The founder is still describing the product — recurrence, logs, profile, gates
are all unspecified. Those descriptions will *want* model changes. Under an
add-only constraint, a model invented too early becomes permanent debt.

**Planning consequence.** The data model is deliberately **sparse and flexible**
until the description settles:

- store a small number of stable fields — id, day-key, timestamp, target, points,
  payload;
- put anything uncertain (gates, score, photo, repeat rules) in a **generic
  payload** rather than dedicated columns, so a wrong guess costs an unused key,
  not a stranded field;
- never introduce `@Attribute(.unique)`, `.deny` delete rules, non-optional
  relationships, or non-defaulted non-optional properties;
- add fields, never rename them; if a name was wrong, add the new one and read
  the old as a fallback.

**Owner:** assistant, with founder sign-off on the visible shape.
**Status:** rule agreed by research, not yet written as invariants.

### 1.2 Rendering has a fidelity split nobody warns you about

`ImageRenderer` — the cheap, no-simulator way to turn a SwiftUI view into a PNG —
**only draws what SwiftUI itself rasterises**: text, images, shapes and their
composites. Anything composited by Core Animation renders as a **placeholder**:
complex controls, materials/blur, web views, media, most UIKit-backed views.

Pointfree's `swift-snapshot-testing` uses the same in-process path, so it inherits
the same limit.

**Planning consequence.** Two tiers of render, chosen per screen:

| Tier | Mechanism | Speed | Handles |
|---|---|---|---|
| **A** | snapshot test in-process (`ImageRenderer`) | seconds, no simulator | layout, type, colour, shapes, the sky, planets, text |
| **B** | booted simulator capture (`simctl io screenshot` or a UI-test attachment) | slower, needs a booted device | materials, blur, UIKit-backed controls, anything Tier A places as a placeholder |

Design implication worth knowing *now*: the more the app is built from shapes,
text and gradients — which is what the description suggests — the more Tier A
covers, and the cheaper every visual pass becomes. Every real material or UIKit
control moves a screen to Tier B.

**Owner:** assistant. **Status:** mechanism verified; pipeline not built.

### 1.3 The CI device may not be an iPhone 15

Codemagic's iOS 26.4 image offers iPhone 16e, 17, 17 Pro, 17 Pro Max, 17e and
Air — **not** iPhone 15. The deployment floor (D-8) and the *render* device are
therefore different problems: we support iPhone 15, but we may only be able to
*screenshot* a nearby model.

**Planning consequence.** Nominate one render device from what the image actually
offers, pin it, and record its geometry in the values sheet. Never compare a
baseline captured on one device against a run on another; the library's own
warning is that snapshots must be reproduced on the exact simulator that recorded
them.

**Owner:** assistant. **Status:** device to be chosen when the pipeline is built.

---

## 2. Blocking before the first line of code

| # | Item | Why it blocks | Owner | Status |
|---|---|---|---|---|
| 2.1 | **Persistence** — SwiftData + CloudKit private DB | The model's type system is set by this choice | assistant | recommend SwiftData (D-10 implies it); not locked |
| 2.2 | **Schema invariants** written as `INVARIANTS.md` rows | Violations fail *silently*, not loudly | assistant | pending |
| 2.3 | **Project scaffold** — committed `.xcodeproj` vs XcodeGen vs Tuist | Determines merge pain and reproducibility | assistant | **unverified** — research did not cover it |
| 2.4 | **Swift version + concurrency mode** (Swift 6.2, default main-actor isolation) | Touches every file; retrofit is a refactor | assistant | recommend latest stable; not locked |
| 2.5 | **Bundle id, iCloud container id, team** | Needed by entitlements and CI | founder (one line) | open |
| 2.6 | **`AGENTS.md` rewritten for Swift** — build/test/screenshot commands, no npm | The agent contract still assumes a web project | assistant | pending |
| 2.7 | **Repo skeleton** — where sources, tests, snapshots, design-notes live | Every later path refers to it | assistant | pending |

## 3. Needed before the first rendered screen

| # | Item | Note | Owner |
|---|---|---|---|
| 3.1 | Codemagic workflow | `mac_mini_m2`, unsigned simulator build (`CODE_SIGNING_ALLOWED=NO`), `xcode: latest` | assistant |
| 3.2 | Render job shape | build → snapshot tests → export attachments → publish artifacts | assistant |
| 3.3 | Artifact retrieval on Linux | Codemagic artifacts API returns a short-lived public URL | assistant |
| 3.4 | Minute budget | **500 free M2 minutes/month**, then $0.095/min; ~25 jobs at 20 min each | assistant |
| 3.5 | Caching | cache `CompilationCache.noindex` + SPM cache. **Caching DerivedData does not help** | assistant |
| 3.6 | Determinism | fixed device, dark appearance, default text size, `en_US`, status-bar override (`--time 9:41 --batteryLevel 100`) | assistant |
| 3.7 | Snapshot discipline | `record: .never` on verification runs so a missing baseline fails loudly | assistant |
| 3.8 | Baseline storage | `__Snapshots__` in the repo, plus `design-notes/` for review renders | assistant |
| 3.9 | Values-sheet generation | must come from the tokens + layout constants, not typed by hand | assistant |

## 4. Before the first screen is built

| # | Item | Owner | Status |
|---|---|---|---|
| 4.1 | **Token pipeline**: DTCG JSON → generated Swift (colour, space, radius, type, motion) | assistant | planned, not built |
| 4.2 | **Typeface** — one family (D-37), which one, and its licence | founder | open |
| 4.3 | **Colour set** — near-black base (D-38), greys for text, the five colourways, baby blue, planet palette | founder | open (D-3) |
| 4.4 | **Spacing scale and radius family** — one each, enforced by tokens | founder/assistant | open |
| 4.5 | **Icon strategy** — SF Symbols vs custom for the five tabs and in-screen glyphs | assistant proposes | open |
| 4.6 | **Animation stack** — Canvas/TimelineView vs Rive vs SpriteKit vs `CAEmitterLayer`, for the orbit, the burst, the death | assistant | open; recommend Canvas for orbit + burst |
| 4.7 | **Are the five colourway icons animated or still?** | founder | open |
| 4.8 | **Shell**: 5 tabs (D-24), tab bar hidden during onboarding, navigation container choice | assistant | planned |
| 4.9 | **Draft data model** — Dub, Planet, Log, under §1.1's constraints | assistant | planned |

## 5. Before shipping

| # | Item | Why it matters | Owner |
|---|---|---|---|
| 5.1 | Onboarding state machine + "has onboarded" flag | 9 beats, one-shot | assistant |
| 5.2 | First-launch state after onboarding (zero planets, 2 points) | The empty state is the first real screen | founder/assistant |
| 5.3 | **CloudKit schema deployed to Production** | Miss this and every release fails silently for users | assistant |
| 5.4 | TestFlight two-device sync test | **TestFlight builds talk to Production**, so this is the only honest check | assistant |
| 5.5 | App Store Connect: name, bundle, screenshots, age rating | 30-char name; screenshots must show the app in use | founder/assistant |
| 5.6 | **Privacy label + policy** | Data is stored in the user's own iCloud; the developer collects nothing — the label should say so, and a policy link is still required | founder/assistant |
| 5.7 | Export compliance (encryption) | Standard OS crypto is exempt, but must be declared | assistant |
| 5.8 | What happens with **no iCloud account** | Data is device-only and dies with the app. A product risk, not a bug | founder |
| 5.9 | Crash visibility | No third-party analytics (D-11…D-17); Xcode Organizer and MetricKit are free | assistant |

## 6. Open product questions — founder's, not mine

Listed only so the plan is honest about what is not yet known. Not to be asked
about; they will arrive with the description.

- Recurrence semantics (D-18: decided in principle, unspecified) — and with it,
  what a repeating planet does at a day boundary.
- The logs: where they appear, what they show, how they are grouped.
- The Profile tab.
- The five icons, as drawn objects.
- The gates in use: validation, what a recorded score looks like afterwards.
- What the Shop unlocks by threshold (D-36: points are a score, never spent).
- The hold window for the throw (a duration).
- The System tab with many planets: how orbits arrange.
- Whether a repeating planet can be deleted manually.

## 7. Risks this register does not fix

- **`PLAN.md` is stale** — it still describes a browser app and four lenses. It
  will be rewritten from `DESCRIPTION.md` once the description settles.
- **Scaffold choice is unverified.** No source in the research covered
  `.xcodeproj` vs XcodeGen vs Tuist in 2026. This must be checked, not assumed.
- **Conflict resolution policy is unverified.** The CloudKit technote (TN3163)
  that would state whether `NSPersistentCloudKitContainer` is last-writer-wins was
  JavaScript-gated. Do not assume.
- **CloudKit record-size limits are unverified** (the cited ~1 MB figure could not
  be confirmed).
- **Renders can go stale silently** if a future pass uses Xcode's MCP preview
  renderer rather than snapshot tests — measured at 20–40% for package-based
  views. Another reason to stay on snapshot tests for Tier A.
