# Process review — is this the right way to plan this app?

**Status: a proposal, 27 Nov 2026. Not canon.** Nothing here is a decision until the
founder says so and `DECISIONS.md` carries it. `PROCESS.md` §2d remains the live plan
until then.

**Why it exists.** The founder asked whether the project is being planned against best
practice — given that he owns every word of copy and every design judgement, that he is a
perfectionist, and that he expects the process to run smoothly. This file answers that.
It is a critique of method, not of product: not one product rule is questioned here.

**Method.** Three inputs: a read-only audit of this repo's own canon (contradictions and
arithmetic); a comparison against the method canon in `~/projects/playbook`; and two
rounds of external research — Apple's HIG, the DTCG token specification 2025.10,
WWDC26 session 227 on prototypes in Xcode, CI cost data, ADR practice, spike discipline,
Shape Up, Reinertsen on batches and queues, and the design critique/review literature.
Sources are cited inline, and vendor claims are marked as vendor claims.

---

## 1. Verdict

**The product work is excellent and the method is the weak part.** 103 decision entries,
contiguous, every object and rule of the loop decided — that is better than most funded
teams manage. But the steps that were *supposed* to turn those rules into screens would
not, as written, produce a single artifact the founder could judge, could not reach a
`done` status, and would decide the typeface and the colour after seven screens were
already drawn.

Concretely: this is a **waterfall that borrowed the build phase's definition of done.**
The definition is met only by a screen that builds, matches a baseline and uses token
values; D-23 forbids building; therefore no artifact in the phase can ever be `done`, so
every row stays `todo` forever and "60% done looks 60% done" — the stated point of the
status system — never happens.

Three further findings, in order of what they cost:

