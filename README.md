# Planetc

{{ONE_PARAGRAPH: what it is, who it is for, what the loop is.}}

**Status:** {{PHASE}} — {{one line of current truth}}.

**Playbook:** `~/projects/playbook` — `STANDARD`, `METHOD`, `DESIGN`,
`ENGINEERING`, `TASTE`, `LESSONS`, `CHECKLISTS`.

## Start here

1. `AGENTS.md` — working rules, authority, proof ladder.
2. `PLAN.md` — product and system truth.
3. `STANDARD.md` (playbook) — what "good" means.
4. `PROGRESS.md` — current phase, next, blockers.
5. `DECISIONS.md` — append-only product decisions.
6. `TECH-DECISIONS.md` — append-only technical decisions.
7. `EDGE-CASES.md` — behaviour of the cases that break apps.
8. `QUESTIONS.md` — phase-assigned question backlog.
9. `INVARIANTS.md` — cross-cutting truths with a test or waiver.
10. `CRITICAL-REVIEW.md` — the standing skeptical audit.

Then: `make check`, `make status`, `make install-hooks`. Machine commands go in
`local.mk` (ignored).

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
