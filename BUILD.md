# Build — what the platform will actually do

**Status: plan. Not a decision, not evidence, not a scope.** Written by the assistant (D-245) to close one gap:
`reference/` now holds the platform in high resolution (`API.md`, `ELEMENTS.md`, `SURFACES.md`, `CONTROLS.md`), and
nothing yet says **which of it lands on which screen, and what it obliges**. This file is the bridge. It adds no
surfaces, no elements and no copy.

Read it when a screen touches the platform for real — a camera, a date, a digit, a colour, a type scale, a
VoiceOver label. Do not read it to design; it has no design in it.

---

## 1. Why this file exists, and the trap that made it necessary

Three of planetc's most expensive defects were invisible on the sheet and obvious in pixels (D-191, D-193, D-194).
The lesson recorded then was *judge in the render*. The research adds a second, colder lesson:

> **The sheet can promise animation the platform will not deliver.** Two examples, both documented, both of which
> would pass a sheet review and fail on a device: a counter whose digits jitter because the typeface has no
> fixed-width figures, and a slot at 02:30 that lands at 03:00 on one Sunday a year.

So this file's job is narrow: for every place where a drawn value becomes a platform behaviour, say **what happens**,
**where it is already decided**, and **what the founder needs to rule on** — before the screen is drawn, not after.

The rule that follows from it, for every session:

> **A screen that draws a platform behaviour is not finished until the behaviour has a decision, a token, or a row
> in `QUESTIONS.md`.**

---

## 2. The structural finding: the check cannot see the platform

`scripts/check.sh` runs fifteen gates. Gate 12 is the only one that touches the Swift:

```
# --- 12. the Swift parses (SwiftUI cannot typecheck on Linux, so this is syntax only) ---
```

and it degrades quietly — *`swiftc absent — syntax check skipped`*. Gate 14b checks that a view's token names exist,
which is a **name** check, not a type check. So today:

| What is proved on Linux | What is not |
|---|---|
| the tokens, layout elements and copy slots are consistent | that the Swift *compiles* |
| a view names only tokens that were generated | that a SwiftUI modifier takes the argument it is given |
| the Swift *parses* | that `AVCaptureSession`, `DatePicker`, `PhotosPicker` or `ContentUnavailableView` behaves at all |

This matters more now than it did last week, because the next work introduces real platform types for the first
time. `AVCaptureSession` is a class with a delegate protocol and a throwing method; a `.numberPad` is an enum case; a
`DatePickerComponents` is an `OptionSet`. **None of those mistakes are visible here.**

**They are visible in a workflow that already exists and is not used as a gate.** `codemagic.yaml` carries two
workflows; the second runs `xcodebuild build-for-testing` (line ~124) and never renders anything. It has been treated
as a spare. It is the compile gate.

**Recommendation (no decision needed to start):**

1. **Render workflow** stays for pictures: `ios-render`, batched per `AGENTS.md` §2b.
2. **Build workflow** becomes the compile gate, run **when a change introduces a platform type** — not per picture.
3. `BUILD.md` §12 names the sessions where that is required. Two of the sixteen.
4. Gate 12's "swiftc absent" note should say what it means: *this proves grammar, not semantics*.

Cost: one macOS run per compile check, out of the same 500 minutes (`PLANNING.md` §3.4). It is the cheapest
insurance in the repo, because the alternative is discovering a one-line type error in a run that was ordered for a
picture.

---

## 3. Three tracks, and the one that matters

Another distinction has to be made explicit or every session will blur it:

| Track | What it is | Where it lives | State |
|---|---|---|---|
| **A. Reference** | the `OnboardingBeat` switch — screens drawn to be judged | `OnboardingScreens.swift` | working, 15 beats |
| **B. Faithful stubs** | the reference drawing every platform state it cannot reach | same file, plus tokens | **missing** — §4 |
| **C. Product** | the app | — | none, by decision (D-23) |

