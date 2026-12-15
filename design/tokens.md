# Tokens — every value the app reads from

The single home for values. A screen may not introduce a value that is not in this table
(`WORKPLAN.md` §2, instrument **T**). Shapes follow the DTCG specification (2025.10), so a
value here is already typed: `color` · `dimension` · `fontFamily` · `fontWeight` · `duration`
· `cubicBezier` · `number`.

**Status:** `O` open · `P` proposed (a value exists — the assistant's provisional choice, or a
board variant — and something judges it) · `L` locked (the founder accepted it, overruled it, or
a decision fixed it). No value is `L` without a pick, a rendered judgement, or a `D-nnn`.

**Units:** dimensions are points (pt) — the same unit SwiftUI uses. Durations in ms.

**Two homes, checked against each other.** The machine-readable source is `design/tokens.json`;
this table is its human view. `scripts/gen-tokens.py` generates
`apps/ios/Sources/Design/Tokens.generated.swift` and `design-notes/values.md` from the JSON, and
`scripts/check.sh` fails if a JSON token has no row here, if a `P` row here has no value in the
JSON, or if the generated Swift is stale. Neither file is edited to match the other by hand.

---

## Colour

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `color.base` | color | `#0B0B10` | P | S1 | near-black with a faint blue-violet cast, not `#000` (D-38); dark enough for stars, lifted enough for a 1 pt hairline to read |
| `color.text` | color | `#C9C9D2` | P | S1 | primary text on base — the light grey (founder, 15 Dec; D-406) |
| `color.text.muted` | color | `#9C9CA8` | P | S1 | secondary |
| `color.text.faint` | color | `#5F5F6C` | P | S1 | the spent state's word, if it exists (Q-02) |
| `color.text.faintLight` | color | `#9A9AA4` | P | S6 | the counter's tile grey **lightened 35 % toward white, as a colour** — a solid fill for a light surface, where an opacity would borrow the thing behind it |
| `chrome.mark.diameter` | dimension | `80pt` | P | S11 | the mark's diameter on the main screen — the founder's own measure, not the sun's |
| `color.blob.purple` | color | `#A96BFF` | P | S11 | the mark's light end — a saturated purple, the colour that blooms over the dark blue |
| `color.blob.deep` | color | `#1B3A8F` | P | S11 | the mark's ground — a dark blue, so the disc reads dark with purple passing over it |
| `color.sun.highlight` | number | `0.32` / `0.28` | P | S1 | where the sun's highlight sits. The sun has **no colour token**: it is the user's icon, so it is drawn in the colourway they picked (D-119) |
| `color.accent` | color | `#BFD9FF` | P | S1→S5 | the `new plan` button's "very light / baby blue" (DESCRIPTION Part 1, S4) |
| `color.route` | color | `#E5484D` | P | S5 | the red a screen-changing button's letter is drawn in, and the same red on the screen that button opens (founder, 10 Dec, D-264); one token so a red mark never means *warning* or *destructive* anywhere else |
| `color.sheet` | color | `#B6C8D8` | P | S1 | the plan sheet's surface, near end — low saturation so it reads as a surface, not a planet (D-154, D-155) |
| `color.sheetDeep` | color | `#8FA5BA` | P | S1 | the sheet's far end; the fill runs between these two so the panel has depth (D-155) |
| `color.point` | color | `#E9CD8F` | P | S1 | the point count's light gold — numbers, never chrome (D-141) |
| `color.accentMuted` | color | `#92A6C2` | P | S1 | the `continue` capsule's outline and label — the accent hue dimmed toward the base (D-136) |
| `color.hairline` | color | — | O | S2 | 1 pt separators |
| `color.planet.1` | color | `#5B8DEF` | P | S1 | the default blue (D-29) |
| `color.planet.2` | color | `#38BDB2` | P | S1 | teal |
| `color.planet.3` | color | `#A8CE5A` | P | S1 | lichen |
| `color.planet.4` | color | `#F0B44C` | P | S1 | amber |
| `color.planet.5` | color | `#E5739B` | P | S1 | rose |
| `color.dim` | (filter) | `saturate(0.46) brightness(0.72)` | P | S1 | one treatment, three surfaces (D-86, INV-005); between board 02's B1 and B2, nearer B2 |
| `color.arc.segment` | color | — | O | S4 | the aiming arc's ground |
| `color.arc.me` | color | — | O | S4 | the `me` segment |

