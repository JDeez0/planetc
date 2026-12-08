# Design — what the platform forces onto the glass

**Status: plan, written by the assistant. Not a decision, not evidence, not scope.** `BUILD.md` answers *what the
platform does on which screen*. `ARCHITECTURE.md` answers *what the app is made of*. Both explicitly refuse design,
and that left a hole: a large part of what the platform research settled is not a technical obligation, it is a
**surface that does not exist yet**. This file names each one, what constrains it, what is already decided, and what
only the founder can rule.

It adds **no product rule, no element and no copy sentence**. Where a design is needed it says so and stops. Every
item ends at a question, a session, or something already drawn.

---

## 1. The shape of the problem

The research did not just tell us how to build what is drawn. It found **nine things the app must show that no one
has drawn**, and three places where the drawing as it stands contradicts a decision. Both are cheap now and expensive
after the screens exist, for the reason `INVENTORY.md` was written: *the undrawn state gets designed by accident by
whoever builds it.*

The discipline that keeps this file honest is the one `BUILD.md` §1 already set:

> **A screen that draws a platform behaviour is not finished until the behaviour has a decision, a token, or a row in
> `QUESTIONS.md`.**

This file is the list of screens where that is currently false.

---

## 2. The gate is five screens, and three of them are blank

D-198 decided the gate's *rules* (no `0` key, straight to the keypad after the shutter, full-screen denial, inert
backspace). It did not decide what four of the five states **look like**. `BUILD.md` §4 and `ARCHITECTURE.md` §3 give
the state machine; here is the artwork it needs:

| State | What is on the glass | Drawn? | What it needs |
|---|---|---|---|
| **prompt** | the system's alert, over our screen | **no** | the backdrop — **ruled: the gate frame, inert** (§2.1) — and the words (**C-073**, three candidates) |
| **denied** / **restricted** | one line (C-055), one button to Settings | **partly** | the frame under the line: what surrounds a refusal |
| **live** | the preview, full screen | **yes** (D-98) | — |
| **capturing** | a gap between shutter and image | **no** | a state, not a flourish (§2.2) |
| **unavailable** | no camera at all | **no** | Q-39 |

### 2.1 The prompt's backdrop is black unless we draw it

This is the sharpest finding in the file. Apple's documented behaviour until permission is granted: the system vends
**black frames and silence**. So on the first run, behind the glass permission alert, the platform gives us a black
rectangle — identical to the rectangle of *denied* and of *session not started*. `EC-THROW-007` already says the
answer ("the gate's own frame, never a black preview"). But **that frame has never been drawn as a state.** S5's
existing drawing assumes a live preview behind the shutter.

So the first screen a new person ever sees is either (a) our frame with an alert on top, designed, or (b) a black
rectangle with an alert on top, decided by the platform. There is no third option.

**Ruled (Q-43, founder, 8 Dec): the gate frame, inert.** The preview area is empty, the shutter is present and does
nothing, and the alert sits over it. It reuses the frame S5 must draw anyway — which is why it beat the light field (a
state S5 would not otherwise need) and styled black (which concedes the first screen to the platform). The drawing
problem is precise and unavoidable: **an empty rectangle has to look intentional**, because the black the platform
vends is the same colour as a failure.

### 2.2 `capturing` cannot be zero frames

`BUILD.md` §4 argues this and it survives scrutiny: `capturePhoto(with:delegate:)` returns nothing, and the image
arrives from `didFinishProcessingPhoto` after capture *and processing*. So the step is not a design choice — but its
**length and look** are, and Q-14 is the founder's call between *look at the photo* and *straight to the keypad*.
What the research adds is only this: the third option the question was written against, "no step at all", does not
exist. Q-14 should be re-asked knowing that.

### 2.3 `unavailable` is every render, so it is the first version anyone sees

Q-39 asks whether it ships; it does not need to be answered to draw it. What is already true: every Codemagic render
and every simulator produces this state, and there is **no HIG page for it** (the empty/error/no-content family is a
confirmed absence). So it is designed, not inherited — and `ARCHITECTURE.md` §8.4's rule stands: it may not be drawn
hatch-marked or greyed, because then nobody judges it.

---

## 3. The words the system will say for us

Two places where copy is not decoration but *interface*, and both are unwritten.

### 3.1 `NSCameraUsageDescription` — the first sentence of the app

