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
  means or how it should feel. **Ask them inside the prod (§2c)** — step by step, and
  shaped by the situation, never as an abstraction about the screen.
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

### The default environment: `samples/`

**D-192.** For this whole visual-development stage, the working surface is
**`samples/index.html` → `samples/ghost/index.html`**, the sheet that
`scripts/paper.py` regenerates from `design/`. Not the render, not the Swift.

Three tiers, cheapest first, and you arrive at the expensive one already correct:

| tier | what | cost | proves |
|---|---|---|---|
| 1 | `scripts/paper.py` → the sheet | 0 | that the manifest says what you think it says |
| 2 | `WORKFLOW=ios-compile scripts/render.sh` | ~2 min | that it **compiles** — names resolve, nothing was swallowed |
| 3 | `scripts/render.sh` | ~9 min | that it **looks like** the sheet, and that SwiftUI agrees |

The sheet is a mock of the mock: it draws the manifest, so it can only be as right
as the manifest, and it can be wrong in ways SwiftUI is not — but it also cannot
see the ways SwiftUI is wrong. **A flexible spacer, a text style applied to the
wrong view, a blur inside `ImageRenderer`** all pass the sheet and fail the
render. So: make the move in the sheet, verify the numbers in the sheet, and
spend the render on the questions the sheet raises and cannot answer. When the
two disagree, **the render is the truth and the sheet is the bug** — that is
exactly how D-191's two defects were found.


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
system-01-grid.png     same render, labelled 1…10 across and 1…22 up (only if positional)
values.md              numbered elements with current values
```

and the reply looks like `3 bigger · 6 lower · 4 duller · arc from C4`. Then you
change the values, re-render, and say what changed in one line.

## 2c. Prodding the founder — contextual, never a script

The founder generates by **narrating steps**, so you must ask for them. But the questions are
shaped by the situation, not recited: a fixed questionnaire gets a fixed, generic answer, and it
asks what is already known. What is fixed is the *habit* — ask before you propose — not the
wording.

**What you hold while asking.** The sequence being told (screen → action → consequence → next
screen); what the repo already fixes, which you quote instead of asking; and what their last
answer left open. The next question is the shortest path to the next thing you don't know.

**The kinds of question, chosen by the gap:**

| The gap | Ask |
|---|---|
| nothing is known about this screen | what's on it right now, in the order your eye moves |
| an action is named, its result is not | what does that do — and then what |
| a result is named, nothing visible was said | what appears or changes on the screen, and where |
| a screen is named, nothing leads out of it | what do you do next, or what does it do by itself |
| the sequence closes with no doubt raised | what should exist on the screen that isn't there yet |
| they trail off, or say "I don't know" | the neighbouring case: at zero, at 25, the failure, the cancel, or backwards from the end |
| an answer contradicts a decision | name the decision, ask which one is true |
| an answer is abstract ("it feels right") | ask for the thing: what is actually on the screen when that happens |

**Rules.**

- **One question at a time**, in their nouns — planet, dub, gate, sun, log — never component,
  transition, state, affordance.
- **Ask only what no document can answer.** If a decision settles it, quote the decision.
- **Never a mood, tone, feel or meaning question** (D-39, D-110). "What's on the screen" is
  specificity; "how should it feel" is not yours to ask.
- **Transcribe verbatim first**, then compile; ask only about what the compile leaves open.
- **Stop when the sequence closes.** A closed sequence does not need a fifth question.

## 2c-bis. The founder directs every screen

**A screen changes on the founder's instruction, not on the assistant's judgement.** On 6 Dec the
assistant rewrote S5's plan sheet — a stack turned into seven placed rows with its own spacing — as
"continuing the design". That was a design decision taken without the person whose screens they are,
and it was reverted (D-150).

**Sharpened 8 Dec (D-250): the founder supplies every design value, and the assistant compiles.** A
position, a size, a weight, a colour, a word, a state, an ordering, a motion — none of those is the
assistant's, not provisionally, not "for now". What the assistant still decides is the method, the
gates, the file layout, the generators, the research, the batching, and the implementation of a value
the founder chose. **A brief is how a design arrives** (`BRIEFS.md`): transcribe the founder's words
verbatim, restate them as fields, and end in open items — never in a proposed number. If a drawing
needs a value nobody gave, it omits it or marks it; the sheet's faint dash in an unset section is the
model. The record of what happens without this rule: D-150 (a sheet silently redesigned) and three
invented camera-alert sentences, all rejected in favour of the founder's own ten words (D-247, Q-44).

So, for every screen: **propose, do not redesign.** Proposing looks like a question, a board, or
"here are two options with the trade-off" — anything the founder can answer. It does not look like a
commit that has already changed the composition when they next look at it. Instrument values (type,
colour, spacing) are the assistant's *inside* a decision the founder has made; they are never a
licence to make the decision. The manifest makes a change cheap to type, which is exactly why the
rule matters: cheap to change is not the same as mine to change.

## 2d. Build, render, check

The project is generated, the render is one CI job, and the checks are local (D-112…D-115).

**First tab of every session** (D-240): serve the repository root and open the master sheet —

```bash
cd ~/projects/planetc && (pgrep -f "http.server 8766" >/dev/null || (setsid nohup python3 -m http.server 8766 >/tmp/planetc-paper.log 2>&1 &))
# then open http://localhost:8766/   ← the master sheet: where the work is, where the truth is, how a change is made
```

It links the ghost sheet (where design happens), the render pass, and the truth table; it also states the two
things that bite — the sheet is a locator and not a judge, and `check.sh` parses rather than builds.

```bash
scripts/check.sh                      # the canon checks itself; run before every commit
python3 scripts/gen-tokens.py         # tokens.json → Tokens.generated.swift + values.md
python3 scripts/gen-tokens.py --check # the table, the JSON and the Swift agree
scripts/gen-layout.py                 # layout.json → Layout.generated.swift + layout.md
scripts/gen-layout.py --check         # the manifest, the Swift and the sheet agree
scripts/gen-copy.py                   # COPY.md → Copy.generated.swift (the words' one home)
scripts/gen-copy.py --check           # the register and the Swift agree

