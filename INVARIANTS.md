# Invariants

Cross-cutting truths that per-screen tests cannot see. One row per invariant.
`Status` is `covered` (with a test name) or `waived` (with a reason). A row left
`open` is a known blind spot; `check.sh` warns and `GATE P2` blocks on it.

Write a failing test for each row **when the rule it protects is written**, not
after the audit. Most of these bugs are invisible from a single screen.

Status: `open` · `covered` · `waived`.

A covered row names the test, e.g.
`| INV-001 | ... | covered | testLedgerReconcilesAfterUndo |`.

| ID | Invariant | Status | Test or waiver |
|---|---|---|---|
| INV-001 | One ledger is the truth; every cache reconciles with it | open | — |
| INV-002 | Scoped inputs stay isolated (one item's exceptions cannot affect another) | open | — |
| INV-003 | A derived value is formatted in one place; every surface renders the same string | open | — |
| INV-004 | Past records keep the values they were given; plan changes apply forward only | open | — |
| INV-005 | Day boundaries are correct across zones, DST, month ends, leap days, week starts | open | — |
| INV-006 | A failed save leaves no partial state and no orphan | open | — |
| INV-007 | Every lifecycle transition is defined (repeating→one-off, pause→resume, archive→restore) | open | — |
| INV-008 | Every entry point validates through one path and surfaces every issue | open | — |
| INV-009 | Every domain action has a surface; no surface acts outside its lens | open | — |
| INV-010 | Every list order is deterministic and documented | open | — |
| INV-011 | Deleting an object leaves no dangling reference or stale derived count | open | — |
| INV-012 | A cache that can be lowered has a complete invalidation-trigger list | open | — |

## Adding an invariant

An invariant is worth a row only if it spans more than one screen or more than one
entry point. If it belongs to one screen, it is an edge case. If it belongs to one
function, it is a unit test.

When a defect is found that no screen-level test could see, add the invariant row
here **and** the regression test in the same change. The row is the guard against
the next instance.