1. **The visual language is scheduled last.** Tokens are WP-8, after seven structure
   packages. The playbook calls this the single most expensive failure it has measured
   ("line width, bar height, glyph size and header edge all changed after six surfaces
   existed", `LESSONS.md:130`), and planetc's own `PROCESS.md:45` quotes the opposite
   order without noticing the contradiction at `PROCESS.md:101`.
2. **Founder input is front-loaded and blind.** 17 tier-A strings must be final *before*
   the box that holds them exists (`COPY.md:83`), while the founder is asked to write
   them from nothing (D-103). The most consequential sentence in the app — the cap
   refusal — has no scheduled moment at all.
3. **There is no mechanism.** Every count in the repo is hand-maintained and half of them
   are already wrong (see §2.6). In a documents-only repo this is trivially fixable and
   it is the cheapest trust purchase available.

**Recommendation: keep the canon, replace the method.** Six artifacts become seven (the
missing one is a legal *throwaway* class); the order changes so the visual language is
frozen on one rendered screen before the second surface exists; copy splits into labels
(before layout) and sentences (against a box); and the deadlock is resolved by **A then B
for exactly one screen** — a specimen that proves the tokens, then the System screen built
as real code and judged provisionally, with everything after it designed against those two
frozen things.

---

## 2. Six defects, with evidence

### 2.1 Nothing can be `done`

`AGENTS.md:133` makes a pass done only when it "builds, matches its baseline, uses only
token values". D-23 (`AGENTS.md:74`) forbids all three. `PROCESS.md:164` makes WP-11's
exit "every bar item is met", and bar item 7 requires *the entry that supersedes D-23* —
which only exists after the founder lifts D-23. The terminal check needs the answer it is
supposed to earn.

**Cost:** every artifact is permanently unfinished; a perfectionist reads that as "nothing
is right yet" and reopens finished work. This is the direct cause of the founder stalling
on the A/B/C question.

### 2.2 Tokens after the surfaces that consume them

`PROCESS.md:152-164` orders WP-3…WP-7 (System, gates, card, form, Shop) before WP-8
(typeface, colour, space, radius, motion). `PROCESS.md:101` justifies it: "a token chosen
before the layout exists gets re-chosen". The playbook and the token literature say the
opposite and give the reason: the re-pick is what you are trying to prevent, and it is
prevented by choosing tokens **against one rendered screen**, then freezing
(`METHOD.md:247`; `DESIGN.md:161`). Both statements are half-right, and the executable
version — *tokens are chosen with the reference screen, not before or after it* — appears
in neither file.

**Cost:** every one of the ~7 surfaces would be drawn twice; motion and colour decisions
would be made blind, in prose, by an assistant.

### 2.3 Copy is asked for before there is anything to read it in

`COPY.md:83` says a tier-A slot is filled **before** its wireframe, and D-102 makes each
one a forced choice of two with the cost stated. D-103 then removed the drafting: "the
founder writes the copy; the assistant maps slots and does not draft into them unless
asked" (`DECISIONS.md:2396`). Both read as live — the truth table has no copy row and
neither entry carries a `superseded by` marker — so the project currently has two
contradictory copy protocols and no way to tell which wins.

**Cost:** lowest for labels (a tab name is two words and its length is known), highest for
sentences (a refusal is judged in place, against a real box and a real button). Tiering by
letter hides that difference. Also: 17 strings authored blind is roughly three times the
load D-102's own estimate assumed.

### 2.4 The judgeable artifact arrives after the judgements

`PROCESS.md:206` names the deadlock honestly and offers three exits, but it was written
*after* 100 decisions and *without* the authority to pick one, so the plan starves the
decision it asks for. D-44 already says renders come only from Codemagic; nothing
converts that into a run budget, so "three passes per screen" (D-41) has no cost and no
calendar.

**Cost:** ~13.5 sessions of visual work with zero founder-verifiable output, then a
decision that must be made anyway.

### 2.5 Open questions live in three homes and none is tracked

`PROGRESS.md` "Open questions, by owner", `PLANNING.md` §8 gap register, and 10 `gap` rows
in `INVENTORY.md`. `INVENTORY.md`'s row shape has no owner and no decision-ID column, so
none of the ten can be traced to closure. Two already-closed questions were still billed
as open in the 27 Nov pass.

**Consequence:** the founder cannot answer "what is left and who owes it" without reading
four files.

### 2.6 The arithmetic has drifted, and the drift is the tell

| Claim | Source | Actual |
|---|---|---|
| 101 decisions | `README.md:8`, `PROGRESS.md:14` | 103 |
| eleven packages | `PROCESS.md:166` | 12 (WP-0…WP-11) |
| 12–13 sessions | `PROCESS.md:166` | 13.5–14.5 by its own column |
| 17 tier-A slots | `PROGRESS.md:99` | 14 rows / 17 strings |
| "nineteen founder answers" | `PROCESS.md:8` | 103 entries |
| `C-056` = one meaning | `COPY.md:74` | used for two different states (`INVENTORY.md:27`, `:157`) |
| "This supersedes `PLAN.md`" | `PROCESS.md:3` | contradicted by `README.md`'s precedence table and `PROCESS.md:237` |
| no throwaway tier exists | `PROCESS.md:82-90` | yet WP-2 introduces artifact "1b" the table never lists |

Every one is a one-line fix, and every one costs trust in the surrounding numbers.

---

## 3. What the outside evidence says

**Tokens are decided first, in a typed file — but only against a render.** The DTCG
specification reached a stable version 2025.10 (Final Community Group Report, 28 Oct
2025): JSON, `$value`/`$type`, groups, aliases, `$description`, `$deprecated`, and typed
values for colour, dimension, duration, cubic-bezier, shadow and typography. [1][2]
Practice guidance is unanimous that the primitive palette plus the semantic (alias) layer
are fixed before components, that skipping the alias layer is the commonest mistake, and
that a component must never hold a raw hex. [3] IBM Carbon is the production proof: token
JSON is the declared source of truth, everything else is generated, generated files are
never hand-edited, and conformance is tested. [4]

**Apple's own current recommendation is design-in-code, with prototypes treated as real.**
WWDC26 session 227 ("Create UI prototypes using agents in Xcode") is explicit: the
differentiator is intentional design, prototype in real native code so the prototype is
not throwaway, ask for *many named SwiftUI previews* per variation, populate with
realistic sample content, and deliberately preview the edge cases — empty state, longest
text, unbounded lists. Its warning is equally specific: a vague up-front description
produces arbitrary layout, invented features and anchoring on a structure you did not
want. [5] (Vendor session; treat as Apple's position, not independent evidence.) Xcode
previews make this loop local-shaped: `#Preview` macros with traits, `@Previewable`,
`PreviewModifier` for expensive shared context, development assets kept out of the build.
[6]

**Specification-first waterfalls fail specifically at visual design.** Royce's 1970 paper
— the origin of the diagram — calls the straightforward implementation "risky and invites
failure", expects up to a 100% overrun, and prescribes *do it twice* with a pilot model
precisely so that judgement-heavy questions can be studied with precision. [7] The
discovery literature reaches the same conclusion from the product side: the prototype
becomes the spec for delivery, and validation happens in discovery rather than after
release ("fake it before you make it"). [8] Shape Up adds the discipline that makes this
survivable: an *appetite* — a fixed time box with variable scope — and a circuit breaker,
so not finishing forces the problem to be reshaped instead of the schedule extended. [9]

**A throwaway artifact is a legal, named class everywhere else.** Extreme Programming's
spike: a small program to answer one question, expected to be thrown away, never copied
into production. [10][11] Shape Up's breadboards are explicitly "not a spec… the
boundaries and rules of a game". [12] The failure mode to guard is the opposite one:
the proof of concept that nobody ever decided to promote, which becomes architecture by
default — the fix being an explicit promotion gate, not a ban on experimenting. [13]

**Nothing is judged without an artifact, and the review must be framed.** The critique
literature separates *critique* (what would make this work better — while it can still
change) from *review* (what decision do we take now — against stated criteria), requires
the objective and constraints to be stated before any comment, and requires the artifact
to show the relevant flow, states and content rather than one polished screen. [14][15]
Every comment ties to a stated goal, or it is taste.

**Batches and queues, for a solo owner.** Small batches shorten feedback and reduce risk;
controlling queue size beats controlling utilisation; the leading indicator is the queue,
not throughput. [16] Translated: the unit here is not "a screen" but "one render run
containing three to six screens", and the queue is the list of undecided elements.

**Decisions need immutability and a status lifecycle.** ADRs are short, numbered,
monotonic, never edited once accepted — reversal is a *superseding* record with a link,
and the status vocabulary is proposed/accepted/deprecated/superseded. [17][18] This
project has the append-only half and not the supersession half, which is exactly why
D-102 and D-103 both read as live.

**For a perfectionist specifically:** classify each decision as a door you can walk back
through or one you cannot. Reversible ones get decided fast and then committed to for a
stated period; irreversible ones get slowed. The dominant failure for a careful solo owner
is treating reversible choices as irreversible — the result is slowness, no experiments and
diminished invention — with the equal and opposite error of walking through a one-way door
casually. [19] The mechanism that stops a perfectionist stalling is not more rigour; it is
a *bounded* box with a stated deletion day.

---

## 4. What survives a rewrite — do not lose these

1. **The append-only decision log with a current-truth table.** It is why this project is
   auditable at all, and it made this review possible.
2. **The artifact-over-drawing rule and ASCII box wireframes.** Diffs, no tool, readable
   on Linux. Correct for this owner.
3. **D-40/D-43's channel**: renders plus a numbered values sheet plus a labelled grid,
   with feedback as `3 bigger · 6 lower`. Best-founded rule in the project (CHI 2026:
   76.1% direct revision vs 49.2% chance for picking A or B), and it serves a non-drawing
   founder exactly.
4. **Forced binary choices with the cost of each stated** — as the *assistant's* input
   format, reconciled with D-103 rather than deleted.
5. **The inventory as coverage map**, including the ugly states: no iCloud, camera denied,
   at the cap, reinstall over restored data.
6. **The 13 invariants** — the class of bug a screenshot cannot see.
7. **The §5 defect-class gate table** (`PROCESS.md:281`) — build-phase asset, untouched by
   any of this.
8. **D-100's surface order**: System first. The order is right; only the sequencing around
   it is wrong.

---

## 5. The proposal — process v2

### 5.1 Artifact set: six become seven

| # | Artifact | What it is | `done` means (this phase) |
|---|---|---|---|
| 0 | **Element ledger** (new, `USER-FACING.md`) | every visible element, once: text, glyph, line, control, surface — each marked **L** locked · **P** proposed · **O** open · **X** out | every element on the screen is listed and marked |
| 1 | Screen & state inventory (`INVENTORY.md`) | surface × state | row has wireframe, strings, and an owner for any gap |
| 1b | Flows | activity level, every abandon edge | every path drawn, no dangling arrow |
| 2 | Box wireframe | ASCII + numbered values sheet | every element numbered, every value a number, ledger row exists for each |
| 3 | Content inventory (`COPY.md`) | every string with screen and state | every slot `chosen`, no two strings share a meaning |
| 4 | State matrix | surface × state × content extremes | longest title, 0 and 25 planets, empty/denied/capped all rowed |
| 5 | Token table (DTCG-shaped) | type, colour, space, radius, motion | every value typed, no raw value inside a component |
| 6 | **Spike** (new) | a throwaway thing built to answer one question | the question is answered, the artifact is deleted on a stated day, one note survives |

**Definition of done, stated once for the whole phase:** an artifact is done when it can
be *read* and checked against the list above — not when it builds. Building is a later
phase and has its own bar (`PROCESS.md` §5).

### 5.2 Order

| Phase | What | Sessions | Founder load |
|---|---|---|---|
| **D0** | Mechanism and canon repair: element ledger opened, one questions register, `check.sh`/`status.sh`, the six count defects and both canon contradictions fixed, chrome pack as numbers | 1 | none — review the diff only |
| **D1** | **Spike S-1** — one throwaway specimen: type at three sizes, colour chips in dark, the spacing and radius cards, the dim token three ways. One Codemagic run. Deleted at the end of D2 | 0.5 | one batch of picks, ~20 min |
| **D2** | **Tokens**: table frozen from S-1's picks, plus chrome-pack values (bar height, top air, header, sheet radius and padding, divider inset, control heights) | 1 | ~20 min |
| **D3** | **The reference screen**: System at N=0, 1, 6, 12, 25; the arc as a formula; the stall point as a number; the sky's density. Box wireframe → built → 3 passes, judged as *provisional* | 2 | 3 short passes, ~15 min each |
| **D4** | Gate panels against D3's stall position; the transition between them | 1 | pick two wordings |
| **D5** | Card + Plans (the six-things problem), form + Calendar | 2 | one pass each |
| **D6** | Shop, log rows, score history, the two deletions, empty states | 1.5 | one pass |
| **D7** | Matrix + third-pass audit; copy sweep; readiness review | 1.5 | the copy sweep |

**Total ≈ 10 sessions, down from 13.5**, and the first founder judgement lands on day
two instead of week three.

Two changes matter more than the count:

- **The chrome pack and the tokens are frozen before the second screen** (the playbook's
  reference-screen gate). After D3, no later package may introduce a new chrome value —
  it may only copy one. That single rule is what makes D-100's order pay.
- **The element ledger is what makes progress visible.** 83 states cannot tell a
  perfectionist whether he is 60% done; 120 elements marked L/P/O/X can, at a glance.

### 5.3 Copy: split by length-determinacy, not by letter

| Class | Examples | When | Who |
|---|---|---|---|
| **Fixed-length labels** | tab names, gate verbs, save/cancel, calendar headers | before the box — the length is the layout constraint | founder, from two drafted options with cost stated |
| **Sentences judged in place** | cap refusal, delete confirmation, broken streak, empty states | with the box on screen, at the pass where the box exists | founder |

This keeps D-102's insight (a card that fits a 4-word title does not fit a 14-word
refusal) and removes its error (authoring the refusal blind). D-103 stands: the founder's
words are the decision. **What needs the founder's yes is narrower than D-103 as written:**
the assistant may *draft two options* for a string, never choose one. That is the channel
with the strongest evidence in the project (see §4.3), and it is what makes 17 strings cost
four short sittings instead of an unbounded authoring task.

### 5.4 Runs are the currency

Codemagic's free tier is 500 M2 minutes per month, then $0.095/min on M2. [20] A simulator
build plus screenshot is minutes, not hours, so **one run per batch of three to six
screens** is affordable and should be the only unit anyone quotes. Convert accordingly:
D1 = 1 run, D3 = 3 runs (one wireframe-proof, two passes), D4–D6 = 4 runs, total ≈ 8 runs.

### 5.5 One questions register

`QUESTIONS.md`: every open item, one row — ID, question, owner, the phase it must be
answered by, status (`open` · `answered` · `deferred`), and **the assistant's
recommendation**. `PROGRESS.md`, `PLANNING.md` §8 and the gap rows all point at it instead
of holding their own copy. This is the cheapest fix in the list and it kills the "three
homes for open" defect outright.

### 5.6 Mechanism: two scripts, both markdown-only

- `scripts/check.sh` — decision IDs contiguous; every superseded entry carries
  `superseded by D-nnn`; every topic in the truth table resolves to a live entry; counts
  recomputed from source files; no duplicate copy-slot IDs in `INVENTORY.md`; no "first
  pass" as a status; every `gap` row has an owner.
- `scripts/status.sh` — prints the handoff: current phase, element counts by L/P/O/X,
  inventory rows by status, copy slots by status, open questions by owner, next unit.

They run on every commit. In a docs repo they need no toolchain, and they would have
caught every defect in §2.6 and both canon contradictions in one pass.

---

## 6. The deadlock, resolved: A, then B for exactly one screen

The three exits in `PROCESS.md:206` are a false menu, because A and B are not exclusive —
they answer different questions on different scopes.

- **A answers "what are the values?"** — and values are only judgeable on a render, so a
  throwaway specimen is the correct instrument. It is not an exception to D-23; D-23's
  purpose is that no artifact argues for itself, and a specimen deleted on a stated day
  cannot argue. XP has named this class for 25 years (§3), and the playbook's Spike tier is
  the same thing.
- **B-for-one-screen answers "does this feel right?"** — and no specimen can answer it,
  because the question is about the System composition, its motion and its stall point
  (D-99). This is the one screen where the prototype *should* be real code, exactly as
  Apple now recommends, and it is where "design in code" stops costing twice.

So: **D-23 is narrowed, not lifted.** Replaced by:

> No product surface exists before its box wireframe, its element ledger rows and its
> strings. A single reference screen — the System — may be built as real code to be judged
> provisionally, capped at three passes (D-41), and may not be pointed at as settled until
> the founder says so. Everything else is specified before it is built. Throwaway spikes
> are permitted when they answer one question, are time-boxed to one render run, and carry
> a deletion date.

That wording is a candidate D-104. It keeps the two lessons that already cost this
project (D-22, D-23) and removes the part that would have cost it fourteen sessions.

---

## 7. What this costs

| | v1 as written | v2 |
|---|---|---|
| Sessions to a judgeable artifact | ~4 (WP-3) | 2 (end of D3) |
| Sessions total | 13.5–14.5 | ~10 |
| Render runs | unstated | ~8 |
| Founder minutes, anticipated | ~6 sittings × 15 min, plus blind authoring of 17 strings | ~20 min (D1), ~20 min (D2), 3 × 15 min (D3), 4 short passes, one copy sweep |
| Screens drawn twice | ~7 | 1 |

---

## 8. What changes in canon if this is adopted

- `PROCESS.md` §2c — artifacts become seven; `done` defined per artifact (`§5.1`).
- `PROCESS.md` §2d — WP tables replaced by phases D0…D7 (`§5.2`); D-100's *surface* order
  is kept and only the surrounding sequence changes.
- `PROCESS.md` §2d readiness bar — item 7 rewritten so it is satisfiable (the bar is
  checked before the founder lifts anything, and the lift is a separate act).
- `PROCESS.md:3` — the stale "supersedes `PLAN.md`" line deleted.
- `AGENTS.md:133` — the pass-is-done rule re-scoped to the build phase.
- `COPY.md:79-95` — copy protocol restated per `§5.3`; `C-056` split into two slots.
- `INVENTORY.md` — row gains `Owner` and `Decision` columns; gaps point at `QUESTIONS.md`.
- `DECISIONS.md` — D-102 marked `superseded by` the copy entry; the truth table gains a
  copy row and a method row. All counts corrected.
- New: `USER-FACING.md`, `QUESTIONS.md`, `scripts/check.sh`, `scripts/status.sh`.
- `PROGRESS.md`, `README.md`, `SESSIONS.md` — one row each, same commit.

**Proposed entries (to be appended only on approval, one rule each):** D-104 the narrowed
D-23 (§6) · D-105 the seven-artifact set and the phase definition of done · D-106 the
phase order D0…D7 with the reference-screen gate · D-107 copy splits by length-determinacy
and the assistant may draft two options, never choose · D-108 one questions register, and
the two scripts enforce the canon counts.

---

## 9. What this does not do

- It does not reopen a single product rule. D-100's surface order, D-45…D-99, the economy,
  the loop, the gesture: untouched.
- It does not ask the founder to design, describe a layout or learn vocabulary.
- It does not restore the deleted web scaffold or any of `TECH-DECISIONS.md`.
- It does not force a decision on the four named rule debts (D-62, D-88, D-69, D-94); it
  only gives each one an owner row so they cannot decay.
- It does not claim the external evidence settles taste. It settles *sequencing*, and that
  is all it is used for here.