The system shows this string verbatim inside a glass alert, attributed to planetc, above a camera prompt. It is not
ours to style, trim, paginate or localise into shape: it is one sentence in a dialog we do not draw. It has been
recorded as a *requirement* since D-52 and **has never been written**.

Constraints the founder is writing inside:
- it appears **before** any of the app's own words, so it is the app's first impression;
- it is read by someone who has not yet seen a screen, so it cannot depend on vocabulary the app hasn't taught;
- Apple rejects vague strings, and an unprintable or missing one raises an exception at runtime rather than failing
  politely;
- the camera's role here is **not** photography. It is a gate that cannot fail (D-52), which is unusual enough that a
  generic "to take photos" string will be wrong.

### 3.2 Accessibility labels are copy, and they collide with two decisions

Q-34 recommends labels; `ARCHITECTURE.md` §5 lists INV-015 as a rule. Two collisions have to be resolved *by the
founder*, not by a session:

1. **D-48 item 3 says the opposite, and it wins.** *"Nothing else. No VoiceOver labelling pass… beyond what SwiftUI
   gives for free."* **Ruled (Q-41, founder, 8 Dec): *"whatever the minimum possible is to comply with Apple, but
   otherwise no voice, anything."*** So: operability, nothing else. Every element we draw that responds to touch is
   reachable and activatable — a label and a trait — and **the payout does not announce**, no hint text exists, and no
   accessibility copy is written beyond words already in the product. INV-015 is `waived` back to the D-48 floor with
   that carve-out recorded. The tonal objection this section raised (a speaking app in a silent design) is answered:
   it will not speak.
2. **D-119 bans the literal sun**, and labels must name things. It cannot say "sun", and "you" needs a sentence
   around it. **Resolved by the same ruling:** the label is a planet's own title, and the centre takes **its
   colourway's name** — existing vocabulary, so the minimal pass writes no new copy. If a colourway name ever reads too
   bare, that is a copy slot, not a design change.

---

## 4. Type: the decision and the plan disagree

`BUILD.md` §8 and Q-33 say the Dynamic Type cap is *"a type-scale cap"* and quote **"at the cap body is 40 pt against
17 — 2.35×"**. D-48, which is the decision, says text scaling is **capped, not supported** — *"sizes are pinned per
token and the system's largest accessibility sizes are not accommodated."* Those are different projects:

| | What it means | Work |
|---|---|---|
| **D-48 as written** | every size is a token, pinned. Body stays 17 pt at every setting | none — already how `Tokens.TypeScale` is shaped |
| **Q-33 as written** | sizes scale to a chosen cap, then stop | a scale rule per text element, and a render at both sizes |

And the number is wrong either way: **40 pt is AX3**. The published ramp is body 17 → 23 at xxxLarge → **28 at AX1**
(1.65×) → 33 at AX2 → 40 at AX3 (2.35×). So "the cap" cannot mean both AX1 and 2.35×. Either the cap is AX1 and the
multiplier is 1.65, or the cap is AX3 and it contradicts D-48's "largest sizes are not accommodated". **Q-33 needs its
own numbers before a session acts on it**, and the correction matters because the collision risk it describes is
computed from whichever number is real.

The design consequence, whichever way it goes: a scaled line box can collide with a pinned element (`Layout` is
absolute), so any scaling means a render at the top of the range, on the arc, where the vertical space is tightest.

---

## 5. Digits, and the one thing the sheet cannot judge

