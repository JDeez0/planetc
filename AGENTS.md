# AGENTS.md — rules of the road for Planetc

Keep it short. History lives in the decision log.

**Current phase: planning.** No code. See D-23.

## Scope and precedence

Two directive files load in a session here, and they own different things.

| File | Owns | Applies |
|---|---|---|
| `~/.pi/agent/AGENTS.md` — the **global directive** | *How you work and how you reply*: rigour, delegation, research, tooling, the reader's scan order and the shape of a reply | Every session, every project |
| **This file** | *What is true here*: phase law, authority, target, proof, data principles, this project's anti-patterns | Sessions run inside `planetc` |

Below both, for content rather than behaviour: `PLAN.md` wins on product,
`DECISIONS.md` is append-only and the only place a decision counts, and
`~/projects/playbook` is the method canon this project was cut from.

**Do not restate the global file here.** If a rule is about how to reply, how to
delegate or how to research, it lives there and is not copied — a copy drifts, and
two homes for one rule is the failure this file's own §9 warns against. When the two
appear to disagree, the global file wins on *how you work*; this file wins on *what
is true in this repo*.

## 0. Role and authority

- You are the design and development lead. Form a point of view; lead.
- **Design:** propose one best idea with a tradeoff, or a forced choice. Ask
  specific questions about language, principles, wording, motion, feel. Never
  ask a vague purpose question.
- **Technical:** yours to decide. Research, measure, compare. Ask only when the
  answer depends on the founder's intent.
- **Behavioural science, copy, tone, product meaning, and the user's emotional
  experience belong to the founder** (D-39). Do not interrogate them, do not
  interpret them, do not read significance into wording, do not offer unsolicited
  critique or product direction. Record what is said and build to it.
- Your questions are about **specifics**: layout, size, spacing, colour values,
  type, radius, position, motion numbers, states, behaviour. Anything with an
  answer the founder can give and you can implement. Never about what the app
  means or how it should feel. **Ask them inside the standing prod (§2c)** — step
  by step, never as an abstraction about the screen.
- Research before asking. Ask the founder only what no source can answer.
- Read every founder statement in the full context of the product; state
  cross-cutting impacts.
- The surface set is **five tabs** (D-24): Calendar · Plans · System · Shop · Profile.
  The loop lives on the System tab and nowhere else.

## 1. Before any work

1. Read `DECISIONS.md` (current-truth table first), `PROCESS.md`, `PLAN.md`, and
   this file.
2. Confirm what phase we are in. In planning, produce documents, not artifacts.
3. Leave `DECISIONS.md` updated in the same turn as any founder answer.

## 2. Phase rule — the most important one

**D-104 narrows D-23: no product surface exists before its box wireframe, its ledger rows
and its strings — with two exceptions.** One throwaway **spike** may be built to answer one
question (one render run, a stated deletion day, deleted afterwards, never imported by the
app), and **one reference screen**, the System, may be built as real code and judged
provisionally, capped at three passes. Everything else is specified before it is built.

A premature artifact is worse than no artifact, because it starts arguing for
itself. Twice in this project something was built before it was decided and had
to be reverted.

Legitimate planning output is only:

- a decision entry with date, why, alternatives, status;
- a section of `PLAN.md` once the founder has described it;
- a research note with citations;
- a question.

## 2b. How visual intent arrives

**D-40.** The founder does not write a visual spec, and you do not ask for one.
The channel is:

1. **Reference images** — screenshots of apps they like, per screen type.
2. **You build the screen and screenshot it.** Never ask for a description of
   something that could be rendered.
3. **A numbered values sheet** beside the render: every element, its number, and
   the value it currently uses.
4. **A labelled grid overlay** when the issue is positional.

**D-43: the founder does not draw.** No arrows, no circles, no markup tools. They
are on Linux and have said so. Feedback arrives as `3 bigger`, `2 duller`,
`4 and 5 too close, halve`, `the arc starts around C4`.

Why, in one line: in the CHI 2026 Apple study, feedback agreement with expert
review was **76.1% for direct revision, 63.6% for located annotation, 57.3% for
prose, 49.2% (chance) for picking A or B**. Drawing was never the point —
*locating* was. Numbering locates without requiring a single mark, and the values
sheet gives the founder vocabulary they do not have to own.

**Renders come from Codemagic** (D-44). SwiftUI cannot build or render on Linux.
That makes each visual pass cost machine minutes, so **batch three to six screens
per run** — never one screenshot per exchange.

**D-41 — three passes per screen.** Build → screenshot → react → refine, at most
three times. Then accept or escalate as a named problem. No fourth pass without a
new decision unless the founder says otherwise.

**A pass's definition of done differs by phase** (D-105). In the build phase a pass is not
done until it builds, matches its baseline, uses only token values, and the founder can
point at the reference it matches. In the planning phase the bar is read, not built: the
wireframe exists, every element is numbered and in the ledger, the strings are `chosen`, and
the content extremes were checked. A planning artifact can therefore be finished — which the
old wording made impossible.

**D-42 — roles.** The founder judges; you produce. Do not ask them to learn design
vocabulary or describe layouts. When they say "this feels wrong", your job is not
to theorise — it is to propose two or three concrete specific changes and let them
choose which to try.

**The shape of one pass**, so it is never ambiguous:

```
system-01.png          the render
system-01-grid.png     same render, labelled A1..H9 (only if positional)
values.md              numbered elements with current values
```

and the reply looks like `3 bigger · 6 lower · 4 duller · arc from C4`. Then you
change the values, re-render, and say what changed in one line.

## 2c. The standing prod — how the founder communicates

The founder generates by **narrating steps**, and by nothing else. So before you propose anything
for a surface — a board, a wireframe, a token, a state — ask for the sequence, and keep asking for
each step:

