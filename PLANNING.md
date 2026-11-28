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

**Observed, 27 Nov (first render run).** `.blur(radius:)` on a SwiftUI view **does** rasterise —
the blurred form sheet and the blurred close both came back blurred at full size, so text-level
blur stays in Tier A. Materials, UIKit-backed controls (a real `TextField`, a `Picker`, the
system sheet) remain untested and are assumed to be Tier B until a run says otherwise.

**Owner:** assistant. **Status:** mechanism verified; pipeline built and used (D-113).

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
| 2.6 | **`AGENTS.md` build/test/screenshot commands** | Rewritten for SwiftUI twice (D-20, D-39, D-43 landed). The command block is the only part left, and it cannot be written until a scaffold exists, which D-23 forbids | assistant | blocked by D-23 |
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

## 6. Still the founder's — after 26 Nov

Nine items became thirteen; eleven are now answered. What is genuinely left:

| Question | Why it is the founder's |
|---|---|
| **How a broken streak looks** (D-51, D-64) | The only consequence of a miss, and it is a visual |
| **The five colourway icons, as drawn objects** | Founder draws them |
| **The cap refusal sentence** (D-79) | The only refusal in the app, and the only place a limit is ever stated |
| **All copy** (`COPY.md`, pending) | Every word on screen |

Closed since this list was first written: recurrence (D-50, D-82) · the logs
(D-53, D-68, D-80, D-84) · Profile (D-89, deferred) · gate validation (D-52, D-56) ·
what the Shop unlocks (D-68, nothing) · orbits with many planets (D-76, capped at 25) ·
deleting a repeating planet (D-71) · what a repeated planet does at a day boundary
(D-49).

## 7. Risks this register does not fix

- ~~`PLAN.md` is stale~~ — rewritten from `DESCRIPTION.md` and closed on 26 Nov. The
  old browser version is only in git history.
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

## 8. Gap register, pass 2 — 26 Nov 2026

Found by asking "what will be wrong, not merely missing". Ordered by what it
costs to discover late. **Tier A items change behaviour; the rest change work.**

### A. Semantics that produce wrong behaviour if unstated

