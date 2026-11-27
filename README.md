# Planetc

A gamified personal-wins tracker for iPhone. You set plans, you **take dubs** with
two swipes, and you **throw** them at planets that orbit a sun. Things that happen
once complete and vanish; things that repeat stay and dim for the rest of the day.
A lifetime score, a log of everything you threw, and no accounts — the data is
yours, in your own iCloud.

**Status:** planning. Documents only, no code — that is a decision (D-23), not an
unfinished job. 103 decisions — the product rules plus the four method entries D-100…D-103
— the loop decided, the language not: zero screens, no tokens, no values.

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
| 5 | `PROCESS.md` | How work is done: gates, artifact set (§2c), the perfectionism rule, and the design-phase plan (§2d: WP-0…WP-11, the readiness bar, the D-23/D-40 deadlock) |
| 6 | `AGENTS.md` | Rules for assistant sessions; D-39 specificity rule; visual handoff (§2b) |
| 7 | `PLANNING.md` | The register: the three real dangers, and the gap register (pass 2) |
| 8 | `research/` | Six files of evidence, with sources |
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
| `INVENTORY.md` | Artifact 1: surface × state coverage | What is unspecified |
| `COPY.md` | Wording | Every string |
| `INVARIANTS.md` | Cross-cutting truths | Test coverage |
| `EDGE-CASES.md` | Named hard cases | Behaviour detail |
| `PLANNING.md` | Risks and gaps | What is unverified |
| `research/*.md` | Evidence | What the sources say |
| `TECH-DECISIONS.md` | **Void** — a web stack that was deleted (D-22) | Nothing. Archaeology |
| `THIRDPARTY.md` | Asset and licence ledger | Licensing |
| `SESSIONS.md` | One row per working session | History |

If two documents disagree: `DECISIONS.md` wins for a rule, `PLAN.md` wins for
structure, and the loser is corrected in the same change.

## The one thing to understand before touching anything

There is no code, and there must not be any yet. Every visual decision is currently
pending, and building a screen now would produce an artifact that argues for
itself — which has already happened twice in this project and been reverted twice
(D-22, D-23).
