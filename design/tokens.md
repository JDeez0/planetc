# Tokens — every value the app reads from

The single home for values. A screen may not introduce a value that is not in this table
(`WORKPLAN.md` §2, instrument **T**). Shapes follow the DTCG specification (2025.10), so a
value here is already typed: `color` · `dimension` · `fontFamily` · `fontWeight` · `duration`
· `cubicBezier` · `number`.

**Status:** `O` open · `P` proposed (a value exists — the assistant's provisional choice, or a
board variant — and something judges it) · `L` locked (the founder accepted it, overruled it, or
a decision fixed it). No value is `L` without a pick, a rendered judgement, or a `D-nnn`.

**Units:** dimensions are points (pt) — the same unit SwiftUI uses. Durations in ms.

---

## Colour

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `color.base` | color | — | O | S1 | near-black, not `#000` (D-38) |
| `color.text` | color | — | O | S1 | primary text on base |
| `color.text.muted` | color | — | O | S1 | secondary |
| `color.text.faint` | color | — | O | S1 | the spent state's word, if it exists (Q-02) |
| `color.sun` | color | — | O | S1 | the sun body; a gradient, so a composite colour pair |
| `color.hairline` | color | — | O | S2 | 1 pt separators |
| `color.planet.1` … `color.planet.5` | color | — | O | S1 | the five colourways (D-29) |
| `color.dim` | (filter) | — | O | S1 | one treatment, three surfaces (D-86, INV-005) |
| `color.arc.segment` | color | — | O | S4 | the aiming arc's ground |
| `color.arc.me` | color | — | O | S4 | the `me` segment |

## Type

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `type.family` | fontFamily | — | O | S1 | one family, logo included (D-37) |
| `type.weight.regular` | fontWeight | — | O | S1 | |
| `type.weight.medium` | fontWeight | — | O | S1 | |
| `type.weight.semibold` | fontWeight | — | O | S1 | |
| `type.size.title` | dimension | — | O | S1 | planet title, card title |
| `type.size.body` | dimension | — | O | S1 | description, refusal sentence |
| `type.size.label` | dimension | — | O | S1 | arc label, state word |
| `type.size.caption` | dimension | — | O | S1 | secondary rows in the log |
| `type.size.counter` | dimension | — | O | S1 | the lifetime number |
| `type.lineHeight.*` | number | — | O | S1 | multipliers, per size step |
| `type.tracking.*` | dimension | — | O | S1 | per size step |
| `type.numerals` | (feature) | — | O | S1 | tabular or proportional (board 01 · B) |

## Space, radius, stroke

| Token | Type | Value | Status | Session | Note |
|---|---|---|---|---|---|
| `space.1` … `space.8` | dimension | — | O | S2 | the scale, in steps |
| `radius.card` | dimension | — | O | S2 | planet card |
| `radius.row` | dimension | — | O | S2 | log row, Plans row |
| `radius.sheet` | dimension | — | O | S2 | keypad, form, history |
| `radius.segment` | dimension | — | O | S4 | arc segment |
| `stroke.hairline` | dimension | — | O | S2 | |
| `size.hitTarget` | dimension | — | O | S2 | 44 pt minimum; exceptions named (XC-05) |
| `chrome.tabBar.height` | dimension | — | O | S2 | |
| `chrome.topAir` | dimension | — | O | S2 | |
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
| `orbit.radiusBand` | dimension | — | O | S3 | inner and outer radius of the field |
| `orbit.angle` | number | — | O | S3 | distribution rule (Q-11) |
| `orbit.scale` | number | — | O | S3 | the N = 1…25 scale-down law |
| `arc.radius` | dimension | — | O | S4 | |
| `arc.sweep` | number | — | O | S4 | degrees of the semicircle |
| `arc.segment.width` | dimension | — | O | S4 | |
| `sky.density` | number | — | O | S3 | stars per area |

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
