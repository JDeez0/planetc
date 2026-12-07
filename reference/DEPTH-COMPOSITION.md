# Depth and composition — making a flat frame read as deep

From Rauno Freiberg's *Designing Depth*. The premise: distilling a
three-dimensional world into a two-dimensional frame is the core problem, and the
solution is **layering** — objects at different distances, doing narrative work,
not decoration.

## 1. Dirty the frame

In filmmaking, the pristine head-on shot is the weakest shot. Foreground
obstructions (props, an unconventional frame) imply the subject is **being
observed from behind something** — which produces unease and information the
clean shot cannot carry. Shooting through windows, out-of-focus foreground
objects, or a centred subject with environmental context all do the same job.

In software: a browser frame sitting flat on a page with no depth reads as "a
sloppy afterthought". Two cheap corrections:

1. **Blur the inner background** to visually push it down the Z axis.
2. **Fade out the container's bottom edge** so the boundary reads as infinite
   rather than clearly terminated.

Then layer: additional offset frames, out-of-focus objects — *using the primary
subjects*, not gimmicks, so the layering communicates something true (e.g. an
abundance of preview deployments).

## 2. Blur is depth of field, and it is also a statement about interactivity

Dimming the backdrop when an overlay launches simulates the depth of field the
eye expects. A context menu over an undimmed Home Screen would feel awkward —
and would also wrongly imply the backdrop is interactive when only the menu is,
and tapping the backdrop closes it. **Dimming is a claim about what is live.**

## 3. Choreography — when something happens, in what order

Choreography is deliberately orchestrating sequence. The analogy is mixing
instruments: layering time and artificial delays in a way that stays true to
nature — you rarely see every leaf of a tree move in concert.

The worked example is the iOS Home Screen swipe-down into Search, in four states:

1. The first row of apps and the Siri suggestions occupy the same space, so the
   Home Screen layer must blur **before** the suggestions surface cleanly — the
   reveal is intentionally delayed.
2. The Search entry point becomes an input, and the keyboard is **subtly
   revealed without fully expanding**, so it does not compete with the
   suggestions.
3. Feedback appears **near the top**, where the gesture originates.
4. Final state and keyboard expansion land in coordination with the finger
   releasing.

Now launch the same overlay by tapping the footer Search button and the
choreography **reverses**: the input transforms immediately, the suggestions
follow a beat later. The order tells the user *"I understood where you came
from"*.

## 4. Staggering

Schools of fish and flocks of birds look mesmerising because movement and timing
differ very slightly while looking identical. Nature does not move in synchrony.

- OpenAI staggers fade-in of loaded grid content. The page does not feel slower;
  it feels deeper, and the user is not left wondering whether the page scrolled
  or how many items changed.
- The iPhone unlock staggers the translation of Home Screen apps, turning a
  primitive swipe into something three-dimensional.
- iOS Control Centre rubber-bands each row with a slightly different spring
  configuration.
- Text staggered per word or line makes a hover feel alive.

Caveat that follows from `MOTION-CRAFT.md` §5: staggering is novelty. It belongs
on rare, high-emotion moments — not on every list that loads.

## 5. Motion as an affordance claim

iPadOS treats the Dock deliberately. Swiping right on the Home Screen raises a
full-screen overlay; the Dock is **not** blurred with the Home Screen, and slides
off-screen while keeping its opacity. That says: *still interactive, swipe to
bring me back*. In Control Centre — also a full-screen overlay — the Dock **is**
blurred along with everything else, and the Home Bar is surfaced above it to say
*dismissable*.

Same visual language, opposite claims, chosen per context. That is the level the
bar sits at.

## 6. The hierarchy this implies

1. **Content** — primary.
2. **Controls** — the functional layer above it, and the only place glass,
   translucency, blur and tint belong.
3. **Overlay fills and vibrancy** — tertiary, and they must make a truthful
   claim about what is interactive.

Which is the same conclusion Apple reached from the platform side
(`LIQUID-GLASS.md` §2). Two independent sources, one rule: **the effect layer
floats; the content layer is honest.**

## Passes

- **2026-12-06** — created from `rauno.me/craft/depth`. Observations of shipped
  iOS/iPadOS/macOS behaviour are the author's; they are not Apple documentation.
