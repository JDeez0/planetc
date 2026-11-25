# Planetc — Plan

**Status:** Day 0 — scaffold and tooling only. **The product model below is a
proposal, not ratified.**
**Source of truth for:** product, surfaces, data, time, phases.

> **Read this first.** D-2 (navigation), D-3 (colour), D-4 (gamification) and D-5
> (mutations) are open founder decisions, reverted 2026-11-23. §3, §4 and §7 are
> the assistant's reading of the brief and must not be built until the founder
> confirms or replaces them. §8–§10 describe tooling that exists and works.

## 0. What changed recently

- 2026-11-23 — scaffold; Storybook MCP verified; draft tokens and core types.
- 2026-11-23 — product and visual decisions reverted to open. Nothing built on
  them.

## 1. Intent

**The loop.** A **dub** is claimed in one tap → it lands on its **local day** in
the ledger and shows in Today and on the calendar → the record itself is the
reward (count of dubs today, marks on days) → undo, not confirmation.

**Who.** Young, digitally-hip people who already track things and are tired of
streak products. Planetc is for the person who wants to see that the week
happened, not to be managed by a dashboard.

**Non-negotiables.**
- One tap to log a dub. No form, no category picker gate, no required fields
  beyond the text.
- No backend. The ledger is local and survives a reload; export is a file.
- Dark, rounded, friendly — expressed as token values, never adjectives.

**Anti-goals.**
- A productivity suite: no projects, no sub-tasks, no dependencies, no teams.
- Engagement mechanics: no streak shaming, no leaderboards, no notifications
  engineered to bring you back.
- A social product: no accounts, no sharing, no profiles.

## 2. Scope

### 2.1 Required
- Claim a dub in one tap; edit and delete it.
- Today lens: today's dubs, today's count, the entry control.
- Calendar lens: month grid, a day mark for every day with ≥1 dub.
- Goal lens: a goal with a target date and/or target count; dubs can be tagged
  to it; progress is `dubs tagged / target`.
- History lens: every dub, newest first, filterable by goal.
- Undo (one level, 5 s) for every mutation.
- Export/import the ledger as a versioned JSON file.

### 2.2 Deferred, not cut
- Recurring goals; multi-goal tagging on one dub; weekly review; the character.

### 2.3 Out
- Accounts, sync, sharing, notifications, iOS/Android shells, AI suggestions.

## 3. Product model

### 3.1 The object

**The ledger.** One per browser profile. `{ version, dubs[], goals[] }`.

```ts
type Dub = {
  id: string;          // crypto.randomUUID()
  day: string;         // local YYYY-MM-DD, the day it counts for
  text: string;        // 1..80 chars, trimmed
  goalId: string | null;
  createdAt: number;   // epoch ms, for ordering within a day
}

type Goal = {
  id: string;
  title: string;       // 1..60 chars
  targetDate: string | null;   // local YYYY-MM-DD
  targetCount: number | null;  // >= 1
  status: 'active' | 'paused' | 'archived';
  createdAt: number;
}
```

Lifecycle: a dub is created → editable → deletable (undo restores it verbatim).
A goal is active → paused (keeps dubs, stops appearing in the picker) →
archived (read-only, hidden from the picker) → restored. Deleting a goal sets
`goalId: null` on its dubs; it never deletes a dub.

### 3.2 The atom

A dub is the only entry. Completion = the dub exists for its day. It is claimed
by the user, never derived from a schedule. Nothing about a dub is computed from
another dub; counts and marks are derived and never stored.

### 3.3 States

- **Day:** empty (no dubs) · some (1..n) · today vs past.
- **Goal:** active · paused · archived · due · past-due · complete.
- **Dub:** saved · being edited · deleted (undo window) · restored.
- **App:** first run (empty ledger) · loaded · write-failed (rolled back).

### 3.4 Invariants

Product truths. Technical test invariants live in `INVARIANTS.md`.

- A dub belongs to exactly one local day, and that day never moves on its own.
- Deleting a goal never deletes a dub.
- Every count on screen is derived from the ledger in the same pass.
- No surface shows a number the ledger cannot reproduce.

## 4. Information architecture

> **§4 is a proposal (D-2 open).** Written as if settled; it is not.

**Navigation model:** *(proposed)* four lenses of one object — Today, Calendar,
Goals, History — as a persistent bottom tab row. Sheets are in-tab overlays; the
chrome stays visible. No nested navigation, no drawer, no header stack.

**Chrome pack:** *(proposed)* recorded in `DECISIONS.md` D-3 and expressed in
`tokens.json` (`chrome` group: tab row 52, pill 44, fade 32).

| Surface | Job |
|---|---|
| Today | Claim a dub; see today |
| Calendar | See which days happened |
| Goals | Set what counts, see progress |
| History | Find a past dub |

### 4.1 Today