Track B is the new one and it is cheap. Right now S5 can only draw the *authorized, session-running* camera,
because that is the only state a render can produce. The other four states — prompt, denied, restricted, unavailable
— are exactly the states the founder must judge, and they are drawable today with no camera at all, as a scrim, a
line and a button. **A state you cannot render is a state that gets designed by accident by whoever builds it**, which
is the reason `INVENTORY.md` exists in the first place.

---

## 4. The gate (S5) is a state machine, and one of its states is not a choice

`API.md` §6 gives the exact behaviour. Assembled, the gate has **five** states, and only one of them is the one the
sheet has drawn so far:

| State | How it is reached | What the screen is | Already decided? |
|---|---|---|---|
| **prompt** | `authorizationStatus == .notDetermined`; creating the first `AVCaptureDeviceInput` prompts automatically | the system alert, over our own frame — never our own copy | partially (D-198) |
| **denied** / **restricted** | the person said no, or policy forbids it | **full-screen denial**: one line (C-055), one button to Settings | **yes** — D-198, EC-THROW-006 |
| **live** | `.authorized`, session running | the preview, full screen | **yes** — D-98 |
| **capturing** | shutter pressed, image not yet delivered | a beat, because the image is **asynchronous** | **no** — Q-14 |
| **unavailable** | no camera: simulator, a render, some future hardware | must not look like an error; it is a normal render state | **no** |

Four consequences that are implementation, not design:

1. **Ordering.** `requestAccess(for:)` does not block and does not itself guarantee a prompt; the prompt appears when
   the first `AVCaptureDeviceInput` is created. Asking twice, or asking *after* starting the session, produces a
   different experience than asking once before. The screen must own a single "did we ask" fact.
2. **Black frames.** Until permission is granted the system vends **black frames and silence**. A preview that is
   black is therefore ambiguous between *denied*, *not yet asked* and *session not started* — which is why state 1
   must be drawn as its own thing and not as a dark camera.
3. **The delegate is mandatory.** `didFinishProcessingPhoto` **must** be implemented or `capturePhoto` raises. There
   is no "capture and hope".
4. **Cancelling writes nothing** — already INV-006 and EC-THROW-001. The state machine must be the **only** place a
   dub is provisional (D-97), so a cancelled throw leaves no row, no photo, no score, no point, no log entry.

**Q-14 re-argued, because the API changes the question.** D-198 said *straight to the keypad after the shutter*. The
platform inserts a real gap there: the image arrives from a delegate callback, after capture and processing — Apple
documents progress methods firing once and result methods possibly many times or never. So "straight" is a jump cut
the hardware will not support. This does not answer Q-14 — the founder's call between *look first* and *go straight*
stands — but the option "no step at all" does not exist, and the question should be asked knowing that.

**Also worth carrying into S5:** the photo gate **cannot fail** (D-52). The API is the reason that is possible: the
delegate returns an error, and the design says an error cancels the whole throw rather than failing a gate. Those are
consistent. They only stay consistent if the cancel path is the same path as the back gesture.

---

## 5. Time (S8, S9), and the day key

`API.md` §7 is the most decision-dense section in the research, because planetc's whole model is day-keyed.

### 5.1 The day key must be components, never a `Date`

D-50 makes a day the local calendar date starting at midnight, and INV-002 makes every day-derived fact recomputed on
read. `Calendar.startOfDay(for:)` looks like the obvious implementation and is **wrong in at least one real
timezone**: where the clocks shift *at* midnight, that local midnight does not exist, and `startOfDay` returns 01:00.
Anything that compares `startOfDay(a) == startOfDay(b)` then compares two instants that are not the boundary the model
means.

**The rule:** the day key is a `(year, month, day)` triple in `Calendar.autoupdatingCurrent`, compared as components —
never a `Date`, never a midnight instant, never `timeIntervalSince1970 / 86400`. This is DST-proof by construction
(`dateComponents(_:from:)` is defined as *"using the calendar time zone"*).

**Proposed INV-014**, in the same change as its test.

### 5.2 The DST policy is now nameable

