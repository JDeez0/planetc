# Planetc — Process Plan

**Status: a plan, not a build.** This supersedes `PLAN.md` where they disagree.
`PLAN.md` was written against a browser stack; D-7 has since made the target an
iPhone app, so its stack sections are stale and its product sections remain
proposals.

Read `DECISIONS.md` first. It holds 103 entries and is the only place a decision counts.

---

## 1. What the founder's answers changed

| Answer | What it removes | What it adds |
|---|---|---|
| iPhone v1, Android later, watchOS last | Every Android/Flutter/RN performance finding in `research/` | A single-platform constraint that halves the proof burden |
| iPhone 15 floor | All legacy-device hedging | **60 Hz display** → the 120 Hz corpus is dormant; budget is 16.6 ms |
| No monetisation | StoreKit 2, Play Billing, paywalls, review §3.1 | Nothing to verify server-side |
| No social | Accounts, moderation, reporting, community rules | — |
| Sync via iCloud, no accounts | Identity, auth, backend | A private DB and a merge rule to design |
| No notifications | Authorisation, channels, exact alarms, Doze, background scheduling | — |
| Own calendar view only | EventKit, `CalendarContract`, permission prompt | — |
| No widget | WidgetKit budgets, timelines, intents | — |
| English only | ICU, plural rules, RTL, expansion testing | — |
| No accessibility in v1 | Dynamic Type, VoiceOver, reduced motion, contrast audits | A deliberate exclusion to revisit |
| Both recurring and dated | — | The largest unspecified product area |

**The single biggest technical consequence:** at a 60 Hz floor, the hardest
performance constraint in the research disappears. Everything about
`CADisableMinimumFrameDurationOnPhone`, `preferredFrameRateRange`, 8.3 ms
budgets, and ProMotion rate ladders is **not a v1 concern**. That is one fewer
class of bug that can make a first attempt look amateur.

## 2. What the research still answers, and what it no longer needs to

**Live and directly usable — iOS, now:**

- Frame budget and measurement: 16.6 ms; hitch time ratio ≤ 5 ms/s as the gate;
  Instruments' Animation Hitches; offscreen-pass elimination (shadow paths,
  masks, squircle masks, blur); `drawingGroup` vs `compositingGroup` and its
  failure modes; `List` vs `LazyVStack` measured (`5.53 s` vs `52.3 s` for 1000
  items); `Canvas` vs views (`500 Circles = 12 fps`, in `Canvas` = 60 fps).
- Motion: the M3 spring tokens and their bezier fallbacks; Carbon's 20 ms
  stagger and <500 ms total; enter/exit asymmetry (exits 50–100 ms shorter);
  the spring tier table (tight 0.14 / responsive 0.32 / elastic 0.42 /
  expressive 0.48 / calm 0.5); Reduce Motion as substitution — kept as reference
  even though a11y is out of scope, because system settings still exist.