## Type

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `type.weight.regular` | fontWeight | `400` | P | S1 | |
| `type.weight.light` | fontWeight | `300` | P | S1 | the weight for type that grows, so a 28 pt Title has the same stroke as 22 pt copy (D-171) |
| `type.weight.medium` | fontWeight | `500` | P | S1 | |
| `type.weight.semibold` | fontWeight | `600` | P | S1 | |
| `type.size.body` | dimension | `17pt` / `1.4118` / `0` | P | S1 | the only size for copy: descriptions, `continue`, plan titles, the sheet's field labels, log rows (D-117) |
| `type.size.statement` | dimension | `22pt` / `1.2727` / `-0.2pt` | P | S1 | the narration lines — "To take a dub, swipe up twice" — and a card's title: one step up from body, never a jump (D-117) |
| `type.size.wordmark` | dimension | `28pt` / `1.1429` / `-0.5pt` | P | S1 | the logo only; a mark is not a text size (D-117) |
| `type.size.counter` | dimension | `64pt` / `1.0625` / `-1.5pt` | P | S1 | the lifetime number; its multiplier line is drawn at 0.62 × this size (≈40 pt), so the pair is one block |
| `type.lineHeight.*` | number | `1.4118` body · `1.2727` statement · `1.1429` wordmark · `1.0625` counter | P | S1 | multipliers chosen so each line box is an exact 4 pt multiple: 24, 28, 32, 68 pt (D-118) |
| `type.tracking.*` | dimension | `0` body · `-0.2pt` statement · `-0.5pt` wordmark · `-1.5pt` counter | P | S1 | per size step |
| `type.numerals` | (feature) | `tabular` | P | S1 | one rule everywhere a number is compared: counter, multiplier, log counts, calendar marks. No proportional figures |

