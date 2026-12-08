# Planetc — The Product

**Status: derived, then ratified rule by rule.** Written from `DESCRIPTION.md`,
which records the founder's words. Every rule this file states now has a decision
behind it; nothing is marked **(inferred)** any more (D-95 was the last). Where
this file states something the founder said, it is fact. Corrections go to
`DECISIONS.md`, and where the two disagree `DECISIONS.md` wins on a rule and this
file wins on structure.

This replaces the previous `PLAN.md`, which described a browser app with four
lenses; that product no longer exists. **As of 27 Nov 2026 the derived model is
closed** — 100 product decisions and one method decision (D-100, the design order),
no known semantic gap in the loop, the economy or the object set. What remains is the list in §8, which
is all design.

---

## 1. Vocabulary

| Word | Means | Note |
|---|---|---|
| **dub** | one win. The atom. 1 point. | A `W` diamond when it appears on screen. |
| **plan / planet** | synonymous. A user-made intention. Appears as an orbiting body and as a card. | |
| **sun / "me"** | **the user's own icon** — their colourway — at the centre of the System. A throw target. | **Never a literal sun** (D-119): no amber, no star, no sky. It is drawn in the colour they picked, and it is the colourway for every burst. |
| **throw** | sending a dub to a target | **Not "feed". The word "fed" is banned.** |
| **take a dub** | the gesture that produces one: two swipes, or three when the target still owes a payment and has a gate (D-95, D-96) | |
| **system** | the whole arrangement: sun, orbits, planets | The centre tab. |

## 2. Objects

**Dub** — created by the gesture in §3 (two swipes, or three when the target still owes a payment and has a gate — D-96). Worth 1 × the ladder at impact. Carries a **kept photo**
and/or a score when its target demands them (D-52: the photo gate cannot fail).
Every dub is written to the log. Nothing else about a dub has been specified.

**Planet** — Title, Description, a day and time, `repeat` (off / daily / weekly),
`streak` (unavailable until **daily** repeat is on; weekly has none — D-82), a `photo` gate, a `score` gate, and a
colour chosen at creation (default: the baby blue of the new-plan button). Shows
as an orbiting body and as a card in Plans.

There are **two classes**, and they are not the same object (D-45):

- **One-shot** — consumed by one dub: grey → shrink → flash → gone, card leaves.
- **Repeating** — never consumed. Being hit dims it until the next day (D-49), and
  a missed day costs nothing unless `streak` is on (D-51).

Every card carries a **small openable score-history button** (D-54) — a query over
the dubs that hit that planet, not a stored record.

**Sun** — the avatar chosen in onboarding, five colourways. Target for undirected
throws. Source of the burst colour.

**Day** — the local calendar date on the device, starting at **midnight**, with no
setting (D-50). Day-derived states are computed on read, never flipped by a timer.

**Points** — a score, never a currency. **A planet pays once per day** and every
later throw at it pays 0 (D-63, D-67); that one payment is `1 × multiplier` by the
ladder in §2b (D-77, D-81, D-85). **The sun pays 1 on every throw and never dims**
(D-73). Points land at impact (D-35). Lifetime total, shown in one place and read
in two.

**Log** — every dub, with whatever it carried: nothing, a **photo** (D-53), a
**score** (D-54), or both. It lives at the bottom of the **Shop** tab. The only
archive; planets leave no trace once they die. Rows are heterogeneous and name the
planet that was hit — except the sun's collapsed day row, which has no planet name
and expands to the individual throws (D-80, D-84). **Deleting a planet does not delete its dubs
(D-71)**, so a row must keep the planet's name as it was, not a live reference.

## 2c. The commitment — streak, goal, punishment

A repeating planet now carries three related fields, and they are the form of its promise (D-249):

| Field | What it is | When `streak` is on (the default) |
|---|---|---|
| **streak** | a toggle; the planet's promise is *unbroken* | **on**, and the two below are locked |
| **goal** | *n* × (days \| weeks \| month \| year) — how many times the person commits to taking the dub in that period | **7 per week** |
| **punishment** | what a missed turn costs: **all lost**, **day(s) missed lost**, or **custom** (a number of points) | **all lost** |

**The lock is a feature, not a restriction.** Choosing a streak is choosing a daily commitment, so the goal and
the punishment are not decisions to be made next to it — they are what a streak *is*. Turning streak off is
what makes them editable, and that is a bigger choice than the other two.

