# Tooling — how design becomes code in 2026

Only what changes how work is done. Nothing here is a purchase recommendation;
`THIRDPARTY.md` and the licensing question in `PROCESS.md` §8 own that.

## 1. Figma has moved from inspection to machine-readable context

The progression on Figma's own Dev Mode blog, in order:

| Date | Step |
|---|---|
| 2024-01 | Dev Mode leaves beta; annotations for designer↔developer handoff |
| 2024-05 | Code Connect best practices from Bumble, GitHub, HP design systems |
| 2024-08 | A year of Dev Mode in a design-system workflow: ten lessons |
| 2025-06 | **MCP server beta** — Figma inside the developer workflow so LLMs generate design-informed code |
| 2025-09 | MCP + Code Connect: design context anywhere you work |
| 2026-04 | Workflow lab: bringing real product states onto the canvas with Figma MCP |
| 2026-08 | **Code Connect in MCP** — agents lack production component context; Code Connect gives it |

The important shift is what is being *measured*. Figma's Aug 2026 post reports
impact on **token usage, task duration and code quality** — not visual fidelity.
Handoff used to be about whether the code looks like the mock. It is now about
whether the agent produced code against the real component, cheaply, correctly.

Why the agent needs the production component: without it, an agent writes a
plausible button from the picture. With Code Connect, it writes *your* button,
with your props, your states and your tokens.

**The failure mode this addresses** is the one planetc has hit: the manifest can
only be as right as its transcription into SwiftUI, and only pixels can tell you
whether the transcription happened (`DECISIONS.md` D-193). Machine-readable
component mapping attacks the same gap from the other end.

Tooling surface as of 2026: Figma Design, Make, Weave, Dev Mode, Motion, Specs
(beta), FigJam, Slides, Draw, Sites (beta), Buzz (beta), Figma agent, an MCP
catalog.

## 2. Apple's design toolchain (WWDC26)

| Tool | What it is |
|---|---|
| **Icon Composer** | Multi-layer icon format for Liquid Glass across iPhone/iPad/Mac/Watch; adjustable glass properties, dynamic lighting previews, appearance-mode annotations, Xcode integration, flattened exports for marketing |
| **Pass Designer** | Mac app for designing and previewing Wallet passes in real time, Apple or custom templates |
| **SF Symbols 8** | 7,000+ symbols, nine weights, three scales, auto-aligned to text, custom symbols exportable |
| **Reality Composer Pro 3** | Iterate/preview/prepare 3-D for visionOS and iOS: cinematic scene building, character animation, deep Xcode integration, visual scripting, generative asset creation |

Plus WWDC26 design sessions of note: *Principles of great design*, *Designing
intuitive search experiences*, *Crafting clear names for features and labels*,
*Creating UI prototypes using agents in Xcode*, *Designing immersive environments*.

## 3. Web approximations of the platform material

Documented in `LIQUID-GLASS.md` §10. Restated as a tooling fact: CSS and SVG
cannot reproduce a Metal-shader material that responds to device motion. The
credible approaches use displacement maps (Snell's Law radial sampling), blurred
masks with chromatic aberration, or shader-based refraction. They are stylised
approximations, Chromium-favoured, and carry trademark exposure if named after
Apple's material.

Not applicable to planetc (native, D-20) — recorded so the constraint is not
misremembered later if a web surface ever appears.

## 4. What is done with tools like these, at the level of craft

- Handoff is a **checklist run alongside the work**, not a document produced at
  the end: developers in early on wireframes, not polished mockups; tokens bound;
  every state and edge case documented; responsive behaviour specified; motion
  specified as type / duration / delay / easing; accessibility; a dedicated
  handoff page.
- Motion must be specified numerically, not adverbially. "Smooth" is not a spec;
  `0.32 s, ease-out, 80 ms stagger` is.
- The review instrument beats the specification. A spec can be transcribed
  wrongly and still look plausible — measurement is what catches it.

## 5. Gaps

The material collected contains no substantive account of **Material 3
Expressive** or Android 16 design guidance (the one scrape returned a stub), and
no first-person studio process accounts from Airbnb, Linear, Instrument, Fantasy,
Metalab, ustwo or Work & Co (one MacStories interview was blocked by a bot
challenge). If a pass is ever commissioned on those, it belongs in this file.

## Passes

- **2026-12-06** — created from Figma's Dev Mode blog tag (16 posts, 2024-01 →
  2026-08), Apple's WWDC26 design guide, and the Liquid Glass tooling references.