`EC-TIME-010` and `EC-TIME-011` were left open with a paraphrase of the resolution. The policy now has names and
worked examples, in Apple's own words:

| situation | `.nextTime` (default) | `.nextTimePreservingSmallerComponents` | `.previousTimePreservingSmallerComponents` |
|---|---|---|---|
| 02:37 on a spring-forward day | **03:00** | **03:37** | **01:37** |

and the fall-back repeated hour is settled by `RepeatedTimePolicy.first` (default) or `.last`.

**Recommendation for Q-20 / EC-TIME-010:** `.nextTimePreservingSmallerComponents` + `.first`.

- *Why the middle one:* the slot is a **time of day**, so preserving the minutes preserves what the person set. `.nextTime` collapsing 02:37 to 03:00 is Apple's "next valid instant", which is right for scheduling and wrong for a
  label that says 2:37.
- *Why `.first`:* a slot that happens twice should show once, on the first occurrence, because the second is not a
  different plan.
- *Why no warning:* Q-20's standing recommendation, unchanged. Nothing in the app refuses a throw on the basis of the
  date (INV-012), so a shifted slot is a display fact, not an event.
- **Owner:** PLAN §10 assigns the DST policy to the assistant. This is a recommendation to be recorded as a decision,
  not a decision taken here.

**And a ban:** `Calendar.current.date(from:)` takes **no policy parameters at all**, so it cannot express either
choice. It must never be the bridge from a `DateComponents` slot to an instant. `nextDate(after:matching:…)` or
`dates(byMatching:…)` are the only correct routes.

### 5.3 The create form has three concrete constraints

- **`DatePickerComponents` has no `.dateAndTime`.** It has exactly `date`, `hourAndMinute`, `hourMinuteAndSecond`, and
  the **default is `[.hourAndMinute, .date]`**. A time-only field must say `.hourAndMinute` explicitly or it silently
  shows a date too. This is the kind of line that passes review and is wrong on screen.
- **A minute interval must divide evenly into 60.** Apple's own example is quarter-hours. If the founder wants 5-minute
  steps the platform is happy; 7-minute steps are not expressible.
- **Compact is a modal, not a field.** The HIG's rule is that compact is the style *when space is constrained*, and
  inside it *"people can make multiple edits… before tapping outside the view to confirm"*. So a compact time picker is
  a second screen in disguise, which is a fact S8 has to draw.

**Q-18 (a time with the date cleared)** now has a mechanical consequence as well as a semantic one: `hourAndMinute`
alone is a *time*, not an instant, and the app stores day-keyed instants. The standing recommendation — the time
clears with the date — is also the only one that keeps the form's output typeable.

---

## 6. The counter, and digits that do not move

`Support.swift` holds `ScoreCounter`. It animates a number, and `Tokens.TypeScale` holds one typeface family (D-37).
The research closes a trap here:

> `monospacedDigit()` is `func monospacedDigit() -> Text`, and *"if the base font of the text view doesn't support
> fixed-width digits, the font remains unchanged."*

So it **fails silently**. A counter built on it looks correct at rest and jitters mid-animation, on exactly the
screen where the number changing is the payoff (S3, S11). And there is **no `Font.numerals` API** and no documented
tabular-figures control — `monospacedDigit()` is the only mechanism the platform offers.

**What the build must do, in order:**

1. **Test the chosen face before committing to it.** One line of digits (`11111` beside `88888`) in the render. If the
   advance widths differ, the face has no fixed-width figures and `monospacedDigit()` is a no-op.
2. If it is a no-op: **lay the counter out on the grid by hand** — one monospaced cell per glyph, which the app's
   4 pt rhythm already supports. planetc draws its own type placement anyway (`Layout.Element`), so this costs a
   helper, not a rewrite.
3. Either way: the counter's *width* must not change when the value changes, or the "1 point at impact" moment moves
   the thing you are meant to be watching.

This is a **founder-visible consequence of a typographic choice**, and it belongs in the typeface decision, not in a
bug report after the render.

