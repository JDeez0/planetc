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

Design happens by **artifact**, not by drawing. Seven artifacts (D-105), in this order — and
the one source they are all compiled from, which D-109 makes explicit. The first three have
almost no interpretive slack; the last two do, so they are reviewed together.

**Before any artifact: the narration (D-110).** The founder tells a surface or a flow as a
sequence of steps — what is on screen, what is touched, what that does, what is on screen next —
and the assistant asks for each step with one fixed shape (`AGENTS.md` §2c). There is no fixed set
of narrations: one is opened when the work reaches a surface or a state, and the queue lives in
`FLOWS.md` §2. The telling is not an artifact; it is the source the artifacts are compiled from.
Artifact 1 is therefore a **compile**, not an elicitation, and the assistant hands back only the
cells the narration never reached. Artifact 4 is the cross-check on the narration and may never be
the first time a hole is noticed.

| # | Artifact | What it is | Slack |
|---|---|---|---|
| 0 | **Element ledger** (`USER-FACING.md`) | every visible element and behaviour, its states, its session | low |
| 1 | **Screen & state inventory** (`INVENTORY.md`) | every surface, every state, one line each — compiled from the narration, never elicited | low |
| 1b | **Flows** (`FLOWS.md`) | the queue of narrations and the founder's words, verbatim; the transitions, carriers and per-surface content lists compiled from them | none on the source, medium on the compile |
| 2 | **Box wireframe** | ASCII layout in a fenced block — diffs, renders in a terminal, no tool | low |
| 3 | **Content inventory** (`COPY.md`) | every literal string, with its screen and state | none |
| 4 | **State matrix** | each surface × each state × content extremes | medium |
| 5 | **Token table** (`design/tokens.md`) | type, colour, space, radius, motion — DTCG-shaped, typed | none |
| 6 | **Spike** (`samples/`, gitignored) | a throwaway built to answer one question: one render run, a stated deletion day, one note surviving | n/a |

**The completeness bar** (from Carbon's component checklist and agency handoff
lists, adapted): a screen is not specified until it has its strings, its states,
its content extremes (longest title, zero planets, twenty planets), its motion
values, and its interaction rules. "Empty states, error states and negative
scenarios are the ones most often missed" — and error copy is the thing builders
invent when it is absent.

**Every row carries a status**: `todo` · `in review` · `done`. The point is that
incompleteness stays *visible* rather than being felt. A spec that is 60% done
should look 60% done at a glance.

**Pass order.** Narration → flows (zoomed out: activities, not features) → per-screen structure
→ states → tokens → motion. Tokens come *after* structure because a token chosen before the
layout exists gets re-chosen — and, since D-109, tokens are the assistant's to propose, marked
`P`, judged inside a rendered screen.

### The elicitation protocol

1. **Set the stage before showing anything.** State the problem, the stage, and
   the kind of feedback wanted. Designers who show work without framing get
   taste reactions.
