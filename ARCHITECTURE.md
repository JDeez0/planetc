# Architecture — how the thing gets built

**Status: plan.** Not a decision, not evidence. `BUILD.md` answers *what will the platform do on which screen*.
This answers the other half: **what is the app made of, in what order, and what proves it.** It adds no surface,
no element and no copy.

Read it before the first session that writes product code (S13 onward) and before any session that adds a platform
type. Do not read it to design — like `BUILD.md`, it has no design in it.

---

## 1. Review of `BUILD.md`: four corrections

`BUILD.md` is sound and its sequencing table (§12) stands. Four things in it are wrong or too confident, and each
one changes what a session does.

### 1.1 The seam already exists — the problem is smaller than §3 says

§3 calls the four undrawable gate states "missing" and proposes drawing them "with no camera at all". The mechanism
is already in the codebase and it is the one the renderer uses:

```swift
enum OnboardingBeat: String, CaseIterable, Sendable {   // OnboardingScreens.swift:13
enum SpecimenVariant: String, CaseIterable, Sendable {  // SpecimenScreen.swift:9
```

and `RenderTests` walks every case:

```swift
for (index, beat) in OnboardingBeat.allCases.enumerated() {   // RenderTests.swift:56
```

So a gate state is not a new capability; it is a **`CaseIterable` enum consumed by a `switch`**, exactly like the
fifteen beats. S5 gains `enum GateState { case prompt, denied, live, capturing, unavailable }` and the row on the
sheet becomes five screens. Nothing new is invented; one more axis is parameterised.

**The correction that matters:** the harness is *parametric*, so the state must be an **input to the view**, never
read from `AVCaptureDevice.authorizationStatus` inside it. A view that asks the system its own state cannot be
rendered, cannot be screenshotted on CI, and cannot be drawn on the sheet. §5 turns this into a rule.

### 1.2 Gate 13 is a regex and a `note`, not an enforcement

`BUILD.md` §11 says "Gate 13 is *no value lives in a view that is not a token*, so anything above that becomes a
number must be one." What gate 13 actually does:

```sh
magic=$(grep -rnE '\.(frame|padding|cornerRadius)\((width|height)?:? *[0-9]' apps/ios/Sources --include='*.swift' | wc -l)
… note "$magic literal layout value(s) in the Swift — each must be a token or a named stand-in"
```

Three modifiers, numeric literal first argument, and it **notes rather than fails**. `Path` control points,
`CGRect(x:y:)`, `Image` insets, `alignmentGuide`, `Spacer(minLength:)`, and every value inside `DatePicker` or
`AVCaptureVideoPreviewLayer` pass it untouched. The discipline is real, but it is **the author's**, not the gate's —
which is the same lesson as D-238's (a gate that parses is not a gate that builds). Say so where a session will read
it, or a session will trust it.

### 1.3 Gate 14 is bidirectional, so scaffolding ahead of a screen fails

```sh
[ -n "$orphans" ] && bad "layout: declared but never placed:$orphans"
[ -n "$ghosts" ]  && bad "layout: placed but not in the manifest:$ghosts"
```

Declaring the `gate` layout elements before S5 draws them is a **failing commit**, and the same shape applies to
tokens in the words sheet. So `BUILD.md` §11's table of four new token groups is not a work item — it is a
**consequence of drawing**, arriving in the same commit as the screen that reads them. There is no scaffold phase.
This is a feature: it is the mechanism that keeps `INVENTORY.md` honest, and it removes the "set up the plumbing
first" work that would otherwise be first.

### 1.4 CI can never prove S5 behaves

`RenderTests` uses `ImageRenderer` in-process — no simulator boot (`RenderTests.swift:10-14`). `ImageRenderer` cannot
host `AVCaptureSession`, and the compile workflow builds and does not run. So for the gate there are **three disjoint
proofs** and no two of them overlap:

| Proof | Where | Proves | Cannot prove |
|---|---|---|---|
| types | Codemagic build workflow | the API takes what it is given | anything about state or look |
| look | the founder's eye on a render | the drawing | that the camera works |
| behaviour | a device | prompt ordering, black frames, the async image | nothing else — it is the only witness |

`BUILD.md` §2 implies the compile gate closes the platform gap. It closes the **type** gap. S5's actual behaviour is
provable only on a device, and that should be written on the session, not discovered.

### 1.5 Also: the sheet and the Swift are two hand-kept lists

`scripts/paper.py` carries `BEATS`; `OnboardingScreens.swift` carries `OnboardingBeat`. Both are hand-maintained,
and nothing compares them. Adding five gate variants to one and not the other is invisible today. See §9.4.

---

## 2. Targets and the dependency rule

```
apps/ios/Sources/
  App/          PlanetcApp.swift          host + the one window
  Design/       Tokens Layout Copy .generated + Support.swift
  Reference/    SpecimenScreen  SystemScreen  OnboardingScreens
  <features>/   one folder per surface, added when its session runs
  Core/         the domain: day key, points, gate state, the log
  Services/     camera, clock, store — the only things that touch the platform
```

**The rule: `Reference` never imports `Services`.** The reference screens are the thing judged; they must render
without a camera, a clock or a store. A second rule follows: `Core` has **no SwiftUI and no AVFoundation** — it is
pure Swift over `Sendable` values, so it is testable on Linux, which is where the day-key and DST tests have to run.

`PlanetcApp` keeps showing the specimen until a surface exists (D-23, `PlanetcApp.swift:6-7`).

---

## 3. The gate as a type

One enum, one view, two providers. This is the whole of S5's structure:

```swift
enum GateState: String, CaseIterable, Sendable { case prompt, denied, live, capturing, unavailable }
```

- `GateScreen(state:)` draws all five. Everything it needs is a token (`gate.*`, `edge.safe`).
- The live preview is **one subview** behind a protocol-shaped seam: `CameraFrame` in the app, a flat rectangle in
  the reference. Same frame, same geometry, same scrim — **only the source of pixels differs**.
- The state is decided by a `GateModel` in `Core`, not by the view, and it is `Sendable` and constructible from a
  plain value:

```swift
struct GateModel: Sendable {
    var status: CameraStatus      // notDetermined / restricted / denied / authorised
    var didAsk: Bool
    var isCapturing: Bool
}
```

`CameraStatus` mirrors `AVAuthorizationStatus` but is **ours** — `Core` cannot see AVFoundation (§2), and a render
cannot construct the real enum.

**Why the stub and the live screen must be one view.** If the reference draws a *different* denial screen than the
app shows, the reference stops being evidence and becomes a second, unbuilt design. The moment a stub is easier to
draw well than the real one, the difference becomes an accidental design decision. One view, two providers, is the
only arrangement where "judged in the render" keeps its meaning (D-191…D-194).

---

## 4. Concurrency

Three threads of control, and each has exactly one home.

1. **UI and state.** `@MainActor`. `GateModel` and every view live here. No view touches the session.
2. **The capture session.** `AVCaptureSession.startRunning()` is documented blocking, so the session lives on **one
   dedicated serial queue**, owned by `CaptureService`, and is never started from the main actor. State changes are
   hopped back: `await MainActor.run { … }`, or an `AsyncStream<GateState>` the model consumes.
3. **The photo.** `capturePhoto(with:delegate:)` returns nothing and delivers through a delegate. The screen wants
   to `await` it, so the service bridges:

```swift
func capture(_ settings: AVCapturePhotoSettings = .init()) async throws -> Data
// delegate → withCheckedThrowingContinuation, resumed exactly once
```

That continuation is the technical answer to `BUILD.md` §4's "the platform inserts a real gap". The gap exists; the
`await` is where Q-14's choice lives, and it is one line either way.