---

## 7. Colour, contrast, and what "dark" costs

The research's colour section is the one that most tempts over-application, because planetc deliberately does not use
the system palette (D-38 near-black, forced dark, five colourways by the founder). Read for **obligations**, not for
values:

1. **`separator` vs `opaqueSeparator` is a real distinction** — the former *"allows some underlying content to be
   visible"*, the latter does not. planetc has a moving background (the sky, the arc's light), so anything drawn over
   it is in the first category by nature. Our separators are ours to draw; the platform's are not available to us.
2. **Semantic colours must never be redefined**, and planetc redefines nothing because it uses none. That is a
   *strength* of D-38, and worth stating once so no session "improves" the palette by adopting `systemBackground`.
3. **Increase Contrast is an iOS setting that a forced-dark app still receives.** Apple's own table has four values
   per hue — light, dark, increased-light, increased-dark — and the direction is the finding: **darker in
   increased-contrast light, lighter in increased-contrast dark**. planetc currently has **one** value per colour and
   expresses its dim state as opacity, which is precisely what Increase Contrast is designed to override.

   Two honest options, and neither is free:
   - **(a) Declare it.** v1 ships one appearance, the dim is opacity, and Increase Contrast is a named debt with a
     cost. Cheapest, and defensible because the app has no light appearance at all (Q-27).
   - **(b) Derive it.** Every colour gains a second value computed the way the four reds were computed (Q-31's mixing
     rule), and the dim state gains a non-opacity variant. Correct, and it doubles the palette to maintain.

   **Recommendation: (a) for v1, with the debt recorded.** It is the choice that keeps "simple and robust" true, and
   Increase Contrast affects a minority of users on a screen whose *content* is colour-and-position — which is the
   next problem below.

---

## 8. Type, the grid, and why Dynamic Type cannot reflow

`Layout` is **absolute**: `x` from the left, `y` upward from the foot, a 4 pt rhythm, 40 pt cells, a 402 × 874 canvas.
D-48 says text scaling is **capped, not supported** — *"sizes are pinned per token and the system's largest
accessibility sizes are not accommodated"* — which is not the same as the "type-scale cap" Q-33 and the earlier
version of this section described. The published ramp: body is 17 pt at the default, **23 at xxxLarge**, **28 at AX1**
(1.65×), 33 at AX2, **40 at AX3** (2.35×).

**So the 2.35× figure belongs to AX3, which D-48 excludes.** Either the cap is AX1 and the multiplier is 1.65, or the
cap is AX3 and D-48's exclusion is reversed. `DESIGN.md` §4 holds the full conflict and Q-33 needs its own numbers
before a session acts on them — this section's *reasoning* is unaffected (a scaled line box can collide with a pinned
element), only its arithmetic was.

At 2.35×, a hand-placed baseline does not move; the glyphs around it do. So:

- **The cap is a type-scale cap, not a reflow promise.** planetc scales point sizes; it never restacks. Saying so is a
  decision, and it should be said because the alternative — real reflow — is incompatible with the arc, the orbit
  field and the wordmark's pinned baseline.
- **A scaled line box can collide with a pinned element.** The build must therefore give each text element a *scaled
  box* with a fixed baseline, and the render must be checked at `.large` **and** at the cap. That is a render
  checklist item, not a new token.
- **The composition is the invariant.** If a larger type size breaks the arc, the answer is a smaller cap (or a
  smaller arc step), never a different composition. PLAN §4's "the system scales down as planets accrue" is the same
  principle applied to planets instead of pt.

**And the tracking table** (SF Pro at 17 pt is −26/1000 em) is reference for *proportion*, not a scale to adopt: one
typeface is fixed (D-37) and every value is the assistant's provisional set (D-109).

---

## 9. VoiceOver on a screen that has no words

This is the finding with the largest design consequence, and it is not a visual one.