- SwiftUI APIs and their traps: `matchedGeometryEffect` needs exactly one
  `isSource`; zoom transitions need `matchedTransitionSource`; content
  transitions only fire inside an `Animation` transaction; `PhaseAnimator` /
  `KeyframeAnimator` (don't do work in the content closure); `CustomAnimation`;
  `Transaction` origin.
- Colour: CSS Color 4 (Oklab default, gamut volumes sRGB 0.820 / P3 1.233,
  gamut mapping, ΔEOK JND 0.02) and APCA's Lc scale. **APCA specifically
  invalidates WCAG 2 ratios as a design tool for dark mode.**
- Typography: SF Pro tracking per point size, Dynamic Type tables, the
  prohibition on bundling SF Pro/Compact/Mono/New York, `ScaledMetric`, OFL 1.1's
  five conditions, `fonttools` subsetting (`--no-hinting` ≈ 30% smaller).
- Layout: size classes describe *space*, not device; safe areas; tvOS/visionOS
  specifics (irrelevant now, kept).
- Icons: SF Symbols (4 render modes, 9 weights, 3 scales, the app-icon
  prohibition) and Material Symbols (Apache 2.0, subset 295 KB → 1.7 KB).
- Persistence: SwiftData's two migration cases and the uniqueness gotcha;
  Data Protection classes; the GRDB benchmark as a prior on object-mapping cost.
- Time: `Calendar.firstWeekday` is read-write and calendar-dependent; weekday
  units are one-based with 1 = Sunday for Gregorian/ISO.
- Release: phased release percentages, the 3-prompts-per-rolling-year ratings
  cap and the "never from a button" rule, 30-character app name, Xcode 26
  required for uploads since 28 April 2026, CI cost table.

**Dormant, kept for later phases:** everything Android, Flutter, React Native,
Unity-as-a-library, Play Billing, and cross-platform CI.

**Now out of scope entirely:** monetisation, social, notification, widget,
EventKit, localisation, accessibility.

## 2c. The design phase

Design happens by **artifact**, not by drawing. Five artifacts, in this order.
The first three have almost no interpretive slack; the last two do, so they are
reviewed together.

| # | Artifact | What it is | Slack |
|---|---|---|---|
| 1 | **Screen & state inventory** | every surface, every state, one line each | low |
| 2 | **Box wireframe** | ASCII layout in a fenced block — diffs, renders in a terminal, no tool | low |
| 3 | **Content inventory** (`COPY.md`) | every literal string, with its screen and state | none |
| 4 | **State matrix** | each surface × each state × content extremes | medium |
| 5 | **Token table** | type, colour, space, radius, motion — DTCG-shaped, typed | none |

**The completeness bar** (from Carbon's component checklist and agency handoff
lists, adapted): a screen is not specified until it has its strings, its states,
its content extremes (longest title, zero planets, twenty planets), its motion
values, and its interaction rules. "Empty states, error states and negative
scenarios are the ones most often missed" — and error copy is the thing builders
invent when it is absent.

**Every row carries a status**: `todo` · `in review` · `done`. The point is that
incompleteness stays *visible* rather than being felt. A spec that is 60% done
should look 60% done at a glance.

**Pass order.** Inventory → flows (zoomed out: activities, not features) →
per-screen structure → states → tokens → motion. Tokens come *after* structure
because a token chosen before the layout exists gets re-chosen.

### The elicitation protocol

1. **Set the stage before showing anything.** State the problem, the stage, and
   the kind of feedback wanted. Designers who show work without framing get
   taste reactions.
2. **Sort what comes back into three buckets.** *Problem-focused* ("I couldn't
   tell what this was") — gold, always dig in, even when the proposed fix is
   wrong. *Prescriptive* ("make it bolder") — ask why; the problem underneath is
   usually real and the fix usually isn't. *Subjective* ("I don't like it") —
   acknowledge, do not act on alone.
3. **Force binary choices, then ask for the reason.** Two options, genuinely
   appealing, parallel, specific. The choice is the signal; the reason is the
   data. (This is the format that has worked in this project.)
4. **Reverse-demo.** Rather than asking what they want, ask them to walk through
   apps they already use and narrate what they like and dislike. Produces
   references and anti-references without needing design vocabulary.
5. **Play back.** Restate what was said in different words and invite correction.

**Decoder** for the phrases that will arrive: "it needs more pop" = flat or low
contrast, ask whether globally or in one area. "Make it look like [brand]" = they
want the *feeling*, ask which part. "Someone didn't get it" = a real clarity
problem. "I like it, but…" = the "but" is the whole message.

### The perfectionism rule

**Gold plating** is adding detail nobody asked for inside the agreed scope.
**Scope creep** is expanding scope without retiring anything. Both are the same
failure at different scales, and the countermeasure is a rule rather than a
feeling:

> **New detail must either retire something or name what it costs.**

And the cadence: a screen gets statuses updated every pass, and a review every
third pass — adding anything a builder had to ask about, removing anything
unused.

## 2d. The design phase plan — the work packages

**What this is.** The order that turns the product decisions into a specified app
with no code (D-100 is this plan itself, not a product rule). Each package names its artifact, its owner, its exit criterion, and the
number of sessions it is expected to take. All packages are `todo`.

Method and order are decision **D-100**. Product content is not.

| # | Package | Artifact | Owner | Exit criterion | Sessions |
|---|---|---|---|---|---|
| WP-0 | **Method scaffolding** — this section, the artifact registry, the state-matrix template, the device matrix | registry table, all rows `todo` | assistant | every surface × state has a row and a status; the device matrix names a render device | 0.5 |
| WP-1 | **Screen & state inventory** | artifact 1 | assistant | one line per surface per state, including **no-iCloud**, **at the cap**, **first launch**, **camera denied**, and **reinstall over restored data** | 1 |
| WP-2 | **Flows**, activity level, not feature level | artifact 1b | assistant | cold launch → onboarding → one dub (all three gate branches) → make a plan → review → delete → reinstall; every abandon and cancel edge drawn | 1 |
| WP-3 | **The System surface** — sun, orbits, **the sky**, counter, tab bar, the touch card, the aim viewport | artifact 2 + 3 | assistant | box wireframe at **N = 0, 1, 6, 12, 25**; the arc radius, the viewport size and the **dub's stall point** are numbers; the orbit curve is a formula; the sky has a density and a rule for whether it moves | 1–2 |
| WP-4 | **The two gate panels** and the transition between them | artifact 2 | assistant | camera (full-screen) and keypad (sheet over scrim) wired against WP-3's stall position; both abandon paths drawn | 1 |
| WP-5 | **The planet card and the Plans cards** — the six-things problem | artifact 2 | assistant | what the card shows **at rest** versus **on tap**, decided once; the list form mirrors it | 1 |
| WP-6 | **The create-plan form and the Calendar** — month grid and day/hours | artifact 2 | assistant | field order on the sheet; a scheduled slot and a hit mark coexist at the same hour; `new plan` at the cap drawn | 1 |
| WP-7 | **Shop, log rows, score history, empty states, and the two deletions** — a planet and a photo | artifact 2 + 3 | assistant | one row shape each for photo, score, both, neither, deleted planet, sun day-row; the score-history sheet and its empty case; the deletion gesture, its confirmation and its strings | 1–2 |
| WP-8 | **Tokens** — type, colour, space, radius, motion | artifact 5 | assistant proposes; founder picks typeface and colour | every value typed; the **dim token specified once for three surfaces** (D-86); the shared impact animation specified once (D-49); the icon lexicon of seven glyphs; all motion except the 2 s death | 2 |
| WP-9 | **The state matrix** and the third-pass audit | artifact 4 | assistant | each surface × each state × content extremes (longest title, 0 planets, 25 planets); every third pass reviewed | 1 |
| WP-10 | **The copy sweep** — the strings every package drafted, reviewed as one voice, plus the four that belong to no surface | artifact 3 | founder | `COPY.md` has a string for every state in the matrix, no two strings share a meaning, and the cap refusal, the multiplier labels and the broken-streak wording are final | 1 |
| WP-11 | **Readiness review** — the bar below, checked row by row | this section | assistant | every bar item is met or has a named owner and cost | 1 |

**Expected total: thirteen and a half to fourteen and a half sessions.** Four of the twelve packages need
founder input — WP-8's two picks, WP-10's sweep, WP-1's states only the founder
knows, and the **copy elicited inside WP-3…WP-7** (D-102).

### Strings are elicited inside each package, not saved for the end

D-102. Copy is artifact 3 and it travels with artifact 2: every structure package
above drafts its own strings into `COPY.md` in the same change as its wireframe,
and the founder picks between drafted options at that point. Three tiers:

| Tier | What it is | When | Why then |
|---|---|---|---|
| **A — structural** | strings whose length or count decides layout: tab names, form labels, the gate panels' verbs, the cap refusal, the multiplier labels, the delete confirmation | before the wireframe of the screen that holds them | A card that fits a 4-word title does not fit a 14-word refusal discovered later |
| **B — state** | one line per state in the matrix: empty, capped, dimmed, broken streak, camera denied | with the matrix (WP-9) | The state list is not known until the inventory exists |
| **C — incidental** | notices, sheet titles, button verbs with one obvious wording | drafted by the assistant, confirmed in a batch | Cheap to change, expensive to discuss one at a time |

**Every tier-A and tier-B string is a forced choice of two**, differing in exactly
one dimension — length, tense, case, or warmth — with what each choice costs stated
beside it (PROCESS §2c, elicitation protocol items 3 and 5). Never "what should this
say". The founder's words remain the decision (D-39); nothing here lets the
assistant invent a voice.

### The readiness bar — what must be true before the founder can lift D-23

D-23's own exit condition is "when the founder says to build", and names no
prerequisites. This is the list that should make that answer safe to give:

1. Every surface in the registry has a box wireframe and a state-matrix row, both
   `done`.
2. Every string in every state of the matrix is in `COPY.md`.
3. The token table is complete and typed — including the dim token, the impact
   animation, the seven icons, and the spacing scale.
4. The data model is drafted against the add-only constraint (§1.1 of
   `PLANNING.md`), and its invariants are rows in `INVARIANTS.md`.
5. The five uncertainty classes are decided: DST, the clock-tamper position, the
   hold window, the orbit maths at N ≤ 25, the arc geometry.
6. The build-phase blockers in `PLANNING.md` §2 are ratified: scaffold, Swift
   version and concurrency mode, repo skeleton, bundle id.
7. The new entry that supersedes D-23 names **what is created first**.

### The deadlock this plan cannot resolve on its own

**D-23 forbids scaffolds; D-40, D-41 and D-43 require a rendered screen for the
founder to judge anything.** D-40: "build something real first; never ask for a
description of a screen that could be rendered." Renders come from Codemagic
(D-44) and a render needs a scaffold. So under D-23 as written, **not one visual
decision in WP-3…WP-9 can be judged by the founder** — box wireframes are the
assistant's own opinion, and the typeface and colour picks cannot be seen.

Three exits, and only the founder can pick one:

| | Exit | What it costs | What it risks |
|---|---|---|---|
| **A** | A narrow, throwaway **specimen scaffold**: one screen carrying a type specimen, colour chips, the spacing and radius cards, and the dim token in its three contexts. No app surfaces. Deleted after the picks | 1–2 Codemagic runs | The artifact argues for a palette before a screen exists |
| **B** | Lift D-23 **once**, and build each screen as it is designed, judging it while it is still provisional | the full build loop, early | The original failure mode: a built screen becoming the decision (D-22, D-23) |
| **C** | Design blind. No visual is judged until WP-11, then judge inside the build phase | nothing now | Every visual decision is made twice; WP-9 becomes guesswork |

**Recommendation: A**, because it is the only exit that produces a judgeable
artifact while keeping D-23's actual purpose intact — no product screen exists to
argue for itself.

### What this plan deliberately leaves out

- **No more craft research.** `research/` is ~3,000 lines; its marginal value is
  low. The one exception is the **licensing block** (PROCESS §8 item 1), which
  WP-8 needs and which three passes have failed to return.
- **No recurrence engine, no sync merge policy, no schema deployment** — all
  build-phase, all blocked by D-23.
- **No Profile design** — deferred (D-89), and WP-11 carries it as a named debt
  rather than a screen.

## 3. The canon — one home per fact

| File | Owns | Must never hold |
|---|---|---|
| `DECISIONS.md` | Every decision, with date, why, alternatives, status | Aspirations |
| `PROCESS.md` (this) | How work is done: gates, order, artifacts | Product detail |
| `INVENTORY.md` | Artifact 1: every surface × every state, with its status | Design decisions, copy |
| `PLANNING.md` | The register of everything still to be decided, with owners | Decisions themselves |
| `DESCRIPTION.md` | The founder's words, recorded verbatim | Interpretation |
| `PLAN.md` | Product description, revised as the founder explains it | Anything marked decided |
| `AGENTS.md` | The behaviour contract for the agent, incl. MCP rules | Product choices |
| `DESIGN.md` | *(not yet created)* Prose: the visual rules and the feel | Raw numbers only |
| token file | *(not yet created)* The single source of every visual value | Rationale |
| `research/*.md` | What the evidence says, with sources | Recommendations stated as decisions |
| `INVARIANTS.md` | Rules that must never break, testable | Wishes |
| `EDGE-CASES.md` | Named hard cases and their expected behaviour | Guesses |

Rule: if a fact appears twice, one copy is wrong. Generated files carry a header
and are never hand-edited. No generated files exist yet (D-23).

## 4. The loop

From the playbook, and unchanged by the platform switch:

1. **Freeze order**: navigation → chrome → tokens → primitives → one reference
   screen → surfaces. Nothing downstream is built on an unfrozen upstream layer.
2. **≤5 decisions per session.** A session that opens ten questions closes none.
3. **No "first pass".** A screen is either built against the canon or it is a
   sketch that is labelled a sketch.
4. **A mockup is a proposal, not a decision.** The founder's word is the
   decision; the mockup is evidence for it.
5. **Proof ladder**: build → test → screenshot → read the screenshot → decision.
   An unread screenshot is not a proof.
6. **One tap to act; undo instead of confirmation.**

## 5. What "professional on the first try" means operationally

Not "the first render is perfect". It means: **every defect class has a gate that
catches it before the founder sees it.**

| Gate | Catches | How |
|---|---|---|
| Tokens generate everything | Drift between a value and its use | Build fails if a component hardcodes a colour, radius, or duration |
| Story/preview per component | A component that only works in one place | One preview per state, colocated |
| Screenshot read | Layout that is wrong in a way tests cannot see | Render, read the image, state what is wrong |
| Frame-time trace | Jank on the floor device | Instruments; hitch ratio ≤ 5 ms/s |
| Day-boundary tests | Time bugs | Fixed clock injected; no `Date()` inside rules |
| Migration test | Data loss on schema change | Old schema fixture → migrate → assert data survives |
| Decision log | Silent reversal of a founder answer | Every change cites its D-entry |

The last one exists because of what already happened in this project: product
decisions were written as settled and had to be reverted. The gate is that a
build change names the D-entry that authorises it.

## 6. Stack — settled

| | |
|---|---|
| Framework | **SwiftUI** (D-20) |
| Deployment floor | **iOS 26** (D-21) |
| Device floor | **iPhone 15** — 60 Hz, 16.6 ms (D-8) |
| Scaffold | **deleted** (D-22) |

**Decided, and it retires D-1.** The web stack (Vite, React, Tailwind,
Storybook, Vitest) is superseded, and every artifact built on it is gone —
including the token generator and the draft palette, neither of which was
authorised.

The architecture that follows from D-7 and D-20, to be recorded as a technical
decision when the build phase opens: **product rules in a platform-free layer**
— dates, day keys, streak arithmetic, validation, undo — with no UI and no clock
of its own. That layer is what a future Android app translates and what a watch
companion shares. It also means the 16.6 ms budget goes entirely to rendering.

No such code exists. It is a shape to keep in mind while planning, not a task.

## 7. Build sequence (proposal — not ratified)

1. Rules + day model, with tests, no UI. Includes the day-boundary cases.
2. Tokens: base → semantic, generated, previewed.
3. App shell: navigation, chrome, one screen that is real.
4. Primitives: the handful of controls the product actually needs.
5. One vertical slice, end to end, proven by screenshot and trace.
6. Surfaces, one at a time, each gated.

Nothing in step 1 is visible, which is why it goes first: it is the only part that
can be proven without a taste decision.

## 8. Research status — the backlog is now four items

Four passes produced ~2,000 lines across three files. The marginal value of more
craft research is now low. What remains genuinely open:

1. **Licensing block** — Phosphor / Lucide / Font Awesome / Heroicons terms, and
   SFX licensing. Cheap, one page each, expensive to get wrong. *(Three passes
   have failed to return it.)*
2. **Recurrence, when the model needs it** — RRULE expansion and its edge cases.
   Deliberately deferred per D-18: do not research an engine before the model.
3. **Day-boundary correctness** — DST, the 23/25-hour day, device clock changes.
   A testing problem more than a research problem; belongs in step 1.
4. **SwiftUI component-catalogue retrieval** — the Storybook-MCP equivalent for
   a native app. Needs a decision about the tooling before it needs research.

## 9. Known risks

- **Accessibility is excluded, not solved.** Recorded in D-17 as a chosen
  exclusion. The research stays on file so the cost of adding it later is
  measurable rather than a surprise.
- **Recurrence is unspecified**, and it is the part most likely to force a data
  model change. That is why it is not being pre-designed (D-18).
- **Sync merge semantics are undesigned.** iCloud with one writer per record is
  simple; two devices editing the same day offline is not. Small surface, real
  edge cases.
- **The plan can outrun the product.** Four research passes produced more craft
  than the product description currently needs. The corrective is to stop
  researching and start listening to how the app works, which is founder-owned.

## 10. What I need from you

Nothing is blocking. The three questions that were blocking are answered and
recorded (D-20, D-21, D-22).

The next input is the product model, whenever you want to start explaining it —
the shape of a goal, a day, a dub. Until then the correct behaviour is to stay
in planning: no artifacts, no assumptions about recurrence, no research that the
product description hasn't asked for.