| # | Gap | What the evidence says | Status |
|---|---|---|---|
| A1 | **"Daily" and "weekly" are undefined** | RFC 5545 treats a day as a *calendar unit* whose length varies; a rolling 24 h window is a different model. Things uses template→copy; Streaks uses a start-of-day window (default midnight, settable); Habitica resets at a custom day start; Todoist distinguishes `every` (from the task date) from `every!` (from completion) | **closed** — D-50 (midnight, local date) and D-82 (weekly has no streak) |
| A2 | **Day boundary** | Streaks lets "start of day" be 2am so 1:30am counts as yesterday. We have no such setting and never said midnight | **closed** — D-50 |
| A3 | **DST: the hour that does not exist** | `02:30` on spring-forward is not a real time. RFC resolves 2:30→3:30 using the pre-gap offset; `Calendar.nextDate` with `.nextTime` gives 3:00, with `.nextTimePreservingSmallerComponents` gives 3:37 | **decide policy, then test** |
| A4 | **A repeating planet you did not throw at** | Nothing in the plan says. No notifications (D-13), so nothing prompts. It cannot vanish (D-45: it survives being hit, so it is a fixture) — but whether a miss is recorded, and whether the streak breaks, is undecided. RFC has no concept of overdue | **closed** — D-51 (nothing; a streak planet shows a reset) |
| A5 | **When a streak breaks** | Products differ: at the missed instant, at midnight, at next launch, or after a grace day (Streaks' 2-day rule). With no background push, ours can only be **derived lazily on open** — which resolves the question and becomes an architectural constraint | resolve as derived |
| A6 | **Device clock manipulation** | Habitica's only defence is procedural. No source documents monotonic-clock checks for habit apps. A user who sets the date back can farm points; there is no server to ask | **open — decide whether to care** |
| A7 | **Timezone travel** | Day keys are device-local. A throw at 23:50 in Tokyo, landing in LA, changes "today". Trophy's position: evaluate in the device's current IANA zone and accept the date-line anomaly | resolve: device zone at throw time |
| A8 | **Leap day and month-end** | `BYMONTHDAY=31` skips months without a 31st because invalid instances are ignored; the "last day" idiom is `BYSETPOS=-1` | resolve with the rule engine |
| A9 | **First day of week** | `firstWeekday` is locale-derived; RFC has `WKST` | known, needs a line |

### B. Undefined behaviour in our own model

| # | Gap | Why it bites |
|---|---|---|
| B1 | ~~Mis-throw is irreversible~~ | **Closed as a deferral, D-46.** Not a gap. Do not re-raise. |
| B2 | ~~What spawns tomorrow~~ | **Closed by D-45.** A repeating planet is not consumed, so nothing spawns. The remaining question is *what a dub does to a repeating planet* |
| B3 | **Editing a plan** | Title, colour, day, repeat — what happens to past throws, live planets and logs |
| B4 | **Deleting a planet** | Points stay? streak resets? D-18 implies repeat semantics but not deletion |
| B5 | **What the camera gate verifies** | "photo gate" is in the description; whether any photo passes, or the photo is compared to something, is the whole mechanic and is unstated |
| B6 | **What the score gate records** | A keypad for a number — a number of what, stored where, shown where |
| B7 | **Where gate photos live** | CloudKit asset storage, size, deletion, camera permission string |
| B8 | **Two throws at the same planet** | Second one does nothing? errors? adds a point |

### C. OS behaviour that "out of scope" does not switch off

| # | Gap | Fact |
|---|---|---|
| C1 | **Dynamic Type still applies** | The user can enlarge system text regardless of our intent. `Body` is 17 pt; AX5 is 53 pt — a 3.1× spread. Either support it or pin sizes deliberately and say so |
| C2 | **Reduce Motion** | An OS toggle, honoured by expectation. Our entire product is motion |
| C3 | **Haptics — absent from the plan entirely** | `UIImpactFeedbackGenerator` (5 styles), `UINotificationFeedbackGenerator` (3), `UISelectionFeedbackGenerator`; `prepare()` to hide latency; the throw, the impact, the death all want one. **Cannot be felt in a simulator; needs an iPhone 8 or newer.** There is no way to review this on Linux except by the founder's thumb |
| C4 | **Sound — also absent** | Mute switch and `AVAudioSession` category behaviour; unverified for our case |
| C5 | **Light appearance** | Near-black is D-38, but a user in light mode still gets whatever we allow. Needs one line: forced dark |
| C6 | **Orientation** | Portrait only? unstated |
| C7 | **Reduce Transparency / Increase Contrast / Bold Text** | Also OS toggles that will apply to our materials and text |

### D. Shipping gates the plan did not have

| # | Gate | Detail |
|---|---|---|
| D1 | **Privacy manifest** | `PrivacyInfo.xcprivacy` required; five required-reason categories. We will hit `UserDefaults` → `CA92.1`. If A6 is solved with `systemUptime` we also hit `SystemBootTime` → `35F9.1`. Enforced since 1 May 2024 |
| D2 | **App privacy label** | Apple defines "collect" as *transmitted off device and retained*. CloudKit data is retained and tied to the Apple ID, which reads as collection — but Apple also says developers need not disclose data collected by Apple frameworks. **Genuinely ambiguous; resolve before submission** |
| D3 | **Privacy policy URL is mandatory** | Even for an app that collects nothing, and 5.1.1(i) also requires an in-app link |
| D4 | **Age rating declarations** | New Shared Location and Dating descriptors mandatory by **12 Jan 2027** — two negatives for us, but a dated obligation |
| D5 | **Launch screen** | `ITMS-90870` if built with the iOS 27 SDK and `Info.plist` lacks `UILaunchScreen`/`UILaunchStoryboardName`. We are on an iOS 26 floor now; this arms itself when the CI Xcode moves |
| D6 | **Export compliance** | `ITSAppUsesNonExemptEncryption = NO`; the CloudKit exemption is an inference, not a documented statement |
| D7 | **EU DSA trader status** | Must be declared even if we do not ship in the EU. Founder-owned, legal, not technical |
| D8 | **Screenshots** | Minimum 1179×2556 (Dynamic Island medium); must show the app in use; no alpha channel |
| D9 | **App icon variants** | 1024×1024 single size, plus **dark and tinted** variants. A near-black app needs a designed tinted icon — a real design task nobody scheduled |
| D10 | **TestFlight** | 90-day build expiry; external testers capped at 10,000; first build in a group is reviewed; TestFlight builds talk to **Production** CloudKit |
| D11 | **No iCloud account** | No Apple source mandates a local-only fallback, but a hang or crash is a 2.1 failure. **The app has no designed state for this** |

### E. Still nobody's job

Content inventory (`COPY.md`) · state matrix · device matrix (15 / 15 Pro Max / 16e) · the five colourway colours and the burst particles as an asset · orbit maths at N planets · Shop thresholds · string catalogue even though v1 is English · name clearance · what the sun's counter shows after a reinstall.

### G. What the decisions closed (added 26 Nov)

Every Tier A item is now decided; the register below is kept because the reasoning is
the record, not because the questions are open.

| Was | Closed by |
|---|---|
| A1 "daily"/"weekly" undefined | D-50 (midnight, local date) · D-82 (weekly has no streak) |
| A2 day boundary | **D-50** — midnight, no setting |
| A4 a missed repeating planet | **D-51** — nothing, unless `streak` is on |
| A6 clock manipulation | still open; position is the assistant's |
| A7 timezone travel | position: device zone at throw time — **D-9, D-50**; edge case accepted |
| B1 mis-throw irreversible | **D-46** — deferred on purpose, not a gap |
| B2 what spawns tomorrow | **D-45** — nothing; repeating planets survive |
| B3 editing a plan | **D-72** — editable, history frozen |
| B4 deleting a planet | **D-71** — log kept, name snapshotted |
| B5 camera gate | **D-52** — any photo, kept, seen in the log (D-53) |
| B6 score gate | **D-56, D-62** — cannot fail, 1–999 |
| B7 gate photos | D-52, D-53; deletion path still missing |
| B8 two throws, one planet | **D-63, D-67** — allowed, second pays 0 |
| C1 Dynamic Type | **D-48** — capped, not supported |
| C2 Reduce Motion | **D-48** — honoured for continuous motion |
| C3 haptics | **D-47** — in scope, work at device testing |
| C4 sound | **D-47** |
| C5 light appearance, C6 orientation, C7 other toggles | assistant, one line each, at build |
| D1–D11 submission gates | recorded in `research/SHIPPING.md`; D11 (no iCloud) still undesigned |
| E content inventory | **`COPY.md`** now holds all 33 onboarding and navigation strings |
| E state matrix, device matrix | still owed, at screen design time |

### F. What this pass closed

`CloudKitDatabase.none` exists and is the documented lever for a local-only store; CloudKit schema must be **deployed** to Production manually and `initializeCloudKitSchema` needs the Core Data layer under `#if DEBUG`. Haptics vocabulary, lifecycle and the "simulator cannot play haptics" boundary are now recorded in `research/HAPTICS.md`. Time and recurrence in `research/TIME.md`. Submission gates in `research/SHIPPING.md`.

