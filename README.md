# Planetc

A gamified personal-wins tracker for iPhone. You set plans, you **take dubs** with
two swipes, and you **throw** them at planets that orbit a sun. Things that happen
once complete and vanish; things that repeat stay and dim for the rest of the day.
A lifetime score, a log of everything you threw, and no accounts — the data is
yours, in your own iCloud.

**Status:** planning. No product code — that is a decision (D-104, which narrows D-23), not
an unfinished job. 230 decisions: the product rules plus the method entries and the render
pipeline, D-100…D-116, plus the type scale, the baseline grid, what the sun is and the dub's shape, S2's one margin and the pass-3 verdict (D-117…D-194), the craft archive `reference/` (D-195), the sheet's glow and first swatch (D-196, D-197), the gate's four rules (D-198), the gate's five words (D-199), S6's planet in the System's treatment (D-200), the arc as S7 with the score on every System screen (D-201), S6's wider orbit with the dub on S7 (D-202), the filled panel with a red-muted palette (D-203), the score as one element (D-204), the sheet taking the plan's colour (D-205), S7's 120 pt lift (D-206), per-panel SVG ids on the sheet (D-207), the arc's two-colour split (D-208), S7b's lit arc (D-209), the fixed first swatch (D-210), the orange plan sheet with one arc shape (D-211), the dub as an abstracted arrowhead (D-212), one orange across plan, sheet, arc and planet (D-213), the light on the arc given two directions (D-214), the shafts settled to a falloff (D-215), the inner wash eased into black behind a sharp seam (D-216), S7c with its drop (D-217, settled by D-218, drawn as a teardrop by D-219), the arc as a thin band (D-220), shorter drops (D-221), the first drop enlarged (D-222), the arc flattened (D-224), S3b's arc placed 80 pt lower (D-225), the arc flattened again (D-226), one band across S7/S7b (D-227), the sheet arranged as a tree (D-228), S7c's planet vanishing as a burst (D-229, redrawn as rays by D-230). The loop is decided; the language is not: one reference screen and no
judged render, one locked token. What is next is the loop told step by step in the founder's own
words, the screens it compiles into, and one Codemagic run to judge the atmosphere in.

**Target:** iPhone 15 and later · SwiftUI · iOS 26 minimum · no accounts · no
monetisation · no social · no notifications.

**Repo:** `github.com/JDeez0/planetc` · **Playbook:** `~/projects/playbook`

## Start here

| Order | File | Why |
|---|---|---|
| 1 | `PROGRESS.md` | Where we are, what is next, what is deliberately open |
| 2 | `DECISIONS.md` | The only place a decision counts — **Current truth table first**, then read forward from D-45. Entry bodies are append-only, so a superseded entry still reads as live: trust the truth table and the Index markers, not an old entry's own status line |
| 3 | `PLAN.md` | The derived product model: objects, rules, loop, surfaces, undesigned list |
| 4 | `DESCRIPTION.md` | The founder's description, verbatim. The source everything derives from |
| 5 | `PROCESS.md` | How work is done: gates, the seven artifacts (§2c), the perfectionism rule, the readiness bar (§2d) |
| 5b | `WORKPLAN.md` | **The plan**: seventeen sessions S0…S16, five zoom levels, seven instruments, every rule hole and micro-detail assigned |
| 5c | `FLOWS.md` | The queue of narrations, the founder's step-by-step words, and every transition and content list compiled from them (D-110) |
| 5c | `USER-FACING.md` | The element ledger: 172 elements and behaviours, each with its states and its session |
| 5d | `QUESTIONS.md` | One register for every open question, with an owner and a session |
| 6 | `AGENTS.md` | Rules for assistant sessions; D-39 specificity rule; visual handoff (§2b) |
| 7 | `PLANNING.md` | The register: the three real dangers, and the gap register (pass 2) |
| 8 | `research/` | Seven files of evidence, with sources |
| 8b | `reference/` | How the best-looking apps are made — archive only (D-195) |
| 9 | `INVARIANTS.md` / `EDGE-CASES.md` | Testable truths and named hard cases |
| 9b | `INVENTORY.md` | Every surface × every state, and the states no decision answers yet |
| 10 | `COPY.md` | Every user-facing string, once the copy pass transcribes it |

## Canonical documents

| File | Role | Wins on |
|---|---|---|
| `DECISIONS.md` | Append-only product decisions | A specific rule; newest supersedes |
| `PLAN.md` | The derived model | Anything structural |
| `DESCRIPTION.md` | The founder's words | Nothing — it is source, never edited |
| `PROCESS.md` | How work is done | Method |
| `AGENTS.md` | Session rules | Behaviour |
| `PROGRESS.md` | Living status | Current state |
| `WORKPLAN.md` | The design-phase plan | What happens in which session |
| `FLOWS.md` | The founder's stories and the compiled transitions | What connects, and what each surface must carry |
| `USER-FACING.md` | Element ledger | What is unspecified, element by element |
| `QUESTIONS.md` | Open questions | What is unanswered, and who owes it |
| `PROCESS-REVIEW.md` | Why the method changed | Method archaeology |
| `INVENTORY.md` | Artifact 1: surface × state coverage | What is unspecified |
| `COPY.md` | Wording | Every string |
| `INVARIANTS.md` | Cross-cutting truths | Test coverage |
| `EDGE-CASES.md` | Named hard cases | Behaviour detail |
| `PLANNING.md` | Risks and gaps | What is unverified |
| `research/*.md` | Evidence | What the sources say |
| `reference/*.md` | Craft archive (D-195) | Nothing — consult for a named element; never adds scope |
| `TECH-DECISIONS.md` | **Void** — a web stack that was deleted (D-22) | Nothing. Archaeology |
| `THIRDPARTY.md` | Asset and licence ledger | Licensing |
| `SESSIONS.md` | One row per working session | History |

If two documents disagree: `DECISIONS.md` wins for a rule, `PLAN.md` wins for
structure, and the loser is corrected in the same change.

## The one thing to understand before touching anything

There is no product code, and there must not be any yet — with two named exceptions
(D-104): a throwaway spike, deleted on a stated day, and one reference screen (the System)
built to be judged provisionally. Building a screen unprompted produces an artifact that
argues for itself, which has already happened twice here and been reverted twice (D-22, D-23).
