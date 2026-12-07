# Practice — the process behind the output

Not the project's `PROCESS.md`. This is how the people whose interfaces are
admired actually work: what they do in what order, and what they cut.

## 1. The shift: prototype in code, not in frames

The designers making the best-looking apps in 2026 are overwhelmingly **design
engineers** — people who build the thing to judge the thing. The reason is
mechanical: the qualities that read as premium (spring behaviour, press states,
interruption, layout continuity, focus) cannot be specified in a static frame.
A Figma file can describe them; only running code reveals them.

Evidence of the shift, all from 2026:

- **Rauno Freiberg** is staff design engineer at Vercel and ships `cmdk`. His
  teaching product, Devouring Details, is **23 chapters with 23 downloadable
  React components** — the component is the deliverable, the chapter is the
  annotation. $249, one-off.
- **Josh Puckett** built Wealthfront and Dropbox design, then Interface Craft:
  40+ articles, walkthroughs, interactive videos and skill files, on a custom
  platform, closed for rebuild and reopening **January 2027**. He describes his
  own origin as "trying to build an idea and realising it sucks in practice,
  iterating, and sometimes arriving by accident at a place where it feels really
  good".
- **Emil Kowalski** ships the same knowledge as **open-source agent skills** —
  20 of them, 4.5M installs, 63k GitHub stars, updated 2026-12-01.

The lesson for a small team is not "hire a design engineer". It is: **judge in
the render, not on the board.** planetc already learned this the hard way —
`DECISIONS.md` D-191/193/194 record three defects the sheet could not see that
pixels caught inside one session.

## 2. The pass order the best teams run

Emil Kowalski's skills are grouped in the order a designer actually reaches for
them. That order is a method:

**Before building** — Animation Vocabulary · Pick a UI Library · Prototyping.

**Building** — Design Engineering (the core) · Animate · Choreograph · Apple
Design · Gestures · Mobile Native.

**Refining and reviewing** — Animation Performance · Break UI · Fix Layout Shift
· Review Animations.

**Looking at the whole app** — Find Opportunities · Improve Animations ·
**Remove Animations**.

**Compounding** — Learn Taste: turns each correction into a rule the next pass
follows.

Bundled as workflows:

| Workflow | Steps |
|---|---|
| Build something new | prototype → animate → break-ui → review-animations → learn-taste |
| Fix an existing app | **remove-animations** → improve-animations → find-animation-opportunities → animate → animation-performance |
| Build for mobile | pick-ui-library → gestures → mobile-native → animation-performance |
| Polish your product | break-ui → fix-layout-shift → mobile-native → review-animations → design-eng |

Two things stand out. **Fixing an app starts by deleting animations**, not
adding them. And **Break UI** is a first-class step: deliberately feed the
interface the worst data you can — long names, empty states, huge numbers — and
watch what breaks. Both are review instruments, not production steps.

## 3. The named failure modes

The prompts the skills answer are a diagnostic list. Read as a checklist:

- Uniform fade-in on every landing-page section — motion applied by reflex.
- A button that has no press state, so taps feel unacknowledged.
- A sheet that "feels dead when released".
- A drawer that jumps when released halfway.
- A collapsing header that stutters on one platform only.
- Grey button flashes on iPhone, page zoom on focusing an input, a blog post
  that jumps on refresh, list reordering that jitters when deleting.
- A bottom bar sitting under the home indicator.
- A bottom sheet that cannot be dragged to dismiss.
- Landing on the wrong tab while the page loads.

Notice how few are about beauty. Almost all are **continuity and acknowledgement**
problems. That is what "feels premium" actually decomposes into.

## 4. Vocabulary before execution

Both Freiberg and Kowalski start with naming. Animation Vocabulary exists
because you cannot specify what you cannot name, and the same effect ("the button
shrinks on click") gets implemented four different ways until it has a name. The
`Learn Taste` skill formalises the loop: a correction becomes a rule, the rule is
applied next pass, so taste compounds instead of resetting.

## 5. What this material cost, and what it is worth

The three sources above are the most detailed public craft writing of late 2025
and 2026. They are also all one lineage — Freiberg and Kowalski endorse Puckett,
Puckett endorses them — and they are heavily Apple-flavoured. There is far less
accessible public writing from large studios (Airbnb, Linear, Instrument, Fantasy,
Metalab, ustwo, Work & Co) about how *they* work, and almost none about Android
or Material 3 Expressive in the material collected so far.

Treat this directory as one strong school of thought, not a survey of the field.

## Passes

- **2026-12-06** — created from `emilkowal.ski/skill`, `devouringdetails.com` and
  `interfacecraft.dev`.
