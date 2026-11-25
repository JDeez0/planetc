# Planetc — Technical Decisions

The assistant owns these. Each entry states the decision, why, alternatives, and
what still needs verification. If a decision changes, append; do not rewrite.

Status: `decided` · `to verify` · `deferred` · `built`.

---

## VOID — all entries below, as of 2026-11-25

**Every entry in this file (TD-1 … TD-8) is void.** They were written against a
browser stack (Vite, React, Tailwind, Storybook, Vitest, a CSS token generator)
and describe work that has since been deleted.

Superseded by:
- **D-20** — the app is SwiftUI.
- **D-21** — minimum iOS 26.
- **D-22** — the web scaffold was removed from this repository.
- **D-23** — no build artifacts while planning.

Kept for archaeology only: they record what was tried and why it was abandoned,
which is more useful than a clean file that repeats the mistake. **Do not cite
any of them as current, and do not implement any of them.**

The technical decisions that replace them will be written when the build phase
opens, after the product model exists.

---

---

## TD-1 — Pure core, thin app shell, dumb UI

**Decision:** `src/core` holds every rule (ledger shape, validation, selectors,
undo stack) as pure TypeScript with no React, no DOM, no clock, no storage.
`src/app` owns today's date, storage, and routing. `src/ui` only renders props.

**Why:** The only part that can be tested in milliseconds is the part with no
clock. Passing `todayKey` in as a string is what makes DST and time-zone edge
cases testable (INV-005) instead of hoped-for.

**Alternatives:** Rules inside hooks (rejected: untestable without a renderer);
a state library (rejected: one object, no async, no server state).

**Status:** open — architecture proposal, reverted 2026-11-23. Two draft files
exist (`types.ts`, `day.ts`); the split itself is not ratified.

---

## TD-2 — `design/tokens.json` generates CSS, not Swift

**Decision:** The kit's generator gained `--css`. `make tokens` writes
`src/styles/tokens.css` (a Tailwind v4 `@theme` block plus a `:root` block for
non-namespaced values) and `design/preview.html`. Generated files carry a header
and are never hand-edited. Color/spacing/radius/type map to Tailwind namespaces
(`bg-surface`, `p-s4`, `rounded-card`, `text-title`); control, chrome, line, and
motion values are plain custom properties.

**Why:** One home for a visual value; the utilities the agent writes cannot drift
from the tokens because they *are* the tokens. Tailwind v4's CSS-first `@theme`
means no JS config to keep in sync.

**Alternatives:** A `tailwind.config.js` theme object (rejected: v4 reads CSS; two
homes). shadcn's HSL variable layer (rejected: a second token system that fights
this one — see TD-5). Keeping the Swift generator only (rejected: no output for
the stack in use).

**Status:** built.

---

## TD-3 — Playbook laws kept, SwiftUI reference replaced

**Decision:** The project keeps the kit's documents, decision log, check script,
and laws. It replaces the SwiftUI-specific pieces: `TOKENS`, `BUILD`, `SHOT` are
overridden in `local.mk`; `scripts/test.sh` runs Vitest; `gen-tokens.py` emits CSS.

**Why:** The playbook's README says exactly this for another stack: override the
three commands, add a test script, replace the generator. The laws are
platform-neutral; the tooling is not.

**Alternatives:** Fork the kit for web (rejected: two kits, one drifts). Run
SwiftUI anyway (rejected: target is a browser).

**Status:** built.

---

## TD-4 — Storybook is the component truth; MCP is how the agent reads it

**Decision:** Storybook 10 with `@storybook/addon-mcp` and
`features.componentsManifest: true`. Stories are colocated
(`Button.stories.tsx` beside `Button.tsx`). `.pi/mcp.json` points at
`http://localhost:6006/mcp` with `exposure: "direct"`. Tests run through
`@storybook/addon-vitest` with the Playwright browser provider; a11y comes from
`@storybook/addon-a11y`.