**The economy follows the goal.** Payment is per completion, up to the goal (§2b), which is what lets a
commitment be *twice* a day: the goal says how many completions pay, the charge says how much each pays, and
the streak says what missing one costs. A planet past its goal still takes dubs — they just do not pay — so
the system can never refuse a throw (D-70, INV-012).

## 2b. Rules

Every screen obeys these.

| Rule | Source |
|---|---|
| A day is the local calendar date, starting at midnight. No setting. | D-50 |
| **A planet pays per completion, up to its goal.** The planet's `repeat` goal is *n* per period (a day, a week, a month, a year — §2c). The first *n* throws in that period pay `1 × multiplier × charge`; every throw after the goal is met **pays nothing from the charge multiplier but is still recorded**. This replaces "pays once per day" (D-63, D-67), which was written before goals existed. | D-63, D-249, INV-016 |
| **Charge is 1–10** and is chosen when the planet is made. It represents importance/difficulty and multiplies the payout. | D-249 |
| **Streak locks the commitment.** With `streak` **on**, the goal is **7 per week** and the punishment is **all lost**, and neither is editable. With it **off**, both are the person's. | D-249, D-82 |
| Totals are sums of whole points and halves, so they end in `.0` or `.5`. Stored as half-points. | D-59, D-81 |
| A scheduled day/time **never restricts a throw**. It places the planet on the calendar and sorts Plans. | D-70 |
| A one-shot planet dies on its first throw. A repeating planet survives and dims for the rest of that day. | D-30, D-45, D-49 |
| Plans is ordered by **next due time**, soonest first; undated planets sit above all of them. | D-61, D-65 |
| A planet with `streak` on pays `1 × multiplier`, where the multiplier is a pure function of streak length: **1 → 1×**, **2–6 → 1.5×**, **7–29 → 2×**, **30+ → 3×**. | D-77, D-81, D-85 |
| A break sends the multiplier straight back to 1×. Weekly plans have no streak and pay a flat 1. | D-82, D-83 |
| **The sun pays 1 per throw, with no limit** — it is never spent and never dims. | D-73 |
| Twenty-five planets, maximum. At 25, `new plan` asks you to free one first — the only refusal in the app. | D-76, D-79 |
| The arc contains every planet; spent ones are dimmed. Throwing at a spent planet is allowed and pays 0. | D-86 |

## 3. The loop

The loop lives on **the System tab and nowhere else**. This is the app's centre of
gravity: taking a dub means going there.

**The gesture is fixed (D-95): `swipe · hold · aim · swipe · gate · swipe`.**
Every throw has exactly two up-swipes, or exactly three when the target **still owes a
payment and has a gate** (D-96). A dub stopped at a gate is **launched and in flight** —
the only moment a dub exists without having landed, and it lives in memory only
(D-97).

1. **Swipe up** — a `W` diamond rises from the bottom.
2. **Hold** — the target arc opens. The finger stays down; a hold is a state, not a
   throw.
3. **Aim** — the arc is a semicircle above the dub, well below the sun, showing
   **`me` and the nearest few planets** (a viewport, not a filter — all 25 are in it,
   and a spent one is dimmed, D-86). It **scrolls round** as the thumb moves and
   selects what is under it.
4. **Swipe up again** — the dub is **launched** at the selected planet. Aiming itself
   never moved it further than the hand; this swipe is what sends it out.
   - **If there is nothing to gate** — no gate on the planet, or no payment left in it
     today (D-96) — the dub flies the **whole way and lands right here**. Go to
     *On landing*.
   - **If there is a gate to satisfy** — it travels only **part of the way** and stops
     in the air (D-99), and step 5 follows.
   - **Without a hold**, this same swipe throws at the **sun** instead: burst in the
     user's colourway, +1 at impact, and go to *On landing*.
5. **The gate** — it appears where the dub stopped.
   The **camera is full-screen** (D-98); it cannot fail (D-52, D-56). Cancelling, or
   leaving the app, cancels the whole throw (D-66, D-97). **What happens after the
   shutter is open**: the score is not typed into a keypad — the model says it is
   determined when the dub is made — so the keypad this plan described is parked, and
   the score's origin is the largest open rule (D-198, D-238).
6. **Swipe a third time** — the dub flies **from where it stopped**, the remaining
   distance only (D-99), and lands: burst, **1 point at impact** (D-35).

### On landing

- **One-shot planet** — grey → shrink over **2 seconds** → gone → **tiny flash** →
  the counter animates and increases. The card leaves Plans (D-33, D-34).