Header: the date, one line. Then today's count in `display`. Then the list of
today's dubs (fact rows: text, goal tag). Primary action at the end of the
content: the "Log a dub" control. Empty state: one line, no illustration.

### 4.2 Calendar

Month grid, 7 columns, cells with tabular numbers; a day with dubs gets a mark;
today has an outline. Tapping a day opens that day's dubs as a sheet.

### 4.3 Goals

List of goals as cards: title, `n / target` or target date, state. One primary
action: "New goal". Progress is a string, not a bar, unless a bar is decided.

### 4.4 History

Every dub, grouped by day, newest first. Filter by goal. No search until the
list is proven.

## 5. Character / agent

None in scope. The `agent` colour token is reserved and unused until a character
is decided. If one arrives, it is a mark, not a mascot: no idle animation, no
speech, no encouragement.

## 6. Data model

Single localStorage key `planetc.ledger.v1`. Read order: parse → check
`version` → migrate if older → validate → hydrate. Any parse or validation
failure means an empty ledger plus a visible one-line error, never a silent
reset.

Derived selectors (`src/core/selectors.ts`): `dubsForDay`, `countForDay`,
`marksForMonth`, `progressForGoal`. All pure; all take the ledger and a day key.

## 7. Time and recurrence

- A day key is the user's local calendar date, `YYYY-MM-DD`.
- "Today" is computed once per render from `new Date()` in the app layer and
  passed into the core as a string. **The core never reads the clock.**
- Dubs can be backdated by opening a past day in Calendar and logging there.
- No recurrence, no streaks, no time zones beyond the local one.

## 8. Platform and stack

- Vite 8 · React 19 · TypeScript 7 · Tailwind v4 (CSS-first `@theme`) ·
  Storybook 10 + `@storybook/addon-mcp` · Vitest + Playwright browser mode.
- `src/core` is pure TypeScript: no React, no DOM, no clock, no storage. It is
  the unit-tested part.
- `src/ui` renders the core. `src/app` owns routing, today's date, and storage.
- Tokens flow one way: `design/tokens.json` → `src/styles/tokens.css`.

## 9. Verification

| Layer | Proof |
|---|---|
| Core rules | Vitest unit tests (`npm test`), fixtures for time and state |
| Components | Storybook stories + `test-run` (a11y included) |
| Screens | `stories-preview` / `.proof/*.png`, read with eyes |
| Docs | `make check` |

A claim of "done" needs the row above it. A screenshot the agent did not look at
is not proof.

## 10. Build sequence

| Phase | Deliverable | Gate |
|---|---|---|
| P1 | Core rules + tests, tokens, primitives, one screen | `make check` green, tests green |
| P2 | Today vertical slice: log → list → undo → count | screenshot read, EC-DATA-001 tested |
| P3 | Calendar lens + day sheet | month marks correct across DST fixtures |
| P4 | Goals lens + progress | delete-goal leaves dubs (INV-011) |
| P5 | History + export/import | round-trip fixture |

Do not start P3 until P2's slice is done.

## 11. Inheritance

Playbook kit (`~/projects/playbook`) scaffolded with `init-project.sh --lite`,
then adapted from its SwiftUI reference to the web stack (TD-3). Laws unchanged.

## 12. Deferred layer seam

The ledger format carries `version` from day one. Sync or a character plugs into
`src/core` without changing a component.

## 13. Guardrails

- No literal colours/sizes in components (`make check` cannot see this yet;
  the review checklist can).
- No new dependency without a TD entry naming what it replaces.
- No animation that moves a tap target.
- No copy that scolds, congratulates, or counts down.

## 14. Risks

| Risk | Mitigation |
|---|---|
| Gamification pulls the product toward badges/streaks and breaks the playbook bar | D-4 is a founder decision; default is record-as-reward |
| localStorage loss feels like data loss | export in P5; one-line error on write failure |
| Four lenses is really four apps | one object, shared selectors; no per-surface state |
| Playbook is iOS-shaped; web needs real a11y (focus, keyboard) | a11y stories + 44px targets; keyboard tested in P2 |

## 15. Definition of done

- The vertical slice works from a cold reload: log, undo, re-derive.
- Every state in §3.3 exists and is proven.
- `make check` green; `npm test` green.
- Every count on screen reproduces from the ledger.

## 16. Process

See `AGENTS.md` and the playbook `METHOD.md`. Budget: ≤5 decisions per session;
one rule per entry; micro changes batched into one design pass. Invariants live in
`INVARIANTS.md` and are covered by P2.

## 17. Glossary

| Term | Use | Notes |
|---|---|---|
| dub | user | a win. Never "entry", "task", "log item" |
| ledger | internal | the one stored object |
| lens | internal | a view of the ledger |
| claim | user | the verb for adding a dub. Never "submit" |
| day | user | local calendar date |
