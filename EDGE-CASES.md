# Planetc — Edge Cases

Every row has an ID. Each row is satisfied by a test or carries an explicit
waiver. `check.sh` verifies coverage when the harness exists.

Status: `planned` · `tested` · `waived`.

| ID | Area | Case | Expected behaviour | Status | Test |
|---|---|---|---|---|---|
| EC-{{AREA}}-001 | {{AREA}} | {{CASE}} | {{BEHAVIOUR}} | planned | — |

## Time / date
- EC-TIME-001 — DST spring-forward gap.
- EC-TIME-002 — DST fall-back repeat.
- EC-TIME-003 — Month-end clamp.
- EC-TIME-004 — Leap day.
- EC-TIME-005 — Week start (Sunday vs Monday).

## State
- EC-STATE-001 — double submit.
- EC-STATE-002 — undo after expiry.
- EC-STATE-003 — edit while paused.
- EC-STATE-004 — delete while referenced.

## Persistence
- EC-DATA-001 — save failure rollback.
- EC-DATA-002 — import future version.
- EC-DATA-003 — export → import round-trip.
