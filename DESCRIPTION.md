# Planetc — Product Description

**Source:** founder, 2026-11-25.
**Status:** recorded, not interpreted. This file is *what was said*. Anything I
derive from it goes in `PLAN.md`; anything settled goes in `DECISIONS.md`.

Copy is transcribed exactly as given, including capitalisation and punctuation.
Where a phrase looks like a typo, it is marked `[sic]` and flagged in §6 — not
silently corrected.

---

## Part 1 — Onboarding

The bottom navigation bar is **hidden** for all of onboarding. It appears when
onboarding ends.

### S0 — Launch

Black screen. The word `planetc` in light grey, **header weight**, **left
justified**. No other element.

### S1 — The premise

Black. Same light grey text. Phrases fade in one at a time and **stay** on
screen:

1. `Once upon a timeline...`
2. `we all spent 30 years of our lives looking at our phones`
3. `Lets use it to take dubs` `[sic]`

Below them, a **continue** affordance: the word `continue` with a small arrow
icon beside it.

### S2 — The star

Black. Same text style. Fades in:

1. `At planetc, we have a system.`
2. `You're the star.`
3. `What's your color?`

Below: **a row of five circles** — the user's avatar, and "a piece of core
gameplay". Each circle is a **relatively dark base colour**, with **brightly
coloured streaks going in and out of the circle** and **little pops of colour**.
Icon design itself is deferred (§6); this is the description of intent.

The user picks one. Then a **continue** button, as on the previous screen.

### S3 — Taking a dub

Different composition from S1/S2. The chosen icon **seamlessly floats** to the
**centre-aligned top third**. Very faint **stars fade into the background**.

Text below the icon, **right justified**, same fade-in style:

1. `To take a dub, swipe up twice`
2. *(does not appear until the first swipe up)* `You deserve it. j using this app counts` `[sic]`

On the **first swipe up**: a **diamond with a `W` on it** appears from the bottom
of the screen.

On the **second swipe up**: the diamond **flies around the left of the text and
into the icon**, producing a **small colourful animation in the colourway the user
chose**.

On impact, a **counter appears at the top right, starting at `1`**, with a
**shooting-star emoji** beside it, entering with a **size/bounce animation** so it
is noticed.

Immediately after, the **continue** button appears **mid-bottom right**.

### S4 — Plans

Same background as S3: stars, the icon ("the sun"), the counter.

Right-justified text: `To focus those dubs, make plans.`

Then a **`new plan` rectangular button**, **very light / baby blue**, fading into
the **bottom right**. (Rectangles are "always bubbled" per the design language
still to be built.)

### S5 — The plan sheet, taught by demonstration

Pressing `new plan` **expands fast** to cover most of the screen, leaving the
**top quarter** black. The edge of the blue region against black is a **very
minimal angled arc — like a horizon line**.

Text appears **above** the blue region, on the black: `want deadlines,
consistency, or improvement? Plans have *fields*.`

Immediately after, the blue region fills with **text fields**:

| Field | Behaviour |
|---|---|
| **Title** | text input |
| **Description** | text input |
| **Day and time** | menu |
| **repeat** | toggle; when checked, prompts a menu for **daily** or **weekly** |
| **streak?** | toggle; gains a **small, gradually increasing multiplier** on points from that planet, labelled `1.5x points` |
| **photo** | toggle; gate — cannot submit the dub without a photo taken **in-app** |
| **score** | gate — requires the user to **record a score** on each submission |

After **a brief second**, all fields **blur until illegible**, and the phrase
above changes to: `skip em for now. swipe up to confirm`.

As that appears, a big **`test`** word appears in the **middle-top of the blue
region**.

### S6 — The planet is born

On swipe up: the **flat blue region shrinks into a circle**, gets smaller, and
moves to appear as if **orbiting the sun**.

Right-justified text, middle of screen: `swipe up again`.

On that swipe: another **large `W` diamond** appears at the bottom, and the phrase
switches to `hold it and focus on the plan. now take the dub`.

**Press and hold** the diamond (a very short window counts as a hold). A **large
semicircular arc** appears above the dub, well below the sun, split into two
segments:

- **`me`** — with the user's sun/icon
- **`Test`** — with the light-blue planet

Swipe the thumb **up toward either** segment to select it; **on release** the dub
flies:

- to the **sun** → the same colourful burst
- to the **planet** → hits the planet with the **same burst**

Once the `Test` planet has received a dub, the **top-right counter increases by
1**.

### S7 — Close

The screen **blurs**. Text appears, **centre justified**: `good luck.`

### S8 — The app opens

The full UX comes into view, **including the bottom navigation bar**, which was
hidden throughout onboarding. All functionality is now available.

---

## Part 2 — Core loop

- **"Taking a dub" is the primary action**: **two swipe ups**. Infinitely
  repeatable, no limit and no cost.
- Taken dubs are **thrown at planets** (plans). "Throwing" is the name because
  that is how the swipe up feels when launching the dub toward the sun/icon.
- A planet created with **gates** (photo, score) inserts a step: after the second
  swipe the user must satisfy the gate, then **swipe a third time** to launch it
  and receive the points.
- **Every dub is recorded in the logs**, along with any information it carries.

## Part 3 — Economy

- **Every dub taken is worth 1 point**, whether it is thrown at the sun or at a
  planet.
- If a planet has **streak** enabled and dubs are submitted to that planet on
  **consecutive days**, the points earned carry a **1.5× multiplier**. The create
  flow labels this `1.5x points`.
- The multiplier is **per planet** ("towards this specific planet").

## Part 4 — Navigation: five tabs

Order, left to right:

1. **Calendar** — dubs that have a time/date appear at the proper date. Needs
   **month view** and **day view with hours**. The `new plan` button lives at the
   **bottom left** of this screen.
2. **Plans** — the user's planets as **2D cards**, listed **in order of recency**.
3. **System** *(centre)* — the sun, the galaxy, the two-swipe system: everything
   described in Part 1.
4. **Shop** — will eventually hold things to buy with points. For now: **total
   points**, and at the **bottom** of the tab, **the logs** — the history of every
   dub taken, including any information attached to it.
5. **Profile**.

---

## 4b — Design behaviours, second session (2026-11-25)

| # | Question | Answer |
|---|---|---|
| 14 | Where can a dub be taken | **The System tab only.** The other tabs are for reading. The loop is a place, not a global gesture. |
| 15 | How planets are arranged at rest | **Each planet has its own oval ring.** Ovals, not circles. Diameters differ but not by much; planets space out to fill the screen width. |
| 16 | A repeating planet over time | **It stays visually the same.** Nothing accumulates, nothing brightens. |
| 17 | Midnight | **Nothing visible happens.** The day flips silently; streaks are computed from dates. |
| 18 | How the rings sit | **In depth, front and behind.** Ovals at different angles, some passing in front of the sun, some behind — the system reads as three-dimensional. |
| 19 | Many planets | **Everything stays, shrinking.** No scrolling, no culling. The whole system is always on screen and scales down as it fills. |
| 20 | Planet names on the rings | **Name on touch only** — a floating label for the planet being touched or aimed at. |
| 21 | Tapping a planet | A **small, minimal card pops up** with the planet's basic info. |
| 22 | The throw arc with many planets | **Shows the nearest few and scrolls round** as the thumb moves. |

**What follows from 14, recorded because it is structural:** the app has a
centre of gravity. Adding a dub means going to the System tab. Everything else —
calendar, plans, shop, profile — is a view of what the System has recorded.

**What follows from 15, 18 and 19, recorded as the composition of the System
screen:** the sun sits in the upper third; elliptical orbits at differing angles
pass in front of and behind it; every planet is always on screen; the system
contracts as planets accumulate. Orbital position also carries meaning — a planet
in front of the sun reads differently from one behind it — so depth becomes a
design tool, not only a visual nicety.

**System tab as it now stands.** Sun in the upper third. Elliptical orbits in
depth, in front of and behind it, contracting as planets accrue. Every planet
always visible; no titles unless touched, and a minimal card on tap. Lifetime
points top right. The two-swipe loop lives here and nowhere else. Tab bar below,
hidden until onboarding ends.

## 5 — What the description establishes that was previously open

- **D-2 (navigation) is answered**: five tabs, named and ordered as above,
  with onboarding hiding the bar.
- **D-4 (gamification) is substantially answered**: points, per-planet streak
  multiplier, no other reward mechanic mentioned.
- The icon chosen in S2 is a **global colourway** as well as an avatar — it sets
  the colour of the burst animations.