The counter (`Support.swift`'s `ScoreCounter`) animates a number, and the payoff moment of S3 and S11 is *the number
changing*. `monospacedDigit()` is `func monospacedDigit() -> Text` and — Apple's own caveat — *"if the base font of
the text view doesn't support fixed-width digits, the font remains unchanged."* It fails **silently**, and there is no
`Font.numerals` to fall back on.

Two findings, one of them about method rather than type:

1. **The test is one line and belongs in the render** (Q-35): `11111` beside `88888`; if the advance widths differ,
   the modifier is a no-op and the counter is laid out on the 4 pt grid by hand instead.
2. **The sheet cannot judge this at all.** `paper.py` draws type with its own metrics — an approximation of the
   platform's. Every judgement that depends on *text width* is therefore outside the sheet's competence: the counter's
   width, line breaks, truncation, whether a wordmark and a number collide. That is a new category for the "judge it
   in the render" lesson (D-191, D-193, D-194), which until now was about motion and colour. **Text metrics are the
   third thing the sheet lies about.**

---

## 6. Colour: the dim state, and the scrim over moving light

D-38 gives planetc a forced-dark palette it owns; D-49's dim is an opacity change. Increase Contrast is an OS setting
that a forced-dark app **still receives**, and opacity-based differentiation is precisely what it exists to override.
Q-32 recommends declaring the debt rather than deriving four values per colour — but the research puts a sharper edge
on *what* the debt is: the affected person sees a dim planet that is, to them, **the same planet**. Two consequences:

- **The dim must survive being flattened.** If the only difference between paid-today and not-paid-today is opacity,
  then the screen has one channel for its most repeated state, and that channel is the one the system overrides. A
  non-opacity component (size, a mark, the segment's edge) costs nothing extra to decide *now* and is a redesign
  later.
- **Scrims and separators sit over the brightest things in the app** — the arc's light shafts on S7b, the vanish
  burst on S7c. Apple's distinction (`separator` lets content show through, `opaqueSeparator` does not) is the platform
  version of the question our own scrims have to answer: **what is the brightest thing that can pass under this
  scrim?** Tuned against a calm frame, a scrim looks correct on the sheet and fails on the apex.

---

## 7. Glass we host but do not draw

`BUILD.md` §10 refuses Liquid Glass, and it is right about the chrome planetc draws — paper and light, not glass. It
is incomplete about the chrome we **host**: on iOS 26 the system draws glass for the permission alert, the keyboard,
and any `DatePicker` or `PhotosPicker` we adopt. So the honest rule is narrower than the row in §10:

> **No glass that we draw. Glass wherever the platform draws it, and our surfaces must be designed to sit under it.**

Which is a real design constraint rather than a slogan: S5's prompt is our frame *under* a glass alert; S8's form is
a paper sheet *under* a glass keyboard; and if the compact date picker is adopted, the form has a glass modal arriving
from the bottom on top of a paper sheet. The two worlds meet on exactly these four screens, and nobody has drawn the
seam.

---

## 8. The empty surfaces, which are ours because Apple has none

The research's confirmed finding: **there is no HIG page for empty states, skeleton screens or "no results"** —
three passes, nothing. So `ContentUnavailableView` is not a convention we are declining, it is one we cannot inherit.
The *copy* for two of them is already registered as pending (`C-051` "No planets yet", `C-054` "Empty score history"),
so the words slot exists and is empty; what does not exist is the drawing. Three surfaces, undrawn and undesigned:

1. **The System with no planets** — the state every new person reaches immediately after onboarding. The sun, the
   orbit field, the arc, and nothing on them. It is the first *app* screen and it is a state of an existing screen, so
   it is a variant, not a screen.
2. **An empty score history** — the card's small button (D-54) on a planet that has never been hit. A query over zero
   dubs.
3. **The gate with no camera** — §2.3, same family: a state the platform produces and nothing else explains.

The pattern in all three is the same and it is worth stating once: **the app's empty states are not "empty" — they are
the composition with nothing in the place the composition expects.** So they are not illustrations with a sentence
under them; they are the same drawing, minus its contents, and the question is whether the drawing survives that.

---

## 9. The time surface is a second screen in disguise

Q-37 frames the choice as compact vs inline/wheel. The research makes it cheaper to decide by naming the constraint:
the HIG's compact style *is* a modal — *"a button that displays editable date and time content in a modal view…
people can make multiple edits to dates and times before tapping outside the view to confirm"*. So:

- **compact** = a new surface, with its own arrival, its own dismissal, and a glass time editor inside it. A row on the
  sheet.
- **inline / wheel** = everything stays on the create sheet, and the wheel's height becomes part of the sheet's
  composition.
- **a wheel of our own** (D-205 says the form is hand-made, and the platform picker is a fallback) = the third option,
  which Q-37 does not currently offer, and the one that keeps the paper world intact.

Two hard constraints either way: **the minute interval must divide evenly into 60** (Q-36 recommends quarter-hours,
the only interval Apple names), and a time-only field must set `.hourAndMinute` explicitly or it silently shows a date
as well.

---

## 10. The canvas has already decided portrait, and nobody has said so

`Layout` is pinned to **402 × 874** — that is iPhone 17 portrait, and it is the number every screen has been drawn
against. Two things follow that no decision states:

1. **Landscape has no composition.** The insets differ (20/20/62/62 instead of 62/34/0/0), the arc's radius and the
   pinned baseline have no landscape form, and the sheet has no landscape row. If the app is portrait-only, that is a
   real decision with an App Store consequence and should be written down. If it rotates, S3 and S7 need a second
   form and nobody has costed it.
2. **The device set is larger than the canvas.** iPhone Air is 420 × 912 with a **68 pt** top inset, Pro Max 440 × 956.
   On a 402-wide canvas those are not "other sizes", they are *different compositions*, and the pin says we have
   chosen not to serve them. That is a legitimate v1 scope — but it is scope, and scope belongs in `PLAN.md`, not in
   a JSON file.

And the provenance caveat, because it will be quoted: **Apple publishes none of these numbers.** The HIG Layout page
says *"No additional considerations for iOS or iPadOS"* and carries no inset table; 62/34/68/20 come from a
third-party article. Anything we fix as a token should be labelled as *the pinned canvas's reading*, not as Apple's
figure.

---

## 11. What only the founder can rule, in the order it gets expensive

Ranked by what it costs to get wrong late, not by size. Each already has a row in `QUESTIONS.md` or gets one.

| # | Ruling | Why it gets expensive | Session |
|---|---|---|---|
| 1 | **The words in the camera permission alert** (§3.1) | it is the app's first sentence; unwritable after the flow is built around it | S5 |
| ~~2~~ | ~~Does the app speak~~ — **ruled: minimum to comply, otherwise no voice** (§3.2) | — | S3 |
| 3 | **Does the dim survive being flattened** (§6) | if opacity is the only channel, the state disappears for the people Increase Contrast is for | S3 |
| 4 | **Pinned or capped type, and which cap** (§4) | decides whether any screen has two type states at all | S13 |
| ~~5~~ | ~~The prompt's backdrop~~ — **ruled: the gate frame, inert** (§2.1) | — | S5 |
| ~~6~~ | ~~Portrait only~~ — **ruled: portrait only, recorded** (§10) | — | S3 |
| 7 | **The time surface**: compact modal, wheel on the sheet, or our own wheel (§9) | one is a new surface, one is a taller sheet | S8 |
| 8 | **What the System looks like with nothing on it** (§8) | it is the first app screen, and it is a state of a screen already drawn | S3 |

Items 1, 2, 5 and 8 all land in sessions that are **next**, which is the reason this file exists now rather than
after S5.

---

## 12. What is not a design obligation

Written down so no session adopts a platform convention because it is the documented path. These overlap `BUILD.md`
§10 deliberately — that list is about *technology*, this one about *drawing*:

- **No illustration for an empty state.** The composition minus its contents, not an artwork with a caption.
- **No glass that we draw** (§7). Glass on the four hosted surfaces is the platform's and we design under it.
- **No system type styles.** The ramp is planetc's (D-37); `Font.Design.rounded` or `.serif` are not candidates
  because the face is chosen.
- **No `ContentUnavailableView`**, and not because we prefer our own — because there is no HIG guidance to follow.
- **No progress indicator, spinner or skeleton** anywhere in the throw path. The step between shutter and keypad is
  one moment with three possible designs (§2.2), none of which is a spinner.
- **No toast, banner or badge.** The counter announces; the burst shows. Nothing else speaks.

---

## 13. What this file does not do

- It does not design. Every section stops at a constraint and a question.
- It does not add copy. The two copy items (§3) name a slot and its constraints; the words are D-107's.
- It does not restate `BUILD.md`'s platform behaviour or `ARCHITECTURE.md`'s structure, only what those two leave
  undrawn.
- It does not reopen the anti-checklist. §12 restates it where a drawing decision could quietly violate it.

## Passes

- **2026-12-08** — created, written against `BUILD.md`, `ARCHITECTURE.md`, `API.md` §4/§6/§7, `SURFACES.md` §3/§5/§9,
  `DECISIONS.md` D-48/D-52/D-91/D-119/D-198/D-205, `QUESTIONS.md` Q-14/Q-32…Q-39, and the repo as it stands:
  `Layout`'s pinned 402 × 874 canvas, `Tokens.TypeScale`'s pinned sizes, `OnboardingBeat`'s fifteen beats, and
  `paper.py`'s type metrics.