**Three invariants the service owns**, from `API.md` §6:
- **one** settings object per capture — reuse with the same `uniqueID` *throws*;
- `didFinishProcessingPhoto` **is implemented**, or `capturePhoto` raises;
- `didAsk` is persisted, because the prompt only appears on the **first** `AVCaptureDeviceInput` and asking twice
  produces a different experience than asking once.

**A cancellation path, not an error path.** Cancelling a throw writes nothing (INV-006, EC-THROW-001), so the service
exposes `cancel()` that stops the session and drains the continuation with a cancellation error the *model* reads as
"return to the previous screen", not as a failure to show.

---

## 5. Rules the code must obey, and where each comes from

| Rule | Statement | Source |
|---|---|---|
| state is an input | no view reads the system's own state; it is passed in | §1.1 |
| the day key is components | `(y, m, d)` in `Calendar.autoupdatingCurrent`; never a `Date`, never `/86400` | INV-014 |
| one route to an instant | `nextDate(after:matching:matchingPolicy:.nextTimePreservingSmallerComponents, repeatedTimePolicy: .first)`; **`Calendar.date(from:)` is banned** | `API.md` §7, Q-20 |
| one provider per frame | the reference and the app differ only in the source of pixels | §3 |
| no platform type in `Core` | `Core` is pure Swift; `Services` is the only thing that knows a framework | §2 |
| the counter's width is fixed | `monospacedDigit()`, verified, or a hand-laid grid of cells | `BUILD.md` §6, Q-35 |
| a label is not a drawing | accessibility labels live in the tree, never on the glass — and they are **operability only**: no announcements, no hint text, no new copy (Q-41) | INV-015 (waived to D-48) |

---

## 6. Data: two stores, one of which cannot be rebuilt

D-54 says score history is *"a query over the dubs"*, and INV-002 says every day-derived fact is computed on read.
That decides the shape:

| Store | Content | Shape | Why |
|---|---|---|---|
| **the log** | every dub, append-only, one per line | JSONL | it is the record; it is never edited, so it needs no transactions and no migration |
| **the planets** | title, gates, day/time, repeat, colour | one JSON document | small, edited often, rewritten whole on change |

Not SwiftData, yet: a ledger that is only ever appended to gains nothing from a managed object graph, and pays for
it in schema migration. If a later session needs queries that a linear scan cannot answer, that is the moment to
revisit — not now.

**The failure mode to design against is a dub pointing at a planet that is gone.** Resolution: planets are
**archived, never deleted** (which one-shot consumption already implies, D-45), and a dub whose planet is missing is
**inert** — it keeps its points and loses its card. Nothing is ever repaired by rewriting the log.

---

## 7. Verification: four tiers, no two interchangeable

| Tier | Runs | Costs | Proves | Cannot prove |
|---|---|---|---|---|
| **pure unit** | Linux, `swift test` | milliseconds | day key, DST resolution, points, streaks, the log's parsing | any drawing |
| **render** | Codemagic, `ImageRenderer` | ~4 min, no simulator | the pixels exist at 402 × 874 × 3 | that a platform type compiles, that behaviour works |
| **compile** | Codemagic, `build-for-testing` | a macOS run from the 500 min | SwiftUI accepts the code | look, behaviour |
| **device** | a phone | the founder's time | prompt ordering, black frames, the async image, VoiceOver | nothing else |

`check.sh` (fifteen numbered gates, plus 14b and 14c) sits under all four and proves **consistency** — tokens, copy, layout, decisions — never
behaviour. Gate 12 is grammar (§1.2).

The DST tests belong to tier one and are cheap: fix a `TimeZone` (`America/Sao_Paulo` shifts at midnight;
`America/New_York` at 02:00), build the components, assert the resolution. They need no device and no render, which
is why `Core` being pure Swift (§2) is worth the rule.

---

## 8. What this obliges on the sheet