- **Repeating planet, first hit of the day** — plays **the sun's own impact
  animation**, then turns **less saturated and slightly darker** until tomorrow.
  Nothing accumulates: no counter, no fill (D-49).
- **Repeating planet, already hit today** — the impact plays, the planet is already
  dim, and nothing is added.
- **The sun** — the burst, +1, no state change. It is never spent and never dims
  (D-73).
- **A missed day** on a repeating planet — nothing, unless `streak` is on, in which
  case the streak resets and the planet shows it, on touch (D-51, D-64). How it shows
  is undesigned.

## 4. The System tab

- **Sun** in the upper third of the screen.
- **Elliptical orbits**, each planet on its own, at differing angles, some passing
  **in front of the sun and some behind** — depth is part of the composition.
- **Everything stays.** No scrolling, no culling; the system scales down as planets
  accrue. There are never more than **25** of them (D-76), so the scaling has a
  known end.
- **No titles on the rings.** A planet is its colour and its position. A name
  appears only on touch or aim.
- **Tap a planet** → a small, minimal card carrying **title, description**, small
  **symbols** for its attributes (gates, repeat, streak), the **streak count** with
  its variable multiplier label (D-60, D-85), an **openable score-history button**
  (D-54), and the **dimmed day state** (D-58). That is six things on a card described
  as "small and minimal" — the obvious unresolved design problem in the app.
- **Lifetime points** top right, with a shooting-star glyph.
- **Tab bar** at the bottom — hidden for all of onboarding.

## 5. Surfaces

Five tabs, left to right (D-24).

**Calendar** — a month view and a day view with hours. It shows **scheduled plans
only**, never dubs as separate entries. A slot that received a dub is **marked**, and
the mark **states when the dub was actually thrown** — which may be a different day,
because the schedule never restricts a throw (D-70, D-75, D-78). The mark links to the
log. `new plan` sits bottom left. A dub thrown at an undated planet never appears here.

**Plans** — the live planets as 2D cards, ordered by **next due time**, soonest first;
**undated planets float above all of them** (D-61, D-65). Each card mirrors the planet:
dim when it has already paid today, with its streak count (D-58, D-60). A completed
one-shot planet's card leaves (D-33, D-55).

**System** — §4. The loop lives here and nowhere else.

**Shop** — total points at the top, the **log** at the bottom. **Nothing in between**
(D-68). The tab sells nothing and keeps the name (D-90).

**Profile** — **deferred** (D-89). Undesigned, and the only place a privacy-policy link,
credits or a version number could live — which makes it a shipping dependency.

## 6. Onboarding

Nine beats, recorded in full in `DESCRIPTION.md` §Part 1. In outline: launch
wordmark → the premise → choose a colourway → first dub (counter = 1) → "to focus
those dubs, make plans" → the plan sheet taught by demonstration → the planet is
born and orbits → a gated-looking throw at it → "good luck." → the app.

It ends with **zero planets and 2 points**: the `test` planet completes by its one
dub, dies on screen 2 seconds later, flashes, and the counter takes the point.

## 7. Symbol vocabulary — required, not yet designed

The planet card represents attributes with **small emoji or symbols used
consistently across the whole app**. This implies a small icon lexicon, at least:
photo gate, score gate, repeat daily, repeat weekly, streak, the score-history button,
and the multiplier label. Same glyph, same meaning, everywhere — card, arc, form, log,
calendar mark.

This is a design-system element and it does not exist yet.

## 8. Not yet designed

**Four kinds of thing live in this list, and they need four different artifacts.**
Read the number as a classification, not a ranking:

| Kind | What it needs | Artifact | Owner | Items |
|---|---|---|---|---|
| **Layout** | a box wireframe + its strings | artifact 2 + 3 | assistant, strings founder | 1–8, 13 |
| **State** | a row in the inventory and the matrix | artifact 1 + 4 | assistant | 10, 17 |
| **Value** | a token or a motion number | artifact 5 | assistant, colourways founder | 11, 12, 15 |
| **Rule** | a decision entry, because behaviour is undefined | `DECISIONS.md` | assistant or founder | 14, and half of 16 |
| **Deferred** | nothing until the build phase | — | founder | 9 |

Two items — **13 the sky** and **16 deleting a planet and a photo** — were absent
from the work packages in `PROCESS.md` §2d entirely; they are now in WP-3 and WP-7.
Everything except 11, 12 and 15 can be specified **without a render**, which means
this list is not blocked by the D-23/D-40 question in §2d.

Ordered by how much the rest depends on them. Semantics for the gates are now
settled (D-52, D-55–D-57, D-62, D-66); what is missing is layout.