2. **Sort what comes back into three buckets.** *Problem-focused* ("I couldn't
   tell what this was") — gold, always dig in, even when the proposed fix is
   wrong. *Prescriptive* ("make it bolder") — ask why; the problem underneath is
   usually real and the fix usually isn't. *Subjective* ("I don't like it") —
   acknowledge, do not act on alone.
3. **Force a binary choice only where the answer is genuinely binary.** Two options, both
   appealing, parallel, specific — the choice is the signal, the reason is the data. It is the
   right instrument for wording and for a value with two credible answers (D-109). It is the
   wrong instrument for composition, atmosphere, or anything the founder must originate: those
   get a whole to argue with, or a prompt and a blank page.
4. **Reverse-demo.** Rather than asking what they want, ask them to walk through
   apps they already use and narrate what they like and dislike. Produces
   references and anti-references without needing design vocabulary.
5. **Play back.** Restate what was said in different words and invite correction.

**Decoder** for the phrases that will arrive: "it needs more pop" = flat or low
contrast, ask whether globally or in one area. "Make it look like [brand]" = they
want the *feeling*, ask which part. "Someone didn't get it" = a real clarity
problem. "I like it, but…" = the "but" is the whole message.

### The compile protocol

What the assistant does with a story, and what it must not do.

1. **Transcribe before interpreting.** The founder's sentences go into `FLOWS.md` in their own
   words, numbered, before anything is derived from them.
2. **Compile three things**: the transitions (from → to, trigger, what carries, what persists,
   what is recomputed), one content list per surface, and the open cells — every state the four
   tellings never reached, each with the surface it belongs to.
3. **Ask only about the open cells, and only in the founder's terms** — "in the third story,
   when the throw is cancelled, what is on the screen after?" Never about a matrix coordinate.
4. **Never enshrine a rule the founder did not say.** A compiled transition is `proposed` until
   it is confirmed in the founder's words; a correction arrives as more story, and the compile
   is re-run rather than patched.
5. **Keep the count.** A compile that produces more open cells than the last one has lost
   ground, and says so.

### The perfectionism rule

**Gold plating** is adding detail nobody asked for inside the agreed scope.
**Scope creep** is expanding scope without retiring anything. Both are the same
failure at different scales, and the countermeasure is a rule rather than a
feeling:

> **New detail must either retire something or name what it costs.**

And the cadence: a screen gets statuses updated every pass, and a review every
third pass — adding anything a builder had to ask about, removing anything
unused.

## 2d. The design phase plan

**The plan is `WORKPLAN.md`** (D-106). Seventeen sessions, S0…S16, over five zoom levels and
seven instruments; `USER-FACING.md` carries the element ledger that a session edits; `FLOWS.md`
carries the queue of narrations, the founder's words and the transitions compiled from them; `QUESTIONS.md`
carries every open item. This section keeps only what belongs to method, and the history of
why the eleven work packages were replaced is in `PROCESS-REVIEW.md`.

**The order inside the sessions is still D-100's**: System first, then the two gate panels, the
planet card and the Plans cards, the create/edit form and the Calendar, the Shop with its log,
score history and the two deletions, then tokens, the state matrix and the copy sweep. What
changed on 27 Nov is what surrounds it:

1. **Narration before structure** — the founder tells a surface step by step, and the flows, the
   transitions and the per-surface content lists are compiled from the telling (D-110). Every
   session that touches a surface opens with its narration; the matrix checks the narration, it
   never replaces it.
2. **The atmosphere is chosen, not elicited** — typeface, scale, numerals, colour, spacing and
   motion are the assistant's provisional set, marked `P`, judged whole inside one rendered
   screen and frozen when the founder accepts or overrules them. No session after S1 may
   introduce a value that is not in `design/tokens.md`.
3. **One reference screen** — the System may be built as real code and judged provisionally,
   capped at three passes. It is the screen that proves the pack and the tokens; every later
   surface copies it rather than inventing a value (D-104).
4. **Throwaway spikes are legal** — one question, one render run, a deletion day (D-104).

### The readiness bar — what must be true before the founder can lift D-23

1. Every surface in the ledger has a box wireframe and every element marked `L` or `P`.
2. Every string in every state of the matrix is in `COPY.md`, `chosen`.
3. The token table is complete and typed — the dim token, the impact animation, the seven
   icons, the spacing scale.
4. Every flow in `FLOWS.md` is drawn, with every abandon and cancel path.
5. The five uncertainty classes are answered or named as debts with an owner: the DST pair,
   the clock-tamper position, the orbit formula, the hold window, and every motion value
   except the 2 s death.
6. Every third pass has been reviewed (D-41).
7. Every rule hole in `QUESTIONS.md` is `answered`, `deferred` or `waived` — no row may be
   left `open` without a named owner and a cost.

**Item 7 used to require the entry that supersedes D-23, which only exists after the lift —
so the bar could never be met. It is replaced by the sentence above. The lift itself is a
separate act: the founder says build, and D-104's successor records what is created first.**

### The deadlock, and how it was closed

D-23 forbade scaffolds; D-40/D-41/D-43 required a rendered screen to judge anything. Three
exits were written (A: a throwaway specimen; B: build each screen as it is designed; C: design
blind and judge at the end). **D-104 closes it as A then B-for-one-screen**: A settles the
values, B settles only the System's composition and feel. The reasoning and the evidence are
in `PROCESS-REVIEW.md` §6.

### What this plan deliberately leaves out

- **No more craft research.** `research/` is ~3,000 lines; its marginal value is
  low. The one exception is the **licensing block** (PROCESS §8 item 1), which
  WP-8 needs and which three passes have failed to return.
  **D-195 amends this: `reference/` is an archive, not a research lane.** Findings
  may land there and may be consulted when a *named element* is being designed;
  they may never justify adding scope. A pass into `reference/` is commissioned by
  a question in `QUESTIONS.md`, never by curiosity.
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
