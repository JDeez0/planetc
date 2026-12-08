# `reference/` — how the best-looking apps are actually made

**Status: archive. Not evidence, not a decision, not a plan (D-195).**

This directory holds what the public craft world knows about making software
that looks and feels excellent — the material behind *"how do the best digital
designers do it?"*. It is deliberately separate from `research/`.

`research/` answers *"what do the sources say we should build, and what does it
cost?"* — it exists to close questions in `WORKPLAN.md`.

`reference/` answers *"how do the people whose work we admire actually work?"* —
it exists so that when a specific element is being designed, the answer is
already on disk.

## What this material may and may not do (D-195)

**May:**

- Be consulted when a *named element* is being designed — a spring curve, a
  press state, a sheet transition, a corner radius, a layering rule.
- Supply provisional instrument values to a session, the same way a session
  already picks them (D-109).
- Be quoted in a decision's **Why** paragraph, with a source.

**May not:**

- Justify **adding scope**. It is not a backlog. A thing being done well
  elsewhere is not a reason to do it here.
- Be cited as a verdict. Everything here is someone else's opinion, or a
  measurement of someone else's product.
- Reopen the corrective in `PROCESS.md` §9 — *"the plan can outrun the product"*.
  That risk was written about craft research, and this directory is where its
  temptation now lives. The rule stands: **a research pass is commissioned by a
  question in `QUESTIONS.md`, never by curiosity.**

## Files

| File | Holds |
|---|---|
| `LIQUID-GLASS.md` | The 2026 platform material: what it is, the API surface, its three variants, the rules and the anti-patterns, accessibility, measured costs, reception, the iOS 26→27 refinement, web approximations |
| `MOTION-CRAFT.md` | Interaction design as an art: metaphors, interruptability, frequency, physics, gestures, implicit input. Complements `research/MOTION.md`, which holds tokens, APIs and frame costs |
| `API.md` | **The declarations themselves**: exact signatures, parameter defaults and documented gotchas for lists and rows, navigation titles and search, drag and drop, sheets/popovers/detents/sizing, keyboard types and content types — with every **UNCONFIRMED** marked as an absence rather than a guess (D-243) |
| `ELEMENTS.md` | **Everything you press or move through**: buttons and their roles, menus, navigation and chrome (stacks, split views, tab bars, search), alerts and action sheets, lists, sliders/gauges/progress, gestures, motion and transitions — with HIG's rules for each and the seven things this pass could not confirm (D-242) |
| `SURFACES.md` | **What things are made of**: materials and where Liquid Glass is allowed, colour and dark mode, typography and Dynamic Type, SF Symbols, layout and safe areas, presentation (sheets, popovers, modality), progress furniture, privacy and the permission strings — with nine named gaps (D-242) |
| `CONTROLS.md` | **The input vocabulary**: date, time, number, option and toggle — the platform's styles for each, HIG's rules (44 pt, contrast, colour never alone, haptics as reinforcement), the iOS 26/27 deltas, and the five things the sources do **not** cover (D-241) |
| `DEPTH-COMPOSITION.md` | Making a 2-D frame read as deep — dirtying the frame, blur as depth of field, faded edges, choreography, staggered motion, affordance |
| `PRACTICE.md` | The process, not the output: prototype in code, when *not* to animate, remove-before-add, the review passes, learning taste |
| `TOOLING.md` | Design-to-code in 2026: Figma Dev Mode / MCP / Code Connect, Apple's Icon Composer · Pass Designer · SF Symbols 8 · Reality Composer Pro, and what the web approximations are not |
| `SOURCES.md` | Every URL, what it holds, and the date it was fetched |

## Rules for adding to this directory

1. **One topic per file.** Append to the file the finding belongs to; add a file
   only when it is a genuinely new subject, and add it to the table above.
2. **A claim carries its source.** Inline `[author or domain]` in the body, and a
   row in `SOURCES.md`. No source, no claim.
3. **Mark certainty.** `(unverified)` = no substantiating source in the material.
   These exist on purpose, so nothing here gets quoted as fact by accident.
4. **Never restate a decision.** If a finding settles something we have decided,
   it is a `DECISIONS.md` entry, not a paragraph here.
5. **Date the pass.** Each file ends with `## Passes` listing the date and what
   the pass added.

## Provenance

Most of this arrived through the `research` tool, which writes what it fetches
into the global knowledge store at `~/.pi/research` (a LanceDB index, ~42 MB,
cross-project). Before commissioning a pass, query the store first — it is
instant and free, and often already holds the answer:

```
research_knowledge_search(["<question>"])
```

The store is not readable as prose. `reference/` is the readable layer; the
store is the raw layer. Every file here names the store rows it came from via
`SOURCES.md`, so a claim can be re-derived without re-fetching the web.