1. **The camera gate** — full-screen, cannot fail, no layout yet; abandoning it
   cancels the throw (D-198). **The keypad is parked**, not designed: the score's
   origin is open, so there is no keypad to lay out (D-238).
2. **The planet card** — shape, size, dismissal. It now carries title, description,
   attribute symbols, a score-history button, day state and the streak count, which
   is a lot for a "small minimal card".
3. **The Plans cards** — the same contents, in list form, ordered by next due, with
   a dim treatment and a streak number.
4. **The calendar** — month and day/hours layouts; how a scheduled slot and a thrown
   dub coexist at the same hour.
5. **The create-plan form** — opens on today, the date is clearable, the repeat and
   streak toggles, the colour picker.
6. **The Shop** — the total at the top, the log at the bottom, nothing between
   (D-68). Layout and how log rows are grouped.
7. **The log row** — what one entry looks like with a photo, a score, both, or
   neither; where a photo is opened; how a deleted planet's rows read.
8. **The score-history button** — what opens, and what the list shows.
9. **Profile** — deferred by decision (D-89). Also the only place a privacy-policy
   link, credits and a version number could live, which makes it a shipping
   dependency rather than a nice-to-have.
10. **The first-launch state** — zero planets, 2 points; what the System shows then.
    The launch itself is a quick fade and nothing more (D-93).
11. **Typographic scale, colour values, spacing, radii** — none exist. One typeface
    (D-37), near-black base (D-38).
12. **The five colourways** — drawn later, per the founder.
13. **The sky** — stars, density, whether they move; and what "the galaxy" is.
14. **Tapping the sun** — undescribed.
15. **The hold window** — how short "very short" is.
16. **Deleting a planet and deleting a photo** — the gesture, the confirmation, the
    copy. Both paths now must exist (D-71, D-52).
17. **The empty states** of every surface above.

## 8b. Scope: one composition, one orientation

**Decided 8 Dec (Q-42, D-247).** The app is **portrait only**, and the composition is pinned to a
**402 × 874 pt canvas** — iPhone 17, the render device. Both halves are scope, not implementation:

- **Portrait**: the arc's radius, the orbit field and the pinned baselines have no landscape form, and
  the landscape safe-area insets differ (20 / 20 / 62 / 62 against 62 / 34 / 0 / 0). Rotation is locked
  rather than supported badly.
- **One canvas**: iPhone Air (420 × 912, a 68 pt top inset) and 17 Pro Max (440 × 956) are **not
  supported in v1**. They are not "other sizes" of this composition; they are different compositions,
  and serving them is a second design, not a resize.

This is recorded because it was previously implied by a JSON file and by nothing else.

## 9. What is fixed

Platform (D-7, D-20, D-21, D-8) · iCloud, no accounts (D-10) · exclusions (D-11…D-17,
minimum in D-48) · five tabs (D-24) · one counter, lifetime (D-28) · the planet
lifecycle (D-26, D-30, D-33, D-34, D-35) · free-form throwing and plans as slots
(D-27, D-70) · planet colour chosen at creation (D-29) · streak gated by repeat
(D-32) · a score, never spent (D-36) · one typeface (D-37) · near-black (D-38).

**The model, end to end:** two planet classes (D-45) · a day starts at midnight
(D-50) · one payout per planet per day, `1 × ladder`, halves stored as half-points
(D-59, D-63, D-67, D-81) · a miss costs nothing unless `streak` is on (D-51) · the card
mirrors the planet and carries the streak number (D-58, D-60) · a photo is kept and
read in the log (D-52, D-53) · a score belongs to the dub and opens from the card
(D-54) · both gates are ritual, never validation (D-52, D-56) · camera then score,
and abandoning either cancels (D-57, D-66) · planets are editable with history
frozen, and deletable with the log kept (D-71, D-72).

## 10. What is open, and whose it is

**The founder owns:** how a broken streak looks, what the Profile tab is, the five
icons as drawn objects, the colour values, the typeface, and every word on screen.

**The assistant owns:** the DST skipped-hour policy, the clock-tamper position,
the state of a plan whose time is set but whose date is cleared (D-69), what
happens behind the launch fade when sync resolution is slow or fails (D-94), the
keypad's `0` rule (D-62), the sun's reaction — burst or wobble (D-88), which
typeface candidates meet "one family with hierarchy", the spacing and radius scales, the symbol
lexicon, the arc's geometry, the orbit maths with many planets, and every motion
value except the 2-second death.