1. **Rows grow to the right, never down** — already the rule. S5's five states are **one row of five**, not five rows;
   the label carries the count.
2. **A state is a variant** — the sheet counts states as variants (a screen plus four states = five), so the running
   total on the master sheet changes meaning and must be recounted when S5 lands.
3. **The sheet must be able to draw what the renderer draws.** Both are driven by the same enum in spirit; see §9.4.
4. **No stub may look provisional.** A state drawn hatch-marked or greyed "because it is a stub" is a state nobody
   has judged. `unavailable` in particular is a *normal* screen (it is every render), so it cannot be drawn as an
   error.

---

## 9. Sequencing

Dependencies, not dates. A session may only start when its `after` is done; two sessions may run in parallel only if
neither writes `tokens.json`, `layout.json` or `COPY.md`.

| # | Work | After | Note |
|---|---|---|---|
| **A1** | `Core`: day key, points, `GateModel`, the log | — | pure Swift; testable on Linux; no rendering needed |
| **A2** | `Core` DST tests (two time zones) | A1 | closes Q-20's mechanics without a device |
| **B1** | `GateState` + `GateScreen` drawn at all five states | A1 | the tokens arrive here (§1.3) |
| **B2** | `CaptureService` + `CameraFrame` provider | B1 | first platform type → **compile gate** |
| **C1** | the create form against the real `DatePicker` | B1 | compile gate; `clock` tokens arrive here |
| **C2** | `Store` (planets document, dub log) | A1 | no UI |
| **D1** | the counter's digit test in the render | — | one line; can run any time |
| **E1** | gate 16: sheet rows ⇄ `OnboardingBeat` | B1 | see below |

**Parallelism rule.** A1/A2/D1/E1 are independent and touch no shared file. B1 and C1 both write tokens — run them in
sequence, never together.

### 9.4 The missing gate

`paper.py`'s `BEATS` and `OnboardingScreens.swift`'s `OnboardingBeat` are the same list kept twice. Add a gate that
parses the enum's cases and the sheet's item ids and fails on a set difference. It is the same class of gate as 14b
(a name check), it costs ten lines, and it is the only thing standing between us and a sheet that quietly stops
showing a screen that exists.

---

## 10. What not to build

- **No scaffold.** §1.3: tokens and elements arrive with their screen or the commit fails.
- **No product flow.** D-23 stands; `PlanetcApp` shows the specimen.
- **No SwiftData, no Core Data, no third-party framework** before a query needs it (§6).
- **No contrast derivation.** Q-32 recommends declaring the debt; deriving doubles the palette and needs a generator
  change (`BUILD.md` §11).
- **No reflow for Dynamic Type.** The composition is the invariant (`BUILD.md` §8).
- **No new `reference/` pass.** `API.md` §10's fourteen absences block nothing (`BUILD.md` §14).

---

## 11. Risks

1. **The stub becomes the design.** Mitigated only by §3's one-view rule; if the reference ever draws a different
   screen than the app, this file's premise is void.
2. **`Core` leaking SwiftUI.** It will happen the first time a helper "just needs a `Color`". A gate that greps
   `import SwiftUI` under `Core/` is cheaper than a review.
3. **The compile gate rotting.** `BUILD.md` §13's risk 2, unchanged, and now on the critical path of two sessions.
4. **Two stores, no transaction.** §6 accepts it because the log is authoritative and planets are archived. If a
   session ever deletes a planet, the accept becomes a bug.
5. **This file becoming a backlog.** Same corrective as `BUILD.md` §13.1: commissioned by a question.

## Passes

- **2026-12-07** — created, from `BUILD.md`, `API.md`, `INVARIANTS.md`, the gates 1–15 + 14b/14c as implemented in
  `scripts/check.sh`, `OnboardingScreens.swift`'s 15 beats, `RenderTests.swift`'s `ImageRenderer` loop, and
  `PlanetcApp.swift`'s empty shell.