- "Plan" and "planet" are **synonymous**; a plan appears as an orbiting circle.

## 6 — Explicitly deferred by the founder

Not to be asked about; will be described later.

- The **design of the five icons** and the planet/appearance system.
- **Where and how the logs appear** in detail ("I will describe where the logs
  appear and the nature of the logs later").
- The **feel numbers**: how short the "very short window" for a hold is.
- **Recurrence semantics** (D-18), to be explained screen by screen during
  development.
- The **Profile** tab.

## 7 — Copy as written, for a later copy pass

Recorded verbatim, not corrected:

- `Lets use it to take dubs` — no apostrophe.
- `You deserve it. j using this app counts` — the stray `j`.
- `skip em for now. swipe up to confirm` — lowercase, informal, intentional?
- `want deadlines, consistency, or improvement? Plans have *fields*.` — the
  asterisks are presumably emphasis, not literal.
- Mixed capitalisation across screens (`At planetc`, `good luck.`, `planetc`).

## 8 — Not specified (see the analysis in the reply, tracked as open)

Gesture grammar after the second swipe; target set when planets exist; whether
the `test` planet persists; the data type of `score`; which timestamp the
calendar uses; whether the top-right counter is lifetime or daily; whether plan
creation picks the planet's appearance; whether a broken streak loses anything.

*(Most of this section was answered the same day — see §9.)*

---

## 9 — Clarifications, 2026-11-25

Answered by the founder in structured questions after the first description.

| # | Question | Answer |
|---|---|---|
| 1 | How a thrown dub gets its target | **Two swipes throws it to the sun. Holding during the throw opens the `me`/planet arc instead.** The everyday loop is two gestures. |
| 2 | Which planets are valid targets | **Any planet, any time.** Throwing is free-form; it is not bound to the plan's scheduled day. |
| 3 | Calendar timestamp | **The moment the user swiped.** The calendar records what happened, not what was scheduled. |
| 4 | `score` field type | **A number, one per submission.** No unit. |
| 5 | Does the `test` planet persist | **Yes — until it is completed**, like any other planet. See the lifecycle below. |
| 6 | Top-right counter | **Lifetime points.** The same number the Shop shows. |
| 7 | Planet appearance | **The user picks the colour on creation.** Default is the blue. Not limited to the five sun/icon colourways. Minimalist in nature. |
| 8 | Does the calendar show plans | **Yes — plans as scheduled slots, plus the separate dubs that land at swipe time.** Two layers: intent and record. |

### The planet lifecycle — new mechanic, revised by answers 9–13

When a **non-repeating** planet is **completed** by its single dub:

1. it **goes grey**, then
2. **shrinks over 2 seconds** (`2 s` supersedes the 20 s first given — "2 seconds
   everywhere"), then
3. **disappears**,
4. then there is a **tiny flash**,
5. and **at that same moment** the counter at the top right **animates and
   increases**. That beat is what tells the user what happened — no copy, no
   explanation.

A planet with `repeat` enabled is never completed this way.

**Points land at impact**, everywhere. The flash-and-count beat is therefore not
when points are awarded for a one-off planet — it is when the *completion* is
announced, because on a one-off planet impact and completion are the same event.

| 9 | What completes a planet | **One dub.** Create it, throw once, it dies. A plan is a task, not a target. |
| 10 | The dying planet's card | The card **does not grey** and stays while the planet dies, then **the card leaves the screen when the planet is gone**. Its history survives only in the logs. |
| 11 | `streak?` on a one-off planet | **The toggle is greyed out and unavailable until `repeat` is on.** Streak does not force repeat on; it simply becomes offerable once repeat is enabled. |

| 12 | Death duration | **2 seconds everywhere** — shrinking, then gone, then a tiny flash. |
| 13 | When points land | **At impact**, always. The flash and counter beat is the *completion* announcement, not the award. |

**Consequences of answers 9–13**, recorded because they follow rather than being
chosen:

- A one-off planet has no progress bar and no `n / target`.
- Its `photo` and `score` gates apply to its single submission.
- A streak can only exist on a repeating planet — the only place D-25's 1.5×
  multiplier can apply.
- **Onboarding ends with zero planets.** The Test planet is completed by its one
  dub, dies on screen 2 seconds later, flashes, and the counter hands over the
  point. The user begins the app with the sun, 2 points, and an empty Plans tab.
