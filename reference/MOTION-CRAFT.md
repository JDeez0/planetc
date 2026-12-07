# Motion craft — interaction design as the art form

Companion to `../research/MOTION.md`, and different in kind. That file holds
tokens, easing families, platform APIs and frame cost. This file holds the
*reasoning* — why a particular motion feels right, by someone who ships it.

Primarily Rauno Freiberg (staff design engineer, Vercel; formerly Arc / The
Browser Company; author of `cmdk`), plus Emil Kowalski's animation skills.
Sources in `SOURCES.md`.

## 0. The premise

Interaction design is not like painting. The user is trying to get something
done, so beauty of form and composition is not sufficient — there is an
inherent satisfaction in a **holistic balance between form and function**. The
subject is *how it responds to human intent*.

## 1. Learning is the currency: reuse the metaphor

Most touch interfaces can be operated with tapping and swiping. iOS explicitly
teaches exactly one gesture — swipe up to open. Everything else is learned by
analogy:

- The sliding up motion teaches that the interface is **stacked layers, like a
  deck of cards** — which is why swiping *down* afterwards finds more controls.
- Horizontal page navigation inherits the **book**.
- Pinching **starts with fingers close together** because precision is an
  intricate motor skill: you anchor, then adjust. A pinch that only engages past
  a threshold gives no confidence at low velocity.

Design motions that teach the next motion. That is the whole trick.

## 2. Interruptability is the test

Flipping a page in a book can be interrupted. An animation you have to wait for
cannot. Truly fluid gestures are **immediately responsive**, then optionally
animate past a threshold — feel the scale delta at once, commit later.

Freiberg's counter-example is iOS Settings: the layer slides in from the right,
but swiping back immediately does not interrupt it, so the user waits. That is
the failure.

## 3. Physics, not curves

- Dismissing an app morphs into the Dynamic Island and **retains the momentum and
  angle it was thrown at** — never centred, never consistent in timing.
- Conceptually lighter things bounce less. A playing card has less bounce than a
  window.
- Lightweight actions (show an overlay) may trigger **mid-gesture** after an
  arbitrary distance. Destructive or expensive actions (dismissing an app in the
  App Switcher) **never fire before the gesture ends**, because the user might
  change their mind halfway.
- A **peek** that doesn't snap into view until the gesture ends makes it cheap to
  look and cheap to abort.

## 4. Spatial consistency

Motion should answer *where did this come from* and *where does it live*. Tapping
the Dynamic Island slides the app out from under the Island; but when the Island
is expanded, the app launches from its icon if visible, or slides in from the
right. The Clock app always emerges from the Island, because there is nothing to
disambiguate.

## 5. Frequency beats novelty — the argument that saves a design

Designers love to animate everything. It is not obvious **when not to**.

> A command menu is used hundreds of times a day. An opacity-and-scale fade
> becomes cognitive burden by the hundredth use.

- macOS context menus appear with **no motion** — thousands of uses, low novelty —
  but fade *out* slowly and blink the accent colour on the selected item, so
  selection is confirmed rather than vanishing abruptly.
- The macOS app switcher never animates. If the Command→Tab delta is short
  enough, focus switches with no overlay at all.
- Freiberg's own bookmarking tool animated its active indicator and list
  additions; it felt great for two days and sluggish after that. Removing motion
  from core interactions made it feel **much faster**.

Rule of thumb: novelty is a budget. Spend it on the once-a-day moments (unlock,
first run, a completion event), never on the hundred-a-day ones.

## 6. Fidgetability, and motion that isn't useful

Some of the best interactions are not practical. The AirPods case is uncannily
satisfying; the Apple Pencil tip has obvious friction to twist. A small amount of
deliberate, non-productive physicality buys affection. This is a legitimate use
of budget — once.

## 7. Landmarks, and hiding what the finger covers

- Shake the mouse on macOS to find the pointer. A scrollbar you can long-press and
  drag, and double-tap to set a landmark to return to, is the same idea for scroll
  position.
- A finger obfuscates the screen, so render a temporary representation of what is
  underneath: the iOS text loupe, the enlarged keyboard key, a slider that keeps
  tracking when the drag leaves the slider, a video scrubber that previews the
  frame under your thumb.

## 8. Implicit input — "the mother of all inputs is no input at all"

An interface that infers intent from context feels magical:

- Maps shows active navigation without unlocking.
- Wallet raises brightness when presenting a pass for scanning.
- Spotify simplifies its interface while driving.
- Some apps deliberately blur their contents in the app switcher to conceal
  medical or banking data — Freiberg assumed it was a performance trick; it was
  concealment.

## 9. Fitts's law is still the strongest law

Time to click = f(distance, size). Hence magic corners (infinite target, cannot
overshoot) and radial menus (all actions equidistant from the pointer, so muscle
memory can select by direction alone as size and distance collapse into one).

## 10. Scrolling owns the pointer, and that is a design decision

Magic Mouse lets you scroll one window, move the pointer to another, and the
scroll stays with the first. An MX Master cancels and steals scroll to whatever
the pointer is over — a daily irritation. Switching windows cancels scroll
explicitly. Direction of causality matters more than feature parity.

## 11. Taste can be taught — but only by naming

> "Understanding *why* something feels right does not come as intuitively as
> designing something that feels right, but they are two sides of the same coin."

Analysing details past "it feels nice" is what grows taste and amplifies
execution. This is why both Freiberg's and Kowalski's material lead with
**vocabulary** — you cannot specify what you cannot name.

## Passes

- **2026-12-06** — created from `rauno.me/craft/interaction-design` and the
  Emil Kowalski skills index. All claims are one practitioner's documented
  observation of Apple's shipped behaviour, not Apple documentation.
