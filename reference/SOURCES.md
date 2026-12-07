# Sources

Every row was fetched on **2026-12-06** and is present in the global knowledge
store (`~/.pi/research`, LanceDB). Store rows are retrievable with
`research_knowledge_search`; the files here are the readable layer.

| Source | URL | Holds | Used in |
|---|---|---|---|
| Apple newsroom, 2025-06-09 | `apple.com/newsroom/2025/06/apple-introduces-a-delightful-and-elegant-new-software-design` | Liquid Glass announcement, Dye's framing, per-platform scope, Lock Screen/Home Screen/Dock | `LIQUID-GLASS.md` |
| Apple HIG | `developer.apple.com/design/human-interface-guidelines` | Foundations (accessibility, icons, colour, layout, materials, typography), patterns, components; new-for-iOS-27 entries | `LIQUID-GLASS.md` |
| Apple HIG — materials | `developer.apple.com/design/human-interface-guidelines/materials` | Regular vs Clear variants, the 35% dimming layer, sparing use | `LIQUID-GLASS.md` |
| Apple technology overview | `developer.apple.com/documentation/technologyoverviews/liquid-glass` | Adoption path, Landmarks sample, design principles, automatic component behaviour | `LIQUID-GLASS.md`, `TOOLING.md` |
| WWDC25 219 | `developer.apple.com/videos/play/wwdc2025/219` | "Meet Liquid Glass" — the material's principles | `LIQUID-GLASS.md` |
| WWDC26 design guide | `developer.apple.com/wwdc26/guides/design` | Icon Composer, Pass Designer, SF Symbols 8, Reality Composer Pro 3, session list | `TOOLING.md` |
| WWDC26 269 | `developer.apple.com/videos/play/wwdc2026/269` | What's new in SwiftUI: automatic adoption, the tint slider, interactive custom glass | `LIQUID-GLASS.md` |
| WWDC26 322 | `developer.apple.com/videos/play/wwdc2026/322` | Advanced graphics effects in SwiftUI: layer/distortion/colour shaders, TimelineView, alignment guides | `TOOLING.md`, `DEPTH-COMPOSITION.md` (technique) |
| Conor Luddy, Liquid Glass reference | `conor.fyi/writing/liquid-glass-reference` | The fullest technical + reception record: API gotchas, variants, anti-patterns, costs, iOS 26.0→27.2.1 timeline, awards, gallery | `LIQUID-GLASS.md` |
| Rauno Freiberg — craft index | `rauno.me/craft` | Index of the essays and prototypes | `MOTION-CRAFT.md` |
| Freiberg — Invisible Details of Interaction Design | `rauno.me/craft/interaction-design` | Metaphor, interruptability, physics, frequency, fidgetability, landmarks, implicit input, Fitts | `MOTION-CRAFT.md` |
| Freiberg — Designing Depth | `rauno.me/craft/depth` | Dirtying the frame, blur as depth of field, choreography, staggering, affordance | `DEPTH-COMPOSITION.md` |
| Devouring Details | `devouringdetails.com` | 23 chapters / 23 components, three units, $249, testimonials, the prototypes list | `PRACTICE.md` |
| Emil Kowalski — skills | `emilkowal.ski/skill` | 20 agent skills, the four workflows, the diagnostic prompt list, 4.5M installs | `PRACTICE.md` |
| Interface Craft | `interfacecraft.dev` | 40+ articles/walkthroughs/skill files, Puckett's background, Jan 2027 reopening, endorsements | `PRACTICE.md` |
| Figma Dev Mode blog tag | `figma.com/blog/dev-mode` | The 2024→2026 progression to MCP + Code Connect, and the metrics Figma reports | `TOOLING.md` |
| Sketchflow, 2026-03 | `sketchflow.ai/blog/engineering/indie-developer-guide-build-beautiful-mobile-apps-without-a-designer` | Hierarchy, whitespace, consistency, platform conventions; the ~50 ms first-impression claim **(unverified)** | `PRACTICE.md` (context) |
| Eleken, handoff checklist | `eleken.co/blog-posts/design-handoff-checklist` | The 14-item handoff checklist: states, tokens, motion specs, accessibility | `TOOLING.md` §4 |
| Apple ML — designer feedback | `machinelearning.apple.com/research/designer-feedback` | Designer-aligned feedback (commenting/sketching) beating ranking-based RLHF for UI generation models | `TOOLING.md` (context) |
| Prototypr | `prototypr.io/news/how-to-take-design-feedback-from-non-designers` | Handling design feedback from non-designers | not used |

## Gaps in the collected material

- **Material 3 Expressive / Android 16** — the only scrape returned a 27-word
  stub. No substantive guidance available.
- **Studio processes** — Airbnb (MacStories/AppStories interview blocked by a
  Cloudflare challenge), Linear, Instrument, Fantasy, Metalab, ustwo, Work & Co,
  Basic, Play. No first-person accounts collected.
- **Sound and haptics** — passing references only. `../research/HAPTICS.md`
  already holds this better than anything the craft sources offer.
- **Verification flag.** Apple ML's paper, the 50 ms first-impression figure, and
  the ~13% Liquid Glass battery figure are the three most quotable low-confidence
  claims in this directory. Do not cite any of them as established.