# moving an element: no render needed to see where it would land
scripts/paper.py                       # every beat, 1:1, from COPY.md + layout.json + tokens
scripts/paper.py  # edit design/ and reload; the one-move viewer is retired (D-238)
                                      # one move drawn at the real baseline: a layout change
                                      # with NO render. `w` / `n` cards mark committed vs proposed
# both write into samples/ghost/ (gitignored); serve the repo root on :8766 and open
#   http://localhost:8766/samples/ghost/          the sheet — G cycles 40 / 20 / off cells,
#                                                 U switches labels between 40 pt units and points,
#                                                 L hides them; both rulers run up from the
#                                                 bottom left, 0 at the top of the foot band
cd . && python3 -m http.server 8766   # then open http://localhost:8766/samples/ghost/

# from Linux (needs CODEMAGIC_API_TOKEN and CODEMAGIC_APP_ID)
WORKFLOW=ios-compile scripts/render.sh   # ~2 min: does it compile? no PNGs. Run this whenever
                                         # Swift or a generated table changed — `check.sh` can only
                                         # parse on Linux, and a name that was never generated is
                                         # invisible to it (D-148)
scripts/render.sh                        # ~9 min: triggers `ios-render`, pulls the PNGs back
```

- **Never commit `*.xcodeproj`** and never edit `Tokens.generated.swift` or `Layout.generated.swift`
  by hand (D-112, D-115, D-127).
- **A view holds no position.** It names an element of `design/layout.json`; one unit (pt), one
  origin (the bottom-left of the canvas — x from the left edge, y *up* from the top of the foot
  band). A move is one number in that file, then `scripts/gen-layout.py` (D-127).
- **One run, several screens.** A visual pass is a batch of screens in one Codemagic job, never one
  screenshot per exchange (D-43, D-44). The batch rule is now arithmetic rather than taste (D-248):

  | | The number |
  |---|---|
  | a render run | ~9 min, and it renders **every** beat (`RenderTests` walks `.allCases`) |
  | the month's budget | 500 min ⇒ ~55 runs |
  | a compile run | ~2 min |

  **So adding screens to a batch is free, and the machine is not what is scarce — a judgement is.** The
  aim is therefore *one question per run*, not the fewest runs. Hoarding changes to "save minutes"
  costs the same minutes and loses attribution.

  **The unit of a batch is a change-set**, and a change-set is one of two things: **one row** on the
  sheet (a primary and its variants), or **one shared token family** across every screen it touches.
  Nothing else is a batch.

  **One axis per batch.** Geometry, colour or type — never two in one run. A render showing three
  wrong things caused by one commit is a render you cannot read.

  **Always include the parent.** A variant is only meaningful against the screen it varies, so a batch
  containing S7b or S7c contains S7. Because a run draws everything anyway, also name one known-good
  screen as the control — if it moved, the change was global.

  **What is never batched**, because each is cheap enough to answer on its own: a change that
  introduces a **platform type** (the compile gate, ~2 min — a type error blocks everything after it);
  a question about a **number** (`verify.py` and the sheet, seconds); a **token value** change with no
  shape change (no run at all — but see staleness below).

  **Staleness is a watermark, not a list.** The dated directory under `design-notes/renders/` is the
  last time anything was judged. Every screen touched since is stale. Because one run redraws
  everything, a single batch clears the whole watermark — which is the argument for batching rather
  than for never batching.

  **Copy still needs the render when length changes.** A string is type: if it can wrap, truncate or
  collide at a pinned baseline, the sheet cannot tell you and the run can.
- **Tier A only, for now.** A view that needs a material, a blur or a UIKit control fails the
  render test rather than lie about it; that is a Tier B screen and a cost to name (D-113).
- **What costs what** (D-148, D-159). Three tiers, and most work needs none of them:

  | Question | Tool | Cost |
  |---|---|---|
  | where does it sit, what does it say, what order | `scripts/paper.py` — the sheet | 0, seconds |
  | does it still compile | `WORKFLOW=ios-compile scripts/render.sh` | ~2 min |
  | is the type right, the colour, the blur, the glow | `scripts/render.sh` | ~9 min |

  Two things learned the hard way: a **block replacement can swallow the declaration next to it** —
  twice now a `datePair` vanished and the file still *parsed*, so only the compile caught it. Gate
  **before committing**, not after. And **batch Swift edits and gate once**, not once per edit — a gate after every small change is the
  middle tier being spent like the first. Copy and token *values* need no gate at all; only a change
  in the shape of the code does. And nothing but a render can answer a question about type, colour or
  a blur — `paper.py` draws an approximation in the browser's font and has no Core Animation, which is
  why it once invented a dub on S4 and could never have caught the glow leaving Tier A.

- A render arrives beside `design-notes/values.md` — the numbers, generated from the tokens — so
  the founder answers with located changes (`3 bigger · 6 lower`) and not with prose.
- The Swift only **parses** on Linux; it is compiled and rendered on Codemagic. A local `check.sh`
  pass is not a build, and never claim one as proof.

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
| What will the platform *actually do*, and what does that oblige? | `BUILD.md` — plan, read when a screen touches a camera, a date, a digit, a colour or a type scale |
| How do the best-looking apps get made? | `reference/` — archive, consult when a named element is being designed (D-195), never to add scope |
| What happens, and what belongs on each screen? | `FLOWS.md` |
| What does "good" mean? | playbook `STANDARD.md` |
| How do I run a session? | playbook `METHOD.md`, `CHECKLISTS.md` |
| What is the visual law? | playbook `DESIGN.md`, `TASTE.md` |
| Why a rule exists | playbook `LESSONS.md` |
| How do I work — delegation, research, tooling? | `~/.pi/agent/AGENTS.md`, the global directive |
| How do I write a reply? | same file, § *Write replies for the way they are actually read* |
| What is currently true? | `PROGRESS.md` |
| **What does the design canvas look like, and what may I change?** | **`design/graph.json`** (`nodes`, `edges`, `notes`, four canvas numbers) **+ `scripts/graphview.py`** (placement and the `comments:` boxes). A row's commentary is a `notes` entry keyed by the row's **first screen**, in the founder's words, tightened (D-287); a box grows to fit its prose rather than clipping it. Read `DECISIONS.md` D-251→D-287 for the rules; screens are named `Screen 5A` and a button that opens a screen carries its `color.route` letter |

**The canvas is where a screen's flow is designed, not just where it is shown.** A transition is an entry in
`design/graph.json`'s `edges`, labelled with the gesture that causes it, and a screen-changing control carries a red
`color.route` letter which the screen it opens wears as its own label. So the flow *is* the data: narrating a screen
now means saying which controls lead where, and the drawing, the letters and the captions follow without code.

**Adding or changing a screen is data, not code**: one entry in `BEATS` (`scripts/paper.py`) and one `node` in
`design/graph.json`, plus `edges` if it has them. `scripts/check.sh` fails if the two lists disagree, and
`scripts/paper.py` refuses to generate. Nothing else needs editing — placement, arcs, sockets, captions and the
commentary boxes all follow.