**Why:** The agent's most common failure is inventing a prop. A generated
components manifest makes `docs-list` → `docs-show` cheaper than guessing, and
`test-run` gives a real a11y/contrast check on every story. `direct` exposure is
right for eight frequently used tools; codemode would hide them behind a script.

**Alternatives:** Reading component source to infer props (rejected: that is the
failure mode). `exposure: "codemode"` (rejected: extra indirection for a small
toolset). Chromatic (rejected for now: no visual-diff service in scope).

**To verify:** whether `react-docgen-typescript` is needed for accurate prop
extraction on our component types; check `manifests/components.json` output when
the first primitive lands.

**Status:** built.

---

## TD-5 — Hand-rolled primitives instead of a component library

**Decision:** `src/ui/primitives` implements the playbook's component set
directly against the tokens: `Button` (outline, pill, 52), `TextAction`,
`IconButton` (44 circle), `Input` (52 pill), `Card` (radius 20, padding 20),
`FactRow`. A `cn()` helper (clsx + tailwind-merge) composes classes.

**Why:** shadcn/ui installs its own semantic variable layer (`--background`,
`--primary`, `--ring` in HSL) which would be a second token system, and its
components are styled by *its* theme, not `tokens.json`. The playbook already
specifies the primitives precisely enough to write them — a few hundred lines
that the agent can change freely.

**Alternatives:** shadcn/ui (rejected: token-layer conflict; revisit for Radix
behavioural primitives). Radix primitives now (deferred). Headless UI (rejected:
same second-theme problem).

**Status:** open — proposal, reverted 2026-11-23. Nothing is built; this is the
largest unwritten architecture choice in the project.

---

## TD-6 — Vitest, two test classes

**Decision:** Two suites. (1) `src/core/**/*.test.ts` — pure rules, node
environment, fixtures for time and corrupted data, no DOM. (2) Storybook stories
run by `test-run` — rendering, interaction, a11y. `npm test` runs the core suite
so `make check` stays fast; browser tests run through `npm run test:stories`.

**Why:** The proof ladder wants boundary tests and a screenshot; they are
different harnesses. Keeping `make check` (which runs `npm test`) free of a
browser means the pre-commit hook stays under a few seconds.

**Alternatives:** One browser suite for everything (rejected: slow, and core
rules do not need a DOM). jsdom for component tests (rejected: the Vitest browser
provider is already installed and gives real layout for screenshots).

**Status:** to verify — `npm run test:stories` needs `npx playwright install
chromium`, done on this machine; confirm in CI if CI is ever added.

---

## TD-7 — Mutation model: apply, then undo

**Decision:** Mutations are synchronous functions over an immutable ledger:
`addDub`, `editDub`, `deleteDub`, `addGoal`, `updateGoal`, `deleteGoal`,
`restore`. `undoStack` holds at most one `{ label, ledger }` snapshot with a
5-second expiry owned by the app shell. A failed storage write restores the
previous ledger and surfaces one error line.

**Why:** A snapshot of an immutable ledger is the simplest undo that cannot
desync; a command/inverse-command model is more code for the same result at one
level.

**Alternatives:** Command pattern with inverses (rejected: more surface, one
level only). Redux-style reducers plus a replay log (rejected: no need for time
travel).

**Status:** open — proposal, reverted 2026-11-23. No mutation code exists.

---

## TD-8 — MCP is a project dependency, not a personal one

**Decision:** `.pi/mcp.json` (project scope, committed) declares the Storybook
server. It requires project trust to load and a running `npm run storybook`.
Nothing else in the repo depends on MCP.

**Why:** The server is a build-time dev tool tied to this repo's port and config;
a user-level entry would leak into unrelated projects. Committing it means a
fresh clone gets the loop with no setup.

**Alternatives:** User-level `~/.pi/agent/mcp.json` (rejected: wrong scope).
`.mcp.json` at root (rejected: that is Claude/Cursor's convention; pi reads
`.pi/mcp.json`).

**Status:** built.

---