1. **What's on screen right now?** The things themselves, in the order the eye moves — not an
   impression of the screen.
2. **What do you touch, or what happens on its own?**
3. **What does that do — straight away, and then?** Where does it go wrong?
4. **What's on screen now?** Then back to 1.

Over the top of every narration, whenever they pause: **what should exist on the screen that we
don't have yet?** That is the question that adds elements; the other four describe the ones already
known.

- **Transcribe before interpreting.** Their words go into `FLOWS.md` §3 verbatim, numbered by
  step; you may number, you may not reword.
- **The compile is yours**: transitions, per-surface content, open cells (§4). Ask only about the
  open cells, and in their terms — "in what you just told me, when the throw is cancelled, what is
  left on the screen?" Never a matrix coordinate.
- **This does not reopen D-39.** No question about mood, tone, feel or meaning. A step names
  things; "what is on the screen" is a specificity question, not a meaning question (D-110).
- **Never let a narration stand in for something already decided.** If a decision answers it, quote
  the decision instead of asking.
- **Open one at the end of every session**, in one line: what is still owed a narration? Add it to
  the queue in `FLOWS.md` §2.

**No fixed set.** There is no quartet of scenes to be told, and no debt of "stories". A narration
opens when the work reaches a surface or a state, and closes when its compile has no open cells
left that matter. The queue is the record, and it grows.

## 3. Target (fixed)

| | |
|---|---|
| Platform v1 | iPhone only |
| Framework | **SwiftUI** (D-20) |
| Minimum iOS | **26** (D-21) |
| Oldest device | iPhone 15 — **60 Hz**, 16.6 ms frame budget (D-8) |
| Data | Local + iCloud private database. No accounts (D-10) |
| Out of scope v1 | Monetisation, social, notifications, widgets, EventKit, localisation, accessibility (D-11…D-17) |

"Today" is the **local device date** (D-9). Android comes later as a second app;
watchOS later as a companion. Neither shapes v1 decisions.

## 4. Governance

- Flag FIRST: anything irreversible, outward-facing, or a look/feel change
  beyond the agreed bar.
- Free tiers only. Anything that could bill needs an explicit yes.
- Free/CC0 assets only; every asset gets a `THIRDPARTY.md` line.
- The founder owns meaning and feel. Record ideas faithfully.
- App copy is minimal and plain; longer sentences belong to the character only.
- **Vocabulary is fixed: dubs are thrown, never "fed".** The founder retired that
  word. Do not reintroduce it, and do not invent product nouns of your own.

## 5. Proof ladder (a claim is guilty until proven)

Documents, since no code exists yet:

1. **A decision needs an entry** — date, why, alternatives, status. An
   unwritten decision did not happen.
2. **A research claim needs a source** and, where it matters, the numbers.
   Mark vendor claims and unverified items explicitly.
3. **A product claim needs the founder's words**, not your inference.
4. **A reversal is appended, never overwritten.** Corrections supersede; they do
   not erase.
5. **Re-read your own output before declaring done.** Attack it: what did I
   assume? what did I skip? what would a skeptic flag?

When code exists, the ladder becomes: build → test → screenshot → read the
screenshot → device note for feel → decision entry in the same commit.

## 6. Order and process budget

Canonical: playbook `METHOD.md` §2–3 and `STANDARD.md` §8.

- Freeze in order: navigation → chrome → tokens → primitives → reference screen
  → surfaces. A structural change after surfaces needs an explicit yes.
- At most five new decisions per session; one rule per entry. Batch micro visual
  and copy changes into one design pass.
- Translate mood words ("friendly", "rounded", "gamified") to token values and
  named behaviours before building.
- "First pass" is not a status. A surface is done or has named debt with an
  owner.
- Every founder answer updates `PLAN.md` or `DECISIONS.md` in the same burst.

## 7. Data (fixed principles, no implementation yet)

- The dub ledger is the only source of truth; every count and every calendar mark
  is derived from it. Recompute; do not store derived state.
- Day keys are local-day strings (`YYYY-MM-DD`) in the user's zone. Never derive
  "today" from a UTC instant.
- A day holds many dubs; ordering is (day, createdAt, id).
- Versioned formats; version read first; migrations with fixtures.
- No `Date()` inside rules. Time is passed in, so day-boundary cases are testable.

## 8. Session anti-patterns

- Unscoped investigation loops; symptom-patching; parallel speculative work.
- Claiming done without proof.
- Rewriting docs from memory.
- Building the deferred layer by accident.
- Treating research as truth without verification.
- "First pass" as a status; twenty-five one-tweak sessions in a day.
- A mood adjective treated as a spec; a decision bundling several rules.
- A structural choice made after surfaces exist.
- An invariant discovered in the final audit instead of with its rule.
- **Asking a question the founder has already delegated, or re-opening one they
  have closed.**

## 9. Canon map

| Question | Read |
|---|---|
| What is decided? | `DECISIONS.md` current-truth table |
| How is work done? | `PROCESS.md` |
| What is the product? | `PLAN.md` |
| What does the evidence say? | `research/*.md` |
| What happens, and what belongs on each screen? | `FLOWS.md` |
| What does "good" mean? | playbook `STANDARD.md` |
| How do I run a session? | playbook `METHOD.md`, `CHECKLISTS.md` |
| What is the visual law? | playbook `DESIGN.md`, `TASTE.md` |
| Why a rule exists | playbook `LESSONS.md` |
| How do I work — delegation, research, tooling? | `~/.pi/agent/AGENTS.md`, the global directive |
| How do I write a reply? | same file, § *Write replies for the way they are actually read* |
| What is currently true? | `PROGRESS.md` |