The System deliberately has **no titles on the rings** and, at rest, no text at all (D-91, PLAN §4). To VoiceOver that
is a screen of unlabelled, unnamed, untyped elements. The research's rules are unambiguous: give every element an
alternative label, describe what an image means, give each screen a unique title, and **announce visible changes** —
an unexpected change *"invalidates the person's mental map"*.

Applied to the System, and it costs nothing visually:

| Element | Needs |
|---|---|
| each planet | label = its title; value = its day state and streak; trait = button |
| the sun | label — it is the user's own avatar, so it is a *name*, not "sun" (D-119 bans the literal sun) |
| the counter | label = the lifetime total; **announce the change** at impact |
| the arc | a container with a label for the selection, and the selected planet announced as it scrolls |
| the burst | nothing announced; it is the same event as the counter's change |

**The distinction that keeps this out of the design's way:** an accessibility label is **not** a title on the ring. It
is not drawn. Every objection to naming a planet visually survives intact, because nothing is drawn — the name exists
only in the accessibility tree, where it was always required and never supplied.

**Ruled, and narrower than this section first proposed (Q-41, founder, 8 Dec):** *"whatever the minimum possible is
to comply with Apple, but otherwise no voice, anything."* So `INV-015` is **waived** down to operability — every element
we draw that responds to touch is reachable and activatable, with a label and a trait — and **nothing announces**. The
counter stays silent at impact. No accessibility copy is written: a planet's label is its own title, the centre takes
its colourway's name rather than the word D-119 bans. S3 still carries it, because that is where planets gain identity,
but it is now a correctness pass and not a voice programme.

---

## 10. The anti-checklist: what planetc deliberately does not adopt

The research is a map of a platform's default vocabulary. planetc's composition is **not** that vocabulary, and the
risk is importing a convention because it is the documented path. Written down once, so no session relitigates it:

| Platform thing | Why not | Already decided |
|---|---|---|
| `List` of any style | the ring is the list; Plans is a card field ordered by due time, not rows | D-24, D-45 |
| System tab bar | the bar is custom, 84 pt, part of the composition | `chrome.tabBar.height` |
| `NavigationStack` / titles | there is nowhere to navigate; each tab is one composition | D-24 |
| `.sheet` for the planet card | the card mirrors the planet; a system sheet would arrive from the wrong edge with the wrong corner | PLAN §4 |
| `DatePicker` *as the form* | the form is a hand-made sheet; the platform picker is a fallback, and its styles are constraints in §5.3 | D-205 |
| Liquid Glass on chrome **that we draw** | planetc's material is **paper and light**, not glass; the sheet is a physical object and the sky is the only lit surface. The qualifier matters: on iOS 26 the system draws glass for the permission alert, the keyboard and any picker we adopt, so the rule is *no glass we draw*, not *no glass on screen* (`DESIGN.md` §7) | D-38, D-205 |
| SF Symbols as the lexicon | S14's lexicon is drawn objects in the colourway | PLAN §7 |
| System semantic colours | forced dark, one palette, no light appearance | D-38, Q-27 |
| `ContentUnavailableView`, skeleton screens | no HIG page exists for empty states — a **confirmed absence** — so ours are designed, not inherited | PLAN §8.17 |

The one place the platform vocabulary is the right answer is the place with **no design in it at all**: the camera
preview, the permission alert, the Settings deep link, the system keyboard on the form. There, matching the platform
is the premium behaviour. That is the split.

---

## 11. Token and generator consequences

Gate 13 is *"no value lives in a view that is not a token"*, so anything above that becomes a number must be one.
`gen-tokens.py` takes flat `{$type, $value, $extensions.planetc.status}` groups and emits flat nested namespaces
(`swatch.1` → `swatch1`) — new groups slot in with no generator change. What is needed:

| Group | Holds | Why now |
|---|---|---|
| `edge.safe` | the top/bottom readings the app actually honours (62 / 34 on the pinned canvas) | §2, and the canvas is pinned to 874 which is *the physical screen*, so the safe inset is a fact about the render, not a margin. **Provenance:** those are not Apple's numbers — the HIG publishes none for iOS, and 62/34 come from a third-party measurement. The token holds *the pinned canvas's reading* |
| `gate` | the denial scrim's opacity, the denial line's y, the settings button's box | §4 states 1, 2, 5 need drawing |
| `clock` | minute interval, the style chosen, the row height | §5.3 |
| `contrast` | *only if* (b) is chosen in §7 | §7 |

**One generator limitation to name, not fix now:** a token cannot carry **per-appearance values**. `$type: color` has
one value, which is exactly right for a forced-dark app and exactly wrong for increase-contrast variants. If §7
chooses (b), that is the generator change — a `$extensions.planetc.appearance` map and four `static let`s per colour.
Do not do it speculatively.

---

## 12. The work, sequenced by session

Only where the research changes the session's job. Everything else in `WORKPLAN.md` stands.

| Session | What the research settles | What it now owes | Track |
|---|---|---|---|
| **S3** System | safe-area reality (§2) | the accessible labels (§9); the deny-unreachable states are *not* here | B |
| **S5** Gates | the five gate states, the ordering trap, the async image (§4) | draw states **prompt / denied / unavailable**, not just live; re-ask Q-14 knowing "no step" is impossible | B |
| **S8** Form | `.hourAndMinute`, the ÷60 minute rule, compact-is-modal (§5.3) | Q-18's mechanical consequence; the title field's autocapitalisation and autocorrection (defaults are `.sentences` and **on**) | A |
| **S9** Calendar | day key as components, DST policy names (§5) | Q-20 as a recommendation; INV-014 | A |
| **S11** Score history | `monospacedDigit()`'s silent no-op (§6) | the digit test in the render | A |
| **S13** Shell | the compile gate (§2), the unavailable state | the build workflow beard as a gate; Q-25/Q-26/Q-27 stated as rules | C |
| **S16** Audit | everything above | gate 12's note rewritten to say *grammar, not semantics* | — |

**Two sessions require the build workflow rather than the render workflow:** any S5 change that adds AVFoundation, and
any S8 change that adds `DatePicker` or `PhotosPicker`. Everything else stays on the sheet.

---

## 13. Risks

1. **This file becoming a backlog.** `PROCESS.md` §9's corrective — *the plan can outrun the product* — applies to it
   directly, and `reference/`'s own rule applies with it: a pass is commissioned by a question, never by curiosity.
   Fourteen absences remain in `API.md` §10 and **none of them blocks a session**.
2. **The compile gate rotting.** A second workflow that runs "sometimes" is worse than none. Either §12's two sessions
   run it or gate 12's limitation is stated as accepted.
3. **Accessibility retrofitted.** §9 is cheap now and expensive at 25 planets. It is the item in this file most likely
   to be deferred and most likely to be regretted.
4. **Importing the default.** §10 exists because the documented path and planetc's composition disagree, and the
   documented path is always the easier one to reach for.

## 14. Absences that block nothing

`API.md` §10 lists fourteen unconfirmed items. Mapped to planetc: **eleven are irrelevant** (published safe-area
tables, glass symbol treatment, the RTL mirroring list, `.insetGrouped`'s metrics, `UIActivityViewController`, badge
authorisation, wording guidance for usage strings, `.numberPad`'s return key — the keypad is parked, `Font.numerals` —
§6 answers it by other means). **Three matter**: the compact-time-field-expands-to-a-wheel question (S8), Apple's own
app conventions for time (S9, and only as taste), and `PhotosPicker`'s permission requirements (S5, and only if a
library picker appears at all).

No session waits on any of them.

## Passes

- **2026-12-07** — created. From `API.md`, `ELEMENTS.md`, `SURFACES.md`, `CONTROLS.md` and the repo as it stands
  (gates 1–15 + 14b/14c, `OnboardingScreens.swift`'s 15 beats, `Support.swift`'s `ScoreCounter`, `layout.json`'s
  pinned 402 × 874 canvas, `codemagic.yaml`'s second workflow).
