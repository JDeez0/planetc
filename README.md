# Planetc

{{ONE_PARAGRAPH: what it is, who it is for, what the loop is.}}

**Status:** planning — no code. Target: iPhone, SwiftUI, iOS 26 minimum,
iPhone 15 floor, no accounts, no monetisation, no social, no notifications.

**Playbook:** `~/projects/playbook` — `STANDARD`, `METHOD`, `DESIGN`,
`ENGINEERING`, `TASTE`, `LESSONS`, `CHECKLISTS`.

## Start here

1. `DECISIONS.md` — the only place a decision counts. Current-truth table first.
2. `PROCESS.md` — how work is done: gates, order, artifacts.
3. `AGENTS.md` — working rules, authority, proof ladder.
4. `PLAN.md` — the product description (a proposal until the founder speaks).
5. `research/` — what the evidence says, with sources.
6. `STANDARD.md` (playbook) — what "good" means.
7. `PROGRESS.md` — current phase, next, blockers.
8. `EDGE-CASES.md` / `INVARIANTS.md` — named hard cases and testable truths.
9. `TECH-DECISIONS.md` — **void**; kept as a record of what was abandoned.

There is no build to run. This repository is currently **documents only**
(D-23): planning happens before code.

## Canonical documents

| File | Role | Precedence |
|---|---|---|
| `PLAN.md` | Product, IA, data model, phases | Wins on product |
| `DECISIONS.md` | Append-only product decisions | Newer supersedes older |
| `TECH-DECISIONS.md` | Append-only technical decisions | Newer supersedes older |
| `AGENTS.md` | Rules for assistant sessions | Process authority |
| `EDGE-CASES.md` | Expected behaviour | Behaviour detail |
| `QUESTIONS.md` | Question backlog | Open work |
| `USER-FACING.md` | Ledger of visible elements | Principle, not scope |
| `COPY.md` | Every user-facing string | Wording truth |
| `INVARIANTS.md` | Cross-cutting truths and their tests | Test coverage |
| `SURFACES.md` | Surface → action contract | Reachability |
| `GATES.md` | Phase gates and proofs | Done definition |
| `CRITICAL-REVIEW.md` | Risks and replan triggers | Audit |
| `PROGRESS.md` | Living status | Current state |
| `SESSIONS.md` + `sessions/` | Conversation records | History |
| `V2-IDEAS.md` | Parking lot | Not current scope |
| `design/tokens.json` | The only home for visual values | Generated into app + board |

If two documents disagree: `PLAN.md` wins for product, the newest decision wins
for a specific rule, and this file is corrected in the same change.