## Space, radius, stroke

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `space.1` … `space.8` | dimension | — | O | S2 | the scale, in steps |
| `radius.card` | dimension | — | O | S2 | planet card |
| `radius.row` | dimension | — | O | S2 | log row, Plans row |
| `radius.sheet` | dimension | — | O | S2 | keypad, form, history |
| `radius.segment` | dimension | — | O | S4 | arc segment |
| `stroke.hairline` | dimension | — | O | S2 | |
| `grid.cell` | dimension | `40pt` | P | S1 | the cell the page draws and a baseline may sit inside; ten 4 pt lines to a cell (D-118) |
| `dub.width` | dimension | `168pt` | P | S1 | the dub's W lozenge, wide: 200 × 120, not a rotated square |
| `dub.height` | dimension | `120pt` | P | S1 | the lozenge's height; the W is set at 0.34 of it |
| `size.hitTarget` | dimension | — | O | S2 | 44 pt minimum; exceptions named (XC-05) |
| `chrome.systemLift` | dimension | `120pt` | P | S5 | how far S7 lifts S6's whole system element — the sun, the oval and the planet together, never one of them — so the arc and the dub have room beneath it (D-206) |
| `chrome.arcApex` | dimension | `480pt` | P | S5 | how far up the page the arc's apex sits, on S7 and S7b alike — the one thing about the arc that a radius change cannot move (D-211) |
| `chrome.topAir` | dimension | `64pt` | P | S1→S2 | air above the counter; S2 owns the chrome pack and may overrule |
| `chrome.gutter` | dimension | `24pt` | P | S1→S2 | the left and right inset every surface shares |
| `chrome.tabBar.height` | dimension | `84pt` | P | S1→S2 | includes the home-indicator inset; S2 owns the chrome pack |
| `chrome.tabGlyph` | dimension | `22pt` | P | S1→S2 | the tab glyph's box; the glyphs themselves are S14's lexicon |
| `chrome.badge.size` | dimension | `20pt` | P | S1 | the `W` badge that leads the point count; its tile is square |
| `chrome.badge.radius` | dimension | `4pt` | P | S1 | the badge's corner radius |
| `chrome.button.height` | dimension | `44pt` | P | S1 | the `continue` button's height — a capsule, so its radius is half of this |
| `chrome.button.stroke` | dimension | `1pt` | P | S1 | the `continue` button's outline weight; the button has no fill |
| `chrome.button.padX` | dimension | `14pt` | P | S1 | the `continue` button's horizontal padding, each side |
| `avatar.diameter` | dimension | `56pt` | P | S1→S12 | the five circles offered in onboarding S2, and the sun's avatar thereafter |
| `chrome.field.height` | dimension | `80pt` | P | S1 | a field section's height — two cells, so every divider falls on a 40 pt line (D-168) |
| `chrome.field.pickerHeight` | dimension | `100pt` | P | S8 | the colour row's height — unchanged, so the sheet's box stays on the line it was approved on; a line for `Color:` and two rows of discs fit inside it (founder, 8 Dec) |
| `chrome.sheet.blockBottom` | dimension | `104pt` | P | S1 | the sheet's form block stands this far off its curved base |
| `chrome.field.columnLeft` | dimension | `120pt` | P | S1 | the centre of a pair's left word, on x = 3 (D-182) |
| `chrome.field.columnRight` | dimension | `280pt` | P | S1 | the centre of a pair's right word, on x = 7 (D-182) |
| `chrome.swatch.size` | dimension | `28pt` | P | S1 | one swatch's circle in the picker — the pitch stays 44, so shrinking it widens the gaps rather than moving the swatches (D-185) |
| `chrome.swatch.rowGap` | dimension | `8pt` | P | S1 | the gap between the two rows, tighter than the 16 between swatches so both rows sit 4 pt closer to y = 18.25 — which they were already centred on (D-190) |
| `chrome.swatch.ring` | dimension | `8pt` | P | S1 | how much wider the selected swatch's ring is than the swatch — a hairline in the dividers' own style (D-188) |
| `chrome.swatch.gap` | dimension | `16pt` | P | S1 | the one gap: between swatches, between rows, and above and below the block — so the spacing is even on every side (D-180) |
| `chrome.swatch.labelWidth` | dimension | `60pt` | P | S8 | the `Color:` column's width — narrowed from 70 so the disc group could shift left without touching the word (founder, 8 Dec) |
| `chrome.field.inset` | dimension | `16pt` | P | S1 | the form's inner rail, inside the box's edge — the dividers run the full box, the content stops here (D-178) |
| `chrome.field.panelWidth` | dimension | `320pt` | P | S8 | the width of every sub-panel the form opens — 320 pt, spanning the same two grid lines as the sheet's own box: x = 1 to x = 9 (40…360), 8 cells wide (founder, 8 Dec; D-249; D-366; D-379) |
| `chrome.field.dashWidth` | dimension | `28pt` | P | S8 | the mark that stands in an unset section — the label and this, and nothing else (founder, 8 Dec: "label + faint dash") |
| `chrome.pill.padX` | dimension | `18pt` | P | S8 | a pill's side padding — wider than the button's 14 so a word is never tight to its own edge (founder, 8 Dec: "a littleeee bit wider") |
| `chrome.field.labelRight` | dimension | `160pt` | P | S8 | the right edge of every section's **label** — labels are right-justified against it, so all of them end on one line (founder, 8 Dec) |
| `chrome.field.valueRight` | dimension | `310pt` | P | S8 | the right edge of every section's **value** — a field, a default, a pill — so every input ends on one line too (founder, 8 Dec) |
| `chrome.calendar.height` | dimension | `348pt` | P | S8 | the month view's block height — the month row, the weekday row and six rows of 44.7, so the rule under the initials lands on 14 and the grid still divides evenly |
| `chrome.calendar.weekdayRow` | dimension | `40pt` | P | S8 | the calendar's weekday row — one cell, so the initials sit close to the days they head |
| `chrome.calendar.width` | dimension | `352pt` | P | S8 | the month view's own width — wider than the 320 pt panel, because seven columns of days need the room; 7 × 41 + 2 × 32 keeps its day cells square on the same margin |
| `chrome.calendar.today` | number | `9` | P | S8 | which day number the ring sits on in the sheet's example month |
| `chrome.field.margin` | dimension | `32pt` | P | S8 | **the one inner margin of every box**, left and right: a label's column starts here and a value ends here, so both sides measure the same (founder, 8 Dec — twice raised: "semi wide but not overkill", then "bigger everywhere") |
| `chrome.field.marginRight` | dimension | `40pt` | P | S8 | the right margin of every box except the month view — 8 pt wider than the left, so a row's values stop a little short of the edge (founder, 8 Dec) |
| `chrome.card.row` | dimension | `64pt` | P | S6 | the planet card's line height — tall enough that a labelled third line can wrap without crowding its neighbours (founder, 8 Dec) |
| `chrome.card.padV` | dimension | `20pt` | P | S6 | the card's top and bottom margins — the text does not touch the box's edge |
| `chrome.field.boxRadius` | dimension | `20pt` | P | S1 | the corner radius of the hairline box the whole form sits in (D-177) |
| `chrome.separator.width` | dimension | `0.5pt` | P | S1 | the hairline between form groups — a separator, not a rule |
| `color.sheetBox` | color | `#C5D3E0` | P | S5 | the form's box, filled a touch lighter than the sheet it sits on, near end — the box is a panel of its own now, not an outline (D-203) |
| `color.sheetBoxDeep` | color | `#BDCDDB` | P | S5 | the same box's far end, a hair darker, so the fill runs and the panel is smooth rather than flat (D-203) |
| `color.sheetPlan` | color | `#DBAD8B` | P | S5 | the plan sheet when the plan's colour is the orange swatch: **orange, written down**, not a terracotta paled toward white — whitening turned pink, which is not the swatch at all (D-205, D-210, D-211) |
| `color.sheetPlanDeep` | color | `#CE956C` | P | S5 | the same orange sheet's far end, a shade deeper so the surface still reads as curving away |
| `color.sheetBoxPlan` | color | `#F0DDCE` | P | S5 | the form's box on that sheet — **clearly** lighter than the orange surface beneath it, far enough to read as a panel rather than as a tint of the surface it sits on (D-211) |
| `color.sheetBoxPlanDeep` | color | `#EED8C7` | P | S5 | the orange box's far end |
| `vanish.width` | dimension | `2pt` | P | S5 | what the arcs are drawn in — a hairline, so they read as a drawing of a vanish |
| `vanish.rings` | number | `2` | P | S5 | how many small arcs stay at the **middle** of the burst, inside the rays — the core the rays leave behind (D-231) |
| `vanish.ringInner` | number | `0.16` | P | S5 | the first ring's radius, as a share of the planet's |
| `vanish.ringStep` | number | `0.14` | P | S5 | what each further ring adds to that radius |
| `vanish.ringArc` | number | `0.70` | P | S5 | how much of each ring is drawn — a gap keeps it a drawing rather than a target |
| `vanish.ringTurn` | number | `52` | P | S5 | how far each ring is turned from the one inside it, in degrees |
| `score.rays` | number | `4` | P | S5 | the small burst around S7c's score digit — four, so they read as a hint rather than a second vanish (D-235) |
| `score.inner` | dimension | `8pt` | P | S5 | where those rays start, measured from the digit's optical centre |
| `score.length` | dimension | `4pt` | P | S5 | how long they are: 8 + 4 pt from the digit's centre, which clears the glyph and stops short of the `W` badge 12.5 pt to its left |
| `score.width` | dimension | `1pt` | P | S5 | a hairline, quieter than the game's lines |
| `score.opacity` | number | `0.5` | P | S5 | how faint the burst is — it is a suggestion, not an event |
| `vanish.rays` | number | `6` | P | S5 | how many straight rays stand where S7c's planet was — the Walmart-spark count, six being enough to read as a burst without becoming a wheel (D-230) — drawn **outside** the rings (D-231) |
| `vanish.inner` | number | `0.62` | P | S5 | where each ray begins, as a share of the planet's radius — the hole at the middle is what says the body has gone, and the rays are cut at this end rather than at their tips (D-233) |
| `vanish.length` | number | `0.58` | P | S5 | each ray's length, the same share again |
| `vanish.width` | dimension | `2.5pt` | P | S5 | the weight of each ray |
| `vanish.turn` | number | `0` | P | S5 | how far the whole group is turned, in degrees |
| `drop.share` | number | `0.40` | P | S5 | the raindrop is **two fifths of the planet's diameter** long — an event on the body, not a second object (D-218, D-221) |
| `drop.sunScale` | number | `1.20` | P | S5 | the sun's drop is this share of the planet's, measured against the **planet's** diameter rather than the sun's — at 1.20 it is a little larger than the planet's, so the first appearance reads as an event rather than a speck (D-221, D-222) |
| `drop.inset` | number | `0.88` | P | S5 | how far out the drop's centre sits, as a share of the planet's radius — **just inside** the rim rather than hanging off it (D-218) |
| `drop.angle` | number | `45` | P | S5 | where on the planet the drop sits, in degrees up from the right: the top right (D-218) |
| `drop.aspect` | number | `0.62` | P | S5 | the drop's width as a share of its length — a belly with a point, not a circle |
| `drop.turn` | number | `200` | P | S5 | how far the teardrop is turned, clockwise from pointing up — so its point aims down and a little left (D-219) |
| `color.dropSun` | color | `#2F3A66` | P | S5 | the same drop on the sun: dark blue, so it belongs to the sun the way the maroon belongs to the planet (D-219) |
| `color.drop` | color | `#6E2F3D` | P | S5 | the raindrop's maroon: the one deep, unlit colour on the screen, so it reads as something *on* the planet rather than part of it (D-217) |
| `color.sheetTyped` | color | `#000000` | P | S5 | a value the user has typed into the sheet — the Title and Description as words rather than as prompts. Black, because a typed value is ink on paper and the sheet's own labels are grey (D-203) |
| `color.swatch.1` | color | `#8FA5BA` | P | S1 | the colour picker's swatch 1 of eleven — muted a quarter, the surface's own colour, painted with the sheet's own gradient clipped to the disc rather than with this hex, since no one value of a gradient is exact on it (D-189, D-197) |
| `color.swatch.2` | color | `#6196BD` | P | S1 | the colour picker's swatch 2 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's top row, running cool from the page's blue (D-189) |
| `color.swatch.3` | color | `#4C9690` | P | S1 | the colour picker's swatch 3 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's top row, running cool from the page's blue (D-189) |
| `color.swatch.4` | color | `#50976F` | P | S1 | the colour picker's swatch 4 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's top row, running cool from the page's blue (D-189) |
| `color.swatch.5` | color | `#88A85D` | P | S1 | the colour picker's swatch 5 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's top row, running cool from the page's blue (D-189) |
| `color.swatch.6` | color | `#8F75B6` | P | S1 | the colour picker's swatch 6 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
| `color.swatch.7` | color | `#B0739E` | P | S1 | the colour picker's swatch 7 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
| `color.swatch.8` | color | `#B9687B` | P | S1 | the colour picker's swatch 8 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
| `color.swatch.9` | color | `#CE956C` | P | S1 | the colour picker's swatch 9 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
| `color.swatch.10` | color | `#C38A50` | P | S1 | the colour picker's swatch 10 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
| `color.sheetInk` | color | `#5E6B77` | P | S1 | the plan sheet's one ink: every label **and** every divider use it (founder, 6 Dec; D-168) |
| `chrome.sheet.glow` | dimension | `40pt` | P | S1 | the blur radius of the glow that rims the sheet's curve — 18 measured as an outline at 15 pt, so it spreads four times as far at two-thirds the weight (D-155, D-196) |
| `chrome.sheet.height` | dimension | `698pt` | P | S1 | the plan sheet's height, measured from the screen's top edge; its bottom edge is the curve (D-151) |
| `chrome.sheet.padding` | dimension | — | O | S2 | |

