# Planetc — Plan

**Status:** {{STATUS}}
**Source of truth for:** product, surfaces, data, time, phases.

## 0. What changed recently
{{RECENT}}

## 1. Intent

**The loop.** {{ATOM → OBJECT → REWARD}}.

**Non-negotiables.**
- {{N1}}
- {{N2}}

**Anti-goals.**
- {{A1}}
- {{A2}}

## 2. Scope

### 2.1 Required
- {{R1}}
- {{R2}}

### 2.2 Deferred, not cut
- {{D1}}

### 2.3 Out
- {{O1}}

## 3. Product model

### 3.1 The object
{{FIELDS, LIFECYCLE}}

### 3.2 The atom
{{COMPLETION/ENTRY, VALUE, DERIVATION}}

### 3.3 States
{{ACTIVE, PAUSED, ARCHIVED, DELETED}}

### 3.4 Invariants
Product truths. Technical test invariants (scope, cache, lifecycle) live in
`INVARIANTS.md`.

- {{I1}}
- {{I2}}

## 4. Information architecture

**Navigation model:** {{HOW SHEETS/PANELS/PERSISTENT CHROME WORK}} — decided before
the first surface.

**Chrome pack:** {{WHERE RECORDED — USER-FACING D# + tokens}}

{{SURFACE → JOB TABLE}}

### 4.1 {{SURFACE_A}}
### 4.2 {{SURFACE_B}}
### 4.3 {{PRIMARY_SURFACE}}
### 4.4 {{FACTS_SURFACE}}

## 5. Character / agent
{{IF ANY: persona, actions, where it belongs, what it never does}}

## 6. Data model
{{ENTITIES, FIELDS, KEYS, RELATIONSHIPS}}

## 7. Time and recurrence
{{LOCAL DAY, RECURRENCE, EXCEPTIONS, PAUSES, STREAKS}}

## 8. Platform and stack
{{STACK, CORE SPLIT, ENVIRONMENT}}

## 9. Verification
{{TEST MATRIX, PROOF LADDER, GATES}}

## 10. Build sequence
{{PHASES AND GATES}}

## 11. Inheritance
{{WHAT CAME FROM WHERE, IF ANY}}

## 12. Deferred layer seam
{{IF ANY}}

## 13. Guardrails
{{WHAT MUST NOT LEAK IN}}

## 14. Risks
| Risk | Mitigation |
|---|---|
| {{R}} | {{M}} |

## 15. Definition of done
- {{DOD1}}
- {{DOD2}}

## 16. Process
See `AGENTS.md` and the playbook `METHOD.md`. Budget: ≤5 decisions per session;
one rule per entry; micro changes batched into one design pass. Invariants live in
`INVARIANTS.md` and are covered by P2.

## 17. Glossary
| Term | Use | Notes |
|---|---|---|
| {{TERM}} | {{USER/INTERNAL}} | {{NOTE}} |