## Motion

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `motion.duration.tap` | duration | — | O | S2 | |
| `motion.duration.enter` | duration | — | O | S2 | |
| `motion.duration.exit` | duration | — | O | S2 | |
| `motion.duration.impact` | duration | — | O | S4 | shared by D-49's dim (one animation) |
| `motion.duration.death` | duration | 2000 | L | — | fixed by D-34 |
| `motion.easing.*` | cubicBezier | — | O | S2 | enter · exit · impact |
| `motion.hold` | duration | — | O | S4 | the hold window (Q-12) |
| `motion.stall` | number | — | O | S4 | the stall point as a fraction of the path (Q-13) |

## Structure

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `orbit.radius.inner` | dimension | `96pt` | P | S1→S3 | the innermost orbit's radius; S3 re-reads it against six compositions |
| `orbit.radius.outer` | dimension | `178pt` | P | S1→S3 | the outermost orbit's radius — **within** the screen: every planet is always visible (DESCRIPTION 4b, #19) |
| `orbit.angle` | number | — | O | S3 | the distribution rule (Q-11); the render spreads evenly at `360/N` and adds the jitter below |
| `orbit.scale` | number | `0.55` | P | S1→S3 | the N = 1…25 scale-down law: the outermost planet's diameter as a fraction of `planet.diameter` |
| `orbit.angle.jitter` | number | `7` | P | S1→S3 | degrees of deterministic offset per index, so the field is not a clock face |
| `orbit.aspect` | number | `0.42` | P | S1→S3 | an orbit's height as a fraction of its width: **ovals, not circles** (DESCRIPTION 4b, #15) |
| `orbit.tilt` | number | `18` | P | S1→S3 | degrees of tilt either side of level; differing angles put some orbits in front of the sun and some behind (#18) |
| `sun.y` | number | `0.34` | P | S1→S3 | the sun's centre as a fraction of screen height: the upper third (DESCRIPTION 4b) |
| `sun.diameter` | dimension | `132pt` | P | S1→S3 | the sun's body; the highlight sits at 32% / 28% of it |
| `planet.born` | dimension | `50pt` | P | S1 | the planet that arrives on S6 (founder, 6 Dec: 30 px, then 50 pt) |
| `planet.orbit.radius` | dimension | `130pt` | P | S1 | how far S6's planet orbits from the sun's centre, measured on the oval's **long** axis — near the sun, never on top of it, and wide enough that the orbit reads as an orbit rather than as a ring around the sun's glow (D-169, D-202) |
| `planet.orbit.angle` | dimension | `35deg` | P | S1 | where on that orbit it sits: degrees above the horizontal, clockwise from +x |
| `planet.diameter` | dimension | `64pt` | P | S1→S3 | the largest planet; smaller ones follow `orbit.scale` |
| `arc.sunShare` | number | `0.6` | P | S5 | how much of the arc belongs to the sun: three fifths of it, measured from the left end over the top, in the sun's own colour — the rest is the planet's (D-208) |
| `arc.sunSaturation` | number | `0.75` | P | S5 | how much saturation S7b keeps in the sun's half of the arc — it loses a quarter there, so the red's glow is the loudest thing on the screen |
| `arc.glow.outer` | dimension | `6pt` | P | S5 | the outward leak: small on purpose, so the arc is lit from inside the cup and only faintly spills outside it |
| `arc.glow.reachIn` | number | `0.55` | P | S5 | how far the inward shaft travels, as a fraction of the way from the orange segment to the `W` — the light goes **to the dub**, not to the side of the page (D-214) |
| `arc.glow.reachOut` | number | `0.16` | P | S5 | how far the outward shaft travels toward the planet, as a fraction of the distance — short-reaching and strong, which is what a rim of light off a body looks like (D-214) |
| `arc.glow.alphaIn` | number | `0.32` | P | S5 | the inward shaft's alpha where it leaves the arc — a wash, not a spotlight (D-215) |
| `arc.glow.alphaOut` | number | `0.30` | P | S5 | the outward shaft's alpha at the arc — short, and gently short (D-215) |
| `dub.shoulder` | number | `0.58` | P | S5 | where the dub is widest, measured from its top: the top half is a little longer than the bottom, which is the whole of the arrowhead it is abstracted from (D-212) |
| `dub.rounding` | number | `0.24` | P | S5 | how far each of the dub's four corners is drawn in — very curved, and still a diamond rather than a lozenge (D-212) |
| `dub.tilt` | number | `12` | P | S5 | how far the dub turns on S7b — clockwise, so its long axis points up the arc to the middle-right (D-209) |
| `arc.span` | dimension | `300pt` | P | S5 | the arc's horizontal space — its **own** token, so a bigger radius makes the curve shallower instead of wider (D-211) |
| `arc.radius` | dimension | `450pt` | P | S1→S4 | provisional so the mid-flight screen can be rendered; S4 decides it |
| `arc.segment.width` | dimension | `10pt` | P | S1→S4 | the band the aiming arc is drawn in |
| `sky.stars` | number | `160` | P | S1→S3 | stars on one 402 × 874 screen; the field is seeded, so it is the same every render |

---

## How a value is locked

Two paths, and they are not interchangeable (D-109).

**A · instrument values — the assistant proposes, the screen decides.** Typeface, scale,
numerals, colour, space, radius, motion. The assistant writes one coherent provisional set at
`P` and cites the session; it is judged **in place**, inside a rendered screen at real values,
not as a line-up of candidates. `L` when the founder says yes or overrules — an overrule is
written straight in, with the founder's reason beside it. A `P` that survives two renders
unchanged is `L` on the third, so nothing stays provisional by neglect.

**B · authored values — the founder decides, and the reason survives.** Anything whose answer
carries meaning: the words, the objects, the sequence, the refusal, the order of a list. Here
the founder's sentence goes in beside the value, verbatim, and no unattended default is ever `L`.

1. A value a screen needs that is not in this table is a bug in the plan, not a decision for
the screen to make.
2. No value is introduced after S1; a later session may only copy one from here.
3. The date, the session, and — for authored values — the founder's words are the citation.

## Retired

| Retired | Replaced by | Date |
|---|---|---|
| — | — | — |
| `color.swatch.11` | color | `#BEA955` | P | S1 | the colour picker's swatch 11 of eleven — muted **twice** — a quarter of the saturation twice over, the picker's bottom row — **the plan's orange**, so the swatch, the sheet it is made on, the arc and the planet are one colour (D-213) |
