# Planetc — Decisions

Append-only. New entries supersede; corrections are appended, not rewritten.
Read the current-truth guide before implementing an early entry.

One rule per entry. A decision bundling several changes cannot be superseded
cleanly. Micro visual and copy changes go in one daily design pass, as one row.

**Date correction, 2026-12-06.** D-121…D-126 and the four session rows were first written
dated 2026-11-29. The work happened on **6 Dec**, eight days after the previous session, as the
commit dates show. The dates are corrected in place and no decision's content changed. References
to **28 Nov** are untouched: that is the day pass 3 was rendered and the graphics survey was
requested, not the day anything here was decided.

**Process correction, 2026-12-07.** The assistant has been designing from inference rather than from the
founder's own account — building on a **score keypad** in which the user types a dub's value from 1 to 999
after the camera. The founder's correction, in his words: *"the dub score will not be chosen after completion
but will be determined somehow in dub creation."* So that screen is **out of the picture** and the scoring
model is **open, not decided**. Consequences, applied the same day:

- `QUESTIONS.md` **Q-08** (the `0` key), **Q-14** (after the shutter) and **Q-16** (backspace at one digit) are
  reopened: each was answered by D-198 about a keypad the founder has not designed.
- `USER-FACING.md`'s **KG-01…KG-12** block is **parked**. Elements and states are recorded; none is designed.
- `COPY.md`'s **C-042** `Score?` and **C-043** `take` are **parked** with it. **C-041**, **C-055** and **C-070**
  stand: they belong to the camera, which the founder has not withdrawn.
- **Q-15** (camera denied → one line and one button, D-198) stands: it needs no keypad.
- `EDGE-CASES.md`'s **EC-THROW-005** (empty submit impossible) is parked with the keypad it describes.
- **D-62** and **D-63** — the `0` key and the 1–999 range — are **not** reversed here. They describe a keypad
  whose existence the founder has put in doubt; they are read as **parked**, and re-read when he designs the
  score's origin.
- No gate screen is drawn, compiled or wired until the founder has designed it (his instruction: *"i dont
  really want you to design or compile the gate screens yet because i havent designed it myself yet"*).

The method point, recorded because it is the real failure: **the assistant points out gaps and makes
suggestions; the founder designs.** Where a screen has not been designed, an extrapolated screen is not a
draft — it is a wrong answer wearing the canon's clothes.

**Undo record, 2026-11-23.** D-2, D-3, D-4 and D-5 were written by the assistant
as settled. They are reverted to open questions at the founder's instruction. The
files they touch (`design/tokens.json`, `src/core/types.ts`, `src/core/day.ts`)
are drafts, not ratifications. Nothing may claim them as decided, and no screen
may be built on them.

## Index

1. 2026-11-23 — Bootstrap the project
2. 2026-11-23 — Navigation model *(open — founder)*
3. 2026-11-23 — Colour scheme and chrome numbers *(open — founder)*
4. 2026-11-23 — Gamification model *(open — founder)*
5. 2026-11-23 — Mutation model *(open — founder)*
6. 2026-11-23 — Local ledger, no backend *(founder direction only)*
7. 2026-11-25 — Platform order *(founder)*
8. 2026-11-25 — Device floor *(founder)*
9. 2026-11-25 — Time base *(founder)*
10. 2026-11-25 — Sync without accounts *(founder asked for simplest + most robust)*
11. 2026-11-25 — No monetisation *(founder)*
12. 2026-11-25 — No social features *(founder)*
13. 2026-11-25 — No notifications *(founder)*
14. 2026-11-25 — Own calendar view only *(founder)*
15. 2026-11-25 — No widget *(founder)*
16. 2026-11-25 — English only *(founder)*
17. 2026-11-25 — Accessibility out of scope for v1 *(founder)*
18. 2026-11-25 — Recurring and dated both supported *(founder)*
19. 2026-11-25 — First milestone is the process plan *(founder)*
20. 2026-11-25 — SwiftUI *(founder)*
21. 2026-11-25 — iOS 26 deployment floor *(founder)*
22. 2026-11-25 — Delete the web scaffold *(founder)*
23. 2026-11-25 — No build artifacts during planning *(founder)*
24. 2026-11-25 — Five tabs, named *(answered by the product description)*
25. 2026-11-25 — Economy: 1 point, 1.5× on streak planets *(founder)*
26. 2026-11-25 — Planet lifecycle: completion is a death *(founder)*
27. 2026-11-25 — Time and targeting *(founder)*
28. 2026-11-25 — Lifetime points, one counter *(founder)*
29. 2026-11-25 — Planet colour is chosen at creation *(founder)*
30. 2026-11-25 — One dub completes a planet *(founder)*
31. 2026-11-25 — The card survives the planet *(founder)*
32. 2026-11-25 — Streak is gated by repeat *(founder)*
33. 2026-11-25 — The card leaves with the planet *(supersedes D-31)*
34. 2026-11-25 — Death takes 2 seconds, then a flash *(supersedes D-26's 20 s)*
35. 2026-11-25 — Points land at impact *(founder)*
36. 2026-11-25 — A dub is a score, not a currency *(founder)*
37. 2026-11-25 — One typeface *(founder)*
38. 2026-11-25 — Near-black background *(founder)*
39. 2026-11-25 — Elicit specifics; never interpret *(founder)*
40. 2026-11-25 — Visual intent arrives as references + annotated screenshots
41. 2026-11-25 — Three passes per screen, then accept or escalate
42. 2026-11-25 — Founder judges; assistant produces
43. 2026-11-25 — Feedback is a values sheet + optional grid, never drawing *(supersedes D-40's annotation step)*
44. 2026-11-25 — Codemagic is the build environment
45. 2026-11-26 — A repeating planet is not consumed by a dub
46. 2026-11-26 — Mis-throw irreversibility is deferred
47. 2026-11-26 — Haptics and sound are in scope; work starts at device testing
48. 2026-11-26 — Accessibility minimum: respect Reduce Motion, cap text scaling
49. 2026-11-26 — A dub flashes a repeating planet, then dims it until tomorrow
50. 2026-11-26 — The day begins at midnight, with no setting
51. 2026-11-26 — A missed repeating planet: nothing, unless streak is on
52. 2026-11-26 — The camera gate accepts any photo and keeps it
53. 2026-11-26 — A kept photo is seen in the logs
54. 2026-11-26 — A score belongs to the dub; its history opens from the planet card
55. 2026-11-26 — A one-shot planet's score history dies with its card
56. 2026-11-26 — The score gate cannot fail
57. 2026-11-26 — Two gates run camera first, then score
58. 2026-11-26 — The Plans card mirrors the planet's day state
59. 2026-11-26 — Every dub at a streak planet pays 1.5, and totals show halves
60. 2026-11-26 — The streak count lives on the card; on the planet it only flashes
61. 2026-11-26 — Plans is ordered by next due time
62. 2026-11-26 — The score keypad takes 1–999 and cannot be submitted empty
63. 2026-11-26 — Only the first throw at a planet each day pays *(supersedes D-59's "every dub")*
64. 2026-11-26 — The streak number flashes on extension and on touch, never on a break
65. 2026-11-26 — Undated planets sort above every dated one
66. 2026-11-26 — Dismissing a gate cancels the whole throw
67. 2026-11-26 — A later throw at the same planet pays nothing
68. 2026-11-26 — The Shop holds points and logs, nothing else, in v1
69. 2026-11-26 — The new-plan form opens on today, and the date can be cleared
70. 2026-11-26 — A scheduled day never restricts a throw
71. 2026-11-26 — Deleting a planet keeps its dubs in the log
72. 2026-11-26 — Plans are editable; recorded history is frozen
73. 2026-11-26 — Every throw at the sun pays 1, with no daily limit
74. 2026-11-26 — A planet's kind is not asserted by the app
75. 2026-11-26 — The calendar shows plans, and marks the ones that were hit
76. 2026-11-26 — Twenty-five planets, maximum
77. 2026-11-26 — The streak multiplier steps up at milestones *(supersedes D-25's flat 1.5)*
78. 2026-11-26 — The calendar mark sits on the due day and states when it was hit
79. 2026-11-26 — At 25 planets, `new plan` asks you to free one first
80. 2026-11-26 — Sun throws are collapsed into one row per day
81. 2026-11-26 — The multiplier ladder is 1.5 → 2 at 7 → 3 at 30, and stops at 3
82. 2026-11-26 — Weekly plans have no streak at all *(narrows D-32)*
83. 2026-11-26 — A break drops the multiplier to 1×, not 1.5×
84. 2026-11-26 — A collapsed sun row expands into its individual throws
85. 2026-11-26 — The first day of any streak pays 1×
86. 2026-11-26 — The targeting arc shows every planet; spent ones are dimmed
87. 2026-11-26 — A cold launch plays a short assembly sequence
88. 2026-11-26 — Tapping the sun makes it react and opens nothing
89. 2026-11-26 — Profile is deferred
90. 2026-11-26 — The tab keeps the name Shop
91. 2026-11-26 — When every planet is spent, nothing happens
92. 2026-11-26 — Onboarding plays once per install
93. 2026-11-26 — No assembly sequence: everything fades in quickly *(supersedes D-87)*
94. 2026-11-26 — Onboarding never replays over restored data *(narrows D-92)*
95. 2026-11-26 — The second swipe is the shot; a gate stops the dub until a third
96. 2026-11-26 — A planet that pays nothing opens no gate
97. 2026-11-26 — Leaving the app mid-gate cancels the throw
98. 2026-11-26 — The two gates are not the same kind of panel (supersedes D-57's "two full-screen panels")
99. 2026-11-26 — The dub stops part-way on the second swipe and resumes from there
100. 2026-11-27 — Design structure runs in a fixed surface order, the System first
101. 2026-11-27 — Onboarding runs on the System composition, without chrome
102. 2026-11-27 — Copy is elicited inside each structure package, in three tiers *(superseded by D-107)*
103. 2026-11-27 — The founder writes the copy and takes the design decisions
104. 2026-11-27 — D-23 is narrowed: no surface before its wireframe, one built reference screen
105. 2026-11-27 — Seven artifacts, and each one's definition of done
106. 2026-11-27 — The order: language first, frozen on one rendered screen
107. 2026-11-27 — Copy splits by length-determinacy, and the founder writes every word *(supersedes D-102)*
108. 2026-11-27 — One questions register, and the canon checks itself
109. 2026-11-27 — The founder originates; the assistant compiles
110. 2026-11-27 — The standing prod: step-based narration, no fixed set
111. 2026-11-27 — The prod is contextual: the question is chosen, not recited
112. 2026-11-27 — The Xcode project is generated, never committed
113. 2026-11-27 — The render is Tier A: `ImageRenderer` in a hosted test, no snapshot library
114. 2026-11-27 — The render device is iPhone 17, pinned, at 402 × 874 × 3
115. 2026-11-27 — Tokens have one machine home; the Markdown is its human view
116. 2026-11-27 — Swift 6.2, main-actor by default, strict concurrency
117. 2026-11-28 — Two text sizes, and only two
118. 2026-11-28 — Text baselines sit on the 4 pt lines inside the 40 pt cell
119. 2026-11-28 — The sun is the user's icon, drawn in their colour
120. 2026-11-28 — The dub is a wide lozenge: 200 × 120 pt
121. 2026-12-06 — S2's statements hang left, on the one margin
122. 2026-12-06 — Pass 3 is judged: both crowdings stand
123. 2026-12-06 — No third-party graphics runtime: the drawing stays native
124. 2026-12-06 — The ledger is not compressed: thoroughness over throughput
125. 2026-12-06 — Rows count up from the foot: the grid's origin is the bottom left
126. 2026-12-06 — S0's wordmark is centred on the screen
127. 2026-12-06 — A position is one row in one manifest, in points, from the bottom left
128. 2026-12-06 — The words have one home: COPY.md, generated into the app
129. 2026-12-06 — The plan sheet's frame is a manifest element
130. 2026-12-06 — S1 and S2 drop one cell
131. 2026-12-06 — S2's third line and S3's arrangement are their own
132. 2026-12-06 — y = 0 is the bottom edge of the page; nothing moved
133. 2026-12-06 — `continue` is a capsule on the x = 9 line
134. 2026-12-06 — The lattice is anchored at the page's bottom edge; the composition moved with it
135. 2026-12-06 — S2's third line and its colourways rise another 20 pt
136. 2026-12-06 — The `continue` capsule: 44 pt, a 1 pt outline, a muted tint
137. 2026-12-06 — S3's sun rises another 20 pt
138. 2026-12-06 — S3b loses its second line; S3's three states share one sun
139. 2026-12-06 — S4 is one sentence and the sun; the sun is one row everywhere
140. 2026-12-06 — `continue` is one row again, on every screen that shows it
141. 2026-12-06 — The point count: a solid W badge, then the number in light gold
142. 2026-12-06 — The `continue` label is one point smaller than the copy
143. 2026-12-06 — The point badge is grey, drawn, and centred on the digit
144. 2026-12-06 — S4's sentence is centred, seven cells up
145. 2026-12-06 — Tokens are enumerated from the JSON, never hand-listed
146. 2026-12-06 — The toolchain is pinned, and a `Shape` is not main-actor
147. 2026-12-06 — An element's origin is the screen's origin, not its parent's
148. 2026-12-06 — A compile-only workflow answers the question `check.sh` cannot
149. 2026-12-06 — The plan sheet is seven placed rows, not a stack
150. 2026-12-06 — S5 is the founder's to design; D-149 is reverted
151. 2026-12-06 — `_word_` underlines; the sheet's curved edge moves to its base
152. 2026-12-06 — S3 says `any`, S4 says `a dub`, and S5 carries no words
153. 2026-12-06 — S3 reads `Take a dub. Swipe up twice`
154. 2026-12-06 — S3's full stop, and the sheet gets a colour of its own
155. 2026-12-06 — The sheet is shaded, less saturated, and rimmed with light
156. 2026-12-06 — The sheet's form: four groups, bottom up
157. 2026-12-06 — S2 reads `You're the star.`
158. 2026-12-06 — S1 says `spent`
159. 2026-12-06 — S5's form: centred, at the project's own size, on a wider rhythm
160. 2026-12-06 — The sheet draws a screen, not an apology
161. 2026-12-06 — The sheet's groups distribute to the block's edges
162. 2026-12-06 — S6: the sun in its own place, with the planet arriving around it
163. 2026-12-06 — S4 says `a W`, with the break kept
164. 2026-12-06 — The sheet's pairs take fixed columns at 2.5 and 7.5
165. 2026-12-06 — The score sits on the x = 9 line
166. 2026-12-06 — Sections are 100 pt, and the chips are the `continue` capsule
167. 2026-12-06 — Every section's content sits the same distance off its line
168. 2026-12-06 — Dividers on the 40 pt grid, content centred, one ink
169. 2026-12-06 — S6's planet orbits the sun
170. 2026-12-06 — A darker sheet ink, a 50 pt planet, capitalised words
171. 2026-12-06 — A darker ink again, a lighter Title, and a colour picker
172. 2026-12-06 — `*italic*` joins `_underline_`; S4 and S1 reworded
173. 2026-12-06 — S6's orbit widens
174. 2026-12-06 — The picker: ten swatches, a label, and a lift
175. 2026-12-06 — The picker is two rows of five, in equal cells
176. 2026-12-06 — Twelve swatches, more distinct hues, and a label at 20
177. 2026-12-06 — The form sits in a box on x 1–9, y 7–19
178. 2026-12-06 — The picker's spacing, worked out rather than guessed
179. 2026-12-06 — The picker's section is 100, and the label goes above
180. 2026-12-06 — Ten swatches, one gap, even on every side
181. 2026-12-06 — The bottom row is staggered half a pitch
182. 2026-12-06 — `Date` and `time`, on x = 3 and x = 7, divided
183. 2026-12-06 — An eleventh swatch, and the box's floor on y = 7
184. 2026-12-06 — The surface drops 20 while the form holds still
185. 2026-12-06 — Small swatches, unmoved; and S4 stops hedging
186. 2026-12-06 — The surface drops another 20, the form still holds
187. 2026-12-06 — Every field on the sheet asks
188. 2026-12-06 — The picker starts at the sheet's own blue, and it is selected
189. 2026-12-06 — The bottom row reverses, the palette mutes, the first swatch is the page
190. 2026-12-06 — Both rows step 4 toward y = 18.25, which they already centred on
191. 2026-12-06 — The render found two defects the sheet could not
192. 2026-12-06 — `samples/` is the default environment of this stage
193. 2026-12-06 — The render verifies itself: a third defect, and the instrument that finds it
194. 2026-12-06 — S5 verified: sixteen measurements green, two questions for the founder
195. 2026-12-06 — `reference/`: an archive of how the best-looking apps are made
196. 2026-12-06 — The glow spreads instead of outlining
197. 2026-12-06 — A swatch needs an edge, and the page's colour is painted rather than shown
198. 2026-12-07 — The gate's four rules: no zero, no look-first, one blocking state, an inert backspace
199. 2026-12-07 — The gate's words are drafted, on the founder's delegation
200. 2026-12-07 — S6's planet wears the System's own treatment, at S6's own size
201. 2026-12-07 — No S6b: the arc is S7, on a System, with the score on every System screen
202. 2026-12-07 — S6's orbit widens; the dub takes the bottom of S7, centred
203. 2026-12-07 — The panel is filled, the palette mutes again, S5b is typed in, and the planet is red
204. 2026-12-07 — The score is one element: the `W` badge and the number, everywhere
205. 2026-12-07 — The sheet takes the plan's colour, and S7 is S6 with the arc and the dub
206. 2026-12-07 — S7 lifts S6's whole system element by 120, from a token
207. 2026-12-07 — Every panel's SVG ids are its own, or the first sheet answers for all of them
208. 2026-12-07 — The arc is the two things it connects: three fifths sun, two fifths planet
209. 2026-12-07 — S7b: the arc from twice the radius, lit from inside the cup, and the dub turned
210. 2026-12-07 — The first swatch is the pale blue again, and the coloured sheet sits on its swatch
211. 2026-12-07 — The plan sheet is orange, the arc is one shape, and its red is pure light
212. 2026-12-07 — The dub is an abstracted arrowhead, still 200 × 120 and still stamped W
213. 2026-12-07 — One orange: the plan, its sheet, its arc and its planet are one colour
214. 2026-12-07 — The light has a direction: two shafts, one aimed at the dub and one at the planet
215. 2026-12-07 — The shafts settle: aimed at the dub, and a falloff instead of a ramp
216. 2026-12-07 — The inner wash eases into black, and its seam stays sharp
217. 2026-12-07 — S7c: the drop lands, the score reads 2, and the arc is plain blue
218. 2026-12-07 — S7c settles: a bigger drop on the planet's shoulder, and no arc at all
219. 2026-12-07 — The drop is a teardrop, turned; and the sun wears one too
220. 2026-12-07 — The arc is a thin band: hard outside, blending in; and S3b wears one
221. 2026-12-07 — The drops shorten, and the sun's is measured against the planet
222. 2026-12-07 — The first drop goes up: `drop.sunScale` 0.70 → 1.20
223. 2026-12-07 — The arc grows wider, and S7c's system settles back down
224. 2026-12-07 — The arc flattens: less curvature over the same 300 pt, not a bigger arc
225. 2026-12-07 — S3b's arc drops 80 pt into its own composition
226. 2026-12-07 — Flatter again: `arc.radius` 290 → 450
227. 2026-12-07 — One band, one thickness: S7 and S7b draw the same line
228. 2026-12-07 — The sheet becomes a tree: primaries down the page, variants to their right
229. 2026-12-07 — S7c's planet vanishes as a burst of concentric arcs
230. 2026-12-07 — The vanish is straight rays, not rings
231. 2026-12-07 — The vanish keeps its middle: rings inside the rays
232. 2026-12-07 — A variant is always to the right: rows never wrap
233. 2026-12-07 — The rays shorten from the inside, so their tips stay put
234. 2026-12-07 — Every row says what it is: screen, variant count, and role
235. 2026-12-07 — The score gets the vanish's language, quietly
236. 2026-12-07 — The row's label goes above its screens, on one line
237. 2026-12-07 — Every screen counts: the row's number includes its primary
238. 2026-12-07 — The audit: what the project keeps, and what it stops carrying
239. 2026-12-07 — The audit closes: all three product calls stay as they are
240. 2026-12-07 — The master sheet: one page that says where the work is
241. 2026-12-07 — The input vocabulary goes on disk before the controls are drawn
242. 2026-12-07 — The rest of the platform goes on disk too: elements and surfaces
243. 2026-12-07 — The remaining gaps close, and one of D-242's facts is withdrawn
244. 2026-12-07 — Four gaps close and three platform myths die
245. 2026-12-07 — The research becomes a build plan, and the check gets a beard
246. 2026-12-08 — The design half of the research is written, and two registers disagree with it
247. 2026-12-08 — Four rulings: what is behind the alert, whether the app speaks, one orientation, and the sentence
248. 2026-12-08 — The render is batched by change-set, and the machine was never the scarce thing
249. 2026-12-08 — The create-plan sheet: six sections, three gates, a commitment, and charge
250. 2026-12-08 — The founder decides every design value; the assistant compiles

## Current truth (read first)

| Topic | State |
|---|---|
| The loop and the gesture | D-95 — **decided**: swipe · hold · aim · swipe · gate · swipe |
| Navigation and surfaces | D-24 — **decided**: five tabs (supersedes D-2) |
| Colour, radius, chrome | **open** — D-3's draft values are void with D-20/D-22; near-black (D-38) and one typeface (D-37) stand; values are WP-8 |
| Gamification | D-25 → D-63, D-67, D-77, D-81, D-85 — **decided** (supersedes D-4) |
| Mutation model | D-26, D-30, D-34 — **decided**: no undo, mis-throw deferred (D-46) (supersedes D-5) |
| Persistence | D-10 — **decided**: iCloud private DB; D-6's `localStorage` key is void with D-20/D-22 |
| Platform order | D-7 — **decided**: iPhone v1 |
| Device floor | D-8 — **decided**: iPhone 15 |
| Time base | D-9 — **decided**: local device date |
| Sync | D-10 — **decided**: iCloud, no accounts |
| Exclusions | D-11…D-17 — **decided** |
| Recurrence + dated | D-18 — **decided in principle**, unspecified |
| Stack | D-20 — **decided**: SwiftUI |
| Deployment floor | D-21 — **decided**: iOS 26 |
| Scaffold | D-22 — **deleted** |
| Artifacts during planning | D-104 — **decided**: no surface before its wireframe; one built reference screen (the System); throwaway spikes allowed and deleted (narrows D-23) |
| Artifact set and `done` | D-105 — **decided**: seven artifacts, each checked by reading |
| Craft archive | D-195 — **decided**: `reference/` may inform a session on a named element; never adds scope |
| Design order | D-106 → D-109 → D-110 — **decided**: language chosen, not elicited; narration before structure; S1 is the loop narration, the atmosphere and one render |
| Authorship | D-109 — **decided**: the founder originates objects, sequence, wording and feel; the assistant compiles, and picks instrument values provisionally |
| How the founder communicates | D-110, D-111 — **decided**: step-based narration, prodded contextually before any board or wireframe; no fixed set of "stories" |
| Open questions | D-108 — **decided**: one register, and the counts are scripted |
| Economy | D-63, D-67, D-77, D-81, D-85 — **decided**: one payout per planet per day; the 1×/1.5×/2×/3× ladder; the sun pays every throw |
| Planet lifecycle | D-34 — **decided**: grey → shrink over **2 s** → flash → gone (supersedes the 20 s in D-26) |
| Time & targeting | D-27 — **decided**: free-form throws, swipe-time calendar, plans as slots |
| Counter | D-28 — **decided**: lifetime points |
| Planet colour | D-29 — **decided**: user picks, default blue |
| Completion | D-30 — **decided**: one dub, **one-shot planets only** (see D-45) |
| After death | D-31 — **decided**: card stays, planet greys |
| Streak availability | D-82 — **decided**: only with **daily** repeat; weekly has none (narrows D-32) |
| Card on completion | D-33 — **decided**: the card leaves; logs keep history |
| Death duration | D-34 — **decided**: 2 s, then a flash, then the count |
| Points timing | D-35 — **decided**: at impact, always |
| Points meaning | D-36 — **decided**: a score; never spent |
| Typography | D-37 — **decided**: one typeface, logo included |
| Background | D-38 — **decided**: near-black, not #000 |
| Agent behaviour | D-39 — **decided**: specifics only |
| Visual handoff | D-40 — **decided**: references + annotated screenshots |
| Iteration cap | D-41 — **decided**: 3 passes, then escalate |
| Roles | D-42 — **decided**: founder judges, assistant produces |
| Feedback format | D-43 — **decided**: numbered values sheet + grid; no drawing |
| Build env | D-44 — **decided**: Codemagic (Linux has no SwiftUI) |
| Repeating planets | D-45 — **decided**: a dub does not consume them |
| Mis-throws | D-46 — **deferred**, deliberately |
| Haptics and sound | D-47 — **in scope**, no work before device testing |
| Accessibility minimum | D-48 — **decided**: Reduce Motion + capped type |
| Dub on a repeating planet | D-49 — **decided**: sun's hit animation, then dimmed until next day |
| Day boundary | D-50 — **decided**: midnight, no setting |
| A missed repeating planet | D-51 — **decided**: nothing; streak planets show a reset (visual TBD) |
| Camera gate | D-52 — **decided**: any photo passes and is kept |
| Where a photo is seen | D-53 — **decided**: the logs, at the bottom of Shop |
| Scores | D-54 — **decided**: a dub attribute; history opens from the card |
| One-shot score history | D-55 — **decided**: dies with the card |
| Score gate | D-56 — **decided**: cannot fail; any number opens it |
| Two gates | D-57 — **decided**: camera, then score, then the throw |
| Card day state | D-58 — **decided**: the card mirrors the planet |
| Streak payout | D-59 — **partly superseded by D-63**; totals still carry .5 |
| Payout frequency | D-63 — **decided**: first throw per planet per day |
| Streak flash | D-64 — **decided**: on extension and on touch |
| Undated planets | D-65 — **decided**: above every dated one |
| Abandoning a gate | D-66 — **decided**: the throw is cancelled |
| Second throw | D-67 — **decided**: pays nothing |
| Shop v1 | D-68 — **decided**: points + logs only; no goods |
| Date required? | D-69 — **decided**: defaults to today, clearable |
| Schedule as gate | D-70 — **decided**: never; display only |
| Deleting a planet | D-71 — **decided**: card and planet go, log stays |
| Editing a plan | D-72 — **decided**: editable, history frozen |
| Sun payout | D-73 — **decided**: every throw pays 1 |
| Planet semantics | D-74 — **decided**: neutral; the copy asserts nothing |
| Calendar content | D-75 — **decided**: plans, with a hit mark linking to the log |
| Planet cap | D-76 — **decided**: 25 |
| Streak multiplier | D-77 — **decided**: steps at milestones; ladder open |
| Calendar mark | D-78 — **decided**: on the due day, saying when it was hit |
| At the cap | D-79 — **decided**: the first refusal in the app |
| Sun throws in the log | D-80 — **decided**: one collapsed row per day |
| Ladder | D-81 — **decided**: 1.5 / 2 at 7 / 3 at 30, capped (supersedes D-76's `25 × 1.5 = 37.5` ceiling; the real ceiling is 75) |
| Weekly streaks | D-82 — **decided**: none |
| After a break | D-83 — **decided**: 1×, rebuilding through 1.5 at 2 days |
| Sun row detail | D-84 — **decided**: expands to individual throws |
| First day | D-85 — **decided**: 1× always |
| The arc | D-86 — **decided**: everyone in, spent dimmed |
| Cold launch | D-87 — **superseded by D-93** |
| Tapping the sun | D-88 — **decided**: it reacts; nothing opens |
| Profile | D-89 — **deferred** |
| Shop label | D-90 — **decided**: keep the word |
| All spent | D-91 — **decided**: nothing |
| Onboarding | D-92 — **decided**: once per install |
| Cold launch | D-93 — **decided**: a quick fade; no assembly |
| Onboarding replay | D-94 — **decided**: never, once complete |
| The gesture | D-95 — **decided**: swipe · hold · aim · swipe · gate · swipe |
| Gate on a spent planet | D-96 — **decided**: none |
| Backgrounding mid-gate | D-97 — **decided**: the throw is cancelled |
| Gate panel shapes | D-98 — **decided**: camera full-screen, keypad a sheet |
| Where the dub stops | D-99 — **decided**: part-way, and resumes |
| Design order | D-100 — **decided**: System before the gates; inventory and flows first |
| Onboarding's surface | D-101 — **decided**: the System composition, without chrome |
| Copy method | D-107 — **decided**: split by length-determinacy; the founder writes every word, the assistant states the minimum each slot must say (supersedes D-102) |
| Design authority | D-103 — **decided**: the founder takes the design decisions and writes the copy; D-42 and D-39 stand |
| Streak count | D-60 — **decided**: a number on the card; a flash on the planet |
| Plans order | D-61 — **decided**: next due time |
| Score input | D-62 — **decided**: 1–999, never empty |
| Project file | D-112 — **decided**: XcodeGen from `apps/ios/project.yml`; `*.xcodeproj` is generated and git-ignored |
| Render mechanism | D-113 — **decided**: Tier A `ImageRenderer` inside a hosted unit test, PNGs as build artifacts; no snapshot library, no baselines until one is judged |
| Render device | D-114 — **decided**: iPhone 17 simulator, 402 × 874 pt at ×3 (1206 × 2622), dark, large type, `en_US`, seeded stars |
| Token homes | D-115 — **decided**: `design/tokens.json` generates the Swift and the values sheet; `design/tokens.md` is the human view; drift fails `check.sh` |
| Swift | D-116 — **decided**: Swift 6.2, default main-actor isolation, strict concurrency, iOS 26 floor |
| Type scale | D-117 — **decided**: 17 pt body and 22 pt statement for all copy; 28 pt wordmark, 64 pt counter; the 13/12 pt steps are gone |
| Baseline grid | D-118 — **decided**: baselines only on 4 pt lines; cell lines at every tenth are the strong ones |
| The sun | D-119 — **decided**: it is the user's icon in their colourway, never a literal sun; it has no colour token of its own |
| The dub's shape | D-120 — **decided**: a 200 × 120 pt lozenge with the `W` upright, not a rotated square |

---

## 2026-11-23 — Bootstrap the project

**Decision.** Planetc starts from the playbook kit (`init-project.sh --lite`) on
a web stack: Vite 8, React 19, TypeScript, Tailwind v4, Storybook 10 with the MCP
addon, Vitest. The kit's SwiftUI reference generator is replaced by a CSS
generator reading the same `design/tokens.json`.

**Why.** The founder asked for a Storybook-MCP design-to-agent loop; the kit
already enforces one home per fact, a decision log, and a proof ladder.
Rebuilding that by hand would spend the first week on process instead of the
product.

**Alternatives.** Next.js (rejected: no server; revisit if a backend appears).
Flutter/Expo (rejected: browser first). Ad-hoc scaffold (rejected: no
enforcement, so the rules would decay).

**Status:** built — infrastructure only. This ratifies tooling, not product.

---

## 2026-11-23 — Navigation model

**Decision (withdrawn as settled).** Proposed: one ledger seen through four flat
lenses — Today, Calendar, Goals, History — with a persistent bottom tab row and
in-tab sheets.

**Why.** "Goal setting and time management plus wins" is three products unless it
is one object. Flat lenses keep every surface derived from the same ledger.

**Alternatives.** Calendar-first with a wins sidebar; goal-first; tabs plus a
header stack. All still live.

**Status:** open — founder decision (reverted 2026-11-23). No surface may be
built on this model until confirmed or replaced.

---

## 2026-11-23 — Colour scheme and chrome numbers

**Decision (withdrawn as settled).** Proposed: one dark scheme, no theme menu.
Values as computed in `design/tokens.json`: base `#121114`, ink `#F3F0E9`
(16.5:1), inkSecondary `#A9A4B3` (7.8:1), inkMuted `#8A8496` (5.2:1), line
`#2B2833`, lineStrong `#6A6478` (3.3:1), accent `#C9F75A`, accentDeep `#DDFF8F`,
danger `#E8735F`, agent `#A78BFA` (reserved). Radii: pill 999, field 16, card 20,
sheet 28. Chrome: tab row 52, tab pill 44, fade 32, hairline 1, controls 52/44/44.

**Why.** "Dark, rounded, friendly" translates to hue, radius and weight, not to
new components. Contrast was computed rather than eyeballed.

**Alternatives.** Warm light (the kit default); two schemes; a violet accent.

**Status:** open — founder approval (reverted 2026-11-23). The values are a
draft that exists and is contrast-checked; they are not the brand.

---

## 2026-11-23 — Gamification model

**Decision (withdrawn as settled).** Proposed: the reward is the record — a mark
on a day that had a dub, today's count in `display`, a goal's `n / target` as a
plain number, one 180 ms affirmation. No streaks, badges, levels, leaderboards,
confetti, loss states or encouragement copy.

**Why.** The playbook's bar rejects badges, counts-as-status, streaks and
celebration sequences; the founder asked for a "gamified" product for a young
audience. Both hold only if the game is the ledger itself. This entry records the
conflict rather than hiding it.

**Alternatives.** Badges + levels; streaks with loss states; confetti on save.
All are the founder's to choose.

**Status:** open — founder decision (reverted 2026-11-23). This is the single
blocking product question; PLAN §3 and §7 must not be implemented before it.

---

## 2026-11-23 — Mutation model

**Decision (withdrawn as settled).** Proposed: every mutation applies
immediately and offers one level of undo for 5 s in place. No confirm dialogs.

**Why.** One tap to act is the loop's promise; a confirmation makes the common
case two taps.

**Alternatives.** Confirm dialogs for delete; soft-delete with a trash lens.

**Status:** open — founder decision (reverted 2026-11-23). No code exists.

---

## 2026-11-23 — Local ledger, no backend

**Decision.** The ledger is one versioned JSON object in `localStorage` under
`planetc.ledger.v1`. Version is read before anything else; export/import is a
file. No accounts.

**Why.** The founder said no backend is needed yet. A local ledger keeps the
whole product testable without a network, and the version field lets the format
grow.

**Alternatives.** IndexedDB; a hosted store. Both deferred until the product
needs them.

**Status:** decided by founder direction. The storage adapter is not built; only
the ledger type is drafted.

---

## 2026-11-25 — Platform order

**Decision.** iPhone first and exclusively for v1. Android second, after the
phone app is right. watchOS after that, as a companion to a finished phone app.

**Why.** Founder direction. Two platforms at once doubles every visual proof and
halves the number of iterations you can afford — which is the opposite of
"right on the first try."

**Alternatives.** Cross-platform from day one (deferred, not rejected: D-7 makes
it a later fork, not a v1 constraint).

**Status:** decided by founder. Consequence: every Android-specific finding in
`research/` is dormant, not wrong. Kept for the Android phase.

---

## 2026-11-25 — Device floor

**Decision.** The oldest supported device is **iPhone 15** (non-Pro).

**Why.** Founder direction. It is a tight, recent floor: it removes almost all
legacy-hardware hedging.

**Consequences that are easy to miss.** iPhone 15 is a **60 Hz** display — no
ProMotion. So the entire 120 Hz body of work (frame-rate ranges, 8.3 ms budget,
`CADisableMinimumFrameDurationOnPhone`) is **not a v1 constraint**. The budget is
**16.6 ms**. RAM 6 GB, A16. This makes the performance problem materially easier
than the research assumed.

**Status:** decided by founder.

---

## 2026-11-25 — Time base

**Decision.** "Today" is the **local device date**. A streak or a day follows
the phone's current calendar date, not a fixed home timezone.

**Why.** Founder direction, and it is the simpler of the two defensible models.

**Alternatives.** Fixed home timezone (would need a stored zone and a rule for
travel).

**Status:** decided by founder. Note: this settles the *rule*, not the
implementation. Day-boundary edge cases (DST, the 23/25-hour day, a device
clock changed by the user) still need tests, not a decision.

---

## 2026-11-25 — Sync without accounts

**Decision.** No accounts. Sync uses **iCloud (CloudKit private database)**, so
there is no sign-in screen, no password, and no server. Reinstall and a second
iPhone restore from the user's existing Apple ID.

**Why.** Founder asked for "most simple and robust". Accounts were only ever
needed for cross-device sync, surviving reinstall, and ownership. iCloud covers
all three with zero identity UI. A backend would be the fourth thing to
maintain.

**Alternatives.** Local-only, no sync (simplest of all, but data dies with the
app and never reaches an iPad). CloudKit public DB (rejected: that is a social
feature). A custom backend (rejected: maintenance and privacy surface for no
user-visible gain).

**Known limit.** iCloud does not sync iPhone↔Android. If D-7's Android phase
needs shared data, this is the decision that gets revisited — deliberately, then.

**Status:** decided by founder instruction. Not built.

---

## 2026-11-25 — No monetisation

**Decision.** The app is free. No IAP, no subscription, no paywall, no ads, no
trial.

**Why.** Founder direction.

**Consequence.** The entire monetisation corpus (StoreKit 2 verification, win-back
offers, Play Billing, paywall placement benchmarks, App Review 3.1.x) is
**irrelevant to v1**. It also removes the review-risk surface around gated
functionality.

**Status:** decided by founder.

---

## 2026-11-25 — No social features

**Decision.** No profiles, no friends, no sharing, no leaderboards, no
multiplayer, no public content.

**Why.** Founder direction.

**Consequence.** Removes account requirements, community guidelines, moderation,
reporting, blocking, and the Kids-Category and third-party-data rules that only
bite when data leaves the device.

**Status:** decided by founder.

---

## 2026-11-25 — No notifications

**Decision.** The app sends no notifications in v1 — no daily nudge, no
reminders, no streak warnings.

**Why.** Founder direction.

**Consequence.** Removes the whole notification stack: authorisation flow,
provisional authorisation, channels, exact alarms, Doze, `BGTaskScheduler`
scheduling. The data model must not preclude adding it later, but nothing is
built for it now.

**Status:** decided by founder.

---

## 2026-11-25 — Own calendar view only

**Decision.** The calendar reads and writes **only the app's own data**. No
EventKit, no `CalendarContract`, no permission prompt.

**Why.** Founder direction: reading the system calendar is too complex for now.

**Alternatives.** Read-only EventKit later; two-way sync much later.

**Status:** decided by founder. Marked as a known later ambition, not a v1
requirement.

---

## 2026-11-25 — No widget

**Decision.** No home-screen widget, no Live Activity, no App Clip in v1.

**Why.** Founder direction.

**Status:** decided by founder. (Noted for later: a widget is unusually cheap
for this app shape, because content is predictable until the day boundary.)

---

## 2026-11-25 — English only

**Decision.** v1 ships in English only.

**Why.** Founder direction.

**Constraint retained anyway.** No user-facing string is built by concatenation,
and no string is embedded in a view. English-only is a scope decision, not
permission to write unlocalisable code — that costs nothing now and everything
later.

**Status:** decided by founder.

---

## 2026-11-25 — Accessibility out of scope for v1

**Decision.** Accessibility work — Dynamic Type, VoiceOver semantics, reduced
motion, contrast auditing — is **explicitly excluded** from v1 at the founder's
instruction. No time is spent on it and no research is pursued for it.

**Why.** Founder direction: "no accessibility concerns right now at all."

**Status:** decided by founder. Recorded here so that its absence later is
visible as a **chosen exclusion**, not an oversight. The research gathered on it
stays in `research/` unbuilt, for whenever that changes.

---

## 2026-11-25 — Recurring and dated both supported

**Decision.** The product model must eventually express **both** repeating goals
and dated, one-off items. The exact semantics will be specified by the founder
during development, screen by screen.

**Why.** Founder direction: "both will be possible… as we are designing I will
explain to you how this will work."

**Consequence for now.** Do not over-specify recurrence. Do not build an RRULE
engine ahead of the model that needs it. Do hold the data model open enough that
"repeats" and "has a date" are not the same field.

**Status:** decided in principle, unspecified in detail. This is the largest
remaining product unknown and it is deliberately the founder's to fill.

---

## 2026-11-25 — First milestone is the process plan

**Decision.** The first deliverable is not code. It is a decided research set, a
canon of documents, and a build process with gates — such that the phone app can
be built right on the first attempt.

**Why.** Founder direction.

**Status:** decided by founder. Deliverable: `PROCESS.md`.

---

## 2026-11-25 — SwiftUI

**Decision.** The app is built natively in **SwiftUI**. Not Flutter, not React
Native, not a web app.

**Why.** Founder direction, following the tradeoff stated in the question:
native controls, native motion, native iCloud, and a direct path to the watchOS
companion. A cross-platform toolkit would compromise the visual references
(Venmo, One Medical) and invalidate most of the animation research.

**Consequences.**
- Android later is a **second app**, not a shared codebase. The rules layer stays
  platform-free so that work is a translation, not a rewrite.
- Every web finding in `research/` is dormant. The iOS half is live.
- The tooling decided in D-1 (Vite, React, Tailwind, Storybook, Vitest) is
  **superseded**.

**Status:** decided by founder.

---

## 2026-11-25 — iOS 26 deployment floor

**Decision.** Minimum deployment target is **iOS 26**. No support for earlier
versions.

**Why.** The device floor is iPhone 15 (D-8), which runs iOS 26 and 27. The
constraint costs no reach and removes the entire compatibility-and-fallback
layer: Liquid Glass controls, zoom navigation transitions, `PhaseAnimator`, and
the current sheet/menu behaviour are all available unconditionally.

**Alternatives.** iOS 18 floor (would need fallback chrome for no added users).

**Status:** decided by founder.

---

## 2026-11-25 — Delete the web scaffold

**Decision.** Remove everything in this repository that was built against the
web stack: `node_modules`, `package.json`, the Vite/TypeScript configs, `src/`,
`.storybook/`, `public/`, `scripts/`, `design/` (the token draft and preview
page), `.pi/` (the Storybook MCP config), the `Makefile` and the kit's check
scripts.

**Why.** Founder direction: "I didn't want you to make these types of things yet
so we can remove them. We are still planning." The scaffold contradicted D-20
and could only bias reasoning toward the browser.

**What survives, and why.** `AGENTS.md`, `DECISIONS.md`, `PROCESS.md`, `PLAN.md`,
the template documents and `research/` — these are the planning output, which is
the work in progress. The repository keeps its git history, so a deleted file is
recoverable rather than lost.

**What was lost with it.** The draft palette (D-3 was already open, so nothing
ratified was discarded) and the generated token pipeline. Both are reproducible;
neither was authorised yet.

**Status:** done. `TECH-DECISIONS.md` entries TD-1…TD-8 are void as of this
entry and are kept only as a record.

---

## 2026-11-25 — No build artifacts during planning

**Decision.** While the product is still being planned, the only legitimate
outputs are **documents**: decisions, the process plan, the product description,
and research. No scaffold, no tokens, no components, no prototypes, no
"just to try it" code.

**Why.** Founder direction. Premature artifacts create false settledness — twice
in this project a thing was built before it was decided and had to be reverted.
The cost of building early is not the building; it is that the artifact starts
arguing for itself.

**What counts as planning output.** A decision entry; a section of `PLAN.md`;
a research note with sources; a question. Nothing executable.

**Exit condition.** This rule lifts when the founder says to build. At that
point a new entry supersedes D-23 and names what may be created first.

**Status:** decided by founder. In force.

---

## 2026-11-25 — Five tabs, named

**Decision.** Navigation is **five tabs**, left to right: **Calendar · Plans ·
System · Shop · Profile**. The bottom bar is **hidden throughout onboarding** and
appears when onboarding ends.

**Why.** The founder described the full UXUI for the first time
(`DESCRIPTION.md` Part 4), and this answers D-2 without ambiguity. Tab counts
and order are no longer a question.

**What each tab holds, as described.**
- *Calendar* — dubs land on their date; needs a month view and a day view with
  hours; `new plan` sits bottom left.
- *Plans* — the planets as 2D cards, ordered by recency.
- *System* — centre; the sun, the galaxy, the two-swipe loop.
- *Shop* — total points now, things to buy later; the dub **logs** sit at the
  bottom of this tab.
- *Profile* — undescribed.

**Supersedes.** D-2 (open). This is the founder's answer to it. The four-lens
proposal (Today/Calendar/Goals/History) is dead.

**Note on *Shop*.** Spending earned points is not monetisation, so this does not
conflict with D-11. Nothing is bought with money.

**Status:** decided by founder, via the product description.

---

## 2026-11-25 — Economy: 1 point, 1.5× on streak planets

**Decision.** Every dub taken is worth **1 point**, whichever target it is thrown
at. A planet with **streak** enabled pays a **1.5× multiplier** when dubs are
submitted to that planet on **consecutive days**, labelled `1.5x points` in the
create flow.

**Why.** Founder direction (D-4 was open; `DESCRIPTION.md` Part 3 answers it in
substance).

**Still unspecified — do not invent.**
- Whether a broken streak costs anything **other than** the multiplier lapsing.
- How a fractional 1.5 is stored or displayed (integer points plus a bonus,
  rounding, or true fractions).
- Whether the multiplier grows beyond 1.5 over time ("a small, gradually
  increasing multiplier" implies it may).
- Whether the top-right counter shows lifetime points or today's dubs.

**Status:** decided by founder; sub-questions open and recorded here rather than
resolved by assumption.

---

## 2026-11-25 — Planet lifecycle: completion is a death

**Decision.** A planet with `repeat` off, once **completed**, **goes grey**, then
**shrinks over 20 seconds**, then **disappears**. This is the universal way
planets vanish. Repeating planets are not completed this way.

**Why.** Founder direction, given as the answer to what happens to the `test`
planet: it vanishes "the same way all other planets vanish when they're
completed".

**Consequences.**
- A plan is **consumable**, not a permanent goal. The default plan is a one-off.
- The 20-second window is a real, named duration — the only timing number in the
  product so far, and therefore the first motion constant.
- Whatever a planet's history is, it must survive the planet. The log is the
  record, not the planet.

**Not settled, deliberately not assumed:** what completes a planet (one dub, or
an `n`-of-target), what happens to its card in the Plans tab, and whether
`streak` means anything without `repeat`.

**Status:** decided by founder.

---

## 2026-11-25 — Time and targeting

**Decision.** Three linked rules about *when* and *at what* a dub is thrown:

1. **Throwing is free-form.** Any planet is a valid target at any time; a plan's
   scheduled day does not gate it.
2. **The calendar records the swipe time**, not the plan's scheduled time.
3. **The calendar shows both layers**: plans as scheduled slots, and dubs as
   separate marks at the moment they were thrown.

**Why.** Founder direction. Rule 1 makes the loop independent of the schedule;
rule 2 makes the calendar a record rather than a plan; rule 3 keeps the intent
visible alongside the truth.

**Consequences.**
- Streaks count **consecutive days of throws**, not "was the plan due".
- A plan has a scheduled time that the calendar draws but the loop ignores. The
  schedule is an *expectation*, entirely advisory.
- Two timestamps exist per dub worth keeping: when it was scheduled for (if
  applicable) and when it actually happened.

**Supersedes.** Nothing. Extends D-18's open recurrence question without answering
the recurrence itself.

**Status:** decided by founder.

---

## 2026-11-25 — Lifetime points, one counter

**Decision.** The counter at the top right of the System tab is **lifetime
points** — the same number shown in the Shop. There is no separate daily tally.

**Why.** Founder direction. Avoids two numbers that mean different things and
drift apart.

**Status:** decided by founder.

---

## 2026-11-25 — Planet colour is chosen at creation

**Decision.** When creating a planet the user **picks its colour**. The default
is the baby blue of the `new plan` button. The palette is **not** limited to the
five sun/icon colourways, and the treatment is **minimalist**.

**Why.** Founder direction. The five colourways belong to the user's identity;
planets are system objects and get their own choice.

**Status:** decided by founder.

---

## 2026-11-25 — One dub completes a planet

**Decision.** **A single dub completes a planet.** A non-repeating plan is a
one-off: create it, throw once, it dies (D-26).

**Why.** Founder direction.

**Consequences — these follow, they are not decisions.**
- A plan is a **task with proof**, not a goal with progress. There is no
  `n / target` for a one-off planet.
- The `photo` and `score` gates therefore apply to that **one** submission.
- Repeating planets are the only thing that accumulates more than one dub, which
  makes them the only place a streak can mean anything (see D-32).
- The System view permanently loses planets; the record is the **card list plus
  the log**, not the orbit.

**Status:** decided by founder.

---

## 2026-11-25 — The card survives the planet

**Decision.** When a planet dies, its card in the **Plans tab stays**. The card
**does not go grey**. Only the planet itself, on the **System screen**, greys out
and shrinks.

**Why.** Founder direction: "card stays, doesnt need to go grey, only the planet
on the system screen should go grey."

**Clarifies.** D-26 said "it goes grey" without saying where. The greying is a
System-screen behaviour only.

**Status:** decided by founder.

---

## 2026-11-25 — Streak is gated by repeat

**Decision.** The `streak?` toggle is **unavailable (greyed out) until `repeat` is
turned on**. Enabling streak does **not** turn repeat on by itself, and repeat
does not turn streak on.

**Why.** Founder direction, chosen over "streak forces repeat on": the two
toggles stay independent, but streak is only *offerable* once the planet repeats.

**Consequence.** A streak is meaningful only where a planet can receive dubs on
consecutive days — i.e. only on repeating planets, which matches D-25's 1.5×
multiplier for consecutive days on that planet.

**Status:** decided by founder.

---

## 2026-11-25 — The card leaves with the planet

**Decision.** When a planet completes, its card **leaves the Plans screen with
it**. The card does not announce the death and does not stay behind. A planet's
history survives **only in the logs**.

**Why.** Founder direction: "cards dont really survive the planet except for its
history in the logs. but when a planet is completed the card leaves that
screen."

**Supersedes.** D-31, which said the card stays. The earlier answer described the
card *during* the death animation (it does not grey), not *after* it. Read this
entry as the correct one.

**Consequence.** Plans is a list of **live** planets only. It shrinks as well as
grows. The log is the sole archive.

**Status:** decided by founder. Supersedes D-31.

---

## 2026-11-25 — Death takes 2 seconds, then a flash

**Decision.** The completion sequence for a non-repeating planet is: **grey** →
**shrink over 2 seconds** → **disappear** → **tiny flash**. The 2 seconds applies
everywhere, not only in onboarding.

**Why.** Founder direction, correcting the 20 seconds first given: "i actually
want it to die faster than previously stated, only taking 2 seconds of shrinking
before disappearing, and then there should be a tiny flash after it dissapears."

**Supersedes.** The 20-second figure in D-26. Every other part of D-26 stands.

**Consequence.** 2 s is the second motion constant in the product (after the 1 pt
value), and the only duration that has been specified by the founder rather than
inferred. Everything else about feel is still undescribed.

**Status:** decided by founder. Supersedes the 20 s in D-26.

---

## 2026-11-25 — Points land at impact

**Decision.** Points are awarded **the instant a dub hits its target**, on every
target — sun, repeating planet, one-off planet.

The **flash and counter beat** on a completed one-off planet is therefore the
**completion announcement**, not the award. On a one-off planet impact and
completion coincide, which is why the two beats sit together there; on a
repeating planet there is only the impact.

**Why.** Founder direction. It also keeps the rule singular: one award moment,
not two.

**Status:** decided by founder.

---

## 2026-11-25 — A dub is a score, not a currency

**Decision.** Points are a **score**. They only ever go up. Nothing is spent, no
balance falls. The Shop is reached by **having earned enough**, not by paying.

**Why.** Founder direction, asked directly: score, currency, or both — answered
"a score". This also resolves the inflation problem that unlimited dubs would
create in an economy where points could be spent.

**Open wording conflict, not re-litigated.** The original description says the
Shop will have "stuff to buy with points". Read as **thresholds to reach**, not
purchases, since the founder has now said the score is never spent. If that is
wrong, this entry gets superseded.

**Status:** decided by founder.

---

## 2026-11-25 — One typeface

**Decision.** **One typeface for everything**, including the `planetc` wordmark.
The logo is the word set in it, not custom lettering.

**Why.** Founder direction.

**Consequence.** No secondary face, no display face. Hierarchy has to come from
size, weight, tracking and colour alone — which is a constraint on the type
choice itself: the family must have enough weights to build hierarchy without a
second voice.

**Not decided:** which family.

**Status:** decided by founder.

---

## 2026-11-25 — Near-black background

**Decision.** The background is a **near-black**, not `#000000`.

**Why.** Founder direction. Keeps room for a base level and surfaces above it,
and avoids the hard cut of pure black.

**Not decided:** the exact value.

**Status:** decided by founder.

---

## 2026-11-25 — Elicit specifics; never interpret

**Decision.** The assistant's job is to **elicit concrete design specifics and
build to them**. It does not interpret the founder's copy, analyse the app's
tone, theorise about the user's emotional experience, or offer views on meaning,
concept, or product direction. Those are the founder's.

**Why.** Founder instruction, twice: "your job isnt to question my copy
decisions" and "the conceptual/user experience of the app is my concern, not
yours". An interpretation the founder did not ask for is noise at best and
presumption at worst.

**What this permits.** Questions about layout, size, spacing, colour values,
typography, radius, position, motion numbers, states, and behaviour — anything
that has a specific answer the founder can give and the assistant can implement.

**What this forbids.** Essays on intent; reading significance into wording;
advice on "how the user will feel"; critique of the concept; unsolicited
product direction.

**Status:** decided by founder. In force, and encoded in `AGENTS.md` §0.

---

## 2026-11-25 — Visual intent arrives as references + annotated screenshots

**Decision.** The handoff method is **not** a written visual spec. It is:

1. **Reference images** — 3–5 screenshots of apps the founder likes, per screen
   type, as the taste input.
2. **A built screen, screenshotted** — the assistant renders something real
   quickly rather than describing it.
3. **Annotated screenshots** — the founder draws on the render and says a few
   words per mark.
4. **Numbers when they exist** — if the founder can measure it in a reference,
   they say it; if not, the assistant measures it from the reference.

**Why — the measured evidence.** From the CHI 2026 Apple study, 21 professional
designers, 1,460 annotations, agreement between designer preference pairs and
blind HCI reviewers:

| Feedback type | Agreement with expert review |
|---|---|
| **Direct revision** (edit the artifact) | **76.1%** |
| **Sketch** (boxes/points + short note) | **63.6%** |
| Commenting (prose) | 57.3% |
| Ranking (pick A or B) | 49.2% — chance |

Speed also inverted the intuition: designers produced 1,063 rankings at **4.8 per
minute** but only 64 revisions at **3.45 minutes each**. Cheap feedback was the
least useful. And a reward model trained on only **181** sketch annotations beat
GPT-5 in blind preference — small, high-quality, *located* feedback moves more
than volume.

Prose is the weakest channel available, which is why the previous proposal ("you
describe each screen in words") is rejected. Ranking is worse, which is why "I
propose three and you pick" is rejected as the primary loop — it discards the
rationale. Annotated screenshots sit at the sweet spot of effort and signal for
someone who does not design.

**What this requires of the assistant.** Build something real first; never ask
for a description of a screen that could be rendered instead.

**Status:** decided. Encoded in `AGENTS.md` §2b.

---

## 2026-11-25 — Three passes per screen, then accept or escalate

**Decision.** A screen gets **at most three passes**: build → screenshot → react
→ refine. After three, it is either accepted or escalated as a named problem.
No fourth pass without a new decision.

**Why.** Every source that measured this converged: two to three passes against a
checklist is usually enough; beyond that the returns are negative. One
practitioner's summary of a Claude-driven SwiftUI loop reported that the model
tends to system defaults even with references, misses subtle differences, and
declares results "good enough" prematurely — so the cap protects against the
model's own complacency and against the founder's perfectionism burning the same
screen forty times.

**Gates that make "accepted" mean something** (deterministic, not taste):
- it builds and runs;
- the screenshot matches the accepted baseline within threshold;
- it uses only token values — no literal colour, size, radius, or duration;
- the founder can point to the reference it matches.

**Status:** decided. Encoded in `AGENTS.md` §2b.

---

## 2026-11-25 — Founder judges; assistant produces

**Decision.** Division of labour: **the founder's input is judgement, the
assistant's is production.** The founder is not asked to write a design
specification, learn design vocabulary, or describe layouts in words. They look
at a rendered screen and say what is wrong. The assistant turns that into values.

**Why.** Founder's own description of themselves — little experience, high
standards — plus the evidence that their judgement is the strongest signal
available and their *prose* the weakest. Asking a perfectionist to spec is asking
them to do the one thing the data says is least reliable.

**What the founder supplies:** reference screenshots; marks on renders; numbers
when they have them; yes/no at the cap.

**What the assistant supplies:** the rendered screen, the measured values, the
snapshot baselines, and the questions that have specific answers.

**Status:** decided.

---

## 2026-11-25 — Feedback is a values sheet + optional grid, never drawing

**Decision.** The founder does **not** annotate by drawing. Each pass ships three
things together:

1. **The render** — the actual screen as a PNG.
2. **A values sheet** — every element numbered, with the value it currently uses:
   size, weight, colour, position, gap, duration.
3. **A grid overlay** — the same render with labelled cells (A1–H9), used only
   when the complaint is about *where* something sits rather than *what* it is.

Feedback is then **numbers plus a direction**: `3 bigger`, `2 duller, it's
shouting`, `4 and 5 too close, halve`, `the arc should start around C4`.

**Why.** Founder constraint: on Linux, and "i dont want to have to draw arrows,
circles, etc." The earlier proposal (D-40), which assumed macOS Markup, is not
available. The *principle* behind it survives: the feedback must be **located and
specific**, not a paragraph of adjectives. Numbering supplies the location;
the values sheet supplies the vocabulary the founder does not need to own.

**Supersedes.** The "annotated screenshots" step of D-40. Everything else in
D-40 (references, build-first, measure the reference) stands.

**Status:** decided by founder.

---

## 2026-11-25 — Codemagic is the build environment

**Decision.** SwiftUI is built and screenshotted on **Codemagic** (macOS CI).
Linux remains the environment for everything else: the repository, the documents,
research, and the agent.

**Why.** Necessity plus founder choice. SwiftUI compiles only on macOS and a
screen can only be rendered by running the app or its previews on macOS. Linux
cannot do either.

**Consequences that shape the loop.**
- Every visual pass costs **machine minutes**, so renders are **batched**: three to
  six screens per run, not one screenshot per conversation.
- List price (Oct 2026, check before relying on it): **$0.095/min** on a Mac mini
  M2, **500 free M2 minutes per month**. That is roughly 100–150 build-and-render
  runs a month if each takes 3–5 minutes.
- The screenshot has to be produced **inside CI** — a simulator capture or a
  snapshot-test PNG — published as a build artifact, and then fetched. It is not
  a thing that can be done by hand on Linux.

**Not yet built.** The workflow file, the artifact step and the fetch are all
build-phase work, blocked by D-23.

**Status:** decided by founder.

---

---

## 2026-11-26 — A repeating planet is not consumed by a dub

**Decision.** D-30 ("one dub completes a planet") and D-33 ("the card leaves with
the planet") apply to **one-shot planets only**. A planet made from a plan with
repeat on **survives** being hit by a dub.

**Why.** Founder correction. The earlier reading — that every planet is consumed —
was an inference recorded in `PLAN.md` §3, and it was wrong.

**Consequences.**
- There are **two planet classes**, and they are not the same object:
  *one-shot* (consumed, card leaves) and *repeating* (persists).
- D-25's **1.5× on streak planets** now has an obvious referent: streak planets
  are the repeating ones, the ones that survive.
- The register's "what spawns tomorrow" question (`PLANNING.md` §8 B2) **dissolves**.
  Nothing spawns. The planet is already there.
- What a dub *does* to a repeating planet is still open, and is the question that
  now blocks the data model.

**Status:** decided by founder.

---

## 2026-11-26 — Mis-throw irreversibility is deferred

**Decision.** No undo is designed for a dub thrown at the wrong planet. It is
recorded as a known property, and revisited only if it becomes a problem.

**Why.** Founder: "let's not worry about the miss throw being irreversible right
now, if this becomes a problem we will deal with it later."

**Consequence.** The absence of undo is a **chosen deferral**, not an oversight. It
must not be "fixed" by an implementer, and must not be raised again as a gap unless
the founder does.

**Status:** deferred by founder.

---

## 2026-11-26 — Haptics and sound are in scope; work starts at device testing

**Decision.** Haptics and sound belong in the plan. No work on either until the
phase where the app is being built to test on the founder's iPhone.

**Why.** Both are unfelt and unheard in a simulator and cannot be reviewed from a
PNG on Linux, so early work would be speculative. They are worthless without a
thumb and an ear.

**What is already recorded** (so the plan is not blank when that phase arrives):
`research/HAPTICS.md` — Apple's generator vocabulary and fixed meanings, the
intensity/sharpness matching rule, the AHAP authoring format, the engine lifecycle
and its idle-timeout trap, and the hard boundary that neither simulation nor
recording can substitute for the device.

**Status:** decided by founder.

---

## 2026-11-26 — Accessibility minimum: respect Reduce Motion, cap text scaling

**Decision.** D-17 stands — no accessibility programme in v1. The **minimum
efficient** subset, delegated to the assistant, is:

1. **Reduce Motion is honoured.** When the OS toggle is on, the continuous motions
   — starfield drift, orbit movement, the burst — are suppressed or replaced with a
   plain fade. Micro-transitions stay. This is cheap in a Canvas/TimelineView
   implementation (stop advancing the timeline) and expensive to retrofit.
2. **Text scaling is capped**, not supported. The type ramp is display-led and the
   app carries very little running text, so sizes are pinned per token and the
   system's largest accessibility sizes are not accommodated.
3. **Nothing else.** No VoiceOver labelling pass, no contrast audit, no
   `accessibilityLabel` inventory beyond what SwiftUI gives for free.

**Why.** The founder delegated the level. Reduce Motion is the one item where
ignoring the OS produces motion that some people physically cannot tolerate;
pinning type is the one item that keeps layouts stable without a design
programme. Together they are a few lines, not a workstream.

**Recorded as a chosen exclusion**, per D-17.

**Status:** decided by founder (level delegated to assistant).

---

## 2026-11-26 — A dub flashes a repeating planet, then dims it until tomorrow

**Decision.** A dub hitting a repeating planet plays **the same hit animation the
sun plays** when a dub hits it. Afterwards the planet becomes **less saturated —
slightly darker** — and returns to full colour **the next day**.

**Why.** Founder. It is the only thing a repeating planet needs to show: that it
has been hit today. It also means the planet keeps no accumulating counter, which
keeps D-45's "nothing accumulates" reading intact.

**Consequences.**
- The dimmed state is a **derived property of the day key** (D-50), not a stored
  flag: `lastThrowDay == today`. Nothing needs to un-dim it at midnight.
- Two new visual values, both still numberless: the dimmed colour (a
  saturation/brightness offset, not a new swatch) and the shared hit animation.
- The sun and a planet now share one impact animation. That is a token, not an
  effect per object.

**Status:** decided by founder. Dim amount and colour to be specified in the visual
pass.

---

## 2026-11-26 — The day begins at midnight, with no setting

**Decision.** A day is the **local calendar date** on the device. No start-of-day
preference, no user control. A throw at 00:00:01 belongs to the new day.

**Why.** Founder. Simplest rule that works; one value in the day-key computation.

**Consequences.**
- The day key is a `yyyy-MM-dd` string in the device's current timezone. Never a
  UTC date, never a 24-hour window (`research/TIME.md` §6).
- The DST policy for a plan time that does not exist on spring-forward day is still
  ours to choose, and is downstream of this, not part of it.
- Midnight also means the day state of D-49 flips with no code running at midnight,
  because it is recomputed on read.

**Status:** decided by founder.

---

## 2026-11-26 — A missed repeating planet: nothing, unless streak is on

**Decision.** When a repeating planet's day passes with no throw:

- **`streak` off:** nothing happens. No miss is recorded, no penalty, no visual
  change. The planet sits there.
- **`streak` on:** the streak resets, and the planet **shows** that it reset. How it
  shows, and how `streak` is displayed at all, is **deliberately unresolved** — it
  will be designed as the description continues.

**Why.** Founder.

**Consequences.**
- "Missed" is not a first-class record. Being missed is the *absence* of a throw on
  that day key, and any consequence is computed from the throws that do exist.
- The one visible consequence that must exist is the streak display, which is now
  the oldest undesigned thing attached to a planet.

**Status:** decided by founder. Streak reset visuals open.

---

## 2026-11-26 — The camera gate accepts any photo and keeps it

**Decision.** The photo gate **cannot fail**: any captured photo opens it. The photo
**is stored** and is visible later.

**Why.** Founder. The gate is a ritual and a record, not a check — which means no
image comparison, no match threshold, no failure state.

**Consequences.**
- One system permission (camera), and `NSCameraUsageDescription`. Per 5.1.1(iii) the
  capture should use the out-of-process picker where the OS allows it.
- Photos become **data we hold**, which changes the privacy label: "Photos or
  Videos" under User Content, purpose App Functionality. They also add a deletion
  path — there is currently no way to remove one.
- They travel through CloudKit as assets, so they need sizing before upload. The
  CloudKit record-size limit is still unverified (`PLANNING.md` §7).
- **Open, and new:** where a kept photo appears, and what happens when a repeating
  planet accumulates one per day forever.

**Status:** decided by founder.

---

## 2026-11-26 — A kept photo is seen in the logs

**Decision.** A gate photo is viewed **in the logs** — the history at the bottom of
the **Shop** tab (`DESCRIPTION.md` §4). Not on the planet card, not on the System
tab.

**Why.** Founder. It also settles the growth question by relocation: a repeating
planet's one-photo-per-day does not accumulate *on a planet*, it accumulates in a
chronological history, which is the right shape for an unbounded list.

**Consequences.**
- The log is **heterogeneous**: rows with no extra, rows with a photo, rows with a
  score, rows with both. That is a layout design, not a data problem.
- The log is now the only place a photo is ever seen, so it is the only place that
  needs a photo view, a full-size view and a deletion path.
- Log rows must carry the planet a dub hit, or the photo has no caption.

**Status:** decided by founder.

---

## 2026-11-26 — A score belongs to the dub; its history opens from the planet card

**Decision.** A gate score is **an attribute of the dub**, recorded with it like any
other carried information. The **planet card** carries a **small openable button**
that shows that planet's own score history. The same values are also in the log,
because every dub is in the log.

**Why.** Founder. One source of truth — the dub — with two views over it. Nothing
is stored twice, and the planet never needs its own score record.

**Consequences.**
- "That planet's history" is a **query, not a field**: the dubs whose target is this
  planet, ordered by time. So every dub needs its target's identity, permanently,
  even after a one-shot planet dies.
- The score history is not editable and not aggregated into a total unless the
  founder says so. At present it is a list.
- Tension to resolve: D-33 says a one-shot planet's card leaves on completion, so
  its score button leaves with it, while its scores live on in the log. Open.

**Status:** decided by founder.

---

## 2026-11-26 — A one-shot planet's score history dies with its card

**Decision.** No exception to D-33. When a one-shot planet completes, its card
leaves and the score button leaves with it.

**Why.** Founder. Confirms that the log is the only durable archive.

**Consequence.** A score is only ever viewable on a card *while that planet is
alive*. Afterwards the same numbers exist in the log, with no per-planet grouping.
Accepted, and it is the price of D-36's "the log is the only archive".

**Status:** decided by founder.

---

## 2026-11-26 — The score gate cannot fail

**Decision.** Any number opens the score gate. It has no range, no comparison and
**no refusal state**. Same shape as the camera gate (D-52).

**Why.** Founder. Both gates are ritual, not validation, which means neither needs
an error state, retry path or failure copy.

**Consequences.**
- The keypad is a **value picker, not a form**. Nothing shown in red, ever.
- What the number *means* is never displayed or judged by the app. It is a
  recorded attribute and a list in the card's history button.
- Still to be pinned down, and cheap: the keypad's own input rules — how many
  digits, whether zero is allowed, whether an empty submit passes.

**Status:** decided by founder.

---

## 2026-11-26 — Two gates run camera first, then score

**Decision.** A plan may have both gates. On a throw at it: **camera first, then the
score keypad**, then the third swipe launches the dub.

**Why.** Founder. One order has to exist; this is it.

**Consequences.**
- A doubly-gated throw is **two full-screen panels in sequence**, which is the
  slowest path in the app. It is meant to be.
- Both panels need a "back out" answer: what happens if the user dismisses the
  first. Undesigned.
- The third swipe is stated only for gated planets (`PLAN.md` §3, still inferred).

**Status:** decided by founder.

---

## 2026-11-26 — The Plans card mirrors the planet's day state

**Decision.** The Plans card reflects what the planet looks like: **dimmed when it
has already been hit today** (D-49), and it shows streak state when `streak` is on
(D-51).

**Why.** Founder. The card and the system must not disagree about the same fact.

**Consequences.**
- The dim treatment and the streak treatment are each **one token rendered in two
  places**, not two designs. Both belong in the visual pass.
- Whether the card shows the streak **count** (not just a broken/extended state) is
  still open.
- Cards are listed "in order of recency" (`DESCRIPTION.md`), and it is still open
  what recency means.

**Status:** decided by founder.

---

## 2026-11-26 — Every dub at a streak planet pays 1.5, and totals show halves

**Decision.** **Every** throw at a planet with `streak` on pays **1.5 points**, not
just the first of the day. The lifetime total therefore shows halves: 13.5.

**Why.** Founder.

**Consequences.**
- Points are no longer whole numbers. They must be stored as **integer half-points**
  (or exact decimals) — never `Float`/`Double` accumulation, or totals drift.
- Every total can end in `.0` or `.5`. Whether `14.0` renders as `14` is a strict
  formatting rule that needs to exist. It does not change the value.
- Every threshold the Shop ever defines must be half-point-aware (D-36: the Shop is
  thresholds, never spending).
- **This makes a repeating planet an unlimited source of points** — see the open
  question recorded under D-61's pass. Nothing currently limits throws per planet
  per day.

**Status:** decided by founder.

---

## 2026-11-26 — The streak count lives on the card; on the planet it only flashes

**Decision.** The streak **number** appears on the **Plans card only** — durable,
readable at rest. On the planet in the system it appears **only briefly, as a
flash/animation**, and does not persist.

**Why.** Founder. Keeps the system tab free of persistent number chrome.

**Consequences.**
- The card carries: title, description, attribute symbols, the score-history
  button, day state (D-58) and now the streak count. That is a crowded small card.
- The system's streak display is **an event, not a state** — which means the moment
  it fires has to be defined. Undesigned.
- D-51 requires a broken streak to be visible on the planet; a flash is a candidate
  for that, and it is unresolved whether extension and reset share one flash or two.

**Status:** decided by founder.

---

## 2026-11-26 — Plans is ordered by next due time

**Decision.** Cards are sorted by **next due time**, soonest first.

**Why.** Founder, replacing the undefined word "recency" in the description.

**Consequences.**
- The order is **derived from time**, so it changes without user action and can
  reshuffle **while the user is looking at the list** — throwing at the top card may
  move it down under the thumb. This is now a stated behaviour to design around,
  not a bug.
- Putting a dub into a planet changes that planet's next due, so the same throw
  both pays points and reorders a screen.
- **Undated objects have no position.** A one-shot planet with no day/time, or a
  repeating planet whose schedule is exhausted, needs a rule.
- Nothing limits repeated throws, so D-59 is farmable.

**Status:** decided by founder.

---

## 2026-11-26 — The score keypad takes 1–999 and cannot be submitted empty

**Decision.** Three digits maximum, **1–999**. Zero is not offered as a value. The
panel cannot be dismissed by submitting nothing.

**Why.** Founder.

**Consequences.**
- The keypad omits a `0` key, or `0` produces no input. One of those two, decided at
  build.
- No error state is needed (D-56): the only impossible submit is empty, and the
  affordance for "enter a number" handles it.
- The recorded score is always ≥ 1, so a zero can never be mistaken for "no score".

**Status:** decided by founder.

---

## 2026-11-26 — Only the first throw at a planet each day pays

**Decision.** **The first throw at a given planet on a given day pays.** Further
throws at the same planet on the same day are **unlimited**, and only the first one
carries the day's payment.

**Why.** Founder. It answers the farming problem D-59 and D-61 opened: a repeating
planet survives, so without this rule a minute of swiping is unlimited points.

**Supersedes.** D-59's "**every** dub at a streak planet pays 1.5". D-59's other
content stands — totals still carry halves and points are still stored as
half-points.

**Consequences.**
- **The dim state (D-49) is now meaningful, not decorative.** A planet is dimmed
  because it has already paid today.
- Points per day are bounded by *the number of planets*, not by thumb speed. That is
  a real economy constraint and the first one the app has.
- Payout is a **per-planet-per-day fact**, so it must be derivable from stored data:
  the day key of the first throw at that planet.
- **Still open: what a later throw pays.** 1 point, or nothing. Both were in the
  option text and neither was chosen explicitly. Unresolved and next.

**Status:** decided by founder.

---

## 2026-11-26 — The streak number flashes on extension and on touch, never on a break

**Decision.** The planet shows the streak number in two situations only:

1. **At the throw that extends the streak** — the same beat as the impact.
2. **When the planet is touched** — a peek, in place.

A broken streak does **not** announce itself on the planet spontaneously.

**Why.** Founder.

**Consequences.**
- The system has **no persistent streak chrome and no unsolicited bad news**.
- D-51's requirement that a reset be "visible on the planet" is satisfied **only
  through touch**, and durably through the card (D-60). That is the resolution.
- Two display moments, possibly two animations, both undesigned.

**Status:** decided by founder.

---

## 2026-11-26 — Undated planets sort above every dated one

**Decision.** In the next-due ordering (D-61), a planet with no day/time **floats
to the top**, above everything scheduled.

**Why.** Founder. An undated planet is always available, so it is always the most
immediately present thing on the screen.

**Consequences.**
- Position in Plans no longer reads as "when", because the top of the list is
  "anytime". That is a deliberate contradiction to design around.
- The undated group also means a card's position can change the moment a date is
  added or removed.
- Undated planets exist, therefore the new-plan form must allow an empty day/time.
  Whether that is the default or an explicit choice is undesigned.

**Status:** decided by founder.

---

## 2026-11-26 — Dismissing a gate cancels the whole throw

**Decision.** Abandoning either gate panel **cancels the throw**: no points, nothing
logged, and the dub is gone. Starting again costs two swipes.

**Why.** Founder.

**Consequences.**
- A gate is a commitment, not a form. This is a deliberate sink of effort and the
  first place the app takes something away without any recovery.
- Nothing partial is ever written: no dub, no photo, no score, no point, no log row.
  The cancel must therefore happen **before** any write, or be rolled back.
- Combined with D-57, a doubly-gated throw can be lost on the second panel after
  the photo was already taken. The photo is discarded with it.
- No undo (D-46). Consistent.

**Status:** decided by founder.

---

## 2026-11-26 — A later throw at the same planet pays nothing

**Decision.** A planet pays **once per day and that is the whole payment**. Any
further throw at the same planet on the same day pays **0**.

**Why.** Founder. The economy is "how many planets did you show up for", not "how
fast can you swipe".

**Consequences.**
- **Daily maximum score = Σ over that day's hit planets of 1 or 1.5.** Not
  unbounded. This is the first real constraint the economy has.
- The dim state (D-49) is literal: a dimmed planet is a spent planet.
- Points can only come from **first throws**, so every payout must be able to answer
  "was there an earlier throw at this planet on this day key". If that question is
  answered from stored throws, the rule is free.
- Together with D-46, a mis-throw is now doubly costly: it spends the *wrong*
  planet's only payment for that day, and a later correct throw at your real target
  still pays, because that planet is untouched. Nothing here is fixed or undone.

**Status:** decided by founder.

---

## 2026-11-26 — The Shop holds points and logs, nothing else, in v1

**Decision.** In v1 the Shop tab contains **the lifetime total** and **the log**. No
goods, no thresholds, no unlocks.

**Why.** Founder. Points are a score (D-36), so there is nothing to buy them with, and
the description's "things to buy with points" is not v1.

**Consequences.**
- The "Shop thresholds" item is **removed from the open list**. The Shop becomes a
  stats and archive surface, however it is named.
- The wording conflict between DESCRIPTION ("buy with points") and D-36 is now
  settled in favour of D-36 for v1, and the description keeps its original text with
  the flag it already has.
- Nothing in the app depends on a purchase ever existing, so this is revisitable
  without breaking anything.

**Status:** decided by founder.

---

## 2026-11-26 — The new-plan form opens on today, and the date can be cleared

**Decision.** The form is **pre-filled with today's date**. Clearing the date is an
explicit action, and produces an undated planet, which floats to the top of Plans
(D-65).

**Why.** Founder. Most plans are for today or soon; undated is the exception and
should cost a deliberate act.

**Consequences.**
- One control must exist whose only job is "no date". It is a control the form does
  not otherwise need.
- A time with no date is a third state to resolve: is time clearable on its own.
  Undesigned.
- The form's default state is itself a design (a form that is valid on open is a
  form you can submit blind, and the copy flag "skip em for now" suggests exactly
  that in onboarding).

**Status:** decided by founder.

---

## 2026-11-26 — A scheduled day never restricts a throw

**Decision.** A planet's day and time **never** stops a throw. Any planet, any
time, always.

**Why.** Founder. Confirms D-27 and closes the question of whether the loop gains a
refusal state.

**Consequences.**
- The schedule's only jobs are: **place it on the calendar**, **set its position in
  Plans** (D-61), and nothing else. It is not a lock and not a due gate.
- A planet scheduled for Tuesday can be paid on Sunday, and again on Monday — the
  payout rule (D-63) is per day, not per scheduled occurrence, so an unthrown
  Tuesday costs nothing and a Sunday throw is worth full price.
- "Overdue" never needs to exist as a state. Nothing is late, because nothing was
  ever due.
- The app has **no possible error state for a throw**, which is why no throw needs a
  refusal design anywhere.

**Status:** decided by founder.

---

## 2026-11-26 — Deleting a planet keeps its dubs in the log

**Decision.** Deleting a planet removes **the card and the planet**. Its dubs stay
in the log.

**Why.** Founder. The log is the archive (D-36's own framing: the only place history
survives).

**Consequences.**
- **A log row must not depend on the planet still existing.** So the row stores the
  planet's name (and colour) as it was at the time, or the planet is soft-deleted as
  a tombstone row. One of those two; the second keeps queries working.
- The score-history button (D-54) queries by planet; for a deleted planet there is
  no card to open it from, so the log is the only route. Same shape as D-55.
- The lifetime total is unaffected. Points were earned; deleting the planet does not
  take them back.
- A deletion gesture, a confirmation and its copy must now exist. Undesigned.

**Status:** decided by founder.

---

## 2026-11-26 — Plans are editable; recorded history is frozen

**Decision.** A plan is **editable after creation**. Edits take effect from then on.
Anything already recorded keeps what it recorded.

**Why.** Founder.

**Consequences.**
- Anything the log shows about a planet must be **snapshotted at throw time**, not
  read live: title, colour, and any gate result. Otherwise renaming a planet silently
  rewrites history.
- Repeat, streak, gate flags and schedule can all change mid-life, so payout rules
  (D-63) must be evaluated against the state at throw time, not today's state. The
  simplest safe rule: the dub records what it paid.
- Colour is editable too, which means a planet can change colour without its past
  dubs changing. Consistent with "history frozen".
- No edit is destructive, so no edit needs an undo. Consistent with D-46.

**Status:** decided by founder.

---

## 2026-11-26 — Every throw at the sun pays 1, with no daily limit

**Decision.** The sun pays **1 point per throw, always**. The once-a-day rule
(D-63, D-67) applies to **planets only**. The sun is never spent and never dims.

**Why.** Founder. It also matches the description's own line — "every dub taken is
worth 1 point, whether it is thrown at the sun or at a planet" — and the onboarding
count of 2 (sun throw, then the `test` planet).

**Supersedes.** The description's "every dub is worth 1 point" holds **only** for
the sun and for the first throw at a planet each day. D-67 is the exception.

**Consequences.**
- **The sun is an unlimited source of points.** Two swipes, one point, no cap, no
  cost — as the description says: "infinitely repeatable, no limit and no cost".
- Therefore the lifetime total measures **activity**, and planet check-ins (1 or
  1.5) are a minority of it. The 1.5× is worth less the more the sun is used.
- D-63's "daily maximum = Σ of planets hit" is **false for the total**. It is true
  only for planet-sourced points. The daily ceiling claim in D-63 is corrected here.
- The log receives dubs that have **no planet**, forever. That is a layout problem
  (rows without a name or a photo) and a growth problem (thousands of rows).
- No refusal, no cap, no error state. Consistent with D-70.

**Status:** decided by founder.

---

## 2026-11-26 — A planet's kind is not asserted by the app

**Decision.** A one-shot planet is **neither a task nor a goal**. It names whatever
the user wants, and **the app's copy never asserts either reading**.

**Why.** Founder. The tension between "one dub completes it" and "a goal takes time"
is resolved by refusing to resolve it.

**Consequences.**
- Field labels, placeholder text and empty-state copy must all be
  **kind-agnostic**. No "what do you want to achieve", no "task".
- `PLAN.md` may not describe a one-shot planet as a goal or a task anywhere.
- This makes the copy harder, not easier: neutral wording that still reads as
  written by a person is a constraint on the copy pass.

**Status:** decided by founder.

---

## 2026-11-26 — The calendar shows plans, and marks the ones that were hit

**Decision.** The calendar shows **scheduled plans only** — not dubs as separate
entries. When a dub is thrown at a scheduled plan, **that slot is marked** as having
received one, and the mark **links to the log**.

**Why.** Founder.

**Consequences.**
- The calendar is a plan of intent with evidence on it, not a diary. Dubs thrown at
  **undated** planets never appear on the calendar at all.
- D-70 lets a Tuesday plan be hit on Sunday, so the mark's position and the throw's
  date can differ. **Which cell carries the mark is unresolved.**
- A mark that "links to the log" makes the calendar a second entry point to the
  archive, alongside the Shop's log list.
- A repeating plan's slot recurs, so "marked" is per occurrence, not per planet.

**Status:** decided by founder.

---

## 2026-11-26 — Twenty-five planets, maximum

**Decision.** The app holds at most **25 planets**.

**Why.** Founder.

**Consequences.**
- Orbit layout only ever has to work for N ≤ 25 — a bounded problem, and the reason
  "orbit maths with many planets" is no longer open-ended.
- Reaching the cap needs a state: what `new plan` does at 25. Undesigned.
- The cap counts live planets. One-shots and repeating planets compete for the same
  25, so completing or deleting is the only way to make room.
- It also bounds the daily planet-sourced maximum: at most 25 × 1.5 = 37.5 a day
  from planets, plus unlimited sun points.

**Status:** decided by founder.

---

## 2026-11-26 — The streak multiplier steps up at milestones

**Decision.** The streak multiplier is **not flat**. It **steps up at milestones** —
discrete jumps, not a gradual rise. The description's "gradually increasing" refers
to this ladder, and its `1.5x points` label shows the **current** value.

**Why.** Founder. It is what the description said all along; D-25 and D-59 had
flattened it to 1.5.

**Supersedes** D-25's flat 1.5× and D-59's "every dub pays 1.5" (already partly
superseded by D-63).

**Consequences.**
- **The ladder itself does not exist yet** — neither the thresholds nor the values.
  It is the one number in the economy that is still missing.
- The payout per planet per day is now `1 × current multiplier`, so a planet can pay
  1.5, 2, 3 and so on. Half-point storage (D-59) still covers every `.0`/`.5` case;
  a ladder with a `1.25` step would not.
- The multiplier at the moment of a throw must be **snapshotted into the dub**
  (D-72), or editing the streak toggle would rewrite history.
- The label on the card is now **variable text**, not a constant string.

**Status:** decided by founder. Ladder values open.

---

## 2026-11-26 — The calendar mark sits on the due day and states when it was hit

**Decision.** The mark is on the plan's **scheduled day**. It does not merely say
"hit" — it **says when the dub was actually thrown**, which may be another day.

**Why.** Founder. Resolves D-75's ambiguity without inventing a second marker.

**Consequences.**
- A late or early throw is legible as **one mark carrying a date**, not two markers.
- The calendar therefore needs a small piece of text or a date within the mark, which
  is more than a dot. Its size in a month cell is a layout constraint.
- The link to the log (D-75) is now a link to a specific dub, not to a day's list.

**Status:** decided by founder.

---

## 2026-11-26 — At 25 planets, `new plan` asks you to free one first

**Decision.** The cap is enforced at the **button**. Pressing `new plan` at 25 planets
produces a message asking the user to **complete or delete a planet first**. No sheet
opens.

**Why.** Founder.

**Consequences.**
- This is **the first refusal in the entire app.** Every other interaction is
  permissive (D-70, D-73, D-56). It therefore carries unusual weight and needs copy
  the founder writes, not the assistant.
- Nothing else in the app ever explains a limit, so this message is the only place
  the 25 is ever stated to the user.
- Once a planet is freed the user starts again from the button; there is no
  half-open sheet waiting.

**Status:** decided by founder. Copy open.

---

## 2026-11-26 — Sun throws are collapsed into one row per day

**Decision.** The log records **one row per day** summarising that day's sun
throws, rather than one row per throw. Planet dubs keep individual rows.

**Why.** Founder. Otherwise unlimited sun throws (D-73) would bury the log.

**Consequences.**
- The log has **two row kinds**: a dub that hit a planet (individual, may carry a
  photo and a score) and a day's sun throws (aggregated, carries a count).
- Whether the summary row expands into individual throws is unresolved. If it does
  not, a sun throw's *time* is lost — only the count survives.
- Sun dubs carry nothing by definition (no planet, so no gate), so the row has no
  photo and no score. It is the only row kind with no planet name.
- The count is per day, so it is another day-keyed fact derived on read (D-50).

**Status:** decided by founder. Expansion behaviour open.

---

## 2026-11-26 — The multiplier ladder is 1.5 → 2 at 7 → 3 at 30, and stops at 3

**Decision.** Three rungs. `1.5×` from the start of a streak, **`2×` at a 7-day
streak**, **`3×` at a 30-day streak**. It **stops at 3×** — nothing beyond 30 days.

**Why.** Founder, choosing the fast ladder: felt inside the first week, ceiling inside
a month.

**Consequences.**
- The planet-sourced ceiling is **25 planets × 3 = 75 a day** at the very best case,
  and only if all 25 are 30-day streaks. Sun points are still unlimited (D-73).
- The ladder is indexed by **streak length in days**, which is a derived number, so
  the multiplier is a pure function of `(streak, streakOn)` and never stored.
- The description's `1.5x points` label is the **first rung only**; the label must be
  variable (see D-83, which makes the first day `1×`).

**Status:** decided by founder.

---

## 2026-11-26 — Weekly plans have no streak at all

**Decision.** The `streak` toggle is **not available to a weekly plan**. A weekly
planet always pays 1. There is no weekly streak and no multiplier for one.

**Why.** Founder. It removes the question of what a weekly streak would even count.

**Narrows D-32.** Streak is no longer "available when repeat is on" — it is
available **only when repeat is daily**.

**Consequences.**
- The new-plan form has a three-state repeat (off / daily / weekly) and the streak
  toggle is only live in one of them. That is a conditional control, and its
  disabled appearance has to be designed.
- A weekly planet's payout is flat 1, forever, and its card never shows a streak
  number or a multiplier label.
- The 3× ceiling can only be reached by daily planets.

**Status:** decided by founder.

---

## 2026-11-26 — A break drops the multiplier to 1×, not 1.5×

**Decision.** A broken streak returns the planet to **`1×`** — no bonus. The ladder
then rebuilds: **2 consecutive days → `1.5×`**, then the normal rungs at 7 and 30.

**Why.** Founder. A break has to cost something real, and `1×` is below the 1.5× the
description labels.

**Consequences.**
- The effective ladder is: **streak 1 → `1×`; 2–6 → `1.5×`; 7–29 → `2×`; 30+ → `3×`.**
- So a planet pays **exactly what a non-streak planet pays** on the first day of any
  streak. The streak toggle earns nothing on day one.
- The `1.5x points` in the description is therefore the **second rung**, not the
  first. The card's label must be able to read `1x`.
- Whether a **brand-new** planet behaves the same on its first day (1×, not 1.5×) is
  not yet stated, and is the next question.

**Status:** decided by founder.

---

## 2026-11-26 — A collapsed sun row expands into its individual throws

**Decision.** The per-day sun row is collapsed by default and **expands to list every
sun throw that day, with its time**.

**Why.** Founder.

**Consequences.**
- Every sun throw **is stored with a timestamp**, despite the collapsed default. The
  collapse is presentation, not storage.
- The log therefore contains one row per throw in all cases, plus a grouping rule per
  day for sun throws. No record is lost anywhere in the app.
- An expanded day can be very long — 200 swipes is 200 rows. The expansion needs to
  cope with that.

**Status:** decided by founder.

---

## 2026-11-26 — The first day of any streak pays 1×

**Decision.** **Day one of any streak pays 1×** — a brand-new planet and a planet
recovering from a break are identical. `1.5×` arrives on day two.

**Why.** Founder. One rule, no exceptions.

**Consequences.**
- **The effective ladder:** streak **1 → `1×`**; **2–6 → `1.5×`**; **7–29 → `2×`**;
  **30+ → `3×`**.
- The `1.5x points` label in the description is the **second** rung. On day one the
  card must read `1x`, so the label is a variable and the first day of a streak is
  visibly worth nothing extra.
- A streak planet on day one pays exactly what a non-streak planet pays. The toggle's
  entire value is deferred by one day.
- The multiplier is a pure function of streak length, so it is never stored on the
  planet — but it must be snapshotted into each dub (D-72).

**Status:** decided by founder.

---

## 2026-11-26 — The targeting arc shows every planet; spent ones are dimmed

**Decision.** The arc contains **every planet**, always, in a stable order. A planet
already paid today is **dimmed**, using the same treatment as the planet itself.

**Why.** Founder. Nothing is ever hidden from targeting.

**Consequences.**
- The dim treatment (D-49) is now **one token rendered in three places**: the planet,
  the Plans card (D-58), and the arc segment. That is the strongest argument yet for
  designing it once, in the visual pass, before any screen is built.
- The arc can contain 25 entries and must scroll, so "the nearest few" in the
  description is a viewport, not a filter.
- Throwing at a dimmed planet is **allowed** — it pays 0 (D-67). So the arc must
  make a zero-value target selectable without pretending it is worth something.
- The dimmed planet and the dimmed arc segment must not diverge, because they describe
  the same fact.

**Status:** decided by founder.

---

## 2026-11-26 — A cold launch plays a short assembly sequence

**Decision.** Opening the app **cold** plays a **short assembly sequence** on the
System tab, then settles. Switching tabs does not replay it.

**Why.** Founder. It is the app's opening moment.

**Consequences.**
- The System tab therefore has two states: **assembling** and **at rest**.
- Everything on that tab must be expressible as a piece that arrives — the sun, the
  planets, the stars, the counter.
- It is a **motion** decision with a cost: it delays first touch on every cold launch,
  and it happens before the user can throw anything. Its duration is undesigned.
- It is the one sequence with no predecessor state, so it cannot be a transition
  between two layouts — it needs its own construction.

**Status:** decided by founder. Content and duration open.

---

## 2026-11-26 — Tapping the sun makes it react and opens nothing

**Decision.** The sun is **tappable but inert**: it plays a small reaction (a burst or
a wobble) and opens no surface.

**Why.** Founder.

**Consequences.**
- The avatar chosen in onboarding **cannot be changed** by this route. Whether it can
  be changed at all is now a Profile question.
- The sun is a target, a picture and a toy. Three roles, none of them navigation.
- No card, no sheet, no navigation from the app's most central object — which means
  the System tab has exactly one way out: the tab bar.

**Status:** decided by founder.

---

## 2026-11-26 — Profile is deferred

**Decision.** The Profile tab is **not designed now**. It stays in the tab bar and
its contents are undesigned.

**Why.** Founder. Nothing in the loop depends on it.

**Consequences.**
- Five tabs, four of them specified. Profile is a shipped empty room until it is
  described.
- **The avatar cannot be changed anywhere** (D-88). The colourway chosen in
  onboarding is permanent for the life of the data. If that is not acceptable, the
  only place it could live is this tab.
- Anything that must exist for submission — a privacy-policy link, credits, version —
  currently has no home either. That is a shipping dependency, not a design one.

**Status:** deferred by founder.

---

## 2026-11-26 — The tab keeps the name Shop

**Decision.** The fifth tab's label stays **`Shop`**, even though it holds the total
and the log and nothing is for sale.

**Why.** Founder. The label is aspirational; the tab may grow into it.

**Consequences.**
- The app's navigation promises a thing that does not exist. This is a **deliberate**
  mismatch and must not be "corrected" by an implementer or a copy pass.
- The description's original line — "will eventually hold things to buy with points"
  — remains the only account of the tab, and D-68 remains what v1 does.
- The other four labels must fit the same rhythm as a four-letter word with a
  commercial meaning.

**Status:** decided by founder.

---

## 2026-11-26 — When every planet is spent, nothing happens

**Decision.** With every planet paid for today, the System tab does **nothing**. The
dim state (D-86) is the entire signal. No message, no reaction, no summary.

**Why.** Founder.

**Consequences.**
- The app has **no "well done" state and no "nothing left" state.** The dimmed
  system is the whole vocabulary, which makes the dim treatment the single most
  important piece of visual state in the app.
- A user with everything spent still has the sun, which always pays (D-73). So the
  screen is never inert, only unrewarding.
- No copy is needed for a completed day. That is one fewer string than planned.

**Status:** decided by founder.

---

## 2026-11-26 — Onboarding plays once per install

**Decision.** Onboarding plays **once per install**. There is **no in-app route** to
see it again, and no data is wiped by replaying it.

**Why.** Founder. Asked whether "once forever" and "once per install" were the same
thing — they are not, and this is the second.

**Consequences.**
- The flag is **local, not synced**. Reinstalling replays onboarding **over restored
  data**, because planets and points come back from iCloud (D-10). A user with 30
  planets and a 40-day streak would be taught the loop again.
- Onboarding's own script assumes a blank slate — it creates a `test` planet and ends
  with 2 points. On a restore, that is a demonstration **on top of** real data, and
  the counts it shows would be wrong.
- **This needs one decision:** whether the flag syncs (never replays) or the replay
  is tolerated. It is the only place where an onboarding assumption meets restored
  state.

**Status:** decided by founder. The restore interaction is open.

---

## 2026-11-26 — No assembly sequence: everything fades in quickly

**Decision.** The app has **no assembly sequence**. On launch the screen **fades in
quickly** and that is the whole opening.

**Why.** Founder. Reverses D-87 the day it was decided.

**Supersedes** D-87 entirely.

**Consequences.**
- The System tab has **one state, at rest**. Nothing arrives, nothing is constructed,
  no piece is choreographed. What was a two-state screen is now a single one.
- The only motion on arrival is a **fade**, which is the cheapest possible motion and
  the one that survives every later decision about the sky, the orbits and the sun.
- One duration to choose, in the motion pass: how fast "quickly" is.
- Nothing on launch competes with the first frame of the app, so time-to-first-throw
  is unaffected by anything decorative.
- Tab switches are **not** faded. The fade belongs to launch only.

**Status:** decided by founder.

---

## 2026-11-26 — Onboarding never replays over restored data

**Decision.** Onboarding plays **when the app has never been onboarded**, and never
again — including after a reinstall on the same iCloud account. The "has onboarded"
flag **travels with the data**, not with the device.

**Why.** Founder. Corrects D-92, which had made the flag local and therefore replayed
the nine beats on top of restored planets and points.

**Narrows D-92.** D-92's "once per install" is replaced by "once per iCloud identity".
The flag is stored in the synced store.

**Consequences.**
- **The first screen cannot be chosen until the sync state is known.** On launch the
  app must find out whether the flag exists before it can decide between onboarding
  and the app. With D-93 that means: fade in, resolve, then show one or the other.
- A restoring user must **never flash onboarding first**. So the resolution has to
  happen behind the fade, and the fade must not end before it is resolved — or the
  first frame is a guess.
- A device with **no iCloud account** has no way to learn it was onboarded before, so
  a reinstall replays it there. That is now the only replay path, and it follows from
  D-10 rather than being chosen.
- Deleting the app and the iCloud data both reset it, which is correct: there is
  nothing to restore.

**Status:** decided by founder.

---

## 2026-11-26 — The second swipe is the shot; a gate stops the dub until a third

**Decision.** The throw is completed by a **second upward swipe**, not by lifting a
held thumb. The full sequence:

1. **Swipe up** — the `W` diamond rises.
2. **Hold** — the arc opens. The thumb is still down.
3. **Aim** — slide along the arc; the selection follows the thumb. Nothing is thrown.
4. **Swipe up again** — the dub is **launched** at the selected target. This is the
   second swipe, and it is what "two swipe ups" always meant.
5. **If the target has a gate** — the dub does not arrive. The gate appears, the user
   satisfies it (camera then score, D-57), it pops away.
6. **Swipe a third time** — the dub completes its flight and lands. Points at impact
   (D-35).

Without a gate, step 4 is the landing: the burst, and the point, at once. Without a
hold, step 4 throws at the **sun**.

**Why.** Founder. It resolves the one inference left in the model, and it makes the
description's own sentence literal: "after the second swipe the user must satisfy the
gate, then swipe a third time to launch it and receive the points" (DESCRIPTION Part 2).

**Supersedes** the "on release the dub flies" reading of DESCRIPTION §S6 and the
**(inferred)** flag in `PLAN.md` §3. "Release" in S6 means *completing the second
upward swipe*, not lifting the finger.

**Consequences.**
- **A hold is not a throw.** Holding is a state you can enter and leave, and the
  aiming happens with the finger down. That is why the arc can "scroll round with the
  thumb" — the thumb never leaves.
- Every throw therefore has **exactly two or exactly three** up-swipes. No other
  counts exist.
- A gated dub is **in flight and stopped** between steps 4 and 6 — a state the dub has
  never had before, and one the gate screens have to show.
- Cancelling at the gate (D-66) cancels a dub that is already launched, not one still
  in the hand. Nothing lands, nothing is written.
- The gesture is now fully specified: `swipe · hold · aim · swipe · gate · swipe`.

**Status:** decided by founder.

---

## 2026-11-26 — A planet that pays nothing opens no gate

**Decision.** If the target planet **already paid today** (so the throw is worth 0,
D-67), its gate is **skipped entirely**. The dub lands on the second swipe, with no
camera, no keypad, no third swipe.

**Why.** Founder. Three up-swipes and a camera for zero points is not a thing the app
should ask.

**Consequences.**
- A gate is **the price of a payment**, not part of what it means to throw at a
  planet. No payment, no gate.
- **Payout is decided at launch, before the dub lands.** The app has to answer "will
  this pay?" at the moment of the second swipe — which it can, from the day key and
  the target's throws (INV-001).
- So a gated planet has **two possible throw lengths**: three swipes while it pays,
  two swipes once it is spent. Both are legal, and the same gesture produces them.
- The arc does not need a second kind of dimming: the dim already means "pays 0",
  and "pays 0" already means "no gate".
- The camera can therefore be reached at most **once per planet per day**.

**Status:** decided by founder.

---

## 2026-11-26 — Leaving the app mid-gate cancels the throw

**Decision.** A dub stopped at a gate is **cancelled if the app goes to the
background** — including an incoming call or a swipe to another app. Same outcome as
dismissing the panel (D-66).

**Why.** Founder.

**Consequences.**
- There is **no persisted stalled-dub state.** The in-flight dub lives in memory only
  and dies with the foreground.
- Nothing partial is ever written: no dub, no photo, no score, no point, no log row —
  so the write happens at the landing, not at the launch.
- A phone call during a camera gate loses the throw. Accepted.
- This makes the gate a **ten-second commitment with no resume**, which is the same
  bargain D-66 already struck.

**Status:** decided by founder.

---

## 2026-11-26 — The two gates are not the same kind of panel

**Decision.** The **camera gate is full-screen** — the scene behind it is gone. The
**score gate is a sheet over a scrim** — the sun, the counter and the planets stay
faintly legible behind it.

**Why.** Founder. Two different jobs, two different weights.

**Consequences.**
- The app has **two gate treatments**, not one component with two contents. They
  share a purpose and nothing else.
- The camera hides the stalled dub; the keypad does not. So the "your dub is still in
  the air" reassurance exists in one gate and not the other — and the sequence camera →
  score means the user sees the dub again only on the second panel.
- The visual pass must design **two panels**, and the switch between them is a
  full-screen panel dismissing onto a sheet. That transition is undesigned.

**Status:** decided by founder.

---

## 2026-11-26 — The dub stops part-way on the second swipe and resumes from there

**Decision.** Aiming at a planet does **not** send the dub any further than the hand:
it stays close while the arc is open. The second swipe launches it **part of the way**
toward the planet, where it **stops** at the gate. The third swipe flies it **from
where it stopped** — the remaining distance only.

**Why.** Founder. The throw is one flight with a pause in it, not two throws.

**Consequences.**
- The second-swipe flight is a **short leg**, not the full distance. That distance is
  a motion value to design.
- The stalled position is **wherever the dub got to**, which is in the air between the
  hand and the planet — so the gate's appearance has to be legible against that.
- Resuming covers **only the remaining distance**, so a fast, close planet has a very
  short third leg and a far planet a longer one. The third swipe therefore does not
  look identical for every planet.
- Nothing about the flight is stored: the whole thing lives in memory (D-97).

**Status:** decided by founder.

---

## 2026-11-27 — Design structure runs in a fixed surface order, the System first

**Decision.** The structure pass (artifact 2, box wireframes) runs in one fixed
order: **System → the two gate panels → the planet card → the Plans cards → the
create-plan form → Calendar month and day → Shop and the log row → the
score-history sheet → the empty, capped, no-iCloud and first-launch states → the
Profile placeholder.** The System surface is planned **before** the gate panels,
reversing `PROGRESS.md`'s previous ordering. Inventory (artifact 1) and flows
(artifact 1b) precede all of it, per `PROCESS.md` §2c. The packages, owners and
exit criteria are `PROCESS.md` §2d (WP-0…WP-11).

**Why.** The gate panels hang off the System composition. D-99 puts the stalled
dub "wherever it got to", which is meaningless until the arc's radius, the sun's
position and the screen's thirds are fixed — so planning a panel first designs
against a composition that does not exist, and the panel then argues for one.
That is precisely the failure D-23 was written for. The previous ordering also
inverted §2c, which puts inventory and flows before per-screen structure.

**Consequences.**
- The **System wireframe is the gating artifact** for WP-4 onward: arc geometry,
  sun position, counter position, tab bar and the stall point all land there.
- The two gate panels are designed **together in one pass**, because D-98 makes
  them two treatments of one purpose and the transition between them is undesigned.
- The surface order applies **only** to the structure pass. The inventory, flows,
  tokens, state matrix and copy passes remain whole-app, in §2c's order.
- Changing this order now needs a new entry, not a preference.
- It makes the D-23 / D-40 deadlock explicit (`PROCESS.md` §2d): nothing in
  WP-3…WP-9 can be judged by the founder until something renders.

**Alternatives.** Gates first, as `PROGRESS.md` had it — rejected, for the reason
above. Tokens first — rejected, because a token chosen before the layout exists
gets re-chosen (§2c). All surfaces in parallel — rejected: one writer, one order.

**Status:** decided by the assistant. Method, not product; no founder sign-off
needed. The `PROGRESS.md` "Next" list is rewritten to match in the same change.

---

## 2026-11-27 — Onboarding runs on the System composition, without chrome

**Decision.** The nine onboarding beats take their two dubs on **the System
composition itself** — the same sun, arc, planet and burst the loop uses — with the
tab bar hidden and no navigation. Onboarding is not a separate loop, a separate
surface, or a second implementation of the throw.

**Why.** `PLAN.md` §6 has the script taking a dub on S3 and a throw at the born
planet on S6, with the arc showing `me` and `Test` segments (C-018, C-019), and
`PLAN.md` §4 already hides the tab bar for all of onboarding. So the script already
describes the System surface. INV-010 ("nothing outside the System tab can create a
dub") contradicted it in writing, which made a builder's first question — *where
does this screen live?* — unanswerable.

**Alternatives.** A separate, simplified onboarding gesture — rejected: two throw
implementations is the drift `PROCESS.md` §5's token gate exists to prevent, and the
founder's script shows the real arc. Onboarding inside the tab bar with the chrome
hidden per-screen — rejected: D-24's tab bar is a shell, not a per-screen flag.

**Consequences.**
- The System surface must therefore be buildable with **zero planets** and with the
  counter at 1, and it must render with the tab bar absent (the register's "first
  launch" state, `PLAN.md` §8 #10, is the same code path).
- INV-010 is restated as the System *composition*, not the System *tab*.
- Whatever the onboarding planet carries — gates or none — is now a question about
  one planet's fields, not about a separate screen. **Open, founder's:** the script
  says "a gated-looking throw", but D-96 opens a gate only when the target still owes
  a payment *and* has a gate, so the beats differ depending on the demonstration
  planet's toggles. Two readings: both gates on (the three-swipe path is taught), or
  no gates (only the two-swipe path is taught, and "gated-looking" is visual).

**Status:** decided by the assistant — structural, following from D-24, D-95 and the
founder's own script. The demonstration planet's gate fields remain the founder's.

---

## 2026-11-27 — Copy is elicited inside each structure package, in three tiers

**Decision.** The strings for a surface are drafted **in the same package and the
same change as its wireframe**, not in a final pass. `PROCESS.md` §2d lists the
tiers. Every string is drafted as a **forced choice of two** wordings that differ in
one dimension, with the cost of each option stated beside it. Tier A strings — the
ones whose length or count decides layout — must exist **before** the wireframe of
the screen that holds them: tab names, form labels, the gate panels' verbs, the cap
refusal, the multiplier labels, the delete confirmation.

**Why.** Layout is a function of string length. Scheduling copy last (WP-10) means
every string arrives after its box is frozen, leaving two bad outcomes: the layout
reopens, or the wording is bent to fit a box nobody chose for it. The cap refusal is
the clearest case — D-79 makes it the only refusal in the app, and it must fit
`new plan` at the cap in WP-6 without re-cutting the form. Founder wording also gets
more specific when it is elicited against a named box than against a blanket "write
all the copy" ask.

**Alternatives.** One final copy pass — rejected for the reason above; it was
`PROCESS.md` §2d's WP-10 before this entry. Assistant writes all copy — rejected by
D-39. Founder writes all copy up front, blind — rejected: without the screens it
produces strings that fit nothing, which is how the `1.5x points` label went stale
in the first place (D-77, D-81).

**Consequences.**
- WP-10 becomes a **sweep**: one voice across strings already drafted, plus the four
  that belong to no surface (the cap refusal's buttons, the privacy link, credits,
  the version number).
- The founder is asked for copy **six times instead of once**, ~15 minutes each.
  That is the whole cost, and it is paid to avoid six layout reopenings.
- `COPY.md` gains a status per string (`none` · `draft` · `chosen`), and the pending
  table is worked from **per package**, not top to bottom.
- The cap refusal and the four multiplier labels must be final **before WP-5 and
  WP-6**, not at the end of the plan.

**Status:** decided by the assistant. Method only; every literal remains the
founder's (D-39).

---

## 2026-11-27 — The founder writes the copy and takes the design decisions

**Decision.** The founder writes all copy and takes the design decisions, rather than
adjudicating options the assistant puts in front of them. The assistant keeps
producing the artifacts — the inventory, the wireframe scaffold, the counted string
slots, the token structure — and records each decision when it is made.

**Why.** Founder direction, 27 Nov.

**Consequences.**
- `COPY.md`'s slots are filled by the founder; the assistant maps them and does not
  draft into them unless asked.
- A design decision is recorded like any other decision entry: date, what, why,
  status. No new machinery.
- D-42 and D-39 stand unchanged. Proposals remain available on request; they are
  simply not the default, and nothing is settled without the founder's word.

**Status:** decided by founder.

## 2026-11-27 — D-23 is narrowed: no surface before its wireframe, one built reference screen

**Decision.** No product surface exists before its box wireframe, its element-ledger rows
and its strings. One exception: the **System** surface may be built as real code and judged
provisionally, capped at three passes (D-41), and is not settled until the founder says so.
Throwaway **spikes** are permitted — one question, one render run, a stated deletion day,
one note surviving — and are deleted, never imported by the app.

**Why.** D-23's purpose is that no artifact argues for itself. A total ban also removed the
only way a visual decision can be judged (D-40, D-41, D-43, D-44): it produced a plan where
fourteen sessions of visual work could produce nothing the founder could look at. Of the
three exits written into `PROCESS.md` §2d, A (throwaway specimen) and B (one provisional
built screen) answer different questions at different scopes, so neither alone was right.
The playbook has carried a throwaway tier since the beginning (±2 days, decisions for rules
only), and Extreme Programming named the spike in 1999.

**Alternatives.** Keep D-23 as written (no artifact exists, no judgement happens — this is
where the project stalled). Lift D-23 wholesale (the D-22 failure: a built screen becomes the
decision). Design blind and judge at the end (every visual decision made twice).

**Consequences.**
- `PROCESS.md` §2c gains a seventh artifact: the Spike.
- One built screen exists before the build phase: the System reference screen.
- Everything else is still specified before it is built.
- Supersedes the "no artifact, ever" reading of D-23. D-22 stands.

**Status:** decided by founder (adoption delegated, 27 Nov).

## 2026-11-27 — Seven artifacts, and each one's definition of done

**Decision.** The design phase produces seven artifacts, each with a `done` that is checked
by reading, never by building:

| # | Artifact | Home | `done` |
|---|---|---|---|
| 0 | Element ledger | `USER-FACING.md` | every visible element listed and marked L/P/O/X |
| 1 | Screen & state inventory | `INVENTORY.md` | row has a wireframe, its strings, and an owner for every gap |
| 1b | Flows | `FLOWS.md` | every path drawn, no dangling arrow |
| 2 | Box wireframe + values sheet | per session | every element numbered, every value a number |
| 3 | Content inventory | `COPY.md` | every slot `chosen`, no two strings share a meaning |
| 4 | State matrix | `INVENTORY.md` | content extremes checked per surface |
| 5 | Token table | `design/tokens.md` | every value typed and `L` with a source |
| 6 | Spike | `samples/`, gitignored | one question answered, deleted on its stated day |

**Why.** The old bar was imported from the build phase ("builds, matches its baseline, uses
only token values"), which D-23 forbade — so no artifact could reach `done` and every status
was permanently `todo`. A phase needs a definition it can actually satisfy.

**Consequences.** `AGENTS.md` §2b's pass rule is re-scoped to the build phase. The
completeness bar in `PROCESS.md` §2c is unchanged and now checkable.

**Status:** decided by founder (adoption delegated, 27 Nov).

## 2026-11-27 — The order: language first, frozen on one rendered screen

**Decision.** Sessions run S0…S16 (`WORKPLAN.md`). Type, colour, space, radius, motion and
the chrome pack are decided **first**, on boards and one render, and are frozen before the
second surface exists. After that, no later session may introduce a new value — it may only
copy one from `design/tokens.md`. D-100's surface order is unchanged and is nested inside
this one: System first, then the gates, the card, Plans, the form, the Calendar, the Shop.

**Why.** The playbook's costliest measured failure is chrome decided after six surfaces
existed. The playbook's own freeze order says tokens before surfaces; `PROCESS.md` §2c said
the opposite; the token literature (DTCG 2025.10) is unanimous that the palette and the
semantic layer are fixed before components. All three agree once the question is stated
properly: tokens are chosen *against one rendered screen*, not before it and not after the
seventh.

**Alternatives.** Tokens last (as WP-8 had it — seven surfaces redrawn). Tokens first in the
abstract, without a render (values chosen by prose, re-chosen later).

**Consequences.** `PROCESS.md` §2d becomes a pointer to `WORKPLAN.md`. The eleven packages
survive as content inside the sessions, not as the order.

**Status:** decided by founder (adoption delegated, 27 Nov).

## 2026-11-27 — Copy splits by length-determinacy, and the founder writes every word

**Decision.** Copy has two classes, split by whether its length is knowable before the
layout exists:

- **Fixed-length labels** — tab names, gate verbs, save/cancel, calendar headers — are
  settled before the box that holds them, because their length *is* a layout constraint.
- **Sentences judged in place** — the cap refusal, the delete confirmation, the broken
  streak, every empty state — are settled with the box on screen, in the session that draws
  it.

The founder writes every string. The assistant does not draft wording: it states the **bare
minimum each slot must communicate**, in one line, and records the founder's words when they
arrive.

**Why.** Founder direction, 27 Nov, restating D-103 and correcting D-102. D-102's insight
holds — a card that fits a four-word title does not fit a fourteen-word refusal — but its
method (author every sentence before its box, as a forced choice of two) asked for the
hardest string in the app in the dark. D-102's estimate of six sittings was written when the
assistant could draft; it no longer applies.

**Alternatives.** Keep D-102 as written (the refusal authored blind). Assistant drafts two
options (founder declined: the words are his).

**Consequences.** `COPY.md` gains a `Must say` column, filled per session, never a draft.
D-102 is superseded; the tiering survives, restated by length rather than by letter.

**Status:** decided by founder.

## 2026-11-27 — One questions register, and the canon checks itself

**Decision.** Every open question lives in `QUESTIONS.md` with an owner column and the
session that cannot proceed without it. `PROGRESS.md`, `PLANNING.md` §8 and the `gap` rows of
`INVENTORY.md` point there and keep no copy. The canon's counts and invariants are computed
by `scripts/check.sh` (fails the commit) and handed off by `scripts/status.sh`; no count in
this repo is maintained by hand.

**Why.** Open questions had three homes and no owners, and eight quoted counts had already
drifted from the files they described (101 vs 103 decisions, eleven packages for twelve,
17 tier-A slots for 14 rows). Every drift was invisible; a script makes it visible in one
run, and a docs-only repo needs no toolchain to have one.

**Consequences.** `check.sh` runs clean today. A question that survives its session becomes
a named debt in `PROGRESS.md` with an owner and a cost.

**Status:** decided by founder (adoption delegated, 27 Nov).

## 2026-11-27 — The founder originates; the assistant compiles

**Decision.** The design phase is aimed at the founder's *generation*, not at the founder's
approval. Four rules follow.

1. **The run-throughs come first.** Before any per-screen work, the founder tells the app
   being used — the way one would describe last night. The prods are in `FLOWS.md` §1: a
   warm-up, four evenings (one that goes right; the day the dub was missed; the evening the
   System was full; the very first time), the long view, and the asides for the small
   disasters. From those tellings the assistant compiles the flows, the transitions (what each
   carries, what persists, what is recomputed) and one content list per surface — then reports
   back only the cells the tellings never reached. The state matrix survives as the
   **cross-check on the tellings**, never as their substitute.
2. **A correction arrives as another telling, not as a strike-through.** A compiled artifact is
   the assistant's to get wrong; the founder's reply is prose — "that's wrong, what actually
   happens is…" — and the compile is redone.
3. **Instrument values are not questions.** Typeface, scale, numerals, colour, spacing, radius,
   motion values and the shape of every artifact are the assistant's: one coherent provisional
   set (`P` in `design/tokens.md`), judged whole inside a rendered screen, overturned only by a
   composition that fails. The founder authors the **atmosphere** — a judgement about a whole —
   and does not rank twelve candidates two percent apart.
4. **A board shows wholes to argue with.** Two or three coherent readings of one screen at real
   values, one axis between them, plus an open slot that asks what is missing. Numbered
   candidate line-ups are retired for anything the founder must *author*; they survive only
   where the answer is genuinely one of two — wording, and a value with two credible answers.

**The metric.** Not founder minutes, which are the product. **Originating decisions per founder
minute.** The cost worth removing is *dead* founder time: minutes whose answer is arbitrary,
already the assistant's to make, or predetermined by the frame the assistant chose.

**Why.** Founder direction, 27 Nov: "whatever prioritizes me and my generation of ideas rather
than correction; authorship is the goal." Before this entry the plan had the founder ranking 47
token values before a screen existed, and placed the project's most authorship-dense artifact —
the 29 empty copy slots — last. D-106's "language first" also inverted cost: values that are
cheap and late-changeable were being decided before the structure that is expensive and early.

**Alternatives.** Drafts for the founder to strike out (rejected — it makes the assistant the
author of the frame and the founder its editor). Twelve-candidate boards everywhere (retired as
an authoring instrument). Tokens by founder pick (superseded for instruments; the founder may
still overrule any value, which is the point of judging it in place).

**Consequences.** `WORKPLAN.md` S1 becomes the stories, the provisional atmosphere and one
render; `FLOWS.md` is new and holds the four prompts and the compiled transitions;
`PROCESS.md` §2c gains the compile protocol and its pass order becomes story → flows →
structure → states → tokens → motion; `design/tokens.md` gains the assistant-`P` path; the copy
sweep shrinks to a gap-check, because sentences land with their boxes. Session numbering S0…S16
is unchanged, so every session reference in `USER-FACING.md` stands.

**Status:** decided by founder (27 Nov).

## 2026-11-27 — The standing prod: step-based narration, no fixed set

**Decision.** The founder communicates by **step-based narration**: what is on the screen, what
is touched, what happens, what is on the screen next — repeated until the sequence ends — plus
one question over the top of every narration: *what should exist on the screen that isn't there
yet?* This replaces D-109's "four tellings", which was an arbitrary fixed set, presented as if
the app could be told in exactly four evenings.

- **No fixed number of narrations, and no set anyone owes.** A narration is opened when the work
  reaches a surface or a state; the queue lives in `FLOWS.md` §2 and grows.
- **The assistant asks it, always, in the same shape**, before any board, wireframe or token is
  proposed for that surface — and at any point a question turns out to be about what *happens*
  rather than what is *chosen*.
- **The answer is transcribed verbatim before it is interpreted** (`FLOWS.md` §3), then compiled
  into transitions, per-surface content and open cells (§4).
- **Not literature.** No scene-setting, no mood, no tone, no prose is asked for. A step names
  things: this is on the screen, you press that, this appears.

**Why.** Founder direction, 27 Nov: "the whole '4 stories' thing is arbitrary, pls remove, but
still keep the same ideas about the way I will be most effectively able to communicate, which is
with step-based narration ... update the way you work with me to always prod me for everything
that should be going on." A fixed quartet also implied the app could be told once, at S1, when in
fact most states only become tellable once the surface in front of us exists.

**Alternatives.** The four fixed evenings (removed). A written spec from the founder (rejected:
it is not how they generate). A per-surface questionnaire (rejected: it yields opinions about
states instead of a sequence, and asks the founder to answer in the abstract).

**Consequences.** `FLOWS.md` becomes a living queue rather than a one-off prompt; D-109's rules
2–4 and its metric stand. `WORKPLAN.md` S1 becomes the atmosphere and one render, with N-01 — the
loop told step by step — as its input; every later session opens with its narration before any
other instrument. `AGENTS.md` gains §2c, *the standing prod*, so the habit is a session rule and
not a good intention.

**Status:** decided by founder (27 Nov).

## 2026-11-27 — The prod is contextual: the question is chosen, not recited

**Decision.** D-110's prod keeps its habit and loses its wording. **The habit is fixed — ask before
you propose. The question is not.** Every question is chosen from what the last answer left open,
along the sequence screen → action → consequence → next screen:

| The gap | The question |
|---|---|
| nothing known about this screen | what's on it right now, in the order the eye moves |
| an action named, its result not | what does that do — and then what |
| a result named, nothing visible said | what appears or changes, and where |
| a screen named, nothing leads out | what do you do next, or what does it do by itself |
| the sequence closes with no doubt raised | what should exist on the screen that isn't there yet |
| the founder trails off, or says "I don't know" | the neighbouring case — at zero, at 25, the failure, the cancel, backwards from the end |
| an answer contradicts a decision | name the decision, ask which is true |
| an answer is abstract | ask for the thing: what is on the screen when that happens |

**Rules.** One question at a time, in the founder's nouns (planet, dub, gate, sun, log), never in
design vocabulary. Never ask what a document already answers — quote the decision. Never a mood,
tone, feel or meaning question (D-39). Stop when the sequence closes: a closed sequence does not
need a fifth question.

**Why.** Founder direction, 27 Nov: "your method of prodding should be more contextual not static
but right idea." A recited template gets a recited answer, asks what the repo already knows, and
spends the founder's attention on the assistant's checklist rather than on the screen in front of
them.

**Alternatives.** The fixed four-question shape (superseded as a script; kept as the four *kinds*
of gap it covers). A per-surface questionnaire (rejected: same failure, longer). Open prompts with
no shape (rejected: D-110's reason — nothing gets compiled from an invitation to free-associate).

**Consequences.** `AGENTS.md` §2c becomes a table of gaps and a rule for choosing, not a script;
`FLOWS.md` §1 becomes "how I ask", with the sequence and the gap table; `WORKPLAN.md` S1 asks one
question at a time and closes with the existential one. D-110's queue, transcription and compile
rules stand.

**Status:** decided by founder (27 Nov).

## 2026-11-27 — The Xcode project is generated, never committed

**Decision.** The Xcode project is produced by **XcodeGen** from `apps/ios/project.yml`. The
`.xcodeproj` is generated on the CI machine and never committed; `.gitignore` already excludes it.

**Why.** A `.pbxproj` is a merge-conflict generator, and this repo is edited from three sides
(the founder, an assistant on Linux, CI on macOS). One declarative file that names the targets,
the sources and the settings is reviewable in a diff; the thing XcodeGen emits is not. It also
keeps the repo's rule that nothing is authored by a tool that only runs on one of the three
sides.

**Alternatives.** A committed `.pbxproj` (rejected: conflicts, and unreadable in review). Tuist
(rejected: heavier, needs its own manifest tooling, no gain at one target). Swift Package only
(rejected: an app bundle cannot be built from a package alone).

**Consequences.** `xcodegen generate` is a build step, so CI installs XcodeGen if the image does
not carry it. Settings that Xcode normally writes into the project live in `project.yml`
instead, and changing a build setting is a one-line diff.

**Status:** decided by assistant (27 Nov); technical.

## 2026-11-27 — The render is Tier A: `ImageRenderer` in a hosted test, no snapshot library

**Decision.** A render is produced by **Tier A** — SwiftUI's `ImageRenderer`, called from a
unit test hosted in the app, writing PNGs to `$RENDER_OUT` and publishing them as build
artifacts. No snapshot-testing library, and no stored baselines until a baseline has been judged.

**Why.** PLANNING.md §1.2: `ImageRenderer` draws text, shapes, gradients and their composites in
process, in seconds, with no simulator boot, and that covers everything this app is made of so
far. A snapshot library would add a dependency, a baseline directory and a pass/fail gate whose
authority nobody has granted — a render is judged by the founder (D-41), not by a diff. The test
asserts only that an image exists and is the size asked for, and it fails loudly if a view has
drifted out of Tier A (a material or a UIKit-backed control renders as a placeholder).

**Alternatives.** `swift-snapshot-testing` (deferred, not refused: it is the right tool once
baselines exist and a pass means something). Tier B simulator capture (needed only when a screen
uses materials or blur; nothing does yet). Screenshotting every screen per exchange (rejected:
machine minutes, D-44).

**Consequences.** Every screen that needs a blur, a material or a UIKit control moves to Tier B
and costs a simulator boot; that cost is now a reason to prefer shapes. `design-notes/values.md`
is generated from the tokens so the numbers beside a render are never typed by hand.

**Status:** decided by assistant (27 Nov); technical.

## 2026-11-27 — The render device is iPhone 17, pinned, at 402 × 874 × 3

**Decision.** Every render is captured at **402 × 874 pt, scale 3** — 1206 × 2622 px, iPhone 17 —
on the simulator named **iPhone 17**, in dark appearance, large dynamic type, `en_US`, with the
star field seeded so the picture is identical on every run.

**Why.** PLANNING §1.3: the iOS 26 image Codemagic offers has no iPhone 15, so the device we
*render* and the device we *support* are different problems (D-8 still stands). A pinned size
also makes a render comparable with the last one, and 1206 × 2622 is one of the App Store's
required screenshot sizes, so a good render is already usable as store art.

**Alternatives.** iPhone 16e (smaller, wrong for the size the App Store wants). Resizable
simulator windows (rejected: a render that changes size between runs cannot be compared with the
last one). Both a small and a large device per pass (deferred: doubles the cost of every pass for
a floor device that cannot be rendered anyway).

**Consequences.** The values sheet records the canvas. A layout that only works at 402 × 874 is
not yet proven at 390 × 844 (iPhone 15); that check waits for a device pass, and is named debt
rather than assumed.

**Status:** decided by assistant (27 Nov); technical.

## 2026-11-27 — Tokens have one machine home; the Markdown is its human view

**Decision.** `design/tokens.json` (DTCG) is the machine-readable truth. `scripts/gen-tokens.py`
generates `apps/ios/Sources/Design/Tokens.generated.swift` and `design-notes/values.md` from it.
`design/tokens.md` stays the human table, and `scripts/check.sh` fails when a JSON token has no
row there, when a `P` row there has no value in the JSON, or when the generated Swift is stale.

**Why.** Two homes for one value is the failure this project keeps naming; three (table, JSON,
Swift) would be worse. The table is what the founder reads and what the values sheet quotes, the
JSON is what the compiler reads, and the check is what stops them parting. It also kills hand-typed
values in the values sheet, which was `PLANNING.md` §3.9.

**Alternatives.** Tokens only in Markdown, parsed by script (rejected: a table is not a format;
the parser breaks on a note). Tokens only in JSON, table generated (rejected: the founder's review
surface would be generated prose with no room for the note or the decision that justifies a value).
Style Dictionary (rejected: a Node dependency for one file and five target groups).

**Consequences.** Adding a token is two edits, JSON then table, and the check names which one is
missing. A value that is not in the JSON does not reach the app; the render's few invented numbers
are listed as invented in `design-notes/values.md`.

**Status:** decided by assistant (27 Nov); technical.

## 2026-11-27 — Swift 6.2, main-actor by default, strict concurrency

**Decision.** `SWIFT_VERSION 6.2`, `SWIFT_DEFAULT_ACTOR_ISOLATION MainActor`,
`SWIFT_STRICT_CONCURRENCY complete`, deployment floor iOS 26 (D-21).

**Why.** PLANNING §2.4: default main-actor isolation is the setting that makes a SwiftUI app's
concurrency story legible, because nearly every type in a SwiftUI app is main-actor by nature.
Retrofitting isolation after the data layer exists is a refactor; setting it before the second
file costs nothing. Strict concurrency is on from the start for the same reason.

**Alternatives.** Swift 5 language mode with warnings (rejected: the warnings never get fixed).
Nonisolated default with explicit `@MainActor` everywhere (rejected: noise, and the wrong default
for this app).

**Consequences.** The persistence layer (SwiftData, PLANNING §2.1) will be the first place the
rule bites; it is written with an explicit actor boundary rather than being allowed to leak. Any
later file that wants to be off the main actor says so, once, in its type declaration.

**Status:** decided by assistant (27 Nov); technical.

## 2026-11-28 — Two text sizes, and only two

**Decision.** Copy is set at **17 pt body** or **22 pt statement**, and nothing else. Everything
that is not the wordmark or the counter uses one of the two: `continue`, plan titles, plan
descriptions, the sheet's field labels, state words, log rows, calendar marks, buttons — all
body 17. The narration lines ("To take a dub, swipe up twice") and a card's title are statement
22. The wordmark keeps its own size (28 pt), because a mark is not a text size; the counter keeps
64 pt, because a number read from arm's length is not copy. The 13 pt label and 12 pt caption
steps are deleted from the tokens.

**Why.** The founder, 28 Nov: *"the small text size for continue etc is way too small, sizes should
be almost totally consistent, just a normal text size (whatever is normal for copy/content in all
consumer apps) and the slightly larger size being used right now for statements"*. 17 pt is iOS's
own body size — the size Messages, Notes and Settings set a sentence at — so "normal" is not a
taste call. Five sizes on screens that carry one sentence was the fault: it made `continue` a
footnote, which is a hierarchy nobody asked for.

**Alternatives.** Keep 13 pt and adjust tracking (rejected: the complaint was the size). A third
size at 20 pt for secondary rows (rejected: "almost totally consistent" is two). Fold the counter
into body (rejected: the lifetime number is the one value read from a distance).

**Consequences.** The type specimen re-renders. Copy that only fitted at 13 pt now needs more room
or fewer words — that is a copy problem and goes to the inventory, not back into the scale.

**Status:** decided by founder (28 Nov); assistant picked the two values.

## 2026-11-28 — Text baselines sit on the 4 pt lines inside the 40 pt cell

**Decision.** A text baseline may only sit on a multiple of **4 pt**. The 40 pt cell lines are the
strong ones: ten 4 pt lines to a cell, every tenth landing on a cell line, and no baseline between
two of them. Line boxes are therefore exact 4 pt multiples — body 17/24, statement 22/28, wordmark
28/32, counter 64/68.

**Why.** The founder, 28 Nov: *"the grid heights should be the only possible baselines for text,
across the app"*. A strict 40 pt step forces 17/40 (a hole under every sentence) or 17/20 (1.18,
too tight); 4 pt is the step that lets the two sizes exist at their natural line heights while
every baseline stays a named position. It also makes every value a whole number of pixels at ×3.

**Alternatives.** Strict 40 pt (rejected: small text floats, and the founder's own 0.5-unit grid
labels imply halves are real). 20 pt half-step (rejected: 17/20 tight, 22/40 loose). Free line
heights (rejected: that is the thing being ruled out).

**Consequences.** A new type size must arrive with a 4 pt line box; a size whose natural line
height is not a 4 pt multiple cannot be added without superseding this entry. The page draws the
4 pt lines (`design-notes/index.html`, `B`), so a baseline out of place is visible rather than
argued about.

**Status:** decided by founder (28 Nov); assistant picked the step.

## 2026-11-28 — The sun is the user's icon, drawn in their colour

**Decision.** The word **sun** in this project always means *the user* — their chosen icon, the
colourway they picked (D-29), standing at the centre of the System. It is **never a literal sun**:
no amber, no yellow, no star, no sky. Every drawing of it uses the chosen colour and the same body
treatment a planet gets, at `Sun.diameter`. It therefore has no colour token of its own — `Sun`
holds only its highlight, diameter and position — and `color.sun.core` / `color.sun.limb` are
deleted. Read "sun" in the plan, the copy, the code or a screen name as "me".

**Why.** The founder, 28 Nov: *"on screen s6 the object in the middle of the screen visually changes
to a larger orange blob, but it should still be the blue sphere in (or whatever color the user chose
earlier) in the middle of the screen as the 'sun', not a literal sun"*. An orange disc says the app
has a sky and a star in it; a sphere in the user's own colour says the thing at the centre is them.

**Alternatives.** Keep an amber halo behind the user's sphere (rejected: any warm light reads as a
star, which is the reading being removed). Put the avatar glyph inside the sphere now (deferred:
there is no photo until the camera gate exists, D-52).

**Consequences.** S6 changes from an orange blob to the blue default sphere; the sun's burst is the
colourway, which D-29 already implied. The tab bar's `sun.max` glyph is a **placeholder** (S14 owns
the lexicon) but it is a literal sun on screen and will have to go when the glyphs are chosen.

**Status:** decided by founder (28 Nov); assistant carried it into the tokens and the render.

## 2026-11-28 — The dub is a wide lozenge: 200 × 120 pt

**Decision.** The `W` dub is **200 pt wide and 120 pt tall** — a lozenge, not a square turned 45°,
with the `W` upright. On S3 and S4 it sits in the horizontal middle of the screen, low on the
bottom, its foot `chrome.topAir` above the edge. Same object, same size, everywhere it appears,
including mid-flight on the arc (S6b).

**Why.** The founder, 28 Nov: *"the diamond holding the W needs to be 200px wide and 120 px tall,
placed in the horizontal middle of the screen but positioned low on the bottom"*. Read in the unit
the page is measured in — 1 px to the pt at life size — that is half the screen's width and just
under a seventh of its height. A square rotated 45° can only ever be as tall as it is wide, which
is why the shape had to become a rhombus with rounded corners rather than a rotated rectangle.

**Alternatives.** 200 × 120 device pixels (rejected: a third of the intended size, and no way for
the founder to have measured it that way on a life-size page). Keep the rotated square at 200 × 200
(rejected: too tall, and not what was asked).

**Consequences.** `dub.width` and `dub.height` are tokens; the `W` is set at 0.34 of the height.
On S6b the object is now much larger than it was, so the arc's composition needs its own look in
the next render — the dub may no longer read as *in flight* at that size.

**Status:** decided by founder (28 Nov); assistant carried the shape and the placement.

## 2026-12-06 — S2's statements hang left, on the one margin

**Decision.** S2's three statements are **left-justified at the gutter**, like every other screen in
onboarding. `COPY.md` C-006 said right-justified; that note was wrong and is corrected.

**Why.** The founder, 6 Dec, judging the render: *left*. Three separate sentences set flush right
give a ragged left edge with nothing to hang from, and S2 would be the only screen in the app whose
text runs to a right margin. The composition has one margin and it is the left one.

**Alternatives.** Right-justified on C-006's authority (rejected by the founder: it would cost a
re-render and make S2 an exception with no column of its own).

**Consequences.** Q-29 closes. `COPY.md` C-006 loses the claim. No redraw: the renders were already
left, so pass 3 stands as drawn.

**Status:** decided by founder (6 Dec).

---

## 2026-12-06 — Pass 3 is judged: both crowdings stand

**Decision.** The two compositions the founder was asked about are **kept exactly as drawn**. On
S3b the second line's baseline stays on line 8 with the sun's top on line 10 — 42 pt of air. On S4
the `new plan` pill's bottom stays 24 pt above the sun's top.

**Why.** The founder, 6 Dec, one word each: the 42 pt of air is *right*, and the pill's 24 pt is
*intentional*. The 42 pt is the same copy-to-object gap the other beats use, so the vertical rhythm
stays single; the pill is right-aligned while the sun is centred, so the 24 pt reads as one layer
standing behind another rather than as a collision. Both are now the number to hold, not a question
to re-ask.

**Alternatives.** Sun down to line 11 on S3b, or the pill up a line on S4 (both rejected at the
render).

**Consequences.** Pass 3 needs no fourth pass for these two cells. Three of the six items on
`PROGRESS.md`'s pass-3 table are closed; items 3, 5 and 6 remain the assistant's, at S3/S4/S14.
D-41's three-pass cap stays consumed and honoured.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — No third-party graphics runtime: the drawing stays native

**Decision.** Planetc ships **no third-party graphics or animation runtime**. The star field, the
orbits, the spheres, the arc and every onboarding beat are drawn in SwiftUI `Canvas`, `Path`,
`Shape` and gradients, plus SwiftUI shader effects if a still ever needs one. `research/RENDER-PATH.md`
is the record of why.

**Why.** The survey found no task this app has that a library performs. There is no rigged
character, no After Effects composition, no texture atlas and no artist in the loop — the whole
graphical surface is Swift that already exists and already renders. Against zero dependency cost,
Rive is +1.88 MiB download / +4.76 MiB installed (measured on a device-thinned app after its 6.27.0
release, 15 Sep 2026) and Lottie ships an ~8 MB XCFramework. More decisively, Tier A decides it:
`ImageRenderer` rasterises only "views that SwiftUI rasterizes directly", so Core Animation-composited
players snapshot as placeholders — Lottie survives only on its main-thread engine with 4.6.1's
`staticRendering` mode, and **Rive has no documented offscreen render path at all**, which means a
Rive screen could not be judged within D-41's three passes. A stack that cannot be reviewed is not a
light and versatile library; it is a blind spot.

**Alternatives.** Rive, on its Linux CLI (a text project, built offline and signed out) — the only
genuinely attractive option, and the one to revisit if hand-authored motion ever becomes a task with
no Swift answer. Spine, whose editor also runs on Linux and whose `renderToImage` is deterministic,
but whose licence is $69/$379 per named person with a $500K revenue cliff.

**Consequences.** No runtime can be deferred behind On-Demand Resources, which are deprecated as of
iOS 27 (uploads rejected from early 2027), so this also keeps the binary free of a large framework
that must ship eagerly. D-40's handoff is unaffected — the reference screen remains the spec, in
Swift. This decision is re-openable only by a new entry naming the task a library removes.

**Status:** decided by founder (6 Dec).

---

## 2026-12-06 — The ledger is not compressed: thoroughness over throughput

**Decision.** The plan runs **as written**: `WORKPLAN.md`'s seventeen sessions S0–S16 across five
zoom levels (L1 surface · L2 region · L3 element · L4 micro-part · L5 state and behaviour), the
83-row `INVENTORY.md` and the 172-row `USER-FACING.md`. The four list surfaces — Calendar, Plans,
Shop, Profile — are **not** replaced by "render it once and specify what the render missed".
D-104 and D-105 stand unamended.

**Why.** The founder, 6 Dec: *"we need to prioritize thoroughness and perfectionism"*. The proposal
to compress came from the assistant, on the observation that the ledger is sized for an asset-heavy
app while this one has no assets. The founder's answer accepts the observation and rejects the
conclusion: the row count is the price of not finding a hole later, and a render answers only what
the render happens to show. Nothing in the ledger is dropped for being expensive.

**Alternatives.** Compress the four list surfaces to one render each and specify only unanswered
cells (rejected). Do N-01 first and decide the ledger afterwards (rejected: the question was
answered rather than deferred).

**Consequences.** S1's exit is reached through the full compile — every transition with what it
carries, what persists and what is recomputed, one content list per surface, and the states the
telling never reached asked back in the founder's terms. Motion stays parked (D-47): animated things
are not judged as fixed-time frames this phase, so the survey's method gain is not taken up now.
This entry exists so the compression is not re-proposed in a later session.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Rows count up from the foot: the grid's origin is the bottom left

**Decision.** The grid's **rows count upward**. The bottom-most cell line is row **1**, the 34 pt band
below it — the home-indicator area — is row **0**, and the screen's top edge is row **22**. Columns
are unchanged: they count across from the left edge, 1…10. In code `Tokens.Grid.lines` is 22 and
`Tokens.Grid.y(line)` converts a row number to a distance from the top; nothing is placed by
multiplying a row by `cell` any more.

**Why.** The founder, 6 Dec: *"make the order of the line numbers start at the bottom left rather
than the top left so that the vertical numbers are increasing up the screen rather than down"*.
Read upward, a row number agrees with the eye: things higher on the screen have bigger numbers, and
the origin is the corner nearest the thumb.

**Why the lattice did not move.** The screen is 874 pt, which is 21 cells and a 34 pt remainder, so a
lattice anchored at the true bottom edge would put every line 34 pt from where the content sits — or,
re-phased, 2 pt off the 4 pt baseline rhythm (D-118), moving every rendered screen. So this is a
**renumbering of the same lines**, not a new lattice: not one point of content moved, and the pass-3
renders stay valid without being re-shot.

**Mapping.** Every earlier reference in this log, in `COPY.md` and on the page used the old top-down
numbering; convert with **new = 22 − old** — so old 5 → **17**, old 8 → **14**, old 10 → **12**,
old 12 → **10**, old 13 → **9**, old 16 → **6**. D-118's "line 10 is 400 pt" is still the same
*physical* line, now called row 12.

**Alternatives.** Measure from the true bottom edge and accept fractional labels (21.85 … 0.85 on
every line) — rejected, because a row number that cannot be read as an integer is not addressable.
Re-anchor the lattice at the foot and re-place all content — rejected, it buys nothing and costs
every render.

**Consequences.** The page's left ruler, the baked `RENDER_GRID=1` overlay and `Placed`/`OnGrid` all
agree again. The 20 pt grid prints the same number at the same height as the 40 pt grid (the 20 pt
line at 40 pt is row 21), so cross-grid addresses still line up.

**Status:** decided by founder (6 Dec); assistant carried the instrument.

---

## 2026-12-06 — S0's wordmark is centred on the screen

**Decision.** `planetc.` on S0 is **horizontally centred** on the screen, its optical middle on the
402 pt axis at 201 pt. Its vertical position is unchanged: first baseline on row 12, 400 pt down.

**Why.** The founder, 6 Dec: *"move the planetc text on S0 to be centered on the screen rather than
left justified, still keeping it sitting on the same vertical position it is now."* S0 is the launch
beat and has nothing else on it; a wordmark alone at the gutter reads as the start of a column, where
the screen has no column to start.

**Alternatives.** Keep it left on the gutter for consistency with every other screen's one margin
(rejected by the founder — S0 carries no copy, so there is no margin for it to align to).

**Consequences.** `OnGrid`/`Placed` gained a `centered` flag: the run is centred inside the frame
between the two gutters, which is the screen's middle, and the baseline arithmetic is untouched.
`COPY.md` C-001 recorded the old left justification and now records the centring. **Not yet seen**:
centring is a code change with no render behind it, so it stays unverified until the next render.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — A position is one row in one manifest, in points, from the bottom left

**Decision.** Every hand-placed content element has **one row in `design/layout.json`**, and a view
names that row instead of carrying a number. One unit — **points**. One origin — the **bottom-left
of the canvas**: x from the left edge, y **upward** from the top of the 34 pt foot band. An element
declares two anchors, `x` as `left` / `centre` / `right` and `y` as `top` / `baseline` / `centre` /
`bottom`, each with a single point value. `scripts/gen-layout.py` emits
`apps/ios/Sources/Design/Layout.generated.swift` and `design-notes/layout.md`, and `--check` refuses
drift; `scripts/check.sh` runs it and additionally fails on an element with no call site and on a
`Layout.x` with no row.

**Why.** The founder, 6 Dec, asked for "a robust and simple way of moving these elements around…
without so much overthinking", and specified only the origin: *"i want my graph/number system
starting from the bottom left not top left"*. The rest of the choice is the assistant's (D-109).
The diagnosis was that a position could be expressed five ways — `Placed`/`OnGrid`, `.position`,
`.offset`, `.padding` with a computed value, or a fraction of the canvas — in three units, with two
copies of the same arithmetic (Swift and the page's JavaScript) and nine numbers living nowhere but
inside a view. That is where the overthinking came from: not the care taken over a position, but
having to work out which of five idioms owns it before the edit can start.

**Why points and not rows.** A row number is an indirection: it must be multiplied by the cell, and
it must be renumbered whenever the origin moves — which is exactly what D-125 cost (fourteen call
sites and every reference in `COPY.md`, `PROGRESS.md` and this log). A point value is the measurement
itself, so it survives any change of origin or lattice. D-118's rhythm does not disappear: the
generator refuses a y that is not on a 4 pt line, so the discipline moved from the vocabulary to the
machine. This retires the row vocabulary of D-125; its origin ruling stands and is what the unit
measures from.

**Alternatives.** Keep rows and cells as the vocabulary (rejected: the renumbering is the cost the
founder asked to remove). Express every position as a fractional position of the canvas (rejected:
0–1 values are unreadable against a render and hide the point). Use a constraint/relationship model,
each element placed relative to another (rejected: it makes most moves indirect, and the elements
that genuinely move together — the sun, the arc and the dub — are chrome and already tokenised).

**Consequences.** Chrome stays out: the dub's foot, the counter and the tab bar are placed by a
token, and the internals of a stack keep their spacing — the manifest is for hand-placed content, so
ten elements cover the fifteen placement sites in onboarding, not eighty. A move is now one number, one generator run, and — before any render —
`scripts/ghost.py`, which draws the proposed anchor over the last PNG so the change is visible at no
cost. What none of this supplies is judgement: it makes a position cheap to change and its
consequence instant to see, and it cannot say a position is right. Width adaptation across screen
sizes remains open and becomes an `LF` row at S13.

**Status:** decided by the founder's origin ruling (6 Dec); assistant carried the mechanism.

## 2026-12-06 — The words have one home: COPY.md, generated into the app

**Decision.** `COPY.md` is the **only** place a string is written. `scripts/gen-copy.py` reads its
table and emits `apps/ios/Sources/Design/Copy.generated.swift`, and a view names a row —
`Text(Copy.c009)` — never a literal. `scripts/check.sh` fails if the register and the generated
Swift disagree, and fails again if a string that exists in `COPY.md` reappears as a literal in any
view.

**Why.** The words were stored twice: the register, and hand-copied literals in the Swift. That is
how `C-003` had drifted — the register says *"We all **spend** 30 years of our lives looking at our
phones"*, the render said *"we all spent…"* — and it is what made the paper sheet unable to be
trusted, since the sheet reads the register and the app reads the literals. A check comparing the
two was tried first and does not hold: Swift string literals cannot be reliably extracted by a
line-oriented rule, and the attempt matched clean across forty lines of code. Generating from one
home removes the comparison instead of automating it.

**Alternatives.** A `copy.json` as the machine home, generating both the Swift and `COPY.md`
(rejected: it turns the register the founder actually writes in into a generated file). Leave the
two homes and accept that the sheet can lie (rejected by the founder, 6 Dec).

**Consequences.** The register keeps its light emphasis — `Plans have *fields*` — and the generator
drops the asterisks, because the app has no markdown rendering yet and dropping them is what the
screens showed before. `C-003`'s wording now follows the register, so one line of S1 changes on the
next render; the flags, `[sic]`s and empty slots stay untouched, since a row with no backticked
string is a slot with no words yet and is skipped. What this does **not** cover is copy that is
*composed* rather than quoted: the streak label is `Copy.c025 + "  ·  " + Copy.c026`, and the
separator is a literal in the view, which is honest — a separator is not a word.

**Status:** decided by founder (6 Dec); assistant carried the generator.

---

## 2026-12-06 — The plan sheet's frame is a manifest element

**Decision.** The plan sheet's frame — its top edge and the horizon arc across the full width — is
the element `plan.sheet` in `design/layout.json`, at `y` 792 (48 pt down from the top). The seven
fields inside it remain a stack, and the sheet's height remains a fraction of the canvas.

**Why.** S5 and S5b were the largest surfaces still placed by canvas fractions, so they were the
places where a move cost a render. Positioning the frame makes the sheet's *place* checkable like
everything else, while leaving its interior alone: a column of fields is a stack, and inventing a
position for each row before the sheet is designed would be deciding it by accident.

**Alternatives.** Manifest the frame, the seven fields and the arc picker now (rejected as
premature — the fields are a stack and their order is not yet judged). Leave S5 out of the manifest
until its session (rejected: it is the surface a founder is most likely to want moved).

**Consequences.** `S5` and `S5b` now appear on the paper sheet with their real frame and their
real words, so the sheet is no longer silent there. Its height (0.75 of the canvas) is the last
fraction in onboarding and is named as debt for S10, when the sheet is designed rather than framed.

**Status:** decided by founder (6 Dec); assistant carried the mechanism.

## 2026-12-06 — S1 and S2 drop one cell

**Decision.** Every element of text and content on **S1** and **S2** moves **one cell (40 pt) down**.
So `left.line1`, `left.line2` and `left.line3` put their baselines 240, 360 and 520 pt from the top;
`left.swatches` sits at 560 pt down; and `continue` on those two screens reads 680 pt down.

**Why.** The founder, 6 Dec: *"move every element of text and content on s1 and s2 down 1 unit"*.
Read on the paper sheet, the block sat too high on an otherwise empty screen; one cell is the grid's
own unit, so the block keeps its internal rhythm and only its place changes.

**The split this forced.** `continue` appeared on S1, S2 **and** S3c as one element. Moving it for S1
and S2 would have dragged S3c's copy down with it — a change the founder did not ask for and would
not have seen until the render. The row is now two: `continueButton` (S1, S2 — 680 pt down) and
`continueButton.thrown` (S3c — 640 pt down). An affordance that two screens must be able to place
differently is two elements, and the manifest says so instead of hiding it behind a shared row.

**Alternatives.** Move the shared element and let S3c follow (rejected: silently changes a screen
nobody was talking about). Leave all three alone (rejected: it is what was asked).

**Consequences.** `design/layout.json` carries it, `Layout.generated.swift` and `layout.md` follow,
and `scripts/paper.py` redraws S1 and S2 with the block a cell lower — so this was judged and
corrected with no render. The pass-3 PNGs still show the old place, so **the next render batch must
carry S1 and S2** or the screenshots and the manifest will disagree. S0's wordmark did not move.

**Status:** decided by founder (6 Dec); assistant carried the manifest change and split the row.

## 2026-12-06 — S2's third line and S3's arrangement are their own

**Decision.** Four changes, all judged on the paper sheet and none of them rendered yet:

1. On **S2**, `What's your color?` rises **20 pt** and the five colourways rise **20 pt** with it.
   Every other line on the screen stays.
2. On **S3**, the phrase `To take a dub, swipe up twice` is **horizontally centred** on the screen's
   middle instead of right-justified to cell 9.5.
3. On **S3**, the sun rises **20 pt**.
4. **S3 shows no dub.** The white `W` lozenge is gone from that beat and appears on S3b.

**Why.** The founder, 6 Dec, judging the sheet: *"lets move the 'whats your color' and the five
circles on s2 up 20 points… keep other text elements on that page the same"*, *"lets also
horizontally center the 'to take a dub, swipe up twice' element on S3 and move the circle/sun on s3
up 20pts"*, *"lets also remove the white element with the 'w' in it on s3"*.

**The three rows this needed.** Every one of these elements was shared, so moving it would have
silently changed a screen the founder was not talking about:

| New row | Was part of | Why it had to be separate |
|---|---|---|
| `s2.line3` (340) | `left.line3` (320) | S1 keeps its third line where it was |
| `s3.line1` (centre 201) | `right.line1` (right 380) | S4's sentence stays right-justified |
| `s3.sun` (460) | `sun.alone` (440) | S3c and S4 keep the sun where they had it |

**Alternatives.** Move the shared rows and let the other screens follow (rejected: three screens
would have changed without being asked). Centre every S3 line (rejected: only the first was named).

**Consequences.** S3 and S3b move together, because they are one screen with a second line arriving
— so S3b's sun is also 20 pt higher, and its first line is also centred. Two asymmetries survive on
purpose, both flagged rather than fixed: **S3b's second line is still right-justified**, under a
centred first line, and **S3b still shows the dub**, which is the point of that beat — but with no
dub on S3 the "risen by 0.14 of the height" is no longer visible as a change from anything. Both are
one word away from being resolved. The 20 pt steps land on the 4 pt lines and not on the 40 pt
cells, so the 20 pt grid is the one to read them on.

**Status:** decided by founder (6 Dec); assistant carried the rows and the split.

## 2026-12-06 — y = 0 is the bottom edge of the page; nothing moved

**Decision.** `y` is measured **up from the bottom edge of the screen**. y = 0 is the page's bottom,
not the top of the home-indicator band. The **canvas** — and with it the 4 pt rhythm and the 40 pt
cell — still starts **34 pt above that edge**, because the screen is 874 pt (21 cells and 34 pt of
home indicator) and the baselines already sit on a lattice anchored there. So every legal `y` is
`34 + 4k`, and every element's value gained exactly **34**, which is why nothing on any screen moved.

**Why.** The founder, 6 Dec: *"why does y=0 start almost a full unit from the center of the page?
readajust this grid unit labelling to have y-0 start at the bottom of the page, but make sure all the
content that we have layed out so far stays in the position it should be in."* The 34 pt offset was
real but arbitrary-looking, and a labelling that begins at the page's own edge is the one an eye
expects.

**Why the rhythm did not follow it down.** It cannot: 874 is not divisible by 4, so a lattice anchored
at the page's edge puts every existing baseline 2 pt off, and a lattice anchored there at 40 pt puts
every one 6 pt off. Both would move content, which the instruction forbids. So the origin moved and
the lattice stayed where the content already was, and the file says so rather than hiding it.

**Alternatives.** Anchor the rhythm at the page edge and move every element 2 pt (rejected: it is
exactly the silent movement the instruction rules out, and it would re-phase every judged
relationship). Anchor at the edge and accept fractional labels — 0.85, 1.85 … on every line
(rejected: a number that is not an integer is not addressable).

**Consequences.** Every manifest value gained 34 — `wordmark` is now `474`, which is the same 400 pt
down from the top it was. The generator's rule became `(y − 34) % 4 == 0`, so an off-rhythm value is
still refused. The paper sheet prints **points from the page bottom** (34, 74, 114 …) or **units from
the canvas** (0, 1, 2 …), the two readings being the same lines; the same change went into
`design-notes/index.html`, so the render page and the sheet still agree. D-125's ruling that rows
count up from the foot is superseded in its origin and kept in its direction.

**Status:** decided by founder (6 Dec); assistant carried the origin, the arithmetic and the rulers.

---

## 2026-12-06 — `continue` is a capsule on the x = 9 line

**Decision.** `continue` is a **button**: a capsule **30 pt tall**, fully rounded, with the label at
the **statement** size (22 pt) in **regular** weight — no longer bold — and the arrow at the same size
as the word. The button's **right edge sits on the x = 9 line (360 pt)**, not on cell 9.5 (380 pt).
Two tokens carry it: `chrome.button.height` 30 and `chrome.button.padX` 14.

**Why.** The founder, 6 Dec: *"make a 30pt tall 100% rounded bevels rectangle button to encapsulate
the 'continue' buttons. make the continue text bigger and not bold. the right side of the button
should be against the x=9 line"*. A word alone at the right margin read as a link; a capsule reads as
the thing you press, and the extra size makes the label the largest thing in that corner.

**Alternatives.** An outlined capsule with no fill (rejected as the weaker guess: every other button
in the app — `new plan` — is a filled accent capsule, and the sheet has to be able to draw it).
Keeping cell 9.5 (rejected: the instruction names x = 9). Adding a third type size for the label
(rejected: D-117 says two sizes, and the statement size is the one above body).

**Consequences.** All three `continue` sites move their right edge from 380 to 360, which is element
data, so the sheet and the app agree. The label's baseline argument changed from `body.firstBaseline`
to `statement.firstBaseline`, since the type is a size larger. A capsule 30 pt tall around a 22 pt
line box leaves about 1 pt above and below — the tightest the two sizes allow, and worth a look on
the next render rather than a guess now. The `continue` glyph arrow is drawn at 22 pt.

**Status:** decided by founder (6 Dec); assistant carried the tokens, the capsule and the anchor.

## 2026-12-06 — The lattice is anchored at the page's bottom edge; the composition moved with it

**Decision.** The **4 pt rhythm and the 40 pt cells are anchored at y = 0, the page's own bottom
edge**. Every element of the composition moved **6 pt up** with them, so its relation to a cell line
is exactly what it was and no relationship between elements changed. The screen is 21 cells and a
34 pt remainder, so the top edge does not land on a line — accepted by the founder as the price.

**Why.** The founder, 6 Dec, twice: *"i still dont see your changes to the y axis reflected, y=0 is
still starting above the real bottom of the screen; it is okay that the top box will not end
perfectly on a grid line"* — and then, asked what should happen to content that was laid out on a
lattice anchored 34 pt higher: **snap it to the cells**. Moving the origin without the lattice left
every element 2 pt off the 4 pt lines and 6 pt off the cells, which is an instrument that shows a
mismatch instead of a design.

**Alternatives.** Leave the content and let the grid show the mismatch (rejected). Snap only to the
4 pt lines, 2 pt (rejected: every element would sit 4 pt off a cell, so the 40 pt grid would stop
being structure). Snap each element to its *nearest* cell (rejected: it would have destroyed the
20 pt steps the founder asked for on S2 — see below).

**Consequences.** Every manifest `y` gained 6 — `wordmark` 474 → **480**, which is 394 pt down
instead of 400, and exactly cell 12 above the page's edge. The generator's rule is now plain
`y % 4 == 0` and the `foot` band is no longer an inset the rhythm has to work around; it is chrome,
and the floor the dub and the tab bar stand on. **Three elements deliberately sit between cells**,
because the founder placed them in 20 pt steps: `s2.line3` (400), `left.swatches` (360 and `s3.sun`
(500) are half-cells, which is legal — a half cell is still a 4 pt line — and the 20 pt grid is the
one that shows them. The notes in `design/layout.json` no longer restate the pt-down figure: the
generated table computes it, so it can go stale in one home only.

**Status:** decided by founder (6 Dec); assistant carried the shift and the generator rule.

---

## 2026-12-06 — S2's third line and its colourways rise another 20 pt

**Decision.** `What's your color?` and the five colourways on **S2** rise a further **20 pt**:
`s2.line3` 380 → **400**, `left.swatches` 340 → **360**. Every other element on S2 is untouched.

**Why.** The founder, 6 Dec: *"move the 'whats your color' and the five dots on s2 up 20 pts but
leave all the other content on it screen the same"*. This restates a move made the same day (D-131),
which the founder could not see; asked, the answer was **another 20 on top**, so this entry records
that the second request was a second move and not a stale tab.

**Alternatives.** Treat it as already done (rejected by the founder's answer).

**Consequences.** S2's own third line now sits 60 pt above S1's third line (400 against 360, i.e.
five cells above the page's edge against four), and the colourways sit one cell under it. Both are
half-cell positions — a half cell is a 4 pt line — so they read on the 20 pt grid and not on the
40 pt one.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — The `continue` capsule: 44 pt, a 1 pt outline, a muted tint

**Decision.** The `continue` capsule is **44 pt tall** with a **1 pt** outline, and both its outline
and its label are drawn in **`color.accentMuted`** (`#92A6C2`) — the accent hue dimmed toward the
base — instead of the full accent. It supersedes D-133's 50 pt and 1.5 pt, and its filled form
already gone.

**Why.** The founder, 6 Dec: *"make the outline of the continue capsule a bit thinner and only 44
points high. the continue text color and capusle color should be a bit more muted than they are
right now."* At 50 pt with a 1.5 pt line and the full baby blue, the button read louder than the
copy above it, which is the thing the screen is about.

**Alternatives.** Outline and label in `color.text.muted` (rejected: it loses the hue, and the accent
is what marks a control). Accent at reduced opacity (rejected: an opacity is a value that has no
home; a named colour can be judged, diffed and replaced in one place).

**Consequences.** A new colour token, `color.accentMuted`, is at `P` with everything else: it was
picked by dimming `#BFD9FF` a quarter of the way toward the base, and it is the value to move if it
lands too grey or too blue on the render. The sheet draws the capsule from the same three tokens, so
the button in the board and the button in the app cannot drift.

**Status:** decided by founder (6 Dec); assistant picked the tint.

## 2026-12-06 — S3's sun rises another 20 pt

**Decision.** On **S3** and **S3b** the sun's centre moves from 500 to **520** — 20 pt higher, and
exactly 13 cells above the page's bottom edge. S4 keeps `sun.alone` at 480, S3c keeps it too.

**Why.** The founder, 6 Dec: *"move the sun on s3 up 20 points"*. With the phrase centred above it,
the sun sits better a little further from the words and nearer the top of its own screen.

**Alternatives.** Move the shared `sun.alone` and take S3c and S4 with it (rejected — that is the
split D-131 already made, and this is the second time the founder has wanted S3 alone to differ).

**Consequences.** S3 and S3b still move together, being one screen with a second line arriving; the
gap between S3b's second line (560) and the sun (520) is now 40 pt rather than 60, which is the air
the founder judged on the pass-3 render — so that judgement is worth re-checking on the next render.
`paper.py` redraws it; nothing was rendered.

**Status:** decided by founder (6 Dec); assistant carried the row.

## 2026-12-06 — S3b loses its second line; S3's three states share one sun

**Decision.** Two things about S3:

1. **S3b no longer shows a second line of copy.** `You deserve it. j using this app counts` (C-010) is
   removed from the screen, and its manifest row `right.line2` is deleted with it, since nothing
   places it.
2. **S3, S3b and S3c place the sun in the same spot** — `s3.sun`, centre 520 — and **S3c shows the
   sun**, which it did in the app but not on the sheet. S4 keeps `sun.alone`.

**Why.** The founder, 6 Dec: *"remove the 'you deserve it. just using this app counts.' from s3b and
make sure the sun on s3 and s3b and s3c are in the same place. the sun should also be on s3c, not
just on the first two s3 screens."* Copy that arrives with the second swipe was competing with the
thing the beat is actually about — the dub appearing — and an icon that moves between three states
of one screen reads as an accident.

**Alternatives.** Keep the row in the manifest, unused (rejected — `check.sh` fails on a declared
element with no call site, and a dead row is a lie about the layout). Leave S3c on `sun.alone`
(rejected: that is the shift the founder is asking to stop).

**Consequences.** The sun is now one computed property in the screen — every `.dubFirst`,
`.dubSecond`, `.dubThrown` state returns `s3.sun` — so a fourth S3 state cannot drift by accident.
C-010 stays in `COPY.md` marked **no longer placed** rather than deleted, because the words are the
founder's and the register is a record. S3b now differs from S3 by exactly one thing: the dub is
there and it is 0.14 of the height higher than it rests. The shoot list for the next render grows
by S3c.

**Status:** decided by founder (6 Dec); assistant carried the removal, the row deletion and the sheet.

## 2026-12-06 — S4 is one sentence and the sun; the sun is one row everywhere

**Decision.** Three things:

1. **The dub is not on S4.** It never was in the app — the white `W` the founder saw on S4 was the
   paper sheet drawing it, because `scripts/paper.py` listed it for that beat. The sheet is corrected
   and the app needed no change.
2. **S4's copy is one sentence**: `Swipe down to plan your dubs and earn more points` (C-011,
   rewritten by the founder), right-justified as before. The **`new plan` pill is gone** — its
   manifest row `plan.pill` is deleted and the Swift view with it — and `new plan` (C-012) stays in
   the register marked **no longer placed**.
3. **The sun is one element, `sun`, at centre 520**, on every screen that shows it: S3, S3b, S3c and
   S4. `s3.sun` and `sun.alone` are both deleted, so no screen can hold it anywhere else.

**Why.** The founder, 6 Dec: *"on s4, remove the big white element with the W in it. chang ethe text
to say 'Swipe down to plan your dubs and earn more points' and then remove the 'new plan' text and
capsule we currently have on that screen. make sure the sun/circle is on the same position on every
screen that it is on right now."*

**Alternatives.** Keep `sun.alone` for S4 as a separate row (rejected — it is exactly the drift the
instruction names, and two rows for one icon is how it happened). Leave `plan.pill` declared
(rejected: `check.sh` fails on an element nothing places, and the pill no longer exists).

**Consequences.** The scene switch keeps S4 with its star field and its sun; only its content
changed. Two rows were deleted and one added, so `design/layout.json` is the record of what the
screens actually hold rather than what they once held. The **board was wrong about S4 and the app was
right** — the honest reading of this is that `paper.py` had invented a dub for a beat that never drew
one, which is the failure mode a hand-written sheet invites and a reason to derive more of it from
the view code later. `chrome.pillPadX`, `pillPadY` and `pillRadius` are now unused by any screen and
become debt for S14, where the lexicon decides whether a pill exists at all.

**Status:** decided by founder (6 Dec); assistant carried the removals and the single row.

## 2026-12-06 — `continue` is one row again, on every screen that shows it

**Decision.** `continueButton` serves **S1, S2 and S3c** from one row at baseline 200, and
`continueButton.thrown` is deleted. The button now sits in the same place on all three screens.

**Why.** The founder, 6 Dec: *"the cntinue button on s3c shoudl be at the sam eposition as it is on s2
and s1."* The split was made the day before (D-130) to stop S3c following S1 and S2 down a cell — a
correct call at the time, and now reversed by the screen's owner, which is the normal life of a row.

**Alternatives.** Keep two rows with identical values (rejected: two rows with one value is how they
drift, and it is what the founder has now asked twice to stop — see `sun`, D-139).

**Consequences.** All three `continue` sites read `continueButton`, so the capsule cannot move on one
screen without moving on the others. S1, S2 and S3c now agree on the sun and on the button, and S3c
differs from S3 only by having the counter in the corner. The shoot list is unchanged.

**Status:** decided by founder (6 Dec); assistant carried the merge.

## 2026-12-06 — The point count: a solid W badge, then the number in light gold

**Decision.** The count in the top-right corner is **a solid `W` badge followed by the number**, set
in the ordinary text style — the statement size at **regular** weight, not the semibold it had — and
coloured **light gold** (`color.point`, `#E9CD8F`). It appears from **S3c** onward and on every
screen after it; before S3c there is no count at all.

**Why.** The founder, 6 Dec: *"make the '1' and all subsequent numbers (point/score count) on the top
right of the screen (starting at s3c) the same style of text as the normal text but light gold and
have a solid W emoji to the left (starting) that piece of text always."* The number is the score, and
the score is denominated in dubs — so the badge is the unit, and it never leaves the number's side.

**Alternatives.** Keep the shooting-star glyph (rejected: it says nothing about points, and the
badge is what carries the meaning now). `🅦` (negative squared, a black tile with a white W) —
rejected because on a near-black screen it disappears; `🆆` (a solid tile with a dark W) is the one
that reads. A third type style (rejected: D-117 says two sizes, and "the same style as the normal
text" is the founder's own answer to that).

**Consequences.** `color.point` is a new colour token at `P`, and the count's weight dropped from
semibold to regular, so the score sits in the same voice as the copy. The badge is a literal glyph in
the view, like the `W` on the dub and the tab's mark — it is a picture, not a word, so the register
does not hold it (D-128). The count no longer appears on S3b, which is where it started before; the
sheet draws it on S3c and S4 only, matching the view. Numbers after the first are drawn by the same
`Text`, so the badge and the gold follow them without another decision.

**Status:** decided by founder (6 Dec); assistant picked the glyph and the gold.

## 2026-12-06 — The `continue` label is one point smaller than the copy

**Decision.** The label inside the `continue` capsule is set at **21 pt** — the statement face, one
point smaller — on every screen that shows it. It is a **scaled step** derived from the statement
(`Tokens.TypeScale.buttonLabel`), not a third size added to the scale, so D-117's two sizes still hold.

**Why.** The founder, 6 Dec: *"make the 'continue' text sizze on every screen just 1 points smaller
than the rest of the normal text."* At the same size as the copy it competed with the sentence above
it; one point under, inside a 44 pt capsule, it reads as the smaller thing that is also the thing you
press.

**Alternatives.** Keep 22 pt (rejected: it is the size the founder is asking to move off). Set the
label at the body size, 17 pt (rejected: five points under is a different statement, not "1 point
smaller"). Add a 21 pt step to `tokens.json` (rejected: the scale is a rule about how many sizes
exist, and a derived step keeps the rule without pretending a new one was invented).

**Consequences.** The three `continue` sites now anchor on `buttonLabel.firstBaseline` instead of the
statement's, because a smaller face has a smaller ascender and the baseline is what `Placed` places.
The arrow takes the label's size too, so the glyph and the word stay in scale. The sheet draws the
capsule at 21 pt from the same arithmetic, so the board and the app agree. The template's `size` for
the capsule reads `statement − 1` rather than a number, so it cannot drift when the statement size
is judged and changed.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — The point badge is grey, drawn, and centred on the digit

**Decision.** The point count is **a grey tile with a `W` cut out of it, then the number in the point
gold**. The **number sits on a grid baseline** (`count` in the manifest, right edge at the gutter).
The **badge does not share that baseline**: its box is centred on the number's **optical middle** —
half a cap height above the baseline — so the `W` rides higher than the digit and the two boxes line
up on the y axis. The tile is drawn (`RoundedRectangle` + `Text("W")`), not typed as an emoji.

**Why.** The founder, 6 Dec: *"make the W emoji grey colored but keep the number the same gold color.
put the whole element (w and numbe included) on a proper basline. then shift the 'w' up enough points
that the center of that letter is in the center of the number."* An emoji cannot be given a colour —
`foregroundStyle` does not tint an emoji glyph — so a grey `🆆` is only possible as a shape. The
baseline instruction is why the count stopped being chrome: it was padded off the corner with
`chrome.topAir`, which put its baseline wherever the ascender landed, so it now has a manifest row and
a baseline on the grid like every other line of text.

**Alternatives.** Keep the emoji and accept its own colours (rejected: it is the one thing the
instruction rules out). Align the badge on the shared baseline (rejected: it is the second half of the
instruction). Leave the count on `chrome.topAir` (rejected: "a proper baseline" is the ask, and a
padded top is not one).

**Consequences.** Two chrome tokens (`badge.size` 20, `badge.radius` 4) and one manifest row
(`count`) carry it. The centring is done with an `alignmentGuide(.firstTextBaseline)` that returns
`centre + capHeight/2`, so it holds at any future type size instead of being a magic offset; `capHeight`
is now a computed property on a type step. The glyph sits at 0.58 of the tile, which is a drawn ratio
rather than a token — it is a mark, not type. The sheet draws the same tile from the same tokens.

**Status:** decided by founder (6 Dec); assistant picked the badge's size, radius and glyph ratio.

---

## 2026-12-06 — S4's sentence is centred, seven cells up

**Decision.** S4's copy is `To plan your dubs and earn more points, swipe down twice.` — the founder's
words, replacing the sentence written earlier the same day — **centred on the x axis** (centre 201)
with its baseline at **y = 280**, which is seven cells above the page's bottom edge. S4 is then the
sentence and the sun, nothing else.

**Why.** The founder, 6 Dec: *"replace the text on s4 with 'To plan your dubs and earn more points,
swipe down twice.'. also, center that text on the x axis. and put the baseline at y=7."* The full stop
is theirs and stays; the sentence is now the whole of the screen's copy, so it reads as the instruction
rather than as a caption above a button.

**Alternatives.** Read `y=7` as 7 points (rejected: that is inside the home-indicator band, off the
4 pt rhythm, and off the canvas — the only reading that lands anywhere is seven cells, and the ruler
prints cells in units mode).

**Consequences.** `right.line1` was renamed `plans.line1` and given a centre anchor — the old name said
what the alignment used to be, and a row that lies about itself is worse than a rename. Nothing else
referenced it, since S3 was given `s3.line1` in D-131. The sentence is long: at 22 pt it runs to two
lines inside the 354 pt box, centred, and the second line is now a thing the render must show
correctly.

**Status:** decided by founder (6 Dec); assistant carried the row and the reading of `y=7`.

---

## 2026-12-06 — Tokens are enumerated from the JSON, never hand-listed

**Decision.** `scripts/gen-tokens.py` generates `enum Chrome` and `enum Palette` by **reading
`design/tokens.json`**, not from a list written in the script. It also **fails** if a `chrome.*` or
`color.*` value does not reach the generated Swift. And `check.sh` fails if any `Tokens.X.y` named in
a view was never generated.

**Why.** The lists were hand-written, and a token added later was silently dropped. `chrome.button.height`,
`chrome.button.stroke`, `color.accentMuted` and `color.point` were all in the JSON, in the values
sheet, and in no Swift at all — the app would have failed to compile, and nothing noticed, because
`check.sh` can only *parse* Swift on Linux and parsing does not resolve names. The same defect had
also hidden the fact that `Tokens.TypeScale.buttonLabel` was referenced in three places and defined in
none, which is why the label size never actually changed.

**Alternatives.** Keep the lists and add a linter (rejected: the generator already knows the JSON, so
the fix is to ask it rather than to police it). Compare the values sheet to the Swift (rejected: the
sheet was also correct while the Swift was not, so the comparison would have passed).

**Consequences.** Adding a `chrome.*` or `color.*` token now reaches the app with no edit to the
generator. The groups still hand-listed (`type`, `arc`, `dub`, `grid`, `motion`, `sun`, `dim`,
`orbit`, `sky`) keep the old risk and are named here as debt; the assertion is scoped to the two
groups that are enumerated, so it cannot cry wolf about the others. Names changed shape where the
JSON key has a dot: `chrome.button.height` is `Tokens.Chrome.buttonHeight`, flat rather than nested,
which is what the call sites now say.

**Status:** decided by the assistant (6 Dec) — a defect, not a preference; the founder's instruction
exposed it.

## 2026-12-06 — The toolchain is pinned, and a `Shape` is not main-actor

**Decision.** `codemagic.yaml` pins **`xcode: 26.6`** instead of `latest`, and both `Shape`
conformances (`Lozenge`, `HorizonShape`) mark `path(in:)` **`nonisolated`**.

**Why.** The first render since 28 Nov failed on code that had compiled then: `latest` had moved from
Xcode 26.6 to 27.2, and Swift 6 — under `-default-isolation=MainActor` (D-116) — now **errors** on a
conformance to a non-isolated protocol (`Shape`) that crosses isolation. The compiler's own note says
to mark the method `nonisolated`, which is also *correct*: a path is pure geometry and belongs to no
actor. A pipeline that changes compiler between runs silently invalidates every render ever judged
against it, so the version is now a deliberate line in the file.

**Alternatives.** Stay on `latest` and chase breaking changes as they arrive (rejected: every render
judged under one compiler is a comparison against the others). Pin without the `nonisolated` fix
(rejected: the code would be wrong under 27 and we would meet this again on the next bump).

**Consequences.** Bumping Xcode is now a deliberate act, with a render to prove it. Both fixes are in
the same commit as the successful green build, so the reason that build passed is on the record.

**Status:** decided by the assistant (6 Dec) — a broken pipeline, not a preference.

---

## 2026-12-06 — An element's origin is the screen's origin, not its parent's

**Decision.** `Placed` wraps its content in a **canvas-sized frame anchored `.topLeading`** before
offsetting, so an element's position is measured from the screen's top-left **wherever it is used**.

**Why.** `.offset` moves a view from wherever its parent put it, and a `ZStack` defaults to centred.
Every copy run looked right because it lives in a top-leading `ZStack`; the point count lives in the
scene's ZStack, which is centred, so `count` — a row saying "82 pt down" — rendered roughly **400 pt
too low**, and it took a render to see it. The paper sheet draws positions absolutely and never
exercises SwiftUI's layout, which is exactly why it could not have caught this.

**Alternatives.** Change the outer ZStack to `.topLeading` (rejected as the only fix: it repairs this
call site and leaves the next one to be found by a render). Use `.position` everywhere (rejected:
`.position` takes a centre, and a text run is placed by its baseline).

**Consequences.** `Placed` costs one full-canvas frame per run — an invisible cost at this scale, and
it makes the component's contract explicit: the parent's alignment no longer matters. `count` now
renders in the top-right corner as the manifest says.

**Status:** decided by the assistant (6 Dec) — a defect found by the render.

---

## 2026-12-06 — A compile-only workflow answers the question `check.sh` cannot

**Decision.** `codemagic.yaml` gains a second workflow, **`ios-compile`**, which generates the project
and runs `xcodebuild build-for-testing`: no simulator run, no PNGs, no render step. Two commands, two
purposes — `WORKFLOW=ios-compile scripts/render.sh` asks *does it compile?* in about three minutes;
`WORKFLOW=ios-render scripts/render.sh` renders and pulls the artefacts back.

**Why.** Today proved the local gate is blind in one specific way: `check.sh` can only *parse* Swift on
Linux, and parsing does not resolve names. Four tokens were referenced and never generated, and a scale
step was used in three places and defined in none — the app could not compile, and every local check
was green. A type check needs a Mac, so the answer is to make the Mac check cheap: a compile is a
fraction of a render's cost and catches every error class that has actually bitten.

**Alternatives.** One workflow (rejected: it makes every typo a full render's worth of minutes). Run
the render every time (rejected: same reason). Do nothing and rely on care (rejected: care is what
failed — the checks were green).

**Consequences.** The render job and the compile job share the pinned toolchain, so they agree. Neither
is a substitute for the other: the compile job cannot see a misplaced element, and the render cannot be
run cheaply. `check.sh` keeps its token-name check as the zero-cost early warning; the compile job is
the truth. This entry is written after the gate was validated by running it.

**Status:** decided by the assistant (6 Dec).

## 2026-12-06 — The plan sheet is seven placed rows, not a stack

**Decision.** S5's seven fields are **seven placed rows** — `plan.row1…7` in the manifest — rather
than a `VStack` inside a fraction-padded box. Each row's **top** is a manifest `y`, its height is
`chrome.row.height` (44 pt), and the rows sit 44 pt apart: field one's top is 106 pt down, field seven's
is 370. Labels are the body size in `base` at 75%; the first three fields carry a hairline rule and the
last four a toggle.

**Why.** S5 and S5b were the last surfaces placed by canvas fractions (`0.055`, `0.075`, `0.16`), and a
form whose rows are laid out by a stack cannot be judged row by row — a change to one row's height
moves every row below it. With rows in the manifest, "the streak field is 8 pt low" is one number.

**Alternatives.** Keep the stack and manifest only the sheet's frame (rejected: it leaves the interior
unaddressable, which is the debt D-129 named). Place every row by a shared rhythm token rather than
seven explicit y values (rejected: the rhythm is real, but the founder will want one row to differ, and
that is one edit here rather than a new parameter).

**Consequences.** The sheet's height is **still a fraction** of the canvas (`0.75`) and is now the last
one in onboarding — named as debt for S10, when the sheet is designed rather than framed. The "test"
caption on S5b is placed off `plan.row1` rather than at `0.16`, so it no longer floats. The rows carry
`base` ink on the blue sheet, and the toggle is 34×20 with `base` at 25% — provisional values, like
everything else at `P`. Nothing has been rendered since: the sheet's new layout is unjudged, and a
render is one command away.

**Status:** decided by the assistant (6 Dec) — spacing is an instrument value (D-109); the founder
judges it on the render.

## 2026-12-06 — S5 is the founder's to design; D-149 is reverted

**Decision.** **D-149 is reverted in full.** The plan sheet goes back to being a `VStack` of fields
inside its frame, with `placeholderField`/`toggleField` and the vertical padding it had; `plan.row1…7`
and `chrome.row.height` are removed; the paper sheet draws S5's frame and its frame's copy only. The
sheet's interior is **the founder's to design**, and changes to any screen come from their direction.

**Why.** The founder, 6 Dec: *"i will give you the directions about what edits to make on the screens.
dont change s5 without my direction! defer the design choices to me."* The assistant had rewritten S5
the turn before — a stack turned into seven placed rows, spacing chosen at 44 pt, first row at 106 pt —
under the heading "continue designing each screen". That is the one thing D-109 does not grant: the
assistant picks *instrument values inside a decision*, which requires the decision to exist first.
"Continuing the design" was an invitation to keep working, not a transfer of authorship.

**Alternatives.** Keep D-149 and invite a correction (rejected: the founder would have had to argue
against a composition already committed to the log, with the work already done). Keep the rows but
leave them unrendered (rejected: a manifest row *is* a design decision, whether or not it is drawn).

**Consequences.** The sheet's interior is once more un-instrumented, and the fractions (`0.075`,
`0.16`) are back — recorded as debt, not as an invitation. `AGENTS.md` gains §2c-bis, which states the
rule where it is read before a screen is touched: propose, do not redesign; a board or a question is a
proposal, a commit is not. The panel outline from the same commit stands, since it was asked for.

**Status:** decided by founder (6 Dec); assistant carried the revert.

## 2026-12-06 — `_word_` underlines; the sheet's curved edge moves to its base

**Decision.** Two directed changes:

1. **The register can mark one word underlined** with `_word_`, and the app renders it as an
   `AttributedString` with `.single` underline (`Copy.attributed(_:)`). S4's sentence uses it on
   `_down_`, which was the word the founder asked to underline.
2. **The plan sheet's curved edge is at its base, not its top.** The blue surface runs from the
   screen's top edge down to a curved base at `plan.sheet` (654 pt down), which reads as the underside
   of a sphere rather than a horizon. `HorizonShape` became `UndersideShape` — the same minimal arc,
   mirrored — and the sheet's height left the fraction list for `chrome.sheet.height` (654).

**Why.** The founder, 6 Dec: *"underline the word 'down' on s4. on s5 i want you to put the curved
edge of the blue part on the bottom rather than the top so that it looks like the camera is looking at
the bottom of the sphere rather than the top of the sphere."*

**Alternatives.** Underline the word by hard-coding a range in the view (rejected: the view would hold
a piece of the copy, which is the register's). Keep a second `HorizonShape` for elsewhere (rejected: it
had one call site; an unreferenced shape is dead code from the day it is written).

**Consequences.** `_` is now the register's only markup, and both the app and `scripts/paper.py` read
it — the sheet prints the word underlined, not with underscores. The sheet's base lands on a 4 pt line
by choosing **654** rather than 655.5, so the last fraction in onboarding is gone. The interior of the
sheet is untouched: it is still the stack it was, with the founder's fields where they were.

**Status:** decided by founder (6 Dec); assistant carried the markup and the mirror.

---

## 2026-12-06 — S3 says `any`, S4 says `a dub`, and S5 carries no words

**Decision.** Three directed copy edits:

1. **S3**: `To take a dub, swipe up twice` → `To take any dub, swipe up twice` (C-009).
2. **S4**: `To plan your dubs and earn more points, swipe down twice.` → `to plan a dub and earn more
   points, swipe _down_ twice.` (C-011) — `your dubs` became `a dub`, the opening capital became
   lower case, and the underlined `down` stays.
3. **S5 carries no words.** The seven fields are rules and toggles with no labels. Their register rows
   (C-021…C-028) stay, marked **no longer placed**, so the words are recoverable when S5 is designed.

**Why.** The founder, 6 Dec: *"on s3 lets change the word 'a' to 'any'"; *"on s4 change the text to
'to plan a dub and earn more points' rather than your dubs'"; *"and remove all text on s5"*.

**Alternatives.** Read S4's instruction as replacing the whole sentence, dropping `, swipe down
twice.` (rejected: the founder had asked for `down` to be underlined the turn before, and the sentence
is the only place it appears — the clause is kept, and this entry records that the reading was a
choice). Remove S5's fields as well as their words (rejected: the instruction was about text, and the
fields are structure, which is the founder's to remove).

**Consequences.** S5's sheet is now a blue surface, seven rules and four toggles, with no words on
either state — the C-015 caption on S5b was left alone, being S5b's. Eight register rows are marked no
longer placed, which is how the register records a word that has left the screens without losing it.
The paper sheet draws S5 with no fields and no exercise of the markup.

**Status:** decided by founder (6 Dec); assistant carried the three edits.

## 2026-12-06 — S3 reads `Take a dub. Swipe up twice`

**Decision.** S3's copy is **`Take a dub. Swipe up twice`** — two sentences, no opening `To`, capital
`T`. It supersedes `To take any dub, swipe up twice`, which was itself written the same day.

**Why.** The founder, 6 Dec: *"on s3, the words should say 'Take a dub. Swipe up twice'"*. Named in
full, so it replaces the whole line rather than one word of it.

**Alternatives.** Keep `To take any dub, swipe up twice` and change `To take` → `Take` only (rejected:
the founder wrote the sentence they want, not a transformation of the old one, and `any` is absent
from it).

**Consequences.** S3 and S3b share the line, so both change. The period after `dub` is the founder's
and stays; the line is now two sentences at 22 pt, which is 34 characters shorter than the longest
version of it and comfortably one line at 354 pt. No other element moves. This is the fourth wording
of this line in one day, which is worth noting only because the register carries each one's replacement
in its note rather than losing them.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — S3's full stop, and the sheet gets a colour of its own

**Decision.** Two directed changes:

1. S3's line is **`Take a dub. Swipe up twice.`** — a full stop at the end (C-009).
2. The plan sheet is filled with **`color.sheet`**, a new token at **`#A9C7E6`**: lighter, less
   saturated and nearer baby blue than the `planet1` it borrowed. The blur overlay on S5b sits on the
   same colour at 35%.

**Why.** The founder, 6 Dec: *"'Take a dub. Swipe up twice.' on those screens, add a period"* and
*"the color of the s5 sheet should be a lighter, less saturated, more baby blue"*.

**Alternatives.** Keep borrowing `color.planet1` and lighten the planets instead (rejected: the sheet
is not a planet — it is a surface the user types on, and the two now have separate reasons to change).
Pick the existing `color.accent` (rejected: `#BFD9FF` is lighter still and is the button's colour; a
field's surface should not be the same value as a control).

**Consequences.** `color.sheet` is at `P` like everything else — the value to move if it lands too pale
or too grey on the render, and it is one hex in `design/tokens.json`. The sheet's ink (`base` at 75%)
keeps its contrast on the lighter surface, and the toggles (`base` at 25%) get quieter, which is worth
a look. `paper.py` reads the token, so the sheet in the board and the sheet in the app are the same
colour. Compile gate run and green after the change.

**Status:** decided by founder (6 Dec); assistant picked the hex.

## 2026-12-06 — The sheet is shaded, less saturated, and rimmed with light

**Decision.** The plan sheet's surface becomes three values instead of one:

- **`color.sheet` `#B6C8D8`** — the near end, and **`color.sheetDeep` `#8FA5BA`** — the far end. Both
  flatter than `A9C7E6` was: less saturation, same lightness, so it reads as a surface rather than a
  tinted panel.
- The fill is a **vertical `LinearGradient`** from `sheetDeep` at the top to `sheet` at the base, so
  the flat panel reads as something curving away from the eye.
- A **glow** rims the curve: the same silhouette, filled with `sheet` at 45% and blurred by
  **`chrome.sheet.glow` (18 pt)**, drawn behind the surface — so the light gathers along the base
  where the sheet meets the sky rather than ringing the whole panel.

**Why.** The founder, 6 Dec: *"even less saturated blue. use shading to make it look 3d. give it a tiny
glow around the horizon"*. Three asks, and all three are about the panel reading as a solid thing lit
from somewhere rather than a coloured region on a black screen.

**Alternatives.** Darken a single token in the view (rejected: a gradient needs two named ends, and a
derived shade cannot be judged or replaced). A white glow (rejected: a white halo reads as a selection
ring; a glow in the sheet's own hue reads as light leaving the surface). An outer `.shadow` (rejected:
its geometry is a rounded rectangle, so it would rim the straight edges too, and a shadow cannot tell
the curve from the frame).

**Consequences.** Three new tokens at `P`: two colours and a blur radius. The glow is drawn *behind*
the surface, so it costs one extra shape fill and one extra blur per sheet — invisible at two screens,
but it is Tier B behaviour inside a Tier A render, and the render test will say so if it is not. The
S5b blur overlay and the fields' ink are unchanged. `paper.py` draws the same gradient and the same
blurred rim, so the board and the app agree, at least in intent — a Gaussian in a browser is not the
one in Core Animation.

**Status:** decided by founder (6 Dec); assistant chose the two ends, the direction of the gradient
and the radius.

## 2026-12-06 — The sheet's form: four groups, bottom up

**Decision.** The plan sheet's form stands in its **lower portion, centred on the screen's middle**,
built bottom up: **Title** in the wordmark size (56 pt row), a hairline, **Description** (44 pt row), a
hairline, the **date row** — `Day` and `time` side by side, each half the width (44 pt) — a hairline,
and the two **options**, `repeat` beside `gate`, as outlined capsules (32 pt), above all of it. The
block stands `chrome.sheet.blockBottom` (72 pt) off the sheet's curved base.

**Why.** The founder, 6 Dec: *"in the x-center of s5 on the lower portion of the sheet, add a input
placeholde for Title in large text, then above that description textholder, then day and time above
that next to eachother, then the options to 'repeat' or 'gate' next to each other above that. separated
by super light and thin grey lines. with industry-standard december 2026 principles for spacing and
usability."*

**What "industry standard" was taken to mean.** A **44 pt row** is the minimum touch target, so a row is
both a row and the thing you hit; an **8 pt grid** for every gap (the token set is already built on
4 pt and 8 pt); a **0.5 pt hairline** at `color.separator` — lighter than the sheet, so it reads as a
seam rather than a rule; **one type change** in the block (the Title's 28 pt against everything else's
17 pt), because a form with three sizes has no hierarchy; and the labels in `base` at 75%, which is
quiet enough to read as placeholders rather than as values.

**Alternatives.** Place every field as its own manifest row (rejected: the founder has directed a
*composition* — four groups in an order, centred, bottom-anchored — and a stack expresses that order
exactly; seven rows would encode the same thing as data nobody asked to move one at a time). Keep
`streak?`, `photo` and `score` (rejected: the founder named the options, and they are `repeat` and
`gate`). A `Day and time` menu as before (rejected for the same reason: the founder asked for `day and
time` next to each other, which is two columns).

**Consequences.** Three new copy rows — `gate` (C-066), `Day` (C-067), `time` (C-068) — and `C-023`
(`Day and time`) marked no longer placed, since those two columns replace it. `C-021`, `C-022` and
`C-024` are placed again after D-152 and are no longer marked otherwise; `C-025…C-028` stay unplaced. Six
tokens carry the spacing (`field.height`, `field.titleHeight`, `field.chipHeight`, `field.gap`,
`sheet.blockBottom`, `separator.width`) plus `color.separator`. `paper.py` draws the whole block from
the same tokens, so the board and the app agree about the order and the gaps, though not about the
font. **Unrendered**: the glow, the gradient and this form have never been on glass, and the glow is a
blur inside a Tier A test.

**Status:** decided by founder (6 Dec); assistant chose the type steps, the ink levels and the chip
style.

---

## 2026-12-06 — S2 reads `You're the star.`

**Decision.** S2's second line drops the opening `And`: **`You're the star.`** (C-007).

**Why.** The founder, 6 Dec: *"on S2 'You're the star.' instead of 'and youre'"*. Two sentences
starting with conjunctions sat oddly next to each other; with the `And` gone the three lines read as
statements rather than as a continuation.

**Alternatives.** None taken; the instruction names the line in full.

**Consequences.** S2's three lines are now `Here at planetc, we have a system.` / `You're the star.` /
`What's your color?` — a statement, an identification and a question, which is a better shape than what
it replaced. Nothing moves; the line is shorter, so it is still one line at 354 pt.

**Status:** decided by founder (6 Dec).

---

## 2026-12-06 — S1 says `spent`

**Decision.** S1's second line reads **`We all spent 30 years of our lives looking at our phones`** —
`spent`, not `spend` (C-003).

**Why.** The founder, 6 Dec: *"'spent' rather than 'spend' on s1"*. The register had been corrected to
`spend` on 28 Nov, and the render of 6 Dec carried `spend` because of it; the founder now wants the
past tense after all, which is also the tense the phrase means — thirty years already gone.

**Alternatives.** None taken; the instruction names the word.

**Consequences.** The register's earlier correction is itself corrected, in place and with a note, so
the history is visible rather than overwritten. Nothing moves; the line is one character longer than
`spend` and still wraps at the same word. This is the second time in two days that a word changed by one
letter in this line — worth noting only because the copy rule (D-128) made both edits a one-word change
in one file.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — S5's form: centred, at the project's own size, on a wider rhythm

**Decision.** Three corrections to the sheet's form:

1. **Every run is centred** — fields, the two date columns, the chips, and the block as a whole.
2. **The text is the size the rest of the project uses for copy** — the **statement** step (22 pt) —
   with **only the Title above it**, at the wordmark step (28 pt). Nothing is at the body size (17 pt)
   any more, and nothing is left-aligned.
3. **The rhythm is wider**: rows 44 → **56**, the Title row 56 → **72**, the gap 12 → **24**, the chips
   32 → **40**, and the block stands 72 → **88** off the curve.

**Why.** The founder, 6 Dec: *"text on s5 needs to be centered and way more spaced out and follow the
same text size as is on the rest of the project except title being bigger."*

**Alternatives.** Keep the body size and call it a form convention (rejected: the founder's rule is that
the project has a copy size, and S5 was the only surface using a smaller one). Centre the block but keep
each field ragged-left (rejected: a centred block with left-aligned rows reads as a mistake rather than
a decision).

**Consequences.** `chrome.field.*` and `chrome.sheet.blockBottom` are now the sheet's rhythm in one
place — five values, each one number, and the gaps are on a 24 pt step rather than 12. The labels at
22 pt in `base` at 75% on a light sheet are quieter than they were at 17 pt, which is the intended
effect of a larger placeholder; if they read as too heavy on the render, the ink level is the next
value to move, not the size. `paper.py` mirrors the sizes, the centring and the rhythm. Compile gate
green.

**Status:** decided by founder (6 Dec); assistant carried the values and the paper sheet.

## 2026-12-06 — The sheet draws a screen, not an apology

**Decision.** `paper.py` no longer writes "not in the manifest" across a panel that has no placed
elements. A beat with nothing placed is simply the screen, with its caption below saying what is there.

**Why.** The founder, 6 Dec: *"remove the 'not in the manifest' text"*. A note explaining the board's own
limitation, set at screen centre, is the board apologising in the middle of the design.

**Alternatives.** Keep it but move it into the caption (rejected: the caption already carries the note;
printing it twice is worse than printing it once).

**Consequences.** S6, S6b, S7 and S8 render as empty panels with captions. Nothing about the app changes;
this is a tool that stopped talking about itself.

**Status:** decided by founder (6 Dec).

---

## 2026-12-06 — The sheet's groups distribute to the block's edges

**Decision.** The two **date columns** and the two **option chips** no longer huddle in the middle:
`Day` anchors the block's left edge and `time` its right, `repeat` its left and `gate` its right, with
`chrome.field.gap` (now 32) as the minimum between them. And the rhythm widened again: the block stands
**96** off the curve rather than 88. The single-line fields (Title, Description) stay centred.

**Why.** The founder, 6 Dec: *"make the repeat, gate, day, time buttons spaced horizontally more evenly
from each other and the edges of the screen. give it all more space."*

**What the research contributed.** Apple publishes no Invites-specific spacing, but three things were
concrete enough to use: a spacing scale of **4/8/16/24/32/40** with 8 pt dominant; the rule that a gap
*between* groups must be **at least 1.5×** the gap within one (so 32 between, with rows at 56 and
separators making the sections); and the settings-row pattern itself — **label at the leading edge,
value at the trailing edge, aligned across rows** — which is exactly space-between, and is why the two
columns and two chips distribute rather than sit centred. It also says rows should be **44 pt minimum**
(ours are 56) and that content should keep **16 pt margins** (ours are 24, the project's own gutter).

**Alternatives.** Keep both groups centred with a fixed gap (rejected: the founder asked for even
distribution from each other *and* the edges, which is space-between). Inset the block further from the
gutters to create air (rejected: it would have *reduced* the horizontal distance the designer asked to
increase).

**Consequences.** The chips are now flush with the block's edges, which makes the block read as a
two-column surface. **The one tension worth naming:** the HIG material the research found is explicit
that body and list content should **never** be centre-aligned, because ragged left edges hurt scanning,
while the founder asked for centred text on this screen and the Title and Description rows are centred
at his instruction. Both are in the file; if the render reads oddly, the alignment is the first thing to
revisit, not the spacing.

**Status:** decided by founder (6 Dec); the values and the distribution are informed by research.

---

## 2026-12-06 — S6: the sun in its own place, with the planet arriving around it

**Decision.** S6 draws **the same sun as every other screen** (`Layout.sun`, the manifest's one row) and
puts **a planet around it**, filled with **`color.sheet`** — the plan sheet's blue — at
`planet.born` (176 pt across), drawn behind the sun so the sun shows in its middle.

**Why.** The founder, 6 Dec: *"on s6 put the sun in the same spot as it was in the other screen and add a
planet around it the same color as the sheet on s5."*

**Alternatives.** Keep `SystemScreen(variant: .empty)` as S6's ground (rejected: its sun is placed by
`sun.y`, a fraction, so it was the one screen where the sun was somewhere else). Use a palette planet
colour (rejected: the founder named the sheet's colour, which also ties the planet to the sheet that
created it).

**Consequences.** S6 and S6b stop sharing a case: S6 is now its own composition and S6b keeps the System
ground and the arc picker. **The sun became one view** (`sunAvatar`), used by every screen that shows it,
so the "same spot" instruction is structural rather than repeated. `planet.*` is now derived from the
JSON like `chrome.*` and `color.*` — a new `planet.born` value would otherwise have been silently
dropped, which is exactly the class of bug D-145 fixed for two groups. Compile gate green.

**Status:** decided by founder (6 Dec); assistant chose the diameter and the draw order.

---

## 2026-12-06 — S4 says `a W`, with the break kept

**Decision.** S4 reads **`To plan a W and earn way more` / `points, swipe _down_ twice.`** — the
founder's words, with a **deliberate break** after `more` (a `\n` in the register), the same statement
size and line spacing, and `down` underlined as before. The register's `\n` becomes a real newline in
Swift and a `<br>` on the sheet.

**Why.** The founder, 6 Dec: *"on S4 make the text say 'To plan a W and earn way more points, swipe down
twice.' with the same line break, spacing, and underline on the down word."* The break is specified, and
letting a longer sentence wrap where it likes would have produced a different rag from the one judged.

**Alternatives.** Leave the string unbroken and let the layout wrap it (rejected: the instruction names
the break, and the natural wrap of the new wording is not the old one). Push the break into the view
(rejected: the break is part of the wording as delivered — the register holds it).

**Consequences.** The register is now the one place a *line break* is also recorded, which is a small
extension of copy-as-data: `\n` is the only control character it will carry, and the generator converts
it once, in `plain()`. The sheet draws the break as `<br>` with `white-space: pre-line`, so both surfaces
break at the same word.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — The sheet's pairs take fixed columns at 2.5 and 7.5

**Decision.** The sheet's two pairs are **centred on fixed columns** — the first button's centre at
`chrome.field.columnLeft` (100 pt, 2.5 cells), the second's at `chrome.field.columnRight` (300 pt,
7.5 cells) — replacing the space-between that distributed them to the block's edges. Chips now sit in
the **same 56 pt row** as every other field, so the hairline under them is as far away as the hairline
under any other field. And the section gap widened again: `chrome.field.gap` 32 → **48**.

**Why.** The founder, 6 Dec: *"for the repeat/gate and day/time buttons, center them at 2.5 and 7.5
respectively. also add even more vertical spacing between each button section. and the repeat/gate
buttons need to be the same distance from the line below them as all the other fields."*

**Alternatives.** Keep space-between (rejected: it pins each item to an edge, so the two pairs' items
cannot share columns, and the founder named the columns). Give the chips a shorter row and add padding
to equalise the gap (rejected: padding is a fudge where a shared row is the actual structure).

**Consequences.** The form is full width and **insets its own parts** — the separators carry the gutter,
the single fields carry the gutter, and the pairs position themselves in screen coordinates — because a
column at 2.5 cells cannot be expressed inside a 354 pt content box without translating every value.
The two pairs now line up with each other, which is the visible change: `repeat` above `Day`, `gate`
above `time`. Chip height (40) is unchanged; only the row it sits in grew, so the chip's optical gap to
the line is 8 pt against a text row's ~12 — if that reads as uneven on the render, the chip height is
the value to raise, not the row.

**Status:** decided by founder (6 Dec); assistant carried the columns and the row.

---

## 2026-12-06 — The score sits on the x = 9 line

**Decision.** The point count — badge and gold number — is right-justified to the **x = 9 line**: its
right edge at **360 pt**, where `continue`'s capsule right edge sits, on every screen that shows it
(S3c and S4).

**Why.** The founder, 6 Dec: *"make the score (gold number iwth emoji to the left of it) right justified
to the 9 line (40pts away from the right edge) across all screens ofc"*.

**A 2 pt note.** The instruction says 40 pt from the right edge, which is 362; the x = 9 line is 360, and
360 is what `continue` uses, so 360 is what was taken — the same line, and a two-point disagreement
between two ways of naming it. If 362 is meant, it is one value in the manifest.

**Alternatives.** Keep the gutter (378) and lose the alignment with the capsule (rejected: the founder
asked for the line, and two right edges four points apart read as an error).

**Consequences.** The count moves 18 pt left, and its badge moves with it. The row is `count` in the
manifest, shared by both screens, so "across all screens" is structural rather than repeated. Nothing
else moves; this is a position, not a re-composition.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Sections are 100 pt, and the chips are the `continue` capsule

**Decision.** Two changes to S5's form:

1. **Every field section is 100 pt tall** — `chrome.field.height` and `chrome.field.titleHeight` are both
   100; only the Title's *type* is larger.
2. **The `repeat` / `gate` chips are the `continue` capsule** in every respect but colour: capsule shape,
   `chrome.button.height` (44), `chrome.button.stroke` (1), `chrome.button.padX` (14), and the label at
   `buttonLabel` (21 pt) in regular weight — drawn in the sheet's ink instead of the accent.
   `chrome.field.chipHeight` is deleted, since the chip is no longer a thing of its own size.

**Why.** The founder, 6 Dec: *"make each field section of s5 be 100pts tall. make the pills around repeat
and gate match the shape/style/height/other spacing (except color) of the pill excapsulating 'continue'."*

**Alternatives.** Keep a 40 pt chip and add padding to match the optical gap (rejected: the founder named
the capsule as the reference, and matching its numbers is the only version that stays matched when the
capsule changes). Keep `field.titleHeight` at 72 (rejected: "each field section" is not "most of them").

**Consequences.** The sheet's form now runs on two numbers — a section is 100, and the gap between
sections is 48 — so the block is roughly 4 × 148 = 592 tall before its standing-off-the-curve inset,
which is most of the 654 pt sheet. It fits today because the Title's section is the last one and sits
above nothing; if a fifth section is ever added it will not, and that is the number to revisit rather
than the sheet's height. The chips at 21 pt are now a point smaller than the `Day`/`time` labels beside
them at 22, which is what "match `continue`" means and is worth checking on the render: if the pairs look
mismatched, the honest fix is the pairs, not the chip. Compile gate green.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Every section's content sits the same distance off its line

**Decision.** A section's content is **bottom-aligned** by one derived inset — what a line of copy
leaves below its own box, `(fieldHeight − statement line box) / 2` — so a capsule and a word stand the
same distance off the divider beneath them.

**Why.** The founder, 6 Dec: *"repeat and gate words/buttons need to be the same distance from the
line/field separator below them as the distance that day, time, and description are all taking."* The
chips had been centred in a taller row, which left them 6.5 pt closer to the line than the copy.

**Alternatives.** Pad the chip by eye (rejected: a fudge where a shared rule is the structure).

**Consequences.** **Superseded the same day by D-168**, which centres every section's content between
two grid-aligned lines — the alignment rule changed from "same distance off the line below" to "centred
between the lines". This entry is kept because it explains why the inset existed at all, and why it was
removed rather than adjusted.

**Status:** decided by founder (6 Dec); superseded.

---

## 2026-12-06 — Dividers on the 40 pt grid, content centred, one ink

**Decision.** The plan sheet's form is rebuilt as **five sections of `chrome.field.height` (80 pt, two
cells)**, with **every divider falling on a 40 pt line**, each section's content **centred between the
two lines that bound it**, and **one ink** — `color.sheetInk` `#8E9BA6` — for every label **and** every
divider. `repeat` and `gate` each get **their own section**, `gate` above `repeat`. Bottom up: Title,
Description, the date pair, repeat, gate.

**Why.** The founder, 6 Dec: *"every divider that is deviding the txt fields on s5 needs to fall on one
of the 40pt grid lines and the text within them needs to be perfectly vertically centered between. put
repeat and gate on their own sections (gate on top of repeat) rather than on the same line. make the
text all the same lightish grey color, and the divider lines the same color as the text."*

**The conflict, and which way it was resolved.** The previous instruction was **100 pt sections**; 100
is not a multiple of 40, so 100 pt sections and grid-aligned dividers cannot both be true. Sections are
therefore **80** — two cells — which puts every boundary on the grid: with the block's floor 100 pt
above the sheet's base, the four dividers land at 400, 480, 560 and 640 above the page's bottom edge.

**Alternatives.** Keep 100 pt and put only some dividers on the grid (rejected: "every divider" is not
"most of them"). Use 120 pt sections and drop the block's floor to 20 pt above the curve (rejected: an
80 pt section keeps the block clear of the curve and still fills the sheet's lower half).

**Consequences.** The dividers are drawn **inside** each section as a bottom overlay, so a line costs no
height and the grid cannot drift by half a point per boundary. `color.separator`, the chips' capsule
geometry and `chrome.field.gap` as a vertical value all fall away: the chip is no longer a capsule, the
sheet has one ink, and the space between sections is the sections themselves. The ink at `#8E9BA6` on a
`#B6C8D8` sheet is a **placeholder contrast of about 1.9:1** — deliberate for a ghosted field, and far
below the 4.5:1 the HIG asks of content, which is worth knowing: if these are ever real values rather
than placeholders, the ink must darken. Compile gate run after the rebuild.

**Status:** decided by founder (6 Dec); assistant resolved the grid conflict and picked the ink.

## 2026-12-06 — S6's planet orbits the sun

**Decision.** S6's planet is **not concentric with the sun**: it is **30 pt** across and sits on an
orbit of `planet.orbit.radius` (64 pt) at `planet.orbit.angle` (35° above the horizontal), so it is near
the sun and never on top of it.

**Why.** The founder, 6 Dec: *"by saying i want the planet 'around the sun' i meant orbiting around; so
the planet should be 30 px in diameter and positioned near but not on top of the sun"*. The first reading
— a disc enclosing the sun — was the wrong sense of "around", and the correction says so precisely.

**Alternatives.** Keep the enclosing disc (rejected: the founder named the intent). Hard-code the
offset in the view (rejected: a radius and an angle are two values that will be tried independently, and
an orbit is exactly what they are).

**Consequences.** The planet's centre is **computed** from the sun's, so the sun moving moves the planet
with it, and its edge clears the sun's by about 11 pt at the 30 pt size. Two new tokens carry the orbit;
the angle is in degrees because that is how an orbit is thought about. Both are at `P`; the size was
later changed to 50 pt by D-170.

**Status:** decided by founder (6 Dec); assistant chose the radius and the angle.

---

## 2026-12-06 — A darker sheet ink, a 50 pt planet, capitalised words

**Decision.** Three directed corrections:

1. `color.sheetInk` `#8E9BA6` → **`#76838F`** — the labels and dividers on S5 both darken, staying one
   value.
2. S6's orbiting planet is **50 pt** across (was 30).
3. **Every word on S5's form is capitalised**: `Repeat` (C-024), `Gate` (C-066), `Time` (C-068);
   `Title`, `Description` and `Day` already were.

**Why.** The founder, 6 Dec: *"the text and field dividers on s5 need to be a bit darker. also make the
planet on s6 50pts in diameter. capitalize the firt letter of all o fthe s5 field text words."*

**Alternatives.** Give text and dividers separate values (rejected: the founder asked for them to match,
and one ink is what makes them match). Title-case the whole word (rejected: "first letter" is what was
asked, and `Repeat` is not `REPEAT`).

**Consequences.** The ink is now about **2.6:1** on the sheet — still below the 4.5:1 the HIG asks of
content, and intentionally so for ghosted placeholders; if these become real values, the ink must darken
again or the sheet must lighten. The three re-cased words live in the register, so the app and the sheet
both changed from one edit — which is what the copy rule is for. This turn also caught the sheet
hard-coding its own field labels: `paper.py` now reads all six by id from the register, so a recased word
cannot drift between the two surfaces again. Compile gate green.

**Status:** decided by founder (6 Dec); assistant picked the darker ink.

## 2026-12-06 — A darker ink again, a lighter Title, and a colour picker

**Decision.** Three changes to S5:

1. `color.sheetInk` `#76838F` → **`#5E6B77`** — text and dividers darken together, still one value.
2. **The Title takes a lighter weight** (`.light`, a new `type.weight.light` token) so that a 28 pt Title
   has the same stroke thickness as the 22 pt copy. Type that grows takes a lighter cut; that is what
   optical weight means.
3. **A colour picker joins the form**, as its own section above `Gate`: the palette's five colourways in
   a row, each 3/4 of `avatarDiameter` across, in the same 80 pt section as every other field.

**Why.** The founder, 6 Dec: *"text and lines on s5 still need to be a bit darker. even though the word
title is a bit bigger than the other text on this page, its letters need to be the sme thickness as the
other pieces of text. also add another section above gate for a color picker. same style as the rest."*

**Alternatives.** Shrink the Title to match the copy's stroke (rejected: the founder wants it bigger). Set
the Title's weight to `.medium` (rejected: that thickens it further — the complaint is that it is too
heavy, not too light). Add a sixth *colour* token for the picker's dots (rejected: they are the palette
that S2 already uses, and two lists of colourways would drift).

**Consequences.** Two generator changes came with this: `type.weight.*` is now **derived from the JSON**
like chrome, colour and planet — a fourth hand-written list that could have dropped a new weight — and
`weight_lines` maps each to its Swift case. The section count is now **six × 80 = 480**, so with the
block standing 100 above the sheet's base it ends at 800 above the page's bottom, comfortably inside 874;
a seventh section would fit, an eighth would not. **The dividers were also wrong** and are now right:
the code drew a line at the form's floor and none between the top two sections, while the sheet drew
lines at every boundary and none at the floor. Every section except the bottom one now closes with its
own hairline, so the two surfaces agree. Compile gate green.

**Status:** decided by founder (6 Dec); assistant picked the ink and the weight.

---

## 2026-12-06 — `*italic*` joins `_underline_`; S4 and S1 reworded

**Decision.** The register's markup grows to two: **`_word_` underlines**, **`*word*` italicises**, and
both render — in the app through `Copy.attributed`, on the sheet through `<u>` and `<em>`. The generator
no longer strips asterisks. With that:

- **S4** reads `To *plan* a W (and earn way more` / `points), swipe _down_ twice.` — `plan` in italic,
  the earning clause in parentheses, the break held before `points`, `down` still underlined.
- **S1** reads `Let's use that time to take mf dubs` (C-004).

**Why.** The founder, 6 Dec: *"italicize the word 'plan' on s4 and then put 'and earn way more points' in
parenthesis"* and *"on s1 make it read 'time to take mf dubs' rather than time to take dubs"*.

**Alternatives.** Strip every marker in the generator and hard-code the styling in the view (rejected: the
view would hold a range into the copy, which the register owns). Leave asterisks stripped and use only
underline (rejected: the founder asked for italic, and one markup that renders is not a system).

**Consequences.** D-128's rule that the generator drops the register's asterisks is **superseded**: they
are markup now, and `C-013`'s `*fields*` would render italic if that string were ever placed again. Two
control characters reach the app — the `_`/`*` markers and a literal `\n` — and nothing else does. The
apostrophe in `Let's`, the absent capital, and `mf` are all the founder's, verbatim: the register is not a
place to tidy.

**Status:** decided by founder (6 Dec).

---

## 2026-12-06 — S6's orbit widens

**Decision.** `planet.orbit.radius` 64 → **80 pt**: S6's planet sits further from the sun.

**Why.** The founder, 6 Dec: *"make the planet on s6 a bit furrther distance from the sun"*.

**Alternatives.** Move the planet's centre directly (rejected: the orbit is two values, and the gap is a
consequence of them — moving the radius keeps the angle and the "orbiting, not beside it" reading).

**Consequences.** The gap between the two edges is now about 17 pt instead of 11, at a 50 pt planet and a
75.6 pt sun. The centre distance is exactly the radius, because it is computed rather than placed — so
"further from the sun" stays true if the sun's size or position ever changes.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — The picker: ten swatches, a label, and a lift

**Decision.** The plan sheet's colour picker becomes:

1. **Ten swatches** instead of five — `color.swatch.1…10`, the palette's five followed by five more.
2. **A label, `Color:`** (C-069), leading the row at the gutter, in the sheet's ink at the copy size.
3. **Smaller circles** — `chrome.swatch.size` 28 pt, down from 42 — **spread evenly** from the label to
   the far gutter, and **lifted** `chrome.swatch.lift` (8 pt) off the divider below them.

**Why.** The founder, 6 Dec: *"add twice as many colors, space them better above the divider line, make
the circles to represent the colors smaller, and add a label Color:."*

**Alternatives.** Extend `color.planet.*` to ten (rejected: S2 iterates that set, so S2's five colourways
would silently have become ten — the picker's colours are a different thing with a different job). Centre
the row and let the label float above it (rejected: a section is 80 pt, and two stacked rows in it would
crowd the dividers the founder just aligned to the grid).

**Consequences.** `color.swatch.*` is a set of ten, five of which currently repeat the palette's values —
duplication that is **deliberate**, because the two lists will diverge: a planet's colour is what the user
picks for their sky, a swatch is a choice in a form. The row is distributed with spacers rather than by
measuring, so ten fit the width without arithmetic; if eleven were added they would still fit, and the
swatches would get the space they need. The lift is a token because "better above the divider" is a value
that will be tried twice.

**Status:** decided by founder (6 Dec); assistant picked the five new colours and the geometry.

**Cleanup note, same day.** `chrome.field.gap` (48) is now used only as a minimum spacing inside the
picker and the `continue` capsule no longer shares its values with anything on this sheet — the chips
that borrowed it are gone (D-168). It is a candidate for retirement at S10 if nothing else needs it.

## 2026-12-06 — The picker is two rows of five, in equal cells

**Decision.** The picker is **two rows of five swatches**, `Color:` occupying **`chrome.swatch.labelWidth`
(96 pt) at the left of the top row**, and the bottom row leading with a clear spacer of the same width so
the two rows **share their columns**. Each swatch sits in an **equal-width cell** (`maxWidth: .infinity`)
within its row, so the spacing is even by construction rather than by arithmetic, and `chrome.swatch.rowGap`
(8) separates the rows.

**Why.** The founder, 6 Dec: *"two rows, the swatches need to be evenly/properly spaced apart, and the
color: word should take up the leftmost side of the top row"*.

**Alternatives.** Compute ten x-positions and place each swatch (rejected: it is arithmetic that has to be
redone whenever the count changes, which is exactly what happened at five, then ten). Put the label above
both rows (rejected: the founder placed it *in* the top row, on the left).

**Consequences.** The block is 64 pt tall (two 28 pt rows and an 8 pt gap) inside an 80 pt section, so it
sits with 8 above and 8 below — the lift now nudges a block that already fits rather than a single row.
Adding swatches no longer needs any layout change as long as they stay in fives: an eleventh would make
the second row uneven, and the honest fix then is six columns, not a wider gap. Both new values are tokens
at `P`. Compile gate green.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Twelve swatches, more distinct hues, and a label at 20

**Decision.** The picker becomes **twelve swatches in two rows**: five beside `Color:` on the top row,
and **seven below it** — the first two filling the label's own width, so the last five sit under the top
row's columns. The hues are **re-spread round the wheel** so any two are tellable at 28 pt, the block
stands **16 pt** off the divider (was 8), and the `Color:` label starts **20 pt** from the left edge
rather than on the gutter.

**Why.** The founder, 6 Dec: *"add two more colors to the left side of the bottom row of colors. give it all
more margin from the divider below. make the colors more diverse/distinuishable. and make the "color:"
word starting 20pt from the left side."*

**Alternatives.** Put the two new swatches at the right of the bottom row (rejected: the founder said the
left, and the label's width is the only place in that row that is empty). Keep the old hues and add two
more (rejected: five of the old set were near enough to be indistinguishable, which is the complaint).

**Consequences.** `color.swatch.1…12` is now a palette of its own, spread across red, orange, yellow,
lime, green, teal, blue, indigo, violet, magenta, pink and brown — the first five no longer repeat
`color.planet.*`, so nothing here shares a value with the planets and neither list can drag the other.
The label's 20 pt inset is its own token because the gutter is 24 and the instruction was 20 — a
four-point difference that would otherwise be lost. The bottom row is now **seven** across the same
height, so the block is wider, not taller, and the 80 pt section still holds it with room.

**Status:** decided by founder (6 Dec); assistant chose the twelve hues.

## 2026-12-06 — The form sits in a box on x 1–9, y 7–19

**Decision.** Four things, and the last one fixed the arithmetic of the first two:

1. **The dividers run from x = 1 to x = 9** — 40 to 360 — instead of gutter to gutter.
2. **A hairline box, in the dividers' own style** (`sheetInk`, `chrome.separator.width`, 20 pt corners),
   surrounds the whole form, its edges on **x = 1…9 and y = 7…19** — a 320 × 480 pt box.
3. **The form moved down 40 pt**, from a floor of 320 to **280**, so that **six 80 pt sections fill the
   box exactly**: floor 280, top 760.
4. The dividers therefore land at **y = 360, 440, 520, 600 and 680** — every one a 40 pt line, 80 apart,
   with the section above the `Gate` boundary counted like the rest.

**Why.** The founder, 6 Dec: *"the divider between 'gate' and 'color' sections is too high compared to the
rest of the dividers which are all spaced 40 pts away from each other. so move that divider slightlyyy
down in order to match the distance of the rest. then, move every element in the whole sheet up about 42
points; so that the divider lines all sit on a gridline. then, make each divider line start at x=1 and end
at x=9. then add a thin (in the same style as the divider lines)box around all the content with 20pt
rounded corners, and edges on x=1 and x=9 and y=7 and y=19."*

**What the "42" turned out to be.** Not 42 and not up: the box's own span settles it. Six 80 pt sections
are 480 tall, and y = 7…19 is exactly 480 tall, so the form has to sit **down** 40 pt to fill the box —
280 to 760. That also makes the five dividers land on 40 pt lines, which was the reason given. The
reported "divider just above `Gate` being too high" was the form's floor sitting at 320 instead of 280, so
the top boundary had 82 pt of air above it against the others' 80.

**Alternatives.** Keep the floor at 320 and make the box taller (rejected: the founder gave the box's
edges, and they are the thing the form has to agree with). Shift by 42 (rejected: it leaves the dividers
2 pt off the lines it was meant to reach).

**Consequences.** The block is now **exactly** the box's inside: 480 pt of sections between two hairlines at
the box's floors, and the box's top edge doubles as the form's top boundary. `chrome.sheet.blockBottom`
60 (from the sheet's base) and `chrome.field.boxRadius` 20 are the only new numbers; the box's geometry is
`10` cells wide minus two, so it is written as `8 × cell` and `12 × cell` rather than as four points.
`paper.py` draws the same box and the same shorter dividers. Compile gate green.

**Status:** decided by founder (6 Dec); assistant resolved the numbers.

## 2026-12-06 — The picker's spacing, worked out rather than guessed

**Decision.** The colour picker is **twelve swatches in two rows of six**, and every number in it comes
from the project's own grid:

| | Value | Why |
|---|---|---|
| the form's inner rail | `chrome.field.inset` **16** | inside the box's edge at x = 1, so content runs 56…346 while the dividers run the box's full 40…360 — the grouped-list separator inset the research described |
| label width | `chrome.swatch.labelWidth` **72** | `Color:` at 22 pt measures about 62; 72 leaves it air and keeps the second row's indent exact |
| cells per row | **6** | twelve divides evenly, so the two rows are symmetric where five-and-seven was not |
| dot | `chrome.swatch.size` **28** | unchanged |
| gap between dots | **8.3**, from equal cells | six cells of 36.33 in the 218 pt the label leaves: 28 pt dot, 8.3 gap — the 8 pt step |
| row gap | **8** | two 28 pt rows and an 8 pt gap are 64 inside an 80 pt section, 8 pt of air above and below |
| the whole block | **+10**, floor 280 → **290** | the founder's raise |

**Why.** The founder, 6 Dec: *"raise everything up another 10 points. and then think critically about how
to place the color swatches (quantity, spacing between themselves and their borders/edge, best/most
spacious positioning of the color word, etc.) … you could even raise the height of that section by 10pts
if needed but think critically to get the most even, consistent, aesthetic spacing."*

**What the critical look found.** Three things, in order of how much they mattered:

1. **The rows didn't respect the box.** Every field padded by `chrome.gutter` (24) — which is outside the
   box's edge at 40 — so the form was *wider* than its own frame. The fix is one token: the rail is
   `chrome.field.inset` (16) *inside* the box, and the dividers keep the box's full width. That is the
   grouped-list pattern exactly, and it made the swatch arithmetic land on 8.
2. **Five-and-seven was asymmetric.** Twelve divides into two rows of six; the label takes the top row's
   leading 72 pt and the bottom row indents by the same, so the columns line up and neither row is
   odd-one-out.
3. **The label could not go above the rows inside 80 pt.** A 31 pt label plus two 28 pt rows plus gaps is
   95 pt, and a taller section would break the `6 × 80 = 480 = 12 cells` relationship the box depends on
   — so the label stays inline, on the rail, where it reads as the first column rather than a heading.

**Alternatives.** Raise the picker's section to 120 and put the label above (rejected: it breaks the box's
arithmetic for 15 pt of air). Ten swatches in five-and-five with the label inline (rejected: the founder
asked for twelve, and six-and-six is the symmetric way to have them).

**Consequences.** `chrome.swatch.labelInset` and `chrome.swatch.lift` are deleted — the label now lives on
the rail and the block is centred, so neither had a job. The box moved with the form because they share a
bottom edge in one stack, so "raise everything by 10" was one token. **The dividers are now 10 pt off the
40 pt lines** (y = 370, 450, 530, 610, 690): the raise was asked for and the grid alignment was asked for
earlier, and they cannot both hold — if the alignment matters more, the raise is 40 and not 10, and that is
one number.

**Status:** decided by founder (6 Dec); assistant worked out the spacing and recorded the trade-off.

## 2026-12-06 — The picker's section is 100, and the label goes above

**Decision.** The colour picker's section is **`chrome.field.pickerHeight` 100** — 20 taller than the
other five — and the 20 pt buys the thing that resolves every earlier compromise: **`Color:` moves above
the rows**, so the two rows of six get the **whole rail** instead of sharing it with a label.

| | before | after |
|---|---|---|
| swatch diameter | 28 | **30** |
| gap between swatches | 8.3 | **18.3** |
| label | inline, taking 72 of the row | above, on the rail |
| section | 80 | **100** |

**Why.** The founder, 6 Dec: *"lets make the color section 20pt taller; design the interior of it to be as
aesthetic/spacious as possible, leave the rest of the sheet the same. the color sawtches need to be able to
be a bit larger and more spaciously spaced."*

**Why the label had to move.** Twelve swatches are **width-bound**, not height-bound: six cells across the
290 pt rail with the label taking 72 left 36.3 pt per cell, so a 28 pt dot could only have an 8.3 pt gap,
and 30 pt would have been 6.3 — the opposite of spacious. Moving the label out of the row gives every cell
48.3 pt, which is an 18.3 pt gap at 30 pt. The extra height is what pays for the label's line above; the
swatches themselves get their space from *width*, and the taller section is what frees the width.

**Alternatives.** Keep the label inline and use the extra 20 pt for vertical air alone (rejected: it leaves
the gaps at 8.3, which is the thing the founder asked to grow). Three rows of four (rejected: 3 × 30 plus
gaps does not fit 100 pt, and two rows are a single control's ranks rather than a grid of three).

**Consequences.** `chrome.swatch.labelWidth` is deleted — nothing shares the row with the label now. The
**box wraps the form rather than the cells**: it is 500 pt tall, which is not a multiple of 40, because it
is `5 × chrome.field.height + chrome.field.pickerHeight`. That is a deliberate change of principle — the
box follows the form, where before both followed the cell — and it is written as one expression so the two
cannot drift. The block's floor is still 290 and the box still ends where the form's floor does, so the
sheet's lower geometry is unchanged, as instructed. **Twice now a block replacement has swallowed a
neighbouring declaration** (`datePair`, both times) and the file still parsed; `AGENTS.md` §2d now says to
gate before committing for exactly that reason.

**Status:** decided by founder (6 Dec); assistant worked out that the space had to come from the width.

## 2026-12-06 — Ten swatches, one gap, even on every side

**Decision.** The picker is **ten swatches, five per row**, and **one value — `chrome.swatch.gap` 12 — is
the gap between swatches, the gap between the rows, and the margin above and below the block.** `Color:`
sits on the top row's line, in an `chrome.swatch.labelWidth` column of 70.

**Why.** The founder, 6 Dec: *"colors are spaced terribly. need to be all even spacing on all sides of
every swatch. delete some swatches if needed. put the color word on the same line as the top line of
swatches and align it all properly."*

**The arithmetic, solved rather than chosen.** Even-on-every-side is three identities, not a look:

- **vertically**, if the margin equals the gap: `2d + 3g = 100` (the picker's section)
- **horizontally**: `L + g + 5d + 4g = 290` (the rail, `chrome.field.inset` inside the box)
- **the labels' column**: `L` is the text's width plus air, and the stack's own 12 pt spacing is the gap
  that follows it

Setting `g = 12` gives `d = 32` from the vertical identity and `L = 70` from the horizontal — an exact fit,
no leftovers, so nothing is distributed by eye. Twelve swatches cannot be made even: six per row needs
48.3 per cell against a 32 pt dot, and 12 away from the label's column the label would have 49 pt, less
than `Color:` needs. Ten is the count the even spacing allows at this size, which is why two were deleted.

**Alternatives.** Keep twelve and keep 8.3 pt gaps (rejected: that is the complaint). Keep twelve with
equal cells (rejected: the gap then depends on what is left over, which is what made the spacing uneven).

**Consequences.** `color.swatch.11` and `color.swatch.12` are deleted — dead tokens invite clutter.
`chrome.swatch.rowGap` is replaced by `chrome.swatch.gap`, because two names for one value is how they
drift apart. The dots are no longer in equal cells: they are their own size with a fixed spacing, which
is the only way the gap is the gap rather than a remainder. The last swatch's right edge lands exactly on
the rail's edge at 346, mirroring the label's left edge at 56.

**Status:** decided by founder (6 Dec); assistant solved the numbers.

## 2026-12-06 — The bottom row is staggered half a pitch

**Decision.** The bottom row steps **half a pitch left — 22 pt, `(32 + 12) / 2`** — so each of its swatches
sits in the gap above it rather than under a neighbour.

**Why.** The founder, 6 Dec: *"shift the bottom row all to the left so that their top is between the space
in between the [swatches] on the top row."*

**What it does to the block's edges.** The bottom row now runs 116…324 where the top runs 138…346: it hangs
22 pt further left, ending 22 pt short of the rail on the right. That asymmetry is the stagger itself, not
a margin to be corrected — the two rows are one staggered block, and their outer edges cannot both sit on
the rail once one is offset. The bottom row's first swatch therefore sits under the end of `Color:`, which
is the only place left for it once the row has moved half a step.

**Consequences.** The half-pitch is derived from the two tokens (`size + gap`, over two) rather than
written as 22, so it stays half a pitch if the swatch size or the gap ever changes. Four of the five bottom
swatches centre exactly on the top row's gaps; the fifth has no gap to sit in and takes the position one
step further out, which is what a staggered grid does at its edge.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — `Date` and `time`, on x = 3 and x = 7, divided

**Decision.** Three changes to the date row, all inside the same 80 pt section:

1. **`Day` becomes `Date`** — C-067 in `COPY.md`, so the sheet and the copy document cannot disagree.
2. **The two words centre on x = 3 and x = 7** — 120 and 280 pt — instead of 2.5 and 7.5 cells, so each
   word's centre sits on a whole cell.
3. **A vertical divider at x = 5** — 200 pt — in the horizontal dividers' own style: `sheetInk`,
   `chrome.separator.width` 0.5, full height of the section.

**Why.** The founder, 6 Dec: *"on the sheet, change 'Day' to 'Date'. center the Date and Time words on x=3
and x=7 respectively. and add a vertical divider line between the two in the same style as the other
divider lines."*

**What the divider is for, structurally.** It turns the section into two cells, which is what the words
were already pretending to be: before, two centred words floated in one 320 pt field and the only thing
separating them was air. With the divider at the halfway line, the row is a table row — and the wording of
the request ("in the same style as the other divider lines") is what keeps it from becoming a second kind
of line: same ink, same half-point, same full-height span, so it reads as part of the same lattice.

**Consequences.** The divider spans the section's whole height, which means it meets the horizontal
dividers at both ends — the crossings are the point (a table's cell boundaries meet), not an accident.
`chrome.field.columnLeft` and `columnRight` move from 100/300 to 120/280, so any future pair reuses whole
cells rather than half ones. The divider is written as `5 * Tokens.Grid.cell` rather than as 200, so it
stays the halfway line if the grid ever changes.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — An eleventh swatch, and the box's floor on y = 7

**Decision.** Two things:

1. **An eleventh colour joins the bottom row's left** — `color.swatch.11` `#D9486B`, the wheel closing back
   toward red — with the same 12 pt gap, so the row is six and runs 72…324 while the top row stays five.
2. **The box's floor sits on y = 7** (280 pt). That is a 10 pt move down, spent as **the sheet 4 and the
   content a further 6**: `plan.sheet` 220 → **216** and `chrome.sheet.blockBottom` 70 → **64**, so
   216 + 64 = 280.

**Why.** The founder, 6 Dec: *"add one more color on the left side of the bottom row, space it perfectly
alongside the other color swatches. then, move the sheet and all content in the sheet down slightly so that
the bottom of the rounded box (and bottom of the title box) sits at y=7."*

**Why the move is split 4 and 6.** A straight 10 would put the sheet's base at 210, which is **not a legal
y**: `gen-layout.py` rejects anything that is not 4k (D-118, D-134), and it rejected this one. The base is
the sheet's horizon, so it is a layout value and cannot take a 2 pt offset; the block's bottom is a token
and can. Four down on the horizon and six more inside the sheet is the same 10 pt for the content, which is
what the constraint was about, and it keeps the box's floor exactly on y = 7.

**Consequences.** The bottom row's lead is now `chrome.swatch.labelWidth − 3 × halfPitch` = 4 pt, because
one and a half pitches left of `Color:` is what puts six swatches where five staggered ones were. That is a
derived number, not a chosen one — adding a twelfth on the same side steps it by another pitch and the
expression stays true. The staggered columns still line up: four of the six centre on the top row's gaps,
and the two at the edges take the positions a staggered grid gives them. `chrome.sheet.height` follows the
base to 658 so the drawn surface and its manifest entry cannot disagree.

**Status:** decided by founder (6 Dec); assistant resolved the 4/6 split from the grid rule.

## 2026-12-06 — The surface drops 20 while the form holds still

**Decision.** The sheet's base goes from 216 down to **196**, and **the content does not move**: the block's
bottom goes from 64 to **84**, so 196 + 84 = 280 — the box's floor is where it was, on y = 7.

**Why.** The founder, 6 Dec: *"keep the content (box, dividers, text etc) in the same place but move the
sheet down another 20pts."*

**What that means structurally.** Until now the content hung off the sheet's edge, so moving the surface
moved the form with it — one number could not be changed without the other. Now the two are separated: the
base is a layout value, the block's bottom is a token, and the form's position is their sum. Holding the sum
while moving one term is what makes "move the sheet but not the content" expressible at all. The consequence
is that the form now stands **84 pt** off the curved base instead of 64, so the gap under the box has grown
by the 20 the surface dropped — visible as more blue beneath the panel, which is the point of the request.

**Consequences.** `chrome.sheet.height` follows the base to 678. 196 is a legal y (4 × 49), so this one went
in whole — unlike the previous 10, which had to be split.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Small swatches, unmoved; and S4 stops hedging

**Decision.** Two unrelated things in one pass:

1. **The swatches shrink to 28 pt and stay exactly where they were** — every centre unmoved, top row
   154…330, bottom row 88…308. Because the **pitch stays 44**, the gaps widen to **16** to absorb the 4 pt
   the circles gave up.
2. **S4's copy becomes `To *plan* Ws and earn way more\npoints, swipe _down_ twice.`** — the parentheses
   went, `any` came and went, and `W` became `Ws`. `plan` is still italic and `down` still underlined.

**Why.** The founder, 6 Dec: *"decrease the size of each color swatch while keeping them in the same
positions"* and *"remove the word any from s4 and say 'Ws' instead of 'W'"*.

**The trade the fixed positions force.** Even spacing on every side was D-180's rule: the margin above and
below equals the gap. With the centres pinned at a 44 pt pitch inside a 100 pt section, that identity
**only holds at d = 32** — the value we just left. At 28 the block is 72 pt in a 100 pt section, so the
margins come out at **14** against a gap of **16**. Two points. Recovering exactness would cost a visible
2 pt shift: a 104 pt section would restore margin = gap = 16 but sit the block 2 pt lower, and a 96 pt one
gives margin 12 against gap 16. Positions were the explicit instruction, so positions won and the two
points stay.

**Consequences.** `chrome.swatch.labelWidth` goes 70 → **68**, which is not cosmetic: the first centre is
`rail + labelWidth + gap + d/2`, so with the gap at 16 the column had to give up 2 for the centre to stay at
154. The bottom row's derived lead (`labelWidth − 3 × halfPitch` = 2) lands its first centre on 88 for the
same reason. One gap token still serves the horizontal gaps and the row gap.

**Status:** decided by founder (6 Dec); assistant recorded the 2 pt trade rather than silently absorbing it.

## 2026-12-06 — The surface drops another 20, the form still holds

**Decision.** The sheet's base goes 196 → **176**, and the block's bottom goes 84 → **104**, so the sum is
still 280: **the box, dividers and text do not move.**

**Why.** The founder, 6 Dec: *"make the bottom of the baby blue background sheet another 20pts lower than it
is. keep other content on that screen the same."*

**What changed in the picture.** The panel now curves 20 pt further down the screen, and the only thing that
visibly moves is **the blue beneath the form**: the gap under the box goes 84 → **104**. That is what the
separation from D-184 buys — the surface and the form are two numbers and their sum, so a request to move
one while pinning the other is a one-line change in each of two places rather than a re-layout.

**Consequences.** `chrome.sheet.height` follows to 698. 176 is a legal y (4 × 44), so this went in whole.

**Status:** decided by founder (6 Dec).

## 2026-12-06 — Every field on the sheet asks

**Decision.** Each label on S5 ends in a question mark **except `Color:`**: `Gate?`, `Repeat?`, `Date?`,
`Time?`, `Description?`, `Title?`.

**Why.** The founder, 6 Dec: *"keep text centered where it needs to be etc but add a question mark to the end
of each word on s5 except color."*

**What it changes.** Nothing about position: every one of these is centred — the single fields in their
sections, `Date?` and `Time?` on x = 3 and x = 7 — so the added glyph grows the word symmetrically about
its own centre. The one visible side effect is `Date?` and `Time?` sitting a hair closer to the vertical
divider between them, because each word is now a glyph wider on the side facing it. Both centres are still
exactly 120 and 280, so the divider still bisects the gap.

**Why `Color:` is exempt.** It is the only label naming a control rather than asking for an answer; the
questions are the fields, and the picker's word is what tells you which field this is.

**Consequences.** Six entries in `COPY.md` changed, so the sheet cannot drift from the document (D-128).

**Status:** decided by founder (6 Dec).

## 2026-12-06 — The picker starts at the sheet's own blue, and it is selected

**Decision.** Three things about the picker, and the third is made necessary by the first:

1. **The first swatch is the sheet's blue** — `color.swatch.1` = **#8FA5BA**, the palette's `sheetDeep`.
2. **It wears a selection ring**: a circle `chrome.swatch.ring` **8 pt wider in diameter** than the swatch
   (36 against 28), drawn in the dividers' own style — `sheetInk` at `chrome.separator.width` 0.5.
3. **The other ten are reordered into one run round the hue circle** from that blue: blue → teal → green →
   lime → yellow → orange → red → rose → magenta → violet.

**Why.** The founder, 6 Dec: *"the first color to the left of the word should be the same as the baby blue
swatch and have a circle around it to show its selected (8px wider in diameter than the swatch itself, same
style as the other lines on this page.) and then the other swatch colors should be arranged to look good with
this baby blue coming first instead of bright orangeish."*

**Why the deeper of the two blues.** The surface is `color.sheet` #B6C8D8 over `color.sheetDeep` #8FA5BA.
Using the lighter one would put a dot on the sheet that is invisible where the gradient is light — the ring
would be circling nothing. `sheetDeep` is still the sheet's own blue and reads against both ends of the
gradient.

**Why the ring is not optional.** If the selected colour is the page's own colour, the fill alone cannot say
"chosen" — without the ring the first swatch looks like a hole. The ring does the work the fill cannot, and
it is deliberately the same hairline as the box and the dividers so it joins the page's line language rather
than becoming a new mark. Eight wider leaves 8 pt of air to its neighbours at the 44 pt pitch, so the ring
never touches the next swatch.

**Consequences.** The old #5B6FD6 indigo is dropped to keep eleven: it sat between the new blue and the
violet, which would have broken the run round the wheel with two adjacent blues. The ring is keyed on the
swatch's **absolute** index, not the row's, or the second row's first swatch would wear a ring too.

**Status:** decided by founder (6 Dec); assistant chose the deeper blue and the eleven-colour order.

## 2026-12-06 — The bottom row reverses, the palette mutes, the first swatch is the page

**Decision.** Three changes, and the third slightly corrects D-188:

1. **The bottom row reverses.** Read left to right it now runs violet → magenta → rose → red → orange →
   yellow, so the two rows sweep out from the page's blue and back through the warm end, rather than both
   running clockwise from cool to warm.
2. **Every colour mutes by a quarter of its saturation** — hue and lightness held, saturation × 0.75. The
   blue goes #3E9BE0 → **#5298CC**, the yellow #E8C22C → **#D0B443**, and so on.
3. **The first swatch is painted as nothing at all** — no fill, so the surface shows through it exactly.

**Why.** The founder, 6 Dec: *"i think if the order of the bottom row of swatches was reversed it would look
better. aso make all the colors a bit more muted. and the first color that is supposed to share the same
color as the background needs to share EXACTLY the same color as the background and only be able to be
differentiated through the 'select' circle around it."*

**Why "exactly" means no fill.** D-188 gave the first swatch `sheetDeep`, which is the *top* end of the
surface's gradient. The swatch does not sit at the top of the surface — it sits about 120 pt down, where the
gradient has already moved on — so a flat `sheetDeep` was visibly a darker disc on a lighter field, which is
precisely what the founder is objecting to. Any single hex is wrong somewhere on a gradient. The only value
that is exact at every point is the surface itself, so the swatch is left unpainted and the background is
literally what you see inside its ring. That also settles the earlier `sheet` vs `sheetDeep` question: there
is no choice to make.

**Consequences.** The palette's numbering follows the visual order, so `color.swatch.1` is the page, 2–5 the
top row, 6–11 the bottom row — the token and the position cannot disagree. The muting is a palette-wide
operation rather than eleven hand-picked hexes, so the relationships between the hues are preserved and the
whole row reads softer without any one swatch standing out. The ring alone now carries the selection, which
is why D-188's ring was not decorative.

**Status:** decided by founder (6 Dec); assistant applied the muting as one transform.

## 2026-12-06 — Both rows step 4 toward y = 18.25, which they already centred on

**Decision.** The row gap goes 16 → **8** (`chrome.swatch.rowGap`), so the top row lands at **748** and the
bottom at **712** — each **4 pt closer to y = 730** (18.25 cells), the same amount, one down and one up.

**Why.** The founder, 6 Dec: *"bring the swatches all (evenly) slightly closer to y=18.25. so the top row will
move down slightly and the bottom row will move up slightly. all the same amount."*

**What the arithmetic said first.** The two rows were **752 and 708**, and their midpoint is **730** — the
block was already centred on y = 18.25 exactly, each row 22 pt away from it. So "closer by the same amount"
cannot mean re-centring, which is a no-op: the only move that takes both rows toward that line by an equal
amount is a **tighter gap**, and any such move leaves the midpoint where it is. Four points each is the
project's own step.

**Consequences.** There are now two vertical and horizontal numbers where there was one — `swatch.gap` 16
across, `swatch.rowGap` 8 between the rows — which is a deliberate split, not a forgotten consolidation: the
horizontal gap is fixed by the 44 pt pitch the swatches must keep, and the row gap is now a free value. The
cost is that D-180's even-on-every-side is gone by a wider margin (margins 18, gap 8), and this is the second
step away from it — the first was the smaller swatches in D-185. If exact evenness matters again, it wants a
section height that fits the gap, not another nudge.

**Status:** decided by founder (6 Dec); assistant reported that the pair was already centred and took the
only reading that moves both.

## 2026-12-06 — The render found two defects the sheet could not

**Decision.** Two fixes, both found by measuring the first real render of S5 rather than by looking at it:

1. **The picker's rows are pinned to `chrome.swatch.size`.** `Color.clear` is flexible in *both* axes, so
   the second row's spacer stretched the row to fill the 100 pt section, which stretched the whole stack and
   pushed the first row up against the box's top border. Both rows now carry `.frame(height: size)`, which
   also stops the label's taller line box from stretching the first one.
2. **`Copy.c013` goes through `Copy.attributed`.** It was a plain `Text`, so the asterisks in
   `Plans have *fields*.` were drawn on the screen.

**How they were found.** Not by eye — by measuring the PNG. `scripts/render.sh` also had two bugs that made
it report failure on a successful build (`status: finished` against a `!= "success"` test, and artifacts
typed `bundle` excluded by a `type == "file"` filter), so the PNGs were pulled by hand and the script fixed.
Then the pixels were read against the manifest:

- **the box and its seams were exact**: 780, 680, 600, 520, 440, 360, 280 — every one as designed;
- **the swatch rows were not**: measured at **766** and **712** rather than 748 and 712, i.e. 54 apart
  instead of 36, with the top row's circles tangent to the box's border.

**Why the sheet was silent.** `paper.py` computes the row centres arithmetically, so it drew 748 and 712 —
correctly, for the manifest, and wrongly for SwiftUI, which lays out a `VStack` with a flexible child as a
fill rather than as its ideal size. This is the exact class of fault the render exists to catch, and the
argument for keeping the cheap sheet and the expensive render as separate gates instead of trusting either.

**Consequences.** D-190's row gap survives; the 4 pt per row is now actually applied. The markup convention
is now checked for both strings that carry it (C-011, C-013) — the other had been right all along, which is
why the fault was easy to miss.

**Status:** found by assistant in the render; fixed under D-150's rule (no composition changed).

## 2026-12-06 — `samples/` is the default environment of this stage

**Decision.** The working surface for this whole visual-development stage is
**`samples/index.html` → `samples/ghost/index.html`** — the sheet `scripts/paper.py` regenerates from
`design/`. That page is now an entry point in its own right: the live sheet first, a short statement of how
the environment is meant to be used, and the retired probes kept below rather than deleted. `AGENTS.md`
§2b records the three tiers and the rule that binds them.

**Why.** The founder, 6 Dec: *"we need to consider this samples/index place we have been working the default
environment/place for this entire visual development stage of our design process."*

**What the rule is, in one line each.** The sheet is where moves are made, because it is free and 1:1 on the
lattice. The compile gate proves the names resolve. The render is the arbiter — **when the two disagree the
render is the truth and the sheet is the bug**, which is precisely what D-191 was. A sheet can never prove a
SwiftUI behaviour; it can only make the render worth its minutes.

**Consequences.** `samples/index.html` stopped describing itself as "throwaway probes"; it is the front door
of the stage. The probes stay, unlinked from the process but linked from the page, because each answered a
question that is still being relied on.

**Status:** decided by founder (6 Dec); assistant wrote it down as standing instruction.

## 2026-12-06 — The render verifies itself: a third defect, and the instrument that finds it

**Decision.** `scripts/verify.py` measures a render against `design/` and prints a table of expected, found
and delta — every hairline, the sheet's base, the Date/Time divider, the picker's two rows, its pitch and its
diameter. Exit code 0 when everything is within 2.5 pt. `scripts/render.sh` now runs it on the pulled set, so
a render reports on itself before anyone looks at it.

**Why.** D-191's two defects were found by measuring one PNG by hand with Pillow. That is not a process, it
is patience — and it found a **third** defect on the second attempt: the picker's `VStack` had no
`alignment`, so it centred its rows, and the shorter bottom row sat **12 pt right** of the stagger the
manifest describes. Fixed by `VStack(alignment: .leading, ...)`.

**What the first two renders actually said.** With the instrument in place, S5 measured as follows — the
first column is the manifest, the second the pixels:

| | expect | found |
|---|---|---|
| box top / seams / floor | 780, 680, 600, 520, 440, 360, 280 | all within **0.3 pt** |
| the sheet's base | 176 | 175.7 |
| `Date?`/`Time?` divider | 200 | 199.8 |
| the picker's top row | y 748, x from 198 pitch 44 | 748.2, 198.8, 44.1 |
| swatch diameter | 28 | 27.7 |
| **the bottom row's first swatch** | **88** | **99.8** ← the defect |

Ten decisions of S5 geometry hold to a third of a point. The three defects found are all outside the
manifest's reach: a flexible spacer, a text style, and a stack's own alignment. **That is the argument for
the instrument**: the manifest can only be as right as its transcription into SwiftUI, and only pixels can
tell you whether the transcription happened.

**Consequences.** The verify tolerance is 2.5 pt because hairline centres land on half-pixels and the canvas
is rasterised at 3×. `render.sh` also no longer calls a successful build a failure (Codemagic reports
`status: finished` with a null `buildStatus`, and the artifacts arrive typed `bundle`, not `file`) — both
fixed, so the pull is now automatic again. The verifier covers S5 only; the other beats carry no geometry
worth checking yet, which is itself worth noticing.

**Status:** built by assistant as tooling (D-150 is about composition, and this changes none).

## 2026-12-06 — S5 verified: sixteen measurements green, two questions for the founder

**Result.** The render at `design-notes/renders/20261206-201841/` passes every measurement: the box and its
five seams within **0.3 pt**, the sheet's base 175.7 against 176, the `Date?`/`Time?` divider 199.8 against
200, the picker's rows 748.2 and 712.2, its pitch 44.1, its diameter 27.7, and the bottom row's first swatch
88.8 against 88. S5's geometry is now verified rather than asserted.

**Two things the numbers cannot settle, and both are the founder's call.**

1. **The glow is nearly invisible.** Measured across the panel's base: 181,198,216 inside, then a 3 pt
   transition, then 27–46 outside against a background of 13–20. So a halo exists — roughly 15 points of
   luminance within 6 pt — but it does not read as light. Either `chrome.sheet.glow` 18 at 0.45 opacity is too
   faint against white-on-black, or the blurred silhouette is being clipped by the sheet's own frame. This is
   a design question, not a bug to fix quietly.
2. **The first swatch reads as unset.** An unpainted ring at the head of a picker looks like a hole or a
   loading state rather than "the page's own colour, currently chosen". That is the literal consequence of
   "exactly the same colour as the background", which is what was asked for — but a first-time user may read
   it as *nothing selected*. The ring is doing all the work.

**Status:** verified by assistant. **Both questions raised and dismissed by the founder the same day:
"those two things the numbers can't settle don't matter."** So the glow stays at `chrome.sheet.glow` 18 and
the first swatch stays unpainted — they are how the surface is meant to behave, not faults. Recorded so a
later pass does not reopen them as bugs.

## 2026-12-06 — `reference/`: an archive of how the best-looking apps are made

**Decision.** A new top-level directory `reference/` holds what the public craft
world documents about making software look and feel excellent — one curated file
per topic (Liquid Glass, motion craft, depth and composition, practice, tooling),
plus `SOURCES.md` listing every URL, what it holds and its fetch date. Its status
line reads **archive: not evidence, not a decision, not a plan**.

**Authority, which is the whole point of the entry.** It **may** be consulted when
a *named element* is being designed — a spring curve, a press state, a sheet
transition, a radius, a layering rule — may supply provisional instrument values
the way any session already picks them (D-109), and may be quoted in a decision's
*Why* paragraph with a source. It **may not** justify adding scope, be cited as a
verdict, or be treated as a backlog. A pass into it is commissioned by a question
in `QUESTIONS.md`, never by curiosity.

**Why a separate directory and not `research/`.** `PROCESS.md` §2 records *"no more
craft research"* and §9 records the risk *"the plan can outrun the product"*, both
written about exactly this material. Rather than reverse a rule that was correct,
this names a second kind of thing: `research/` closes questions in `WORKPLAN.md`
and carries recommendations; `reference/` is a library that answers "how did they
do that" and recommends nothing. The law stays true word for word — craft
*research* is still stopped — while the material has one honest home.

**Provenance.** It arrives through the `research` tool, which writes what it
fetches into the global knowledge store at `~/.pi/research` (LanceDB, ~42 MB,
cross-project). The store is the raw layer and is not readable as prose; these
files are the readable layer over it, and every claim names its source so it can
be re-derived without re-fetching the web. `SOURCES.md` flags the three
low-confidence claims in the collection so they cannot be quoted as established.

**Consequences.** `AGENTS.md` canon map gains one row; `README.md`'s start-here
and canonical tables gain one each; `PROCESS.md` §2 carries the amendment inline
so the two rules are never read apart. Nothing in `reference/` is a design input
until a surface is being drawn, and nothing in it can widen the plan.

**Status:** built by assistant, structure chosen by the founder (location,
depth, and authority were put as a forced choice the same day).

## 2026-12-06 — The glow spreads instead of outlining

**Decision.** `chrome.sheet.glow` goes **18 → 40 pt** and the blurred silhouette behind the surface goes
**0.45 → 0.30** opacity. Nothing else about the sheet changes.

**Why.** D-194 measured the glow across the panel's base and found a halo of about fifteen points of
luminance confined to six, then recorded the founder's ruling that the two things numbers could not settle
did not matter. He has since re-ruled the glow *is* wrong, and the measurement says why: an 18 pt blur on a
680 pt-wide silhouette spreads roughly one and a half blade-widths past the edge, which is the profile of a
stroke, not of light. A blur radius is a *distance*, so tripling it and dropping the weight is the same
quantity of light spread over nine times the area — which is what gathering light does. The founder's
instruction was that it must read as light.

**Consequence.** `paper.py`'s `stdDeviation` follows the token (`glow / 3`, so 13.3), and its opacity follows
the Swift. The render is the proof: at 0.30 the halo should measure as a gradual falloff over roughly 30 pt
rather than a step over 6. **The founder proposed this value; it supersedes D-194's first question.**

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-06 — A swatch needs an edge, and the page's colour is painted rather than shown

**Decision.** Two changes to the colour picker, and one to the instrument.

1. **Every swatch wears a hairline edge** — `chrome.separator.width`, in `sheetInk`, one of them wearing it
   too. The selected swatch keeps its wider ring; nothing else about the picker moves.
2. **The first swatch is painted with the sheet's own gradient**, in the sheet's own coordinates, clipped to
   the disc — not with `color.swatch.1`'s hex, and no longer left as a hole.
3. **`scripts/verify.py` samples it.** One new measurement: the disc's centre against the surface 26 pt to
   its right, max channel difference ≤ 3/255.

**Why.** D-194's second question was that an unpainted ring reads as *unset* rather than as "the page's own
colour, chosen". The founder's instruction was to pick whatever makes the most sense, looks best and is most
robust, so: the painting is a correctness point, and the edge is the legibility point, and they are two
different points. **Painting the disc alone would have changed no pixel** — the surface showing through and
the surface drawn are the same image — so the fix that matters is the edge, which is what makes eleven chips
read as eleven chips instead of ten chips and a hole. The gradient rather than a hex is for robustness: a
disc 120 pt down a gradient is not any single value of it (D-189's finding), so a hex would go stale the
moment the surface moved, while a gradient drawn in page coordinates cannot.

**Why the measurement, and why it is a subtraction.** `distanceFromSheetTop` is now the one number in the
picker that is *derived* rather than stated — the sheet's height less the block's standoff, five sections,
the picker's section, the padding above the block, and half a swatch. Four renders measured the picker's
geometry and none could see a colour, so a drifted derivation would have been invisible until someone looked
at a screenshot and trusted their eye. The probe is the same instrument D-193 introduced, pointed at the one
thing its sixteen measurements left unmeasured.

**Consequence.** `design/tokens.md`'s row for `color.swatch.1` now says the hex is nominal and the paint is
the gradient. `paper.py` gains a `userSpaceOnUse` copy of the sheet's gradient for exactly this use, and
draws the edge on every disc. The eleven swatches are otherwise unchanged. **This supersedes D-194's second
question.**

**Status:** decided by the founder (who left the pick to the assistant), implemented and checked green by
assistant. The probe is unproven until the next render.

## 2026-12-07 — The gate's four rules: no zero, no look-first, one blocking state, an inert backspace

**Decision.** Four rules that the two gate panels needed, taken together because they are one
principle — *nothing on the gate can produce a value the app then has to refuse.*

1. **Q-08.** The score keypad has **no `0` key**. Digits 1–9 only. With no zero, the score is
   1–999 and an empty submit is structurally impossible, so `confirm` needs no disabled state.
2. **Q-14.** After the shutter, the gate goes **straight to the keypad**. There is no look-first
   step, no retake screen, and no judgement of the photo anywhere in the throw.
3. **Q-15.** Camera permission denied is **a full-screen state**: one line (C-055) and one button
   that opens Settings. Nothing else on it. It is the app's only blocking state.
4. **Q-16.** Backspace **at one digit does nothing**. The key stays enabled, the value stays.

**Why together.** Each of the four removes a state rather than drawing one: no disabled `confirm`,
no retake decision, no half-blocking banner, no cleared field. The founder's standing instruction
on the gate is "simple and robust in every way", and the robust form of a rule is the one with
nothing to be invalid: a keypad that cannot type zero cannot submit empty, and a backspace that
cannot empty the value cannot leave `confirm` in a state it must refuse.

**What each one costs, named.** No `0` means a user who wants zero learns by finding no key — the
cheapest possible failure, because the domain has no such dub. No look-first means a bad photo is
never caught before the score, which is D-52's rule (any photo passes) already. The full-screen
denial means the gate has exactly one exit on that path: Settings, or leave. The inert backspace
means a double-tap at one digit does nothing at all, which is what makes it safe to press.

**Consequences.** `QUESTIONS.md`'s four rows move to answered; `EDGE-CASES.md`'s EC-THROW-006 is no
longer *unhandled*, it is the denial screen; `FLOWS.md`'s N-05 and N-06 stay queued as *narration*
—the states are decided, the steps are still untold. `COPY.md`'s C-055 states what its line must
communicate and is still the founder's to write (D-107). **The one new slot this opens** is the
Settings button's verb, which no row holds yet: it is named when S5 is drawn, not now, because a
word is the founder's.

**Status:** decided by the founder (all four as recommended by the assistant), recorded and
propagated by assistant. Ruled with: *"everything should be simple and robust in every way."*

## 2026-12-07 — The gate's words are drafted, on the founder's delegation

**Decision.** The five gate slots — **C-041** `cancel`, **C-042** `Score?`, **C-043** `take`,
**C-055** `The camera is off. Nothing else is.`, **C-070** `open settings` — were authored by the
assistant, not the founder. **C-040** retires: the shutter is a disc with no word on it.

**Why this is an amendment and not a slip.** D-103 and D-107 make the founder the only author of
every string, and `COPY.md` says the assistant *"never drafts wording"*. The founder's instruction
today: *"if these are copy decisions they don't matter too much and they shouldn't be overthought"*,
with *"whatever makes most sense and is consistent and simple"* applied to all five. That is a
delegation, not a suggestion — but it is delegated to **the register's own rules**, which are his:
sentence case, buttons are verbs, one meaning per wording, no synonyms, and the app's nouns over
new ones. `take` is not a new word, it is C-017's.

**What it does not change.** D-103's authorship rule stands for every slot not named here, and the
founder's veto on these five is unconditional — a single word of his replaces any of them and the
slot is his again. `COPY.md` records the delegation in the section itself, so a later pass cannot
mistake the words for his.

**Why C-040 retires rather than gets written.** A word there would be type on a full-bleed preview
that says what the shape of the control already says. The register's own minimalism (*"Minimal,
plain, no big words"*) argues for the empty version, and an empty version cannot be wrong.

**Consequence.** `Copy.generated.swift` now holds 41 strings (36 + 5) and the gate screens can be
drawn at all — until now they could not compile, because a slot with no wording generates nothing.
The rule stays: no string is ever invented *into* a screen while the founder is available to write
it; this is a case where he has said the words are not worth his attention.

**Status:** decided by the founder in prose, transcribed and drafted by assistant. The screens
themselves are drawn next.

## 2026-12-07 — S6's planet wears the System's own treatment, at S6's own size

**Decision.** On S6, the born planet is drawn with the **System's planet treatment** — `PlanetBody`,
the radial gradient lit from the upper left and falling to 55 % at the limb — and the orbit it rides
is drawn as the System draws its rings, a hairline in `textFaint` at 0.16. **Nothing changes size**:
the sun stays at `avatar.diameter × 1.35` and the planet at `planet.born`. The sun's own drawing is
untouched.

**Why.** S6's planet was a flat disc of `color.sheet`, which is a *colour*, not a body: beside the
System's spheres it read as a chart mark rather than as the planet arriving. The founder's
instruction was to look at how S8's planets are pictured orbiting the sun and give S6's the same
style, holding both sizes — so the style moves and the geometry does not.

**Why the orbit ring is a circle and not an ellipse.** `planet.orbit.radius` and `planet.orbit.angle`
are polar: the planet's centre is computed as `sun + radius × (cos θ, sin θ)`, so the path it rides is
a **circle** of that radius. The System's planets ride ellipses (`orbit.aspect`, `orbit.tilt`), but S6
has neither, so drawing an ellipse here would put a ring on the screen that the planet does not sit
on. A ring the planet is not on is a drawing of an orbit, not an orbit.

**Consequence, and a defect it exposed.** `scripts/paper.py`'s sheet branch shadowed the module's
`base` colour with a y coordinate, so *every panel after S5* — S6, S6b, S7, S8 — was filled with the
string `698` instead of the background colour, and had been since the sheet gained S5. The panels
looked right anyway because the page beneath is the same near-black, which is exactly how a sheet
hides its own bugs. The local is now `base_y` and all thirteen panels carry the real colour.

**Status:** decided by the founder, implemented by assistant. Unrendered — the sheet shows it now;
the render is the arbiter when the next batch goes.

## 2026-12-07 — No S6b: the arc is S7, on a System, with the score on every System screen

**Decision.** Four changes, one reading of the onboarding's back half.

1. **There is no S6b.** The minor-beat naming goes with it: the arc beat is **S7**, `good luck.` is
   **S8**, and the bar appearing is **S9**. Thirteen beats still, and no screen deleted — the labels
   move, and every document that named S6b names S7 instead.
2. **S7 carries the System.** The arc no longer hangs under an empty sky with one hand-placed planet
   at (300, 330): the sun and the System's six planets are behind it, and that stand-in is deleted,
   because a screen whose subject is *aiming at a planet* has to have the planets.
3. **The score is on every screen that shows the System** — S6, S7, S8, S9. It was `SystemScreen`'s
   private `counter`, so a screen that drew a System without being `SystemScreen` — S6, the planet
   being born — had no score at all. It is now `SystemCounter`, one element with one definition, and
   S6 composes it.
4. **Two defects from the previous pass are fixed.** S6's orbit is the System's **oval**
   (`orbit.aspect` 0.42, tilted `orbit.tilt` 18°) rather than a circle, and the planet's centre is
   computed on that same oval — the polar point, then the tilt, which is exactly what
   `PlanetField.placements` does. And **the sun keeps its face and gains the System's light**:
   `SunGlow` is now its own view, used by `SunBody` and by the onboarding sun, so the arcs are never
   washed out and S6's sun stops looking like a different element from S8's.

**Why the labels were worth moving rather than tolerating.** `S6b` described a screen that the founder
says does not exist: the arc is not a sub-beat of the planet being born, it is the next screen after
it, and a name that says otherwise is a claim the reading has to keep quietly overwriting. Renaming
costs one sweep of five documents; leaving it costs every future session a correction.

**Why the score is one definition and not two drawings.** `SystemCounter` and the onboarding `counter`
(the `W` badge and the gold number, D-141) are **not the same element** and this decision does not
merge them: the badge counts *this app's* points at the statement size, the counter states the
lifetime number and the multiplier at 64 pt. That they both sit top right is the founder's
composition, not a duplicate to collapse. Flagged here so a later pass does not "fix" one into the
other without him.

**Consequence.** `paper.py`'s beat list is S0…S9 with no S6b, and it now draws a `score` marker (the
number and the multiplier, top right) on S6, S7 and S9. S7's six planets are **not** drawn on the
sheet: they are `PlanetField`'s seeded field, and re-deriving that seed in Python would be a second
source of truth for positions. The sheet draws the sun, the arc and the score, and says so.

**Status:** decided by the founder, implemented by assistant. Unrendered — the sheet shows it now.

## 2026-12-07 — S6's orbit widens; the dub takes the bottom of S7, centred

**Decision.** Two moves.

1. **S6's orbit is a wider oval.** `planet.orbit.radius` goes **80 → 130**, measured on the oval's
   long axis; with `orbit.aspect` 0.42 that makes the orbit **260 × 109**, tilted 18°, and the planet
   sits on it as before. Sizes of sun and planet unchanged.
2. **S7 carries the dub on the bottom, centred** — the same white lozenge with the `W` inside it that
   S3b shows, at the same place: bottom edge `chrome.topAir` off the floor, on the screen's middle.
   C-017 stays above it, right-aligned.

**Why the orbit needed the width.** At 80 the oval was 160 × 67 and it sat **inside the sun's own
glow**, which reaches 1.45 × the sun's diameter — 102 pt from the centre — so the ring was drawn over
light rather than over sky and read as a circle round a sphere. At 130 the long axis is 260, well past
the glow, and the oval reads as the path the planet is on. The founder asked for a wider oval rather
than a circle; the number is the assistant's, and it is the smallest change that makes the shape legible.

**Why the dub's place is one rule.** S3b and S7 are showing the same object in the same hand, so it
gets one position: centred, `chrome.topAir` off the bottom. S7 previously sat it bottom-trailing with
its own 60 pt nudge, which is a second rule for the same thing — the kind of drift that costs a
correction later. C-017's line moves up with it so the words sit above the object they are about.

**Consequence.** `paper.py` draws S7's dub now, at the same centred position, so the sheet and the
Swift agree on where the thing is. **The render on `design-notes/index.html` is a build behind all of
D-200…D-202** — the S6 orbit there is still the old circle and S7's dub is still bottom-trailing — so
none of this is proven until the next Codemagic run; the sheet is ahead of the renders, which is the
order the environment is built for.

**Found while drawing S7, and left open: the sun has two places.** `SystemScreen` composes its sun from
`sun.y` — 0.34 of the height — while the onboarding beats place theirs from the manifest's `sun` element
at 520 pt up. At this canvas those are **57 pt apart**, and S7 is the first screen to show both at once.
The sheet draws the System's, because that is the composition that has been rendered and judged, and the
drift is **Q-30**: my recommendation is that the manifest's element moves to meet the System, so `sun.y`
retires into the manifest rather than living beside it.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — The panel is filled, the palette mutes again, S5b is typed in, and the planet is red

**Decision.** Five things about the sheet, taken together because they are one change of picture: the
plan sheet stops being an outline over blue and becomes a **panel**.

1. **The box is filled.** `color.sheetBox` `#C5D3E0` at its near end and `color.sheetBoxDeep`
   `#BDCDDB` at its far end, running far-to-near inside the same rounded rectangle, with the hairline
   kept as its edge. Both are a touch lighter than the sheet they sit on, so the panel reads as laid
   **on** the surface rather than drawn on it, and the fill is smooth rather than flat.
2. **Every swatch mutes again** — a second quarter of saturation, hue and lightness held, the same
   transform D-189 applied once. Swatch 1 is untouched: it is the panel's own colour and is painted by
   the gradient, so it has no saturation of its own to lose.
3. **S5b is the sheet filled in.** The Title section reads **`study`** and the Description **`math`**
   (C-071, C-072) in `color.sheetTyped` — black, because a typed value is ink and the prompts around it
   are grey. Same size and weight either way: typing into the sheet moves nothing.
4. **S5b's chosen swatch is the red**, swatch 9, so the demonstration shows a plan being made in a
   colour rather than in the sheet's own blue. S5 keeps the blue.
5. **S6's planet is born in that red.** `color.swatch.9` is the planet's colour, so the plan that was
   just made and the body that appears from it are visibly the same thing.

**Why the first swatch had to follow the box.** It is the surface's own colour, painted by gradient
rather than by hex (D-197). Once the picker sat inside a lighter panel, "the surface" at that point was
the panel, not the sheet — so the disc now paints `boxFill` in the **box's** coordinates and its offset
is measured from the box's top. **`scripts/verify.py`'s colour probe is what makes that safe**: it
compares the disc's centre against the panel 26 pt beside it, and it would fail the moment the two
drifted. There is a second trap here, found and fixed on the sheet while making this change: an SVG
gradient without `gradientUnits="userSpaceOnUse"` scales to the shape's own box, so a 28 pt disc takes
nearly a flat slice of it and the fill would have been wrong while looking almost right.

**What is deliberately not touched.** The form's geometry: same box, same radius, same five sections,
same dividers, same picker rows, same type. The change is colour and ink only, which is why nothing in
`verify.py`'s sixteen geometry measurements moves.

**Status:** decided by the founder, implemented by assistant. Unrendered; the sheet shows it.

## 2026-12-07 — The score is one element: the `W` badge and the number, everywhere

**Decision.** The score is drawn **once**, as a grey `W` tile and the number in the point gold at the
statement size, the number on the `count` baseline and the tile centred on the number's optical middle
(D-141, D-143) — the element S3c and S4 have. Every screen that shows a score composes it, the System
included. **The 64 pt "1,284" with a "2×" under it is retired and is never drawn again.**

**Why it was wrong, in the founder's words.** *"the type of numbers that you put on the top right corner
are completely wrong… i was trying to tell you to add the same number/score style that exists on page s3c
and s4."* The invented element stated a lifetime total and a multiplier at a size that exists for the
specimen, in a style nothing else in the app uses — and the multiplier said `2×` on a screen where no
streak had been named. It was never a decision: it came in with `SystemScreen`'s first pass and then
spread to S6 and S7 by my composition.

**Why the count reads `1`.** The onboarding is a demonstration of one dub taken, which is what S3c's
counter is showing. There is no lifetime total on these screens because there is nothing yet to total.

**What the extraction changes.** `ScoreCounter` is now one view in `Support.swift`, placed by the
manifest's `count` row; the onboarding's private `counter` and `counterBadge` are gone, and
`SystemScreen`'s `SystemCounter` is deleted outright rather than kept beside it. Three definitions of
one element is how the invented one survived: each looked locally reasonable.

**Left alone, deliberately.** `SpecimenScreen` still prints "1,284" and "2×" — it is a **type specimen**,
showing numerals at each scale step, not a screen and not a score. If those sample numerals should be
something else, that is one line.

**Consequence.** `paper.py` draws the badge-and-number counter on S6, S7 and S9 instead of the retired
marker; the sheet and the Swift now agree, and the string "1,284" appears nowhere in the sheet.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — The sheet takes the plan's colour, and S7 is S6 with the arc and the dub

**Decision.** Two changes that make the end of the onboarding continuous.

1. **The sheet takes the colour of the plan being made.** On S5b — where the plan is red — the surface,
   its glow and the form's box are all carried into that red: `color.sheetRed` `#E7C8C3` and
   `color.sheetRedDeep` `#DCAFA9` for the surface, `color.sheetBoxRed` `#EFD9D6` and
   `color.sheetBoxRedDeep` `#ECD4D0` for the panel. S5 keeps the app's pale blue. S6's planet stays the
   chosen swatch, so the plan, the surface it was made on and the planet born from it are one colour.
2. **S7 is S6 with two things added** — the arc and the dub. The same sky, the same sun with its face and
   its light, the same red planet on the same oval, the same score. The six-planet System S7 was given
   earlier is gone from it: S7 is the next screen after S6, not a second composition of the System.

**Why the six planets went.** I had read "add the system (sun and planets) to S7" as the System at N = 6 —
`SystemScreen` — and built it that way. What was meant, and is now recorded, is that S7's sun and system
should **match S6's**, which shows one planet arriving. Two screens in a row that draw the same System
differently is exactly the kind of drift this file exists to catch; the founder's correction is the
authority here (D-204's lesson, twice in one session).

**Why the tint is four written-down values and not a formula in a view.** D-205 records the coloured
sheet as four tokens, made by mixing the chosen red toward white in two steps each — 0.62 / 0.45 for the
surface, 0.74 / 0.70 for the box. Deriving them in code would have put four ratios in a view, which
`design/tokens.md` rule 1 forbids and `useState` cannot check. The question of whether **every** swatch
should tint the sheet — and whether those ratios are the rule — is **Q-31**, for the session that decides
the create form: today the red is the worked example, not yet a law.

**Consequence.** `paper.py` draws S5b's surface and panel in the same four values, and S7 from S6's own
`born` marker plus the arc and the dub, so the sheet shows the continuity the Swift has. `verify.py`'s
colour probe still measures the first swatch against the panel it sits in — the panel simply changed
colour, and the probe compares the two rather than asserting either.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — S7 lifts S6's whole system element by 120, from a token

**Decision.** On S7 the **sun, the oval and the planet** move up **120 pt together**, as one element.
`chrome.systemLift` holds the value; S6 has no lift.

**Why one value and three moves.** The three are one drawing — the planet's centre is computed from the
sun's, and the oval from both — so lifting any one of them on its own would break the relationship
D-200 and D-201 spent two passes settling. The lift is therefore read in one place, `systemLift`, and the
sun and the orbit both subtract it, which is why they cannot drift apart on S7.

**Why it is a token.** It is a layout value, and the rule is that a value living in a view is a value the
app reads from code (`design/tokens.md` rule 1). 120 pt is also not obvious enough to be worth
rediscovering: it is what buys the gap between the sun's lower edge and the arc's apex, which the founder
saw touch on the sheet and asked to clear.

**Consequence.** `paper.py`'s `born` marker takes the same token when S7 draws it, so the sheet shows the
gap the Swift will. Also in this pass: the sheet's page now carries `cache-control: no-store` — the
regenerated sheet was being read through a stale cache, which is how a colour change that had landed
looked like it had not.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — Every panel's SVG ids are its own, or the first sheet answers for all of them

**Decision.** `scripts/paper.py` suffixes every gradient, filter and paint-server id with the panel that
defines it — `sheetfill-S5`, `sheetfill-S5b`, `boxcolor-S5`, `bornplanet-S6`, `bornplanet-S7`, and so on.

**Why.** The sheet puts thirteen SVG panels in one HTML document, and an SVG id is **document-wide**. With
a bare `sheetfill`, the *first* definition won: S5's blue gradient answered for S5b's red one, so S5b drew
a blue sheet while the file plainly said `#E7C8C3` three times. The same fault was latent in
`boxfill`/`boxcolor`, `sheetglow`, `pagecolor` and `bornplanet` — S6 and S7 both draw a planet, and only
their colours being identical kept that one invisible.

**Why I did not see it, and the founder did.** I checked the change by extracting S5b's `<svg>` on its own
and rendering *that*, where its ids are unique because it is the only panel in the document. The page is
the artefact, and the page was never screenshotted for this change. **Verify the thing that ships, not an
excerpt of it** — the same class of mistake as reading a stale page, and the reason the founder's
correction ("i still don't see the change") was right and my earlier answer was wrong.

**Consequence.** The sheet now shows S5 in blue and S5b in red, side by side, which is what was asked for
four corrections ago. No Swift changes: the app never had this problem, because it composes views rather
than one document of definitions.

**Status:** fixed by assistant, prompted by the founder. Verified by screenshotting the served page.

## 2026-12-07 — The arc is the two things it connects: three fifths sun, two fifths planet

**Decision.** S7's arc is drawn in **two colours**: the left **three fifths**, measured from the left end
over the top, in the **sun's** colour (`color.planet.1`, the colourway the sun is drawn in); the
remaining **two fifths**, down the right side, in the **planet's** red (`color.swatch.9`). The split is
`arc.sunShare` = 0.6. The grey it was — `textFaint` at 0.35 — is gone, and so is the second, lighter
overlay arc that ran over the left half of it.

**Why.** The arc is the gesture between the two things it joins: the user's icon at the top and the planet
at its right end. Drawing it grey left the two ends doing all the work; drawing each end in its own colour
says which is which before a word is read, and it matches what the render already does with the two
labels (`me` at the apex, `Test` at the planet).

**Why the share is a token.** A fraction inside a view is a value the app reads from code, and
`design/tokens.md` rule 1 forbids it; 0.6 is also a design number, not an implementation detail, so it
belongs where the founder can move it. `sweep` counts the whole circle (180°), so the trim arithmetic is
`0.5 + 0.5 × share` — three fifths of the **half** arc, not of the circle.

**A defect this exposed in the generator.** `scripts/gen-tokens.py` still hand-writes the `Arc` enum's
members rather than deriving them, which is what D-145 set out to end and did not finish for this group:
adding `arc.sunShare` produced a token the JSON held and the Swift did not, and the compile would have
failed on a Mac while `check.sh` stayed green. The generator now emits it, with a comment saying the
group is still hand-listed so the next person is warned rather than caught.

**Consequence.** `paper.py` draws two paths at the same split, computed from the same token, and the
founder's page shows S5b red and S7's arc in two colours — verified on the served page, not on an
extracted panel.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — S7b: the arc from twice the radius, lit from inside the cup, and the dub turned

**Decision.** A new beat, **S7b**, is S7 with four changes and nothing else.

1. **The arc comes from twice the radius over the same 300 pt span.** `arc.radiusWide` = 300, so the
   oval's sagitta drops from 150 to 40 and the ends rise — **the apex holds still**, which is what ties
   the arc to the planet above it. The frame is unchanged, so the apex lands where S7's does.
2. **The red two fifths glow from inside the cup.** Three layers on the same stroke: two at
   `arc.glow.far` (72) and one at `arc.glow.near` (20), all masked to `CupInterior` — the region below the
   arc — so the light reaches far into the hollow and cannot spill above it. A fourth, at
   `arc.glow.outer` (6), is unmasked: the small outward leak.
3. **The sun's three fifths lose a quarter of their saturation** (`arc.sunSaturation` = 0.75), so the red
   is the loudest thing on the screen.
4. **The dub turns 20° clockwise** (`dub.tilt`), so its long axis points up the arc toward the middle-right.

**Why one Shape serves both beats.** With `radius` = half the span the arc is *exactly* the semicircle S7
has drawn since D-208, so `CupArc` replaced the trimmed `Circle` on both without moving a pixel — and the
split, the end markers and the glow are written once. `arc.sunShare` counts the arc's own sweep, not the
circle's, which is why the trim arithmetic that existed only to handle that no longer exists.

**Why the light is additive.** A blurred copy *painted over* the dark reads as a smear of colour, not as
light: the glow layers use `.blendMode(.plusLighter)` (and `mix-blend-mode: screen` in the sheet) so they
add to the dark instead of covering it, and the far blur is drawn twice so its falloff accumulates. This
is the same point D-196's glow was, arrived at from the other direction.

**Two hard edges were removed before the bloom looked like light.** The filter regions were sized to the
stroke's bounding box (a shallow arc is 300 × 40), so they clipped the blur within 40 pt of it; they now
extend far past it. And `CupInterior` originally closed its walls at the arc's own ends, which put a
straight vertical edge on the bloom — the walls and floor now run far off the panel.

**Consequence.** `paper.py` gains the beat, the same shape arithmetic from the same tokens, and the glow
mirrored as additive SVG. `OnboardingBeat` gains `arcWide`, so the render test picks it up by itself and
the sheet has fourteen panels.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The first swatch is the pale blue again, and the coloured sheet sits on its swatch

**Decision.** Two corrections to the picker and the coloured sheet.

1. **Swatch 1 is the app's pale blue, painted flat** — `color.sheet`, everywhere, on every beat.
2. **The red sheet moves onto its swatch.** The four red values are re-mixed much closer to `color.swatch.9`:
   `sheetRed` `#D8A59E`, `sheetRedDeep` `#CB887E`, `sheetBoxRed` `#E3BEB8`, `sheetBoxRedDeep` `#E0B6B0`.

**Why the first swatch had to stop being the surface.** D-197/D-203 painted it with the panel's own
gradient so that "the page's own colour" was literally the surface showing through — which worked while
the sheet was blue and broke the moment S5b turned red: the swatch turned red with it, and the picker lost
the one colourway that is always in it. Flat `sheet` is simpler, cannot drift, and reads the same on S5,
where it was always intended to be the sheet's colour.

**What that retired.** `distanceFromBoxTop` — the offset derivation that existed only to place the panel's
gradient inside the disc — is gone, so nothing in the picker is derived any more. `verify.py`'s colour
probe now compares the disc against `color.sheet` rather than against the surface beside it: it is a
cheaper check, and it is the honest one now that the paint is a stated value rather than a derived one.

**Why the sheet moved.** Paled to 62 % of the way to white, the surface read as a tint of the swatch
rather than as the swatch's colour, and the planet — which *is* the swatch — looked like it belonged to a
different family. Mixing to 38 % puts the surface in the same breath as the swatch while keeping the sheet
light enough for `sheetInk` to stay readable on it.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: swatch 1
`#B6C8D8` in the S5b panel, the sheet terracotta. Unrendered.

## 2026-12-07 — The plan sheet is orange, the arc is one shape, and its red is pure light

**Decision.** Four corrections, one of which is a bug I introduced two passes ago.

1. **The coloured sheet is orange, written down.** `sheetPlan` `#E3AC83`, `sheetPlanDeep` `#D79463`, and the
   panel `sheetBoxPlan` `#F3D6BC`, `sheetBoxPlanDeep` `#F0CEB0`. The four `sheetRed*` tokens retire.
2. **The panel is clearly lighter than the surface it sits on.** `#F3D6BC` against `#E3AC83` is a step of
   about 20 levels, where the previous pair was within 5 — a panel has to read as a panel, not as a tint of
   the surface.
3. **One arc shape for S7 and S7b, at `arc.radius` = 210** — the happy medium between the 150 semicircle
   and S7b's 300. **`arc.span` is its own token at 300**, so the horizontal space no longer scales with the
   radius, and **`chrome.arcApex` (480) pins the apex** so a radius change moves the ends and never the
   apex. `arc.radiusWide` retires.
4. **On S7b the red is light and nothing else.** No crisp stroke: a soft core (blur `arc.glow.outer`), a
   near bloom and a far one, all additively blended and all masked to `CupInterior(from: sunShare)` — the
   cup below the arc with a **vertical wall at the seam**, so the only hard edge in the whole shape is the
   join with the blue. The glow tightens: far 44 → 28, near 14 → 10.

**Why whitening a terracotta gave pink.** The founder asked for orange and got red/pink twice, and the
reason is arithmetic: `#C06E62` paled 62 % toward white sits at a hue of about 6° and a saturation near
0.25, which the eye reads as dusty pink, not as the swatch. A surface that is *the plan's colour* has to be
written as a colour, not derived by dilution — so the orange is stated in four values, and the derivation
idea behind Q-31 is now the less likely answer.

**Two geometry errors of mine, both caught by looking.** `span` had been derived as `radius × 2`, so
raising the radius to 210 widened the arc to 420 and pushed it off both edges of a 402 pt screen — the
span had to become independent. And the arc's frame is `2 × radius` tall, so raising the radius moved the
apex up 90 pt into the planet; the apex is now pinned by a token and the frame hangs from it.

**The bug.** `paper.py` lost a `</defs>` when the panel's page-space gradient was removed for D-210. An
unclosed `<defs>` swallows every element after it, so S5b's panel, its dividers and its swatch edges all
vanished while the page still parsed and the text still drew — the shape of failure D-207 warned about in
a different form: the sheet can lose half a panel and look merely *plain*.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: S5b orange with
a cream panel, swatch 1 pale blue, S7 and S7b sharing one arc, S7b's red soft everywhere with a single crisp
seam and its `W` turned. Unrendered.

## 2026-12-07 — The dub is an abstracted arrowhead, still 200 × 120 and still stamped W

**Decision.** The dub's silhouette changes shape. It is still a **diamond with very curved corners**, still
**200 × 120** — wider than it is tall (D-120) — and still white with the `W` stamped in its middle. What
changes is that its **widest line sits below the middle**: `dub.shoulder` = 0.58 of the height from the top,
so the top half is a little longer than the bottom and the shape reads as a faint, abstracted **arrowhead**
without becoming a symbol. The corners are drawn in by `dub.rounding` = 0.24, which is what keeps it minimal
rather than pointed.

**Why a shoulder rather than a new outline.** The lozenge was already four points joined by quad curves with
their corners pulled in; the asymmetry is one coordinate in that path, not a second shape. `shoulder` is the
same parameter the geometry already had implicitly at 0.5, so the symmetric diamond is still reachable by
setting one number, and nothing else about the element — its width, its gradient, its type — moves.

**Why the constant stayed 200 × 120.** The dub is the object in the hand and in flight on every screen that
shows it (S3b, S7, S7b), so its box cannot change without moving those compositions. The arrowhead is
therefore entirely inside the same box: the top vertex stays at the top edge, the bottom vertex at the
bottom edge, and only where the shape is widest moves.

**Consequence.** `paper.py` mirrors the path point for point — the same four corners, the same drawn-in
distance, the same quad curves sampled, and the same normalisation onto the bounding box (a quad reaching a
corner only gets three quarters of the way there, which is why D-120's normalisation exists at all). The
sheet's dub was a rounded rectangle before this and is now the shape the app draws.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — One orange: the plan, its sheet, its arc and its planet are one colour

**Decision.** Everything that was red becomes **the plan's orange**, and there is now exactly one of it.

1. **The sheet softens:** `sheetPlan` `#DBAD8B`, `sheetPlanDeep` `#CE956C` — the same hue a little less
   saturated, so a whole screen of it stays calm. The panel follows: `#F0DDCE` / `#EED8C7`, still clearly
   lighter than its surface.
2. **Swatch 9 becomes the plan's orange** (`#CE956C`) rather than a terracotta red, so the thing selected in
   the picker is the thing the screen is made of.
3. **The planet on S6 and beyond takes `color.sheetPlan`** — not the swatch's hex and not the arc's deep end.
   The sheet, the planet and the arc's right section are now the same value.
4. **The arc's right section takes it too**, and **the dub's tilt on S7b drops to 12°**.
5. **S7b's band keeps the arc's width** (`arc.segment.width`): what grows is the light, not the stroke. The
   inward bloom is stronger and reaches further (`arc.glow.far` 52, `near` 18, three far layers plus two
   near), and there is a **very slight** outward leak (the core at 0.15, unmasked).

**Why one colour and not a family of related ones.** The founder's rule, and it is the useful one: *"the
elements we are building such as the arc connect to the colors that will be appearing in the 'system' and
should match accordingly."* An arc that joins the sun to a planet has to be drawn in the sun's colour and the
planet's colour, or it is drawing a relationship the screen does not have. The same logic collapses the
sheet, the swatch and the planet into one value; before this they were three near-neighbours, which is how a
screen ends up looking *almost* coherent.

**One technical finding, and it is why the band went white.** Three additive (`plusLighter` / screen) layers
over a colour at L = 0.70 pile up past white, so the band stopped being orange at all. The **core now paints
rather than adds** — it carries the colour at full strength and is the only layer that is not blended — and
the blooms are additive at `0.55 × arc.glow.opacity`. Light adds; paint does not.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: S5b orange with
a cream panel, S6's planet the same orange, S7b's band the same thickness as S7's with a deep inward bloom
and a faint outward one, the dub at 12°. Unrendered.

## 2026-12-07 — The light has a direction: two shafts, one aimed at the dub and one at the planet

**Decision.** The orange segment's light is no longer a blur. It is **two shafts**, each a band extruded
from the segment toward its own target and filled with a gradient along that axis:

- **inwards**, long and strong, aimed at the **`W`** — `arc.glow.reachIn` 0.92 of the way there, alpha
  `0.95` at the arc;
- **outwards**, short and strong, aimed at the **planet** it is bound to — `arc.glow.reachOut` 0.20, alpha
  `0.85`.

Both start at the **band's own edge** (the inward one at its inner edge, the outward one at its outer), so
the orange band stays a band of the arc's width rather than being swallowed by its own light. And the **dub
narrows**: `dub.width` 200 → 168, on every screen that shows it.

**Why a blur could never do this.** A blur spreads in every direction at once — which is exactly what the
founder saw and named: the glow reached the side of the page instead of the dub, and leaked upward instead of
toward the planet. Direction is not a parameter of a blur; it is a parameter of a *shape*. So the light is a
polygon from the segment to the target, and the falloff is a gradient running along it. The shape's own hard
silhouette is softened with one small blur, which is the only thing a blur is good for here.

**Why the targets are what they are.** The inward shaft ends at the `W`'s centre and the outward one at the
planet's — the two things the arc *joins*. Light travelling from a body toward the thing it is aimed at is
the only reading of a lit arc that matches the picture: the sun's half of the arc is the user, the orange half
is the plan, and the light falls between them.

**Retired.** `arc.glow.far`, `arc.glow.near` and `arc.glow.opacity` go with the blooms they sized; the band's
own soft edge keeps `arc.glow.outer`.

**Consequence.** `paper.py` builds the same two polygons from the same tokens — including the target points,
which it derives from `chrome.arcApex`, `chrome.topAir`, `planet.orbit.*` and `chrome.systemLift` the same way
the Swift does. The `W`'s narrower width is a token, so S3b, S7 and S7b all narrowed together.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: a band of the
arc's width, a long wash toward the dub, a short one toward the planet, one crisp seam. Unrendered.

## 2026-12-07 — The shafts settle: aimed at the dub, and a falloff instead of a ramp

**Decision.** The two shafts are toned down and re-aimed.

1. **The inward shaft is aimed at the `W` itself**, and only **0.55** of the way there — it points at the dub,
   but as a wash that fades before it lands rather than a beam that arrives. `arc.glow.alphaIn` 0.55 → **0.32**.
2. **The outward shaft shrinks**: `reachOut` 0.20 → **0.16**, `alphaOut` 0.42 → **0.30**. Still aimed at the
   planet, still strong enough to read as a rim, half the distance of before.
3. **The falloff is a curve, not a ramp**: four stops at 0 / 0.26 / 0.56 / 1 with alphas `a`, `0.62a`, `0.26a`,
   0 — so the light fades into the black evenly instead of hitting it on a straight line. One helper in the
   Swift (`falloff(from:to:)`) and the same stops in `paper.py`, so the sheet and the render agree.

**The bug this pass found, which explains what the founder saw.** `paper.py` aimed the inward shaft at
`arcApex − topAir − dubHeight/2` — the dub's distance **below the arc's apex**, a *frame* measurement — and
then used it as a *page* coordinate. The sheet's light therefore stopped about 190 pt high, pointing at the
empty middle of the screen directly under the arc, which is precisely what the founder described. The
correct value is the dub's own centre above the page's bottom, `topAir + dubHeight/2`, and the two spaces are
now named in the comment so the next change cannot mix them again.

**Why the numbers came down rather than the shape changing again.** The direction was right after D-214; what
was wrong was how much light and how far it ran — the brief's own words are *"much more smooth/subtle"* and
*"a much more even curve towards blackness"*, and both are properties of the alpha curve, not of the geometry.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The inner wash eases into black, and its seam stays sharp

**Decision.** Two properties of the inward wash, and nothing else.

1. **Smoother**: six stops on a gentle curve — `a`, `0.78a`, `0.56a`, `0.34a`, `0.14a`, 0 at 0, 0.16, 0.34,
   0.54, 0.78, 1. Where the four-stop version still had a ledge in the middle, this one keeps more of the
   light closer to the arc and loses it evenly, so the fade reads as orange dimming into black rather than as
   a ramp meeting a wall.
2. **The left wall stays sharp**: the blur that softens the shaft's silhouette is not allowed to smear the
   seam. The wash is clipped **after** its blur, by the half-plane to the right of the seam's own x, so the
   one edge the eye is meant to read as a boundary is a boundary.

**Why the order matters.** A mask before a blur is blurred; a mask after it is not. The seam is therefore
applied as the last step in both implementations — `clipShape(RightOf(x:))` after `.blur` in the Swift, and a
`clip-path` on the filtered path in the sheet — which is the only ordering that keeps an edge crisp through a
soft edge beside it.

**Consequence.** `paper.py` uses the same six stops (written as one list so the two cannot drift) and the same
hard seam clip. Nothing else on the screen moved: the band's width, its colour, the outward rim, the dub's
168 pt width and 12° turn are as D-213…D-215 left them.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet at 2×: a crisp
vertical seam, an even falloff into black. Unrendered.

## 2026-12-07 — S7c: the drop lands, the score reads 2, and the arc is plain blue

**Decision.** A fourth beat in the arc's family, **S7c**, is S7b with three changes and nothing else.

1. **A maroon raindrop on the planet's edge** — a quarter of the planet's diameter long (`drop.share` 0.25 =
   12.5 pt), `drop.aspect` 0.62 wide, in `color.drop` `#6E2F3D`, its belly hanging below the rim. It is the
   only deep, unlit colour on the screen, so it reads as something **on** the body rather than part of it.
2. **The score reads 2** — `ScoreCounter` takes a value, and this beat passes `"2"`.
3. **The arc is entirely blue and has no light on it.** One colour, one stroke, both halves the sun's blue;
   the orange half, the two shafts and the shaded band are all absent.

**Why the arc changes with the drop.** The three beats are one event: S7 is the arc as a plain idea, S7b
lights the orange half because the plan is *arriving*, and S7c is the moment it has arrived — the drop has
landed on the planet, the score has moved, and the arc has done its job and gone quiet. A lit arc after the
landing would be describing an arrival that has already happened.

**Why the drop is a token pair rather than a drawn size.** It is sized *from the planet* — a quarter of its
diameter — so if the planet's diameter ever moves, the drop moves with it; a fixed 12.5 pt would be a
coincidence that only holds today.

**Consequence.** `paper.py` gains the beat, a `plain` mode for its arc marker, a numeric argument for the
counter, and a `drop` marker that draws the same teardrop from the same two tokens. The sheet has fifteen
panels and the render test picks the beat up by itself.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: score 2, all-blue
arc, the maroon drop on the planet's lower edge. Unrendered.

## 2026-12-07 — S7c settles: a bigger drop on the planet's shoulder, and no arc at all

**Decision.** S7c changes again, and one part of D-217 is withdrawn.

1. **The drop triples**: `drop.share` 0.25 → **0.75**, so it is 37.5 pt on a 50 pt planet rather than 12.5.
2. **It moves to the planet's top right and sits just inside the rim**: `drop.angle` 45° up from the right,
   `drop.inset` 0.88 of the planet's radius — so its centre is inside the body and only its upper point
   breaks the edge.
3. **The arc and the dub are gone from S7c.** Not dimmed, not turned down: absent.

**Why the arc goes entirely, having only just gone plain.** D-217 had it plain blue on the reasoning that the
arrival was over. The founder's reading is stronger: if the throw is over, the gesture is over, and a plain
arc is still a gesture. Removing it leaves the screen with what the event actually produced — a sun, the
planet, and something on the planet — which is the first screen in this family that shows a *result* rather
than an action. The dub goes with it for the same reason: it is the thing that was thrown.

**Why the drop's position is two tokens.** Angle and inset are what separate "on the edge" from "on the
shoulder"; both will move again, and neither should require re-deriving a coordinate by hand. `drop.inset` is
also the only reason the drop reads as *part of the planet* rather than as a thing orbiting it.

**Consequence.** `paper.py` drops the arc and dub markers from the beat, and computes the drop's centre from
the planet's own placement plus `drop.angle`/`drop.inset` — the same two numbers the Swift uses. The sheet's
S7c is now: sun, planet, oval, score, drop.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The drop is a teardrop, turned; and the sun wears one too

**Decision.** Three changes to the drop, and one new appearance of it.

1. **It is a real teardrop**: a circular belly with two curves that leave the point and arrive **tangent to
   the belly**, so the silhouette is smooth everywhere except the single point. The previous path's sides
   met the belly at an angle, which is what made it read as a wedge rather than as a drop.
2. **It is turned 200° clockwise** from pointing up (`drop.turn`), so the point aims down and a little left,
   as a drop falling past the body would.
3. **On the sun, on S3c**, the same drop appears in `color.dropSun` `#2F3A66` — same angle, same
   `drop.inset`, same `drop.share` of that body's diameter, only the body and the colour differ.

**Why the sun gets one.** The sun is the user's own icon (D-119), so a drop landing on it is a drop landing on
*them* — the same event the maroon drop marks on the planet, told in the colour of the body it falls on rather
than in a second symbol. It also makes S3c the first screen where the score and a mark on the sun appear
together, which is what the beat is for.

**Why the share, the angle and the inset are reused rather than re-chosen.** A drop is a drop; if the sun's
were placed by its own numbers the two would drift apart the first time either body's diameter moved. The
tokens are the *rule*, and the body is the argument.

**Consequence.** `paper.py`'s drop marker takes the body as its argument (`"sun"` or the planet) and builds the
same teardrop — circular belly, tangent sides, the same turn — so the sheet shows both. The Swift's `sunDrop`
lives beside `sunAvatar` and is composed only on `.dubThrown`.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: a teardrop with one
point on the planet's shoulder, and a dark blue one on the sun. Unrendered.

## 2026-12-07 — The arc is a thin band: hard outside, blending in; and S3b wears one

**Decision.** The arc changes from a stroked line to a **band**, on every screen that has one.

1. **Thin**: `arc.segment.width` 22 → **10**.
2. **Hard on the outside, blended on the inside**: the band is a closed path between the arc's radius and
   10 pt inside it, filled with a radial gradient centred on the arc's own circle — opaque at the outer
   edge, down to nothing at the inner one, with the fade caught in the last half of the band.
3. **S7b keeps its light.** The shafts are unchanged, so the wide shading off the orange half still runs
   toward the `W` and toward the planet even though the line it comes off is now thin.
4. **S3b wears the same arc as S7**, in the same place — same radius, same span, same apex — **all blue**,
   no second colour and no light.

**Why a band and not a stroke with a blur.** A stroke has two hard edges and a blur softens both, which is
how the arc kept reading as a thick line with soft hair either side. The brief is not softness on both sides:
the outer edge is *hard* — it is the line — and only the inside fades, so the arc reads as light coming off
an edge rather than as a ribbon. A gradient across the band says exactly that and costs one fill.

**Why S3b gets one.** S3b is the second swipe: the dub has just risen and is about to be aimed. The arc is
the thing being *learned* at that moment, and it belongs on the screen where it first appears rather than
only on the screen where it is used. It is all blue because nothing has been planned yet — the orange half of
S7's arc is the plan's colour, and there is no plan.

**Consequence.** `paper.py` builds the same band — outer arc plus inner arc closed, filled by a radial
gradient in the page's coordinates — for S7, S7b and S3b. `ArcBand` is a Shape of its own, so the band, the
shafts and the seam clip all read from the same radius and span.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The drops shorten, and the sun's is measured against the planet

**Decision.** Both teardrops get shorter, and the sun's is measured against a different body.

1. **`drop.share` 0.75 → 0.40**: the planet's drop is two fifths of its diameter rather than three
   quarters — 20 pt on a 50 pt planet.
2. **The sun's drop is measured against the *planet*, not the sun**: `drop.sunScale` 0.70 of the planet's
   drop, so it is **14 pt** on a 75.6 pt sun — the same mark, deliberately small on a bigger body, and
   smallest on the screen where it first appears.

**Why the sun's reference body changed.** With `drop.share` applied to the *sun's* diameter, the sun's drop
was 56.7 pt — the largest drop in the app, on the screen where the motif is introduced. That is backwards: a
motif should arrive small and grow into its meaning, and the sun is the biggest body in the composition, so
sharing a *proportion* with the planet made the mark loudest where it was least familiar. Measured against
the planet instead, both drops are the same object at two sizes, and the first one is a detail.

**Consequence.** `paper.py` re-measures the sun's drop the same way and now recomputes its width *after* that
re-measurement — the earlier draft took the width from the planet-sized length, which is why the sun's drop
was the right height and too wide.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The first drop goes up: `drop.sunScale` 0.70 → 1.20

**Decision.** The sun's drop on S3c grows from **14 pt to 24 pt** — a fifth larger than the planet's 20 pt,
and still a third of the sun's own diameter.

**Why.** D-221 made it the smallest mark in the app on the reasoning that a motif should arrive quietly. The
founder's reading is the opposite and it is the better one for this screen: S3c is the beat where a dub has
just been thrown and the score has just moved to 1, so the drop is the *event* being told, not a detail
ornamenting it. At 14 pt it read as a speck; at 24 pt it reads as a mark on the body without competing with
the sun it sits on.

**Why it does not go further.** The sup drop is placed on the sun's shoulder at `drop.inset` 0.88 of the
radius, so its centre is inside the body and only its point breaks the rim. Much past this size and the belly
starts to read as a second disc rather than as something falling on the sun.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The arc grows wider, and S7c's system settles back down

**Decision.** Two moves.

1. **The arc gets bigger on every screen it appears on**: `arc.radius` 210 → **252** and `arc.span` 300 →
   **360**, keeping the radius-to-span ratio so the *shape* is unchanged and only its size is — the apex is
   pinned by `chrome.arcApex` (480) as it has been since D-211, so the arc grows outwards and upwards never
   moves.
2. **On S7c the whole system element drops 120 pt** — the sun, the planet, the oval and the drop together.
   That is exactly the lift S7 and S7b carry (`chrome.systemLift`), removed for this beat.

**Why the ratio and not just the radius.** With the span left at 300, raising the radius only flattens the
curve; the founder asked for **more wide**, with the top staying put. Scaling both leaves the arc the same
figure at 1.2 ×, which is what "the same arc, bigger" means.

**Why S7c comes back down.** S7 and S7b lift the system to make room for the arc and the dub beneath it. S7c
has neither, so the lift has nothing to make room for and the composition is left with a hole in it: the body
belongs in its own place once the gesture is gone.

**Consequence.** S7b's two shafts are built from the arc's own geometry and from the two targets, so they
follow the new curvature without a change of their own — the light travels further to reach the `W` because
the orange segment now starts further right, and it still lands where it did. A defect showed up in the sheet
and was fixed: the drop marker subtracted the system lift unconditionally, so S7c's drop floated 120 pt above
the planet it belongs to.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The arc flattens: less curvature over the same 300 pt, not a bigger arc

**Decision.** D-223's arc change is **reverted** and replaced. `arc.span` goes back to **300** and
`arc.radius` to **290**. The arc keeps its width and its apex and simply **flattens**: the sagitta drops from
63 pt to 41.8 pt.

**What I got wrong.** "Bigger radius, more wide, top stays put" reads two ways, and I picked the wrong one:
I scaled radius *and* span together (252/360), which grows the whole figure at 1.2 × and changes nothing about
its curvature — the same arc, larger. What was asked for is the opposite relation: hold the span, raise the
radius, and the curve **loses depth**. The arc is then wider *in the sense that matters* — a broader, flatter
sweep across the same horizontal space — rather than a larger copy of itself.

**Why the pair of tokens exists for exactly this.** D-211 split `arc.span` from `arc.radius` for this reason:
span is how much of the screen the arc crosses, radius is how much it curves. Tying them together (as D-223
did by scaling both) removes the only control that changes curvature without changing reach.

**S7b's light follows again** — the shafts read the arc's geometry, so a flatter arc sends them further along
before they converge, and they still land on the `W` and on the planet.

**Status:** decided by the founder (revert and retry), implemented by assistant. Verified on the served sheet:
sagitta 41.8 against 63, same 300 pt width, same apex. Unrendered.

## 2026-12-07 — S3b's arc drops 80 pt into its own composition

**Decision.** S3b's arc sits **80 pt below** the apex S7 uses: `chrome.arcLower` = 80, so its apex is at 400
up rather than 480. The arc itself is unchanged — same band, same radius, same span, same colour.

**Why an offset and not a second apex.** S3b shows the sun in its own place, higher than the System's, and the
dub lower; the arc has to sit in *that* composition rather than in S7's. One number says how far the shared
arc moves for this beat, where a second apex value would be a second definition of the same thing — and the
first time either moved, the two would disagree.

**Consequence.** `paper.py` adds the same offset for the beat's `plain` arc. Nothing on S7, S7b or S7c moves.

**Status:** decided by the founder, implemented by assistant. Unrendered.

## 2026-12-07 — Flatter again: `arc.radius` 290 → 450

**Decision.** `arc.radius` goes **290 → 450** over the same 300 pt span, so the sagitta falls from 41.8 pt to
**25.7 pt**. Every arc in the app — S3b, S7, S7b — is the same sweep and moves together.

**Why a bigger step than the last one.** D-224 moved 210 → 290, a change of 21 pt of sagitta, and it still read
as a curve rather than as a shallow sweep. The relation is not linear in the radius — sagitta is
`R − √(R² − (span/2)²)` — so each further flattening costs a larger radius: 290 gives 41.8, 450 gives 25.7,
and 900 would only give 12.6. The radius is the cheap dial; the curvature is what the eye reads.

**Consequence for S7b.** The shafts are built from the arc's geometry and their two targets, so a flatter arc
sends them a little further before they converge and they still land on the `W` and the planet. The band's
frame grows to `2 × radius` (900 pt) and hangs below the page — it is empty space, and the apex pinning in
D-211/D-225 makes the extra height inert.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — One band, one thickness: S7 and S7b draw the same line

**Decision.** Three changes across the arc family.

1. **S7b's line is S7's line.** S7b drew the band *and* laid a blurred 10 pt stroke over its orange half,
   which made that half read thicker and softer than S7's. The extra stroke is gone; only the shafts above it
   are S7b's own.
2. **S3b's arc is removed.** The screen is the sun, the line and the dub again.
3. **S7c gains `continue`** — the same capsule, in the same place, that S1, S2 and S3c carry.

**Why the thickness mattered.** D-220 made the arc a band so that its outer edge would be hard and its inner
one soft; a second blurred stroke on top of it softened the *outer* edge too, on one screen only. Two screens
showing the same arc with different weight is the kind of difference that reads as an accident rather than as
emphasis, and emphasis here belongs to the shafts, which are unmistakably S7b's.

**Why S3b loses its arc.** It was added on the reasoning that the arc should appear where it is first learned.
In place it competed with the beat's own line and the rising dub, and the screen has to read as *swipe up
again*, not as a diagram of the arc. `chrome.arcLower` retires with it — it had one user and now has none.

**Why S7c gets `continue`.** It is the first screen in the family that is a *result*, and a result needs a way
on. The capsule is the app's one affordance for that, so it is the same view, in the same place, on the same
baseline — not a new control styled to match.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The sheet becomes a tree: primaries down the page, variants to their right

**Decision.** `samples/ghost/index.html` is arranged as a **column of primary screens** — S0, S1, S2 … S9
running down the page — with each screen's variants in the same row **to its right**: S3b and S3c beside S3,
S5b beside S5, S7b and S7c beside S7.

**Why the wrapping grid had to go.** The sheet was a two-column flow, so a variant landed wherever the flow
put it: S3b sat under S2 and S3c under S3, reading as *screens in a sequence* rather than as detail on one
screen. That was tolerable at thirteen beats and is wrong at the stage the work is entering — the founder's
next pass adds `a`, `b`, `c` variants to many screens to answer "exactly what is happening at this moment",
and a flow cannot say *this is a sub-state of that*.

**How a variant is recognised.** A beat whose id is a bare `S` and a number opens a row; anything with a
suffix joins the row above. That is the whole rule, so adding the next sub-screen costs nothing in the sheet:
name it `S4b`, give it an item list, and it appears beside its parent.

**Consequence.** The page is taller and each row is wider (three panels reach past 1300 px), so rows wrap on a
narrow window rather than scrolling sideways. The intro paragraph now says how the arrangement works, because
a layout that encodes meaning has to state it.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: ten rows, S3
carrying S3b/S3c, S5 carrying S5b, S7 carrying S7b/S7c.

## 2026-12-07 — S7c's planet vanishes as a burst of concentric arcs

**Decision.** On S7c the planet is no longer a disc. It is **three concentric arcs** in its own orange,
each wider than the one inside it, each turning its gap **52°** further round, drawn at `vanish.width` 2 pt
with a round cap, and fading 0.22 per ring outward. The oval, the sun, the score, the drop and `continue` are
unchanged.

**Why the disc had to go.** The drop was landing on a planet that looked entirely present — the score said 2
and the screen still showed the body whole. A vanished planet drawn as a whole planet is a contradiction the
eye resolves by not believing either thing. Concentric broken rings are the oldest cartoon shorthand for
*poof*, and they cost no colour of their own: the burst is the planet's orange because it is what is left of
the planet.

**Why the gaps turn.** Three concentric rings with their gaps aligned read as a target or a loading spinner —
a thing waiting, not a thing gone. Staggering the gaps by an increasing angle makes the group read as rotation
and dispersal, which is the motion the screen is about.

**Why the tokens are five small numbers.** Rings, share drawn, radius step, gap turn and stroke are each
independently the thing a viewer would want changed — the count for how loud the burst is, the step for how
far it spreads, the turn for how much it spins. Deriving any of them from the planet's diameter would make the
burst change size with a body it is replacing.

**Consequence.** `paper.py` draws the same burst as dashed circles (`stroke-dasharray` of the drawn arc plus a
generous gap) rotated by the same step, so the sheet and the Swift agree on the group's look. The `born`
marker takes a `vanish` argument, which is how S7c asks for it.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The vanish is straight rays, not rings

**Decision.** D-229's concentric arcs are replaced. The burst is now **six straight rays** in the planet's
orange, each `Capsule`-capped, starting at `vanish.inner` 0.40 of the planet's radius and running
`vanish.length` 0.80 out from there, evenly spaced around the middle at `vanish.turn` 0, drawn at
`vanish.width` 2.5 pt — the Walmart-spark arrangement.

**Why "concentric" was the wrong instruction, and what it cost.** Rings and rays are opposite readings of the
same event: rings expand, so they say *pulse* — a thing still here, radiating; rays point at a centre, so they
say *gone* — the thing has left and these are the marks of it leaving. The founder's word was "concentric"; the
likeness being described was the spark, which is radial. It is worth recording that the tokens changed *shape*
(rings → rays) rather than the values changing, because no amount of tuning a ring makes it a ray.

**Why six.** The spark's count: enough to surround a centre, few enough that the eye counts them and sees a
drawing rather than a wheel. The hole at the middle is doing the same work the missing body does — a burst with
no centre is the cartoon of an absence.

**Consequence.** `paper.py` draws the same six lines from the same five tokens, rotated by 360/rays each, so the
sheet and the Swift agree. The drop still sits where the planet's rim was, which is now the outer end of the
upper-right ray rather than a disc's edge.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The vanish keeps its middle: rings inside the rays

**Decision.** D-230's rays stay, and the **middle gets its rings back**: `vanish.rings` **2** small arcs at
`vanish.ringInner` 0.16 and `vanish.ringStep` 0.14 of the planet's radius, each drawing `vanish.ringArc` 0.70
of its circle and turning `vanish.ringTurn` 52° from the one inside it. The six rays then start at
`vanish.inner` 0.40, outside both rings.

**Why both.** The rays say *gone* — they point at a place rather than describing a body — but on their own they
leave a hole where the planet was, and a hole reads as an empty slot the eye expects to be filled. The small
rings fill it with the *trace* of the body: not the planet, the mark of where it was. Together the group reads
as the old cartoon of a thing disappearing rather than as a spark that has nothing to do with the planet.

**Why the rings are small and the rays are outside them.** A ring at the planet's own radius would rebuild the
disc the burst is replacing. These sit well inside `vanish.inner`, so there are three distinct zones: a traced
core, a gap, and the rays leaving it.

**Consequence.** Ten numbers now describe the whole burst — five for the rays, five for the rings — and all ten
are independent, so the group can be made louder, tighter or spinier without any of them implying another.
`paper.py` draws the rings as dashed circles turned by the same step and the rays as lines from the same
target, so both implementations agree.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — A variant is always to the right: rows never wrap

**Decision.** A row of the sheet is `flex-wrap: nowrap` and its figures are `flex: 0 0 auto`, so a screen's
variants stay to its right however narrow the window is; `.wrap` carries `overflow-x: auto`, so the page
scrolls sideways to reach screens further out.

**Why the wrap had to go.** D-228's arrangement says *this is a sub-state of that*, and a wrapping row breaks
that statement silently: at a narrow window S3c dropped below S3b and read as the next screen in the sequence —
which is exactly the reading D-228 was made to stop. A layout that encodes order has to keep encoding it when
the window changes, or it is encoding nothing.

**Why sideways rather than smaller.** The panels are 1:1 on the 40 pt lattice (D-43), so shrinking them to fit
would make every number in the picture wrong. Scrolling costs nothing and keeps every measurement true.

**Consequence.** The page is now wider than the viewport when a row has three or more screens (S3 and S7 reach
about 1330 pt), and that is the intended reading order: downwards for the sequence, rightwards for detail.

**Status:** decided by the founder, implemented by assistant. Verified at 760 pt wide: S3b stays beside S3 and
runs off the right edge rather than dropping below it.

## 2026-12-07 — The rays shorten from the inside, so their tips stay put

**Decision.** `vanish.inner` 0.40 → **0.62** and `vanish.length` 0.80 → **0.58**, so the rays' **inner ends move
out** and their **outer tips do not move at all**: the two still sum to 1.20 of the planet's radius.

**Why which end matters.** A ray cut from the outside would shrink the burst — the marks would stop reaching as
far, and the group would read as smaller rather than as more open. Cut from the inside, the burst keeps its
extent and gains air at the middle, which is the whole point of the rings sitting inside it: the hole has to be
big enough to see through. `inner + length` is the outer tip, so the sum is the thing that stays fixed and the
split is the thing that changes.

**Consequence.** Both implementations read the two numbers independently and neither derives one from the
other, so the split is free to move again. The sheet's caption for the beat now names the rays and the middle
arcs rather than the old concentric reading.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — Every row says what it is: screen, variant count, and role

**Decision.** Each row of the sheet gains a label at its **top left**, in three parts: the screen's id at 30 pt
(`S3`), how many variants it has (`2 variants`, `1 variant`, `no variants`), and a one-line statement of the
screen's role — `the first swipe up — taking a dub`, `the plan becomes a planet in the System`, and so on.

**Why the label belongs at the row's start and not in the caption.** The captions under each panel already say
what that *panel* contains, at length. What a reader arriving at this page needs first is the shape of the
whole: which screens exist, which of them have detail, and what each is *for* — and that is a property of the
row, not of any panel in it. Putting it in the left margin also makes the vertical list readable on its own as
a table of contents.

**Why sticky.** A row of three screens is wider than most windows, so the variants are reached by scrolling
sideways. A label that scrolled away with them would be absent exactly when a reader is furthest from the
primary screen it names; pinned to the left edge of the scroll container, it stays beside what it describes.

**Where the role sentences live.** A `ROLES` map in `paper.py`, one line per primary beat, beside the beats
itself. They are documentation, not design values — no token, no decision — and the founder's veto is the same
as for copy: any line can be replaced without touching anything else.

**Consequence.** The sheet can be read three ways now: down for the sequence, right for detail, and at the left
of each row for what that screen is. Nothing about the panels themselves changed.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet: S0 with no variants,
S3 with two, S5 with one, S7 with two, each with its role.

## 2026-12-07 — The score gets the vanish's language, quietly

**Decision.** On S7c the score's digit wears **four short rays** — the same linear language as the planet's
vanish, at `score.rays` 4, `score.inner` 8 pt, `score.length` 4 pt, `score.width` 1 pt, `score.opacity` 0.5, in
`textMuted`. They sit around the digit's optical centre, drawn **behind** the glyph.

**Why the same language, quieter.** The screen now has two events that are one thought: the planet going and the
score moving. Using the same mark for both is how a reader learns that the language means *this just happened*;
using it at a quarter of the weight and twice the spacing is how they know which is the event and which is the
trace of it. A second, unrelated ornament would have read as decoration.

**Why the geometry is what it is.** The digit's cap is about 15 pt tall, so a ray starting at 5 pt sat *inside*
the glyph and was invisible. 8 pt clears it. And the `W` badge's right edge is 12.5 pt from the digit's centre,
so the ray must not exceed 12 — hence 8 + 4 exactly, which is the largest burst that cannot touch the badge.

**Why behind the glyph.** A hairline over a 22 pt numeral frays its counters; drawn first, the digit sits on top
of its own light, which is the same ordering D-216 settled for the arc's seam and its wash.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet. Unrendered.

## 2026-12-07 — The row's label goes above its screens, on one line

**Decision.** A row's label moves from the left of its screens to **above** them, and reads **horizontally**:
`S3` at 30 pt, then `2 VARIANTS` in small caps, then the role sentence — one line, wrapped only if the window
forces it. Rows gain vertical distance (`gap` 30 → 66 pt) and their screens sit in a `rowpanels` flex row that
still never wraps.

**Why above rather than beside.** Beside the screens, the label cost 150 pt of width on every row and made the
first panel start at a different x on rows of different heights — the column of screens was never actually a
column. Above, every screen starts on the same left edge, so the vertical run of primaries is a straight line
again and the label introduces the row the way a heading introduces a section.

**Why horizontal.** Three short facts stacked read as a block of prose in the margin; on one line they read as a
title and its subtitle, which is what they are. It also keeps the label's height to a single line, so the extra
vertical distance between rows is doing the work of separating them rather than the labels.

**Consequence.** The sheet's vertical rhythm is now label → screens → gap → label, and the horizontal scroll is
unchanged: `rowpanels` is `nowrap`, so a variant is still always to the right of its parent.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet at 2100 pt wide.

## 2026-12-07 — Every screen counts: the row's number includes its primary

**Decision.** A row's count is the number of **screens** in it, the primary included: `S0` says **1 variant**,
`S3` says **3**, `S5` says **2**, `S7` says **3**. "no variants" no longer exists — every row has at least one.

**Why.** The founder's rule is the honest one: a screen is a variant of the moment it shows, and the primary is
not a container the others hang off but the first of them. Counting only the sub-beats made the label say
*something about the extras* rather than *how many states surround this beat*, which is the question a reader
scanning the column is asking — and it made a bare screen read as having nothing, when it has exactly one state.

**Consequence.** The rule is one expression in `_row_html` (`len(row["panels"])`), so the count cannot drift from
the arrangement: a new sub-screen named `S4b` increments its parent's number by being in the row.

**Status:** decided by the founder, implemented by assistant. Verified on the served sheet:
1, 1, 1, 3, 1, 2, 1, 3, 1, 1 down the column.

## 2026-12-07 — The audit: what the project keeps, and what it stops carrying

**Decision.** A critical pass over the whole repository against two goals — **robustness** and **simplicity** —
asking of each thing: does the project *act* on it, or only record it; is it a current need or a forecast; is it a
second copy of something that already has a home. Verdicts below are the decision; the ones marked ✔ are executed
in this commit.

### The finding that matters most: HEAD did not compile

Seven helpers (`band`, `falloff`, `seamX`, `frameH`, `segY`, `dubCentre`, `planetCentre`) were deleted with
`redArc` in D-227 while their call sites stayed inside `arcCup`. **`scripts/check.sh` passed**, because it runs
`swiftc -parse`, which checks syntax and not symbols; only a Mac build would have said so. They are restored, and
the gate now holds the check that would have caught it — *every `Copy.cNNN` a view names must exist* (gate 14c) —
the same trap as the token gate at 14b, one layer over. **A syntax gate is not a build gate, and this repo cannot
run the build**; the comment in `check.sh` says so.

### Deleted ✔

| what | why |
|---|---|
| `PROCESS-REVIEW.md` (392 lines) | Self-declared *"Not canon"*. Every adopted item is D-105…D-110; `PROCESS.md` §2d states the method |
| `TECH-DECISIONS.md` (194 lines) | Void since 23 Nov — D-20/D-21/D-22 are the record. A file that says it is void is a third copy of one fact |
| `research/2D-ANIMATION.md` (571 lines) | Dead under D-123 (no third-party runtime) and the motion park. The rest of `research/` is cited by live work and stays |
| `scripts/ghost.py` + `samples/ghost/move.html` (248 lines) | A second HTML page with its own anchor model, **34 pt off** the manifest's origin, serving a need `paper.py` already serves |
| 11 dead tokens (+ rows, + generator lines) | `type.family`, `arc.sweep`, `chrome.field.gap`, `chrome.field.titleHeight`, `chrome.bottomAir`, `chrome.pillPadX/Y/Radius`, `motion.death` — nothing reads them; the pill went in D-139 |
| `CupInterior`, `distanceFromSheetTop`, `allBlue` (Swift) | Unreferenced since the red-arc mask, the flat first swatch and S3b's arc left |
| `paper.py`'s `pill` branch, `plain` path, `arcLower` path, two unused format args | No beat reaches them |
| `WORKPLAN.md` §5 | A 20-row reprint of `QUESTIONS.md`; replaced by a pointer |
| Two thirds of `SESSIONS.md` | 73 KB → 19 KB: one line per session, the decision range kept, the restatement gone |

### Kept, deliberately

`DESCRIPTION.md` (the founder's words, the only true source) · `DECISIONS.md` (the record) · `design/tokens.json`
and its two views plus the three generators (one home per value, and the gate that holds it) · `QUESTIONS.md`,
`EDGE-CASES.md`, `INVARIANTS.md`, `USER-FACING.md`, `COPY.md` (each a distinct axis, each edited) · `reference/`
(an archive with no authority) · `research/` minus the dead file · the paper sheet and `verify.py` · `paper.py`'s
copy, button, sheet, counter and marker kinds.

### Corrected, because they said something false ✔

`PROGRESS.md`'s *"the product model is closed"* (the score's origin is open, D-198) · `PLAN.md`'s keypad (parked) ·
`PROCESS.md`'s *"103 entries"* and two *(not yet created)* rows that exist · `status.sh`'s phase (*"no code"*, on a
repo that renders 21 screens) · `README`'s status paragraph and its recital of decision titles · the Swift comments
quoting values that had moved (dub 200 → 168, the picker's ten/five/12/70/32, `chrome.field.gap`).

### Not decided here, and why

Three findings are **product calls**, so they are recorded and left:

1. **`paper.py` is a second implementation of ~450 lines of Swift** (dub geometry, raindrop, vanish, swatch
   stagger, orbit maths ×4). It earns its keep for *where things sit* and cannot be trusted for *how they look*;
   the two stay equal only by a human retyping both. The honest cut is to strip it to the locator kinds and let the
   render own shape — which removes the sheet's ability to show the arc and the dub, so it is the founder's call.
2. **`DECISIONS.md` at 6,180 lines** is append-only by design, and ~118 entries are one-day micro-iterations whose
   live state is now only in the tokens. Compaction into one as-built entry per surface would halve it and destroy
   the reasoning trail the file exists for.
3. **`INVENTORY.md` → `USER-FACING.md`**: two files answer *what is unspecified* on different axes. Merging is
   right on every ground except cost, and the founder is mid-design.

**Status:** executed by assistant after a two-agent audit; every deletion grep-verified before it was made, and
`check.sh` green after each step. The three product calls are the founder's.

## 2026-12-07 — The audit closes: all three product calls stay as they are

**Decision.** The three items D-238 recorded and left open are **closed by keeping them as built**:

1. **`paper.py` stays.** It is not cut back to the locator kinds; the sheet keeps drawing the dub, the raindrop,
   the vanish burst, the swatch stagger and the arc.
2. **`DECISIONS.md` is not compacted.** The append-only log and its ~118 same-day micro-iterations stay whole.
3. **`INVENTORY.md` and `USER-FACING.md` stay separate.** No merge.

**What that means for how they are used, now that the risk is known and accepted.** The risk D-238 named is
real and stays real: `paper.py` re-implements ~450 lines of Swift by hand, so the two can drift and only a human
typing both keeps them equal. The founder's ruling is that the sheet's value as a free, instant mirror outweighs
that. So the sheet's docstring now states its own authority explicitly — **it is a locator and a mirror, and the
render is the arbiter of look** — and `verify.py` stays pointed at the render, not at the sheet. Nothing else
changes: no file moves, no tokens, no layout.

**Why an entry for three "no"s.** A recorded decision not to change something is the only thing that stops the
same audit being run again in three weeks: the next pass will find the same duplication and can find the answer
instead of re-deciding it.

**Status:** decided by the founder, recorded by assistant.

## 2026-12-07 — The master sheet: one page that says where the work is

**Decision.** `index.html` at the repository root is **the master sheet**, served at
`http://localhost:8766/`, and it is **the first thing opened in a session**. `AGENTS.md` §2d carries the command
that serves it and the instruction to open it.

It holds five things: **where we are** (design phase; variants being built one at a time on the ghost sheet),
**the working tabs** (ghost sheet, render pass, and the two older pages, each with what it is *for*), **where the
truth lives** (a table: product, decisions, open questions, values, positions, words, coverage, edge cases,
sessions, method — each with its one home), **how a change is made** (edit the data → regenerate → look for free →
say why → gate → render only when look is in doubt), and **the screens and what each is for**, with their variants.

**Why a page and not a paragraph in a readme.** The work alternates between five artefacts and eleven documents,
and every session begins by re-establishing which is which. A master page makes that a glance instead of a
re-reading, and — because it is served from the same root as everything else — one URL opens the whole
environment: the master page, then any tab from it.

**What it is careful to say.** Both lessons of the last two passes are on it, in the reader's words: *the ghost
sheet is a locator and not a judge* (D-239), and *the gate parses, it does not build* (D-238). A page that lists
only the tools would let both traps be walked into again.

**Not generated.** It is one hand-written file of ~120 lines with no facts that a script owns: the counts and the
screen roles are prose, and if they drift `check.sh` does not care — so it states no count that a checker already
holds except in one "where we are" line, which is the line to update at the end of a session.

**Status:** built by assistant, structure chosen to answer "where do I go next" in one screen.

## 2026-12-07 — The input vocabulary goes on disk before the controls are drawn

**Decision.** `reference/CONTROLS.md` (239 lines) enters the archive under D-195's rules: **consultable for a named
element, quotable in a decision's *Why*, never a reason to add scope.** It covers the five families the next pass
needs — **date, time, number, option, toggle** — as: the platform's styles for each and when HIG suggests them, the
SwiftUI API surface, the accessibility each control arrives with, the cross-cutting rules (44 × 44 pt, contrast,
colour never alone, Reduce Motion/Transparency, haptics), the iOS 26/27 deltas that change a system control's look
for free, and a section of **five named gaps**.

**Why before and not during.** The next work is a form: a date, a time, a repeat choice, a toggle, a number. Each
has four to six system styles, a documented HIG rule about which to use, and accessibility already spoken aloud —
and each is easy to hand-draw badly. Two research passes cost $0.09 and an hour; discovering mid-screen that a
`DatePicker` cannot express *no time* costs the screen.

**What the material already changed, without designing anything.** Three things landed on existing open questions
rather than on new ones: (a) a `Date` is always an instant, so **Q-18's cleared time** needs its own representation
before a control is picked; (b) the streak toggle is a **dependent** control (D-32/D-82 make it available only
when repeat is daily), and disabling-with-a-reason is the one toggle behaviour HIG does not illustrate; (c) the
**parked keypad**'s rationale is now written down — an app builds its own keypad when it must guarantee the shape
of a value, not when it merely wants a number — which is a fact about D-62/D-63 that D-198's parking did not record.

**Why the gaps are written into the file.** "One hundred percent thorough" is not available from two passes, and a
document that implies otherwise is worse than a shorter honest one. So §8 names what is *not* established: the
numeric keyboard cases (Apple's page documents only `.emailAddress` and `.default`), `.insetGrouped` and the row
inset/separator family, the detents page (404), **Apple's own conventions for choosing a time**, and DST's skipped
and repeated hours.

**Status:** compiled by assistant from two research passes (54 sources analysed, Apple's own documentation
throughout), written into the archive with sources per claim and confidence flagged per section. No screen, token or
copy changed.

## 2026-12-07 — The rest of the platform goes on disk too: elements and surfaces

**Decision.** Two more archive files, under the same D-195 rules as `CONTROLS.md`: **consultable for a named
element, quotable in a decision's *Why*, never a reason to add scope.**

- **`reference/ELEMENTS.md`** (219 lines) — buttons (three attributes, 44 × 44 pt, one prominent per view, the four
  roles, the styles, the `.plain` press-state trap), menus (labels, grouping, a menu of unavailable items still
  opens), navigation and chrome (stacks, split views collapsing to a stack, the 2026 floating tab bar, toolbar
  overflow APIs, searchable), alerts and action sheets (when an alert is warranted, anatomy, copy rules, button
  placement, four-button cap), lists, sliders/gauges/progress, gestures, and the motion ladder — springs and their
  retargeting, transitions, `PhaseAnimator`/`KeyframeAnimator`, `matchedGeometryEffect`, the 2026 `@Animatable`
  macro, and Reduce Motion as *fade instead of travel*.
- **`reference/SURFACES.md`** (255 lines) — materials (**Liquid Glass is the navigation layer's material and not the
  content layer's**; the four iOS standard materials; vibrancy levels; `GlassEffectContainer` because glass cannot
  sample glass), colour (semantic-first, never hard-code a system colour, glass takes its colour from behind, dark
  mode is not an inversion, contrast targets), typography (variable SF/NY, 17 pt default and 11 pt minimum, text
  styles, Dynamic Type obligations, tracking tables), SF Symbols (four rendering modes, nine weights, three scales,
  outline-vs-fill by context, variable colour = change and hierarchical = depth, the animation set), layout (safe
  areas, size classes *not* device or orientation, the scroll edge effect instead of a painted bar), presentation
  (sheets and detents, the grabber's VoiceOver role, popovers' one-at-a-time rule, modality's "no hierarchy inside a
  modal"), progress furniture, status bar, and privacy — including the purpose-string conventions in Apple's own
  examples.

**Why this is the same job as D-241 and not scope.** These are the parts of an iPhone app that are *not* a control:
what a button is, where a sheet may be dismissed, what a glass surface may cover. Every one of them is Apple's
answer already, and every one has a rule that a screen can violate by accident. The archive exists so a screen is
drawn against the platform rather than beside it — and D-195's discipline (no authority, no backlog) is what keeps
that from becoming a redesign of the app.

**What the reading changed in our own plan, without designing anything.** Three of our decisions now sit against a
named platform rule rather than a preference: **modality** ("no hierarchy inside a modal") bears on S5's sheet and
S8's form; **`Form`/`List` section patterns** bear on the same form; and **the scroll edge effect instead of a
painted bar** bears on S9's tab bar, which we have drawn as a plain bar since pass 2. None of those is changed here.

**Why eleven gaps are written down.** Two passes, ~435 candidate sources, 52 analysed. What did *not* survive is
named in each file's final section — the full system-material list, the system-colour value tables (they rendered
empty), numerals and tabular figures, Large Content Viewer, the 16 pt margin and the keyboard-safe area, the sheet
`presentationBackground` APIs, empty/loading/error states, the camera and document-picker APIs, and literal
Info.plist key names. A file that implied completeness would be worse than these three.

**Status:** compiled by assistant (two depth-3 research passes), written into the archive with sources per claim and
confidence flagged per section. No screen, token or copy changed.

## 2026-12-07 — The remaining gaps close, and one of D-242's facts is withdrawn

**Decision.** Three more research passes (~1,000 candidate sources, 66 analysed) close most of the eleven gaps D-242
named, and add **`reference/API.md`** — the declarations themselves, so a session quotes a signature instead of
remembering one.

### Closed

**Lists and rows** (`API.md` §1): `insetGrouped` exists as `InsetGroupedListStyle` and Apple's *only* description is
a continuous background wrapping the section — **none of its metrics are published**; `listRowInsets`,
`listRowSeparator(Tint)`, `listRowBackground`, `listSectionSeparator`, `listRowSpacing` and `listSectionSpacing` all
exist, and the section rule is precise: **half above, half below, a section's value overriding the list's**;
`swipeActions` defaults to **trailing** with **full-swipe allowed**, and **adding swipe actions stops SwiftUI
synthesising Delete**.

**Navigation, search, drag, reorder** (§2): the three title display modes (`.automatic` *inherits from the previous
item*); six search placements including `toolbarPrincipal`; `sidebarAdaptable` — which is **a tab bar that can adapt
into an iPadOS sidebar, not the reverse**; `draggable` preserving the item's id; `dropDestination`'s `([T], CGPoint)
-> Bool` contract; and `SubmitLabel`'s **nine** cases, including `.route`, with **no per-case keyboard behaviour
documented**.

**Presentation** (§3): every signature for sheets, `fullScreenCover`, popovers, detents, drag indicator, corner
radius, background, content interaction, sizing and adaptation, with the defaults that matter — detents default to
** `.large` only**, sheets and popovers **become full-screen covers in compact height**, a **popover becomes a sheet
on iPhone**, `presentationContentInteraction` defaults to *grow the sheet first*, and
`interactiveDismissDisabled` has **no effect on programmatic dismissal**.

**Text entry** (§4): all twelve `UIKeyboardType` cases with Apple's own descriptions, and `UITextContentType.dateTime`
— the correct hint for a time field. **The SwiftUI modifiers around them remain UNCONFIRMED** (404s).

**Colour, materials, type, RTL, loading, accessibility** (`SURFACES.md`): the twelve hue colours' light and dark RGB,
the gray ramp, **four** iOS materials and their vibrancy levels, the full Dynamic Type table including **AX1–AX5**
(so AX3 > 200%, AX5 > 300%), SF Pro tracking at every size, the detailed **RTL flip rules** (what flips, what must
not, why a number's digits never reverse while a counting sequence does), the **Loading** HIG page's own opening line,
and `UILargeContentViewerInteraction` as the answer for elements that must not scale.

### Withdrawn, and why it matters

**D-242 recorded "the iOS 26 sheet restyle — inset corners, opaque at full height" as fact.** Three passes could not
corroborate it from any Apple source: it rests on one practitioner comparison of the same binary on iOS 17.5 and
26.3. `SURFACES.md` §6 and §9 now mark it **UNCONFIRMED**. The rule this re-establishes is the file's own: a
practitioner claim is a lead, not a fact — especially when it is the kind of claim a screen would be designed around.

### Still open, deliberately

Camera and photo APIs and the **literal Info.plist keys**; **all DST behaviour**; **Apple's own time-picking
conventions**; tabular figures and `.monospacedDigit()`; a glass-specific symbol treatment; numeric safe-area insets
for iPhone 17-class devices; empty/skeleton state guidance (which has **no HIG page at all** — a confirmed absence, so
those patterns are ours); and the SwiftUI keyboard/focus modifiers. Nine items, each marked in place.

**Status:** compiled by assistant; every claim in `API.md` and the three design files carries a source or an explicit
UNCONFIRMED. No screen, token or copy changed.

## 2026-12-07 — Four gaps close and three platform myths die

**Decision.** Four more research passes (~1,000 candidate sources, 88 analysed) close most of what D-243 still listed.
`reference/API.md` gains §5–§8: typography mechanics, media and permissions, dates and DST, and layout numbers. The
theme this time is less "more facts" than **three things everyone believes that Apple does not say**.

### Myth one: iOS has published safe-area numbers

The HIG *Layout* page, **updated 2026-09-09**, carries **no numeric safe-area inset, no status-bar height and no
home-indicator height for iOS or iPadOS**, and under Platform considerations says in emphasis *"No additional
considerations for iOS or iPadOS."* Its only numbers are tvOS (>60 pt top/bottom, 80 pt sides; the 2–9-column widths)
and visionOS (60 pt button centres). Its change log *claims* iPhone 17 / Air / 17 Pro / Pro Max specifications were
added on 9 Sept 2025 — **the body contains no such table**. The 62/68/34/20 pt figures that circulate come from one
third-party article (Use Your Loaf, 2025-10-13), now tabulated in `SURFACES.md` §5 with that caveat attached. **No
16 pt or 20 pt horizontal margin is prescribed anywhere** — 16 pt is folklore that happens to be about right on a
402 pt screen. Also settled: `UIScreen.safeAreaInsets` **does not exist** (the endpoint 404s and it is absent from
`UIScreen`'s topic list), and a discrete home-indicator height is unpublished.

### Myth two: symbols get a glass treatment in iOS 26

The SF Symbols HIG page never says "Liquid Glass", has **no 2026 change-log entry**, and its newest is 2025-07-28
(SF Symbols 7, Draw animations and gradient rendering). Liquid Glass appears only in non-symbol contexts. **UNCONFIRMED,
after four passes.** What *is* documented is the four `SymbolRenderingMode` cases with their exact descriptions — and
the detail that decides a design: **palette with only two colours on a three-level symbol makes the secondary and
tertiary layers share the second colour**.

### Myth three: `.submitLabel(.next)` advances focus

Nothing in `submitLabel`, `onSubmit` or `focused(_:)` documents it, and **Apple's own login form moves focus by
assigning the `FocusState` binding**. So D-198's "straight to keypad after the shutter" has to be implemented, not
inherited from a label — the same shape as the gate's other four rules. Related: **`.numberPad`'s return key is
undocumented** — whether it exists, and what it does — so on a numeric keypad our own commit affordance is not a nicety.

### What closed

**Text entry, completely** (`API.md` §4): every modifier with its declaration and default, including
`textInputAutocapitalization` defaulting to **`.sentences`**, `autocorrectionDisabled` to **`true`**, `onSubmit`'s
triggers to **`.text`**, and both `focused` variants. **Typography mechanics** (§5): `monospacedDigit()` is
`func monospacedDigit() -> Text` with the caveat that *"if the base font… doesn't support fixed-width digits, the font
remains unchanged"*; `Font.Design`'s four cases and `Font.Width`'s five confirmed; **no `Font.numerals` and no
tabular-figures discussion exists** — `monospacedDigit()` is the only documented digit-width mechanism.

**Media and permissions** (§6): the capture stack with its real gotchas — `startRunning()` is **blocking** and belongs
on a serial queue; the settings object is **copied and cannot be reused** (duplicate `uniqueID` throws); the delegate
**must** implement `didFinishProcessingPhoto` or the call raises; until permission, **black frames and silence**.
`requestAccess(for:)` covers **video and audio only**, and creating the first `AVCaptureDeviceInput` **prompts
automatically**. The four usage-description keys are confirmed literally, with Apple's one distinction: **read/write
needs `…UsageDescription`, add-only needs `…AddUsageDescription` instead**. Plus `fileImporter`'s security-scoped URL
requirement, `ShareLink`, and `PhotosPicker`'s **PNG/JPEG-only** `Transferable` conformance.

**Dates and DST** (§7) — the item open since D-242. `MatchingPolicy`'s four cases with Apple's own worked example: a
skipped 2:37 am resolves to **3:00 am** under `.nextTime` (default), **3:37 am** under
`.nextTimePreservingSmallerComponents`, **1:37 am** under `.previousTimePreservingSmallerComponents`;
`RepeatedTimePolicy` settles the fall-back hour `.first` or `.last`. **`date(from:)` takes no policy parameters at
all**, so a wall-clock time that must survive a boundary has to go through `nextDate`/`dates(byMatching:)`. And
`DatePickerComponents` has exactly **three** members — `date`, `hourAndMinute`, `hourMinuteAndSecond`, **no
`.dateAndTime`** — with the HIG's usable rules: **compact is the style for constrained space**, a **minute interval
must divide evenly into 60** (Apple's example is quarter-hours), and **countdown mode is unavailable in inline and
compact**.

**Colour, completely** (§`SURFACES.md`): the **increased-contrast pairs for all twelve hues** — the direction is the
finding, *darker* in increased-contrast light and *lighter* in increased-contrast dark, which is why a hand-picked
accent needs four values; the **two background sets** with their nesting rule; the **foreground roles by purpose**,
including the answer to which separator to use over moving content (`separator` lets it show through,
`opaqueSeparator` does not); and the **Liquid Glass colour rules** — colour the background of a primary action rather
than the symbol or text, never multiple controls, and ship both appearances even if the app is single-mode.

**Status:** compiled by assistant. Fourteen items remain in `API.md` §10, each marked as an absence. No screen, token
or copy changed.

## 2026-12-07 — The research becomes a build plan, and the check gets a beard

**Decision.** `reference/` now holds the platform in high resolution and nothing said what it obliges, so **`BUILD.md`**
is written: one page per place where a drawn value becomes a platform behaviour. It adds no surface, no element and no
copy. It is a plan (D-195's rule: reference material never adds scope), and its own §13 names the risk that it becomes
a backlog.

The findings that changed something, rather than adding a paragraph:

**1. The check cannot see the platform.** Gate 12 parses Swift; SwiftUI typechecks only on a Mac, and gate 14b checks
*names*, not types. So `AVCaptureSession`, `DatePicker` and `PhotosPicker` are unverifiable here — and the next work
introduces all three. `codemagic.yaml` already contains a second workflow running `xcodebuild build-for-testing`; it has
been treated as a spare. **It is the compile gate**, to be run when a change introduces a platform type (S5, S8) and
not per picture. Gate 12's note is to say *grammar, not semantics*.

**2. The gate is five states, not one.** `.notDetermined` (the system prompts when the first `AVCaptureDeviceInput` is
created, and does not block), `.denied`/`.restricted` (D-198's full-screen denial), live, **capturing** — the image
arrives from an asynchronous delegate callback, so a step exists between shutter and the next screen whether or not one
is designed — and **unavailable** (simulator, a render), which must look like a normal state. Until permission is
granted the system vends **black frames**, so a black preview is ambiguous between three states and cannot be the
drawing.

**3. Q-14 changes shape.** D-198 said *straight to the keypad after the shutter*. The platform cannot deliver "no step",
because the photo arrives from a callback. The founder's choice between looking first and going straight stands; the
option "nothing at all" does not.

**4. The day key must be a `(y,m,d)` triple** — `startOfDay` returns 01:00 where the clocks shift at midnight, so no
instant is the boundary the model means (INV-014). And **DST is now nameable**: `.nextTimePreservingSmallerComponents`
+ `.first`, so 02:37 shows 03:37 rather than `.nextTime`'s 03:00, with no warning and no effect on throwing (INV-012).
`Calendar.date(from:)` takes **no policy at all** and is banned as the slot-to-instant route.

**5. The counter has a silent failure mode.** `monospacedDigit()` is `func monospacedDigit() -> Text` and does nothing
if the face lacks fixed-width digits; there is no `Font.numerals`. A typeface choice can therefore produce a jittering
counter on the screen where the number changing is the payoff. It is now Q-35 and a render test.

**6. The System is illegible without sight.** No titles on the rings, silence at rest (D-91) — to VoiceOver that is a
screen of unlabelled dots. An accessibility label is **not drawn**, so labels violate nothing the founder decided. Q-34
asks it; INV-015 records it; S3 carries it, because that is where planets gain identity and 25 of them is too late.

**7. Type scales, it never restacks.** `Layout` is absolute on a pinned canvas, so D-48's cap is a type-scale cap; at
the cap body is 40 pt against 17 — 2.35× — and a scaled line box can collide with a pinned element. The composition is
the invariant: if a bigger size breaks the arc, the cap moves, never the arc.

**Also recorded:** the anti-checklist of platform vocabulary planetc does not adopt, so no session relitigates it (lists,
system tab bar, `NavigationStack`, `.sheet` for the card, Liquid Glass on chrome, SF Symbols as the lexicon, system
semantic colours, empty-state views) — with the one exception where matching the platform *is* the premium behaviour:
the camera preview, the permission alert, the Settings link, the system keyboard, because there is no design in them.
Six new questions (Q-32…Q-38), two invariants (INV-014, INV-015), three gate rows (EC-THROW-007…009), and the DST policy
named in EC-TIME-010/011.

**Not decided here**, and deliberately left to the founder: Increase Contrast (Q-32), the Dynamic Type wording (Q-33),
labels (Q-34), the typeface test (Q-35), the minute interval (Q-36), the time picker's surface (Q-37), autocorrect on
the title (Q-38). Each has a recommendation and a session. Nothing was built, rendered or run.

**Status:** plan written by assistant; no screen, token or copy changed; no workflow triggered.

## 2026-12-08 — The design half of the research is written, and two registers disagree with it

**Decision.** `BUILD.md` answers *what the platform does on which screen*; `ARCHITECTURE.md` answers *what the app is
made of*. Both refuse design, by design. That left the largest part of the research unplaced: **nine things the app
must show that nobody has drawn**, and three places where the drawing as it stands contradicts a decision. `DESIGN.md`
is the third half. It adds **no product rule, no element and no copy sentence**; every item ends at a constraint, a
question, or something already drawn.

### The finding that matters most, and it is a screen

**The camera permission prompt has nothing behind it.** Until permission is granted, Apple's documented behaviour is
that the system vends **black frames and silence** — and a black rectangle is equally the face of *denied* and of
*session not started*. So unless we draw the backdrop, the first screen a new person ever sees is a black screen with a
glass dialog on it, and that dialog is indistinguishable from a failure. `EC-THROW-007` already rules out a black
preview; what was missing is the drawing that replaces it. It is now **Q-43**, and it lands in **S5, which is next**.

**And the dialog's sentence is unwritten.** `NSCameraUsageDescription` is the one piece of copy the system renders
verbatim, in its own typography, above a button we do not draw. It has been a recorded *requirement* since D-52 and has
never been written. It is now **C-073** in `COPY.md` — the first copy slot that is an interface rather than a line —
because the register is where an owed string becomes visible.

### Two registers that disagree with the research, and neither was noticed

1. **Q-33 and D-48 describe different projects.** D-48 says scaling is *capped, not supported* — *"sizes are pinned per
   token"*, no scaling at all. Q-33 (and `BUILD.md` §8 as first written) said "a type-scale cap" at **2.35×**, which is
   **AX3** — a size D-48 explicitly excludes. The published ramp is 17 → 23 (xxxLarge) → **28 (AX1, 1.65×)** → 33 →
   40 (AX3). Corrected in both places: the choice is *pinned* or *a chosen cap*, and 2.35× is not an answer to a
   question capped at AX1. The reasoning was always sound — a scaled line box can collide with a pinned element — only
   the arithmetic was wrong.
2. **INV-015 supersedes a decided exclusion.** D-48 item 3: *"Nothing else. No VoiceOver labelling pass… beyond what
   SwiftUI gives for free."* INV-015 asserts labels on every interactive element. The invariant was written as though
   ratified; it is `open`, and the row now says **it needs a founder's ruling** (Q-34, Q-41). And the labels are
   **copy before they are code**: D-119 bans naming the centre a sun, so the first thing accessibility needs is a word.

### The rest of the missing surfaces, named

The gate is **five screens and three are blank** (prompt, capturing, unavailable — Q-39 owns the third). The dim state
is **opacity only**, which is the one channel Increase Contrast exists to override, so the cheap mitigation is a
non-opacity component (Q-32). The time picker has a **third option nobody had offered** — a wheel of our own, which
D-205's hand-made form already permits (Q-37). The canvas is **402 × 874, which is iPhone 17 portrait**, so the app's
orientation has been decided by a JSON file and never recorded (Q-42). And **glass** needs its rule narrowed: *no glass
we draw*, because iOS 26 draws it for the alert, the keyboard and any picker we adopt — four screens where a paper sheet
sits under borrowed glass and nobody has drawn the seam.

**Also new, and about method:** `paper.py` draws type with its own metrics, so **text width is the third thing the
sheet lies about** — after motion (D-191) and colour (D-193, D-194). The counter's digit width, line breaks and
truncation cannot be judged on the sheet at all; they are render-only judgements.

**Status:** plan written by assistant. Four new questions, one new copy slot, one invariant flagged for ratification,
two corrections applied. **No screen, token, copy sentence or workflow changed; nothing was built, rendered or run;
nothing committed.**

## 2026-12-08 — Four rulings: what is behind the alert, whether the app speaks, one orientation, and the sentence

**Decisions, all founder.** Four questions that S3 and S5 could not start without.

**1. Behind the camera alert: the gate frame, inert (Q-43).** S5's own composition with the preview area
empty and the shutter present but doing nothing. Chosen over a light field (a state S5 would not
otherwise need) and over styled black (which concedes the app's first screen to the platform). The
drawing problem is exact: **an empty rectangle has to look intentional**, because the black the platform
vends until permission is granted is the same colour as a failure — and the same as *denied*.

**2. VoiceOver: the minimum that complies, and no voice (Q-41, Q-34).** *"Whatever the minimum possible is
to comply with Apple, but otherwise no voice, anything."* Every element we draw that responds to touch is
reachable and activatable — a label and a trait — and **nothing announces**: the payout stays silent at
impact, no hint text exists, and no accessibility copy is written, because a planet's label is its own
title and the centre takes its colourway's name rather than the word D-119 bans. This **keeps D-48 item 3
standing** rather than superseding it: `INV-015` is waived down to operability with that carve-out
recorded, and the tonal objection the question existed to test is answered — the app will not speak at
its quietest moment.

**3. Portrait only, recorded (Q-42).** The composition is 402 × 874 and iPhone 17 is the device. Rotation
is locked; iPhone Air and 17 Pro Max are **not supported in v1**, because they are different compositions
rather than other sizes of this one. Written into `PLAN.md` §8b, where scope belongs, instead of being
implied by `layout.json`.

**4. The camera sentence: three drafts, founder picks (Q-44).** Delegated once, as the gate words were
(D-199), with the veto intact. Three one-sentence candidates sit in `COPY.md` C-073 and `QUESTIONS.md`
Q-44; all three say only what the camera is for, and none promises privacy, value or delight. Then the
pick fills the slot and S5 can be rendered faithfully.

**Status:** decided by founder. Two registers updated in place, `PLAN.md` §8b added, `DESIGN.md` §2.1/§3.2
and `BUILD.md` §9 rewritten to the narrower rulings. No screen, token or workflow run; nothing built or
rendered.

---

## 2026-12-08 — The render is batched by change-set, and the machine was never the scarce thing

**Decision.** The batch rule in `AGENTS.md` §2d is now arithmetic, not taste. A render run costs ~9 min
and renders **every** beat, because `RenderTests` walks `.allCases`; the month has 500 min, so ~55 runs;
a compile run is ~2 min.

**Two consequences, and the second is the point.**

1. **Adding screens to a batch is free.** So the batch should be as wide as the pending judgement, and
   hoarding changes to "save minutes" costs the same minutes while destroying attribution.
2. **The machine is not scarce — a judgement is.** The aim is *one question per run*, not the fewest
   runs. A render showing three wrong things from one commit cannot be read.

**The rules.** The unit is a **change-set**: one row on the sheet (a primary and its variants) or one
shared token family. **One axis per batch** — geometry, colour or type, never two — so a failure is
attributable. **Always include the parent** of a variant, plus one known-good screen as a control, since
a run draws everything and a control that moved means the change was global. **Never batched**: a change
introducing a platform type (compile gate, ~2 min — a type error blocks all that follows), a question
about a number (`verify.py` and the sheet), or a token value change with no shape change. **Staleness is
a watermark**: the dated directory under `design-notes/renders/` is the last time anything was judged,
and because one run redraws everything, one batch clears it. **Copy still needs a run when its length
changes** — a string is type, and the sheet cannot see a wrap.

**Status:** decided by assistant, recorded for the founder to overrule. No workflow triggered.

## 2026-12-08 — The create-plan sheet: six sections, three gates, a commitment, and charge

**Decision, all founder, described across three messages on 8 Dec.** Transcribed verbatim in `BRIEFS.md` B1
and compiled there field by field; this entry records only what changes in the canon.

**The box has six sections**, top to bottom: **color, gate, time, charge, description, title**. The founder's
list named five and then added description and title below it; asked which, they took six with **description
above title**, which is the order the sheet already drew. An empty section is **its label and a faint dash** —
not a hint sentence, and no copy is spent on saying what could be there.

**The gate section holds up to three gates**, each `camera`, `comment` or `score`. `camera` attaches the photo
gate D-52 already decided (the photo cannot fail, and it is kept in history). `comment` and `score` are
**ordinary text fields the person fills in** before submitting — so a planet may demand words, and may demand
three things at once. Entering one gate reveals another empty field, to a maximum of three.

**The time section is a card with a toggle at the top, `one time` / `repeat`.**
- `one time`: a **due date toggle**, and when on, a line of **two buttons** — a date opening a **month view
  defaulting to today and offering the future**, and a time **defaulting to 11:59 pm**.
- `repeat`: **`Streak`** with a toggle (**on by default**), then **Goal** (*n* × days|weeks|month|year), then
  **`Punishment:`** with **all lost / day(s) missed lost / custom**. With Streak on, all three are
  **preselected and locked**: **7 days/week**, **All lost**.

**Charge is 1–10**, chosen on a slider, describing importance/difficulty, and it multiplies the payout.

### The change this makes to the economy

The founder added, and it supersedes a standing rule: **a dub can pay more than once per day** when the goal
is more than once per day, and **once the goal is met the person can still throw and record dubs at that planet
— they simply stop receiving major points from the charge multiplier.** So:

- payment is **per completion, up to the goal** — `1 × multiplier × charge` each time;
- past the goal, a throw still exists, still logs, still shows — it pays no multiplier points;
- **nothing ever refuses a throw** (INV-012), which the goal rule now extends from the schedule to the payout.

`PLAN.md` §2b/§2c and `INV-016` carry the rule; **INV-001 ("pays at most once per day")** is waived to it.
That is a real economy change and the founder made it deliberately, to make the goal meaningful.

**Drawn the same day** (`scripts/paper.py`): the six sections with label-and-dash, and five panels standing to
the right of S5 in the same row — `S5c` gate menu, `S5d` one-time off, `S5e` one-time on with the button pair,
`S5f` repeat with Streak on and locked at 7 days + All lost, `S5g` the charge slider. Eight founder strings
entered into `COPY.md` (C-074…C-089), one flagged rather than assumed (C-090, the due-date toggle's label).

**Still open, in `QUESTIONS.md`:** removing a gate (Q-45), the due-date label (Q-46), the goal's range per unit
and the reading of "7 days/week" (Q-47), what `custom` punishment may be (Q-48), and what the gate section shows
once a comment gate exists (Q-49). **The submenus for the month view, the time picker and `repeat` with Streak
off are described but not yet drawn** — they are the next four panels.

**Status:** decided by founder; compiled by assistant. Sheet regenerated, no Swift written, nothing rendered.

---

## 2026-12-08 — The founder decides every design value; the assistant compiles

**Decision, founder.** *"Loop me in for EVERY decision… plan this build and design process around my
perfectionism and need for 100% choice and control around everything related to design."*

This is a rule about **where a value comes from**, not about who does the work. It sharpens D-109: instrument
values are the assistant's *only inside a decision the founder has made*, and a decision the founder has not made
has no instrument value at all.

### The rule

1. **The founder supplies every design value** — a position, a size, a weight, a colour, a word, a state, a
   motion, an ordering. Not one of those is chosen by the assistant, not even provisionally, not even "for now".
2. **The assistant compiles, and stops where a value would be needed.** A brief (`BRIEFS.md`) transcribes the
   words, restates them as fields, and ends in **open items** — never in a proposed number.
3. **A question is the deliverable, not a placeholder.** If a drawing needs a value nobody gave, the drawing
   either omits it or marks it — the way the sheet now draws a faint dash for an unset section rather than an
   invented default.
4. **What the assistant still decides** (unchanged, and not design): the method, the gates, the file layout, the
   generators, the research, the batching, and the implementation of a chosen value.
5. **The founder's veto is unconditional** on anything the assistant writes, including this file.

### Why it is a rule and not a courtesy

The founder's stated need is total control, and it is not a preference to be managed — it is the constraint the
process is built around. Two failures already exist in the record for its absence: D-150 (a sheet silently
redesigned) and the assistant's three invented camera-alert sentences, all rejected, replaced by the founder's
own line in ten words. The second is instructive: the failure was not bad writing, it was **writing at all**.

**Recorded in `AGENTS.md`** §2c-bis, where a session will read it before proposing anything.

**Status:** decided by founder. `BRIEFS.md` created as the instrument, `AGENTS.md` amended, nothing else changed.
---

## 2026-12-10 — The design surface becomes a node canvas

**Decision, founder.** *"our development approach/environment is going to get designed next. we are going to
changed from our rows and collumns approach to a blender-nodes style sheet where elements can be connected to
each other. details and labels and titles etc use similar sizes of text; screens remain intact but on the top
left corner have a transparent circle connected to the line(s) which will connect all of the various screens."*

Four answers settled the shape of it in the same exchange: a line is **a transition and carries the gesture that
makes it** (not containment, not bare order); the canvas runs **strictly left to right**, one column per step, so
a screen's column is the step it belongs to; **only the canvas chrome flattens to one type size** — the screens
inside the nodes are untouched; and the canvas is **a view over the same manifest**, not a replacement for it.

### The rule

1. **One manifest, two views.** The rows and the canvas draw the *same* `<figure>` per beat, from `COPY.md`,
   `design/layout.json` and `design/tokens.json`. The canvas decides only **where a figure sits** and **which
   links join them**, so the two views cannot disagree about what a screen contains. `V` switches between them.
2. **A screen keeps its 1:1 drawing.** 402 × 874, unchanged, with one 14 pt transparent socket on its exact
   top-left corner as both ends of any link. A screen is a source and a target; direction is read from the flow,
   never from a glyph.
3. **A link is a transition, and its label is the gesture** — `continue`, `swipe up · hold`, `second swipe`,
   `tap a planet`. Every link names the document its trigger came from, in `design/graph.json`.
4. **No trigger, no label.** Where no document names the action, the link is drawn **dashed with a dash for a
   label** — the sheet's own convention for an unset value — so the canvas states where `FLOWS.md` §4 is empty
   instead of filling it in. A screen with no link at all is the same finding, stated more bluntly.
5. **Placement is the assistant's; content is not.** A node's column and its position in that column are the
   environment, which `D-250` item 4 leaves to the assistant. Everything a screen *says* remains the founder's.
6. **The chrome is one type size.** The id, the beat's name and its notes are all 12.5 pt, separated by weight
   and ink only. The screens' own typography is not reopened by this entry.
7. **A column may wrap into lanes.** Fourteen panels in one step would be a wall 15,000 pt tall, so a column
   deeper than six nodes fills down a lane and then starts another, inside one frame with the step number on it.

### Why

Two reasons, and the second is the one that mattered. The **method** reason is that the flow this project has
never written down is the one thing only the founder can close, and the rows had nowhere to put it: an edge is a
fact you cannot express by stacking. The **evidence** reason is what the canvas showed the moment it drew: **15
of 31 screens have no narrated way in or out** — the whole plan sheet (`S5b`…`S5n`), the card's second variant,
the alternative arc, and both hand-offs at the end of onboarding. That number was not visible before, and it is
the honest state of the design phase.

### Alternatives rejected

- **Replace the rows wholesale.** Deletes a 143 KB generator's arrangement and every `SESSIONS.md` note that
  refers to it by position, for no gain: the two views read the same manifest, so keeping both costs one CSS
  class and a key.
- **Clusters per family, connected** (onboarding, the form, the app) — the founder chose strict left-to-right.
- **A free canvas** — same.
- **Containment links** (variant → parent), which is what the rows already express by putting sub-beats to the
  right. Rejected: the canvas is for transitions, and containment would have made it a nicer drawing of the old
  arrangement rather than a different instrument.

### Also recorded

- `Sxx` now has two meanings in this repo — a **workplan session** (`WORKPLAN.md`, and the `Session` column of
  `QUESTIONS.md`) and a **screen** (the sheet, `SESSIONS.md`, `BRIEFS.md`). The canvas's columns are called
  **steps**, 1…10, and never `S`-anything, so a third sense is not introduced. The collision itself is left
  alone here: renaming either family touches four documents and belongs in its own entry.
- The generator gained `design/graph.json` (columns, nodes, edges, and a `unlinked` block that says in words why
  each unlinked screen is unlinked) and `scripts/graphview.py`. `paper.py` still draws every figure; it now also
  emits the canvas around them.

**Status:** decided by founder; environment built by assistant. No design value changed, nothing re-rendered,
the eighteen drawings of `D-249` carried across unaltered.

---

## 2026-12-10 — The canvas reads downwards, like the lines of a book

**Decision, founder.** *"it needs to be arranged vertically like lines in a book where each screen is a line
and every line is only as long as the screen is complex/how many variants it has so screen1 needs to be below
screen0 etc. if the horizontal progression needs to split because of different options etc, the next row/line
will just start even lower down, give it all enough space it needs."*

D-251 built the canvas left to right, one column per step. The **axis** was wrong, not the instrument: the steps
run down the page, and a step's **line** runs across. This entry supersedes the placement in D-251 items 1 and 6
only — the sockets, the links, the manifest, the type rule and the `unlinked` audit all stand.

### The rule

1. **A step is a line, read downwards.** `S0` is the first line, `S1` the second, `S2` the third, and so on: the
   sequence is the y axis, in the order the founder numbered it.
2. **A line is only as wide as the step has screens** — one screen for a step with no variants, three for the
   arc, fourteen for the plan sheet. Width is the count, so the drawing says how complex a step is before
   anything is read, and the frames are ragged rather than a grid.
3. **A long line wraps down.** Past **five screens** the rest of the step starts the next line, lower on the
   page, and the frame around the step covers every line it took — so a split step still reads as one step
   (`S5` takes `S5…S5f` on one line and `S5g…S5n` on two more).
4. **The canvas gets the space it needs.** 2,870 × 17,086 pt for 31 screens at 1:1, with `gapX` 130, `gapY` 90
   between lines and `stepGap` 130 between steps. Nothing is scaled down to fit; the opening view is fitted
   across the viewport (`min(0.72, …)`), because a book opens at a readable width rather than at a fixed
   number that is wrong on every other monitor.
5. **The steps are renumbered to the canonical order**: `1` wordmark · `2` premise · `3` star · `4` the first
   dub · `5` what a plan is · `6` the plan sheet · `7` the plan becomes a planet · `8` the arc and the hand ·
   `9` the letting go · `10` the app itself · **`11` the planet card** · **`12` the main screen and the
   concept**. The card needs planets to click, so it follows the app rather than sharing its line.

### Why

Because the flow *is* chronological, and a horizontal strip made a 31-screen story read as a wall. Turning the
axis costs nothing — the placement is the only thing that changed, and it changes in `graph.json` alone — and it
buys the founder's own test of the drawing: **a step's line length is its complexity**, visible at a glance,
which is a property the columns never had.

### Also

- The in-line and fine-print link labels were made readable earlier the same day: an in-line link now draws a
  vertical bounding-box silhouette behind its label, because a link that steps back to the left passed
  straight through its own words (`impact`, `resume the loop`).
- `subGap` was removed from `graph.json` with the lanes it spaced. A view is still pinnable in the URL
  (`?z=&x=&y=`), and still switches to the rows with `V` or `?view=rows`.

**Status:** decided by founder; layout rebuilt by assistant. No screen, link or string changed.

---

## 2026-12-10 — A step's hand-off comes from its first screen, and a variant branches off it

**Decision, founder.** *"if a screen has multiple variants it shouldnt be the last screen that is connected to
the next row; it should just be connected by the first screen and then the variants are connected to the first
screen in their row but dont necessarily connect to any other rows etc."*

D-252 gave each step a line; it left the hand-off between lines attached to whichever screen was drawn last, so
`S3c` carried the step to `S4` and `S7c` carried it to `S8`. That made a variant look like the end of a step. It
is not: a variant is a **detail of the same moment**, and the moment is the step's first screen.

### The rule

1. **A step leaves the page from its first screen, and from nowhere else.** `S3 → S4`, `S7 → S8`,
   `S11 → S10`, `S9 → S11`. The first screen of a line is the step's **anchor**, and the anchor is what the
   next step's socket receives.
2. **A variant branches off the anchor, and connects to no other step.** It is drawn as a **thinner, greyer,
   arrowed** line leaving the anchor along a horizontal just above the two screens' shared top edge, so a
   variant being present never changes where the next line comes from.
3. **A variant is never a source for another step** — and, by the same rule, never a source for another variant.
   With `S3b` sitting between `S3` and `S3c`, `S3c` was branching off a variant; that link now comes from the
   anchor too (`S3 → S3c`), and the reading is that the sun-throw is a choice at the same moment rather than a
   third thing that follows a second thing.
4. **A step's line may have one anchor and one or more branches**, so the row's shape says which screen is the
   moment and which are the variations on it — without reading a single caption.

### What this changed

`S3 → S4` now leaves `S3`, not `S3c`; `S7 → S8` leaves `S7`, not `S7c`. Six branches are drawn:
`S3 → S3b`, `S3 → S3c`, `S7 → S7b`, `S7 → S7c`, `S11 → S11b`, `S10 → S10b`. `S7b` and `S11b` stop being
unlinked screens — their gap was never "nobody knows how to get here", it was "nobody has said how to get
here", and a variant is reached by being a variant.

**Status:** decided by founder; the canvas's routing rebuilt by assistant. No screen, string or edge label
changed.

---

## 2026-12-10 — The canvas scrolls like a page, and zoom gets its own control

**Decision, founder.** *"make it so scroll scrolls normally (and left and right and horizontally etc if possible
too (to accomodate trackpad?) anyways find a different efficient means to scroll in/out control +- would be
preferred but something else would be fine too."* Then, on the gesture: *"pinching/zooming on the trackpad would
also work idk how that translates to mouse/keyboard etc just be smart."*

### The rule

1. **The scroll position pans; the scale does not.** The canvas is a natively scrollable element and the world's
   box is set to the world **at this zoom**, so every scroll input the platform has — a wheel, a trackpad's two
   axes, shift+wheel, the keyboard's scroll keys, a fling, the scrollbars — pans it, on both axes, with no code.
2. **Zoom is `transform: scale()` and nothing else.** It is not a pan and it never moves the scroll position;
   what changes is only how big the world is and where the box ends.
3. **Zoom has a control of its own**: `−` `100%` `+` at the bottom right, the percentage doubling as
   *reset to one-to-one*. `+`/`−` on the keyboard do a 1.25 step, `F` fits, `1` is one-to-one, `0` returns to
   the opening view.
4. **Pinch and ctrl+wheel zoom.** A trackpad pinch arrives as a wheel event with `ctrlKey` set, which is exactly
   the case taken; a mouse's ctrl+wheel sends the same thing, so one handler serves both and both hold the point
   under the cursor still. Every other wheel scrolls.
5. **The opening view is unchanged** — the whole canvas fitted across the window, from the top.

### The fault this was hiding

The first version scrolled the container **and** translated the world by the scroll offset, which is a loop:
the translate moved the world out of its own scroll range, the range collapsed towards the viewport, the scroll
clamped back to zero, and the next scroll event read zero and translated nothing. Measured, not reasoned: at 50%
`scrollTop` could be set to 7,622 and read back as `0` on the next event, and clicking `+` collapsed the
translation to `translate(0px)`. The fix is to stop moving twice.

The same measurement pass confirms the contract, which is why it is written down: a plain wheel is **not**
cancelled (`defaultPrevented: false`), a ctrl+wheel **is** (`true`, 50% → 91%), the last pixel of the page is
reachable (`scrollTop` 14,671 of a 14,671 maximum), the horizontal axis works at every zoom, and the transform is
`scale()` with no translation.

**Status:** decided by founder; rebuilt and measured by assistant. Nothing on the canvas itself changed.

---

## 2026-12-10 — A variant that follows a variant chains from it; only a choice branches

**Decision, founder.** *"if a screen variant appears after another variant but isnt in a situation where there
was more than one option to take etc, that screen's connection should be going to the previous variant that
preceded it not the original screen variant (because then realistically that would mean that theres a way to
get to the third screen while skipping the second. for instance on screen s3, s3c should not be connected to s3
but instead s3b."*

D-253 said a variant branches off its step's anchor and off nothing else. That was too wide: it made `S3c`
reachable from `S3` directly, which claims a route that skips `S3b` — a route that does not exist. This entry
supersedes D-253 item 3 only.

### The rule

1. **Two variants are two different things, and the drawing tells them apart.**
   - **A choice** — several alternatives at the same moment, any one of which may be taken — branches off the
     step's anchor, and the alternatives do not connect to each other. `S7 → S7b` (a wider arc) and
     `S7 → S7c` (the throw landing) are choices at one moment; neither is a step on the way to the other.
   - **A sequence** — the next state, which only exists because the previous one happened — **chains from the
     variant that precedes it**. `S3 → S3b → S3c`: the dub has to exist before it can be thrown, so `S3c`
     hangs off `S3b`, not off `S3`.
2. **The test is whether the earlier state must be passed through.** If a line drawn from the anchor would
   imply a route that skips a state, the line is wrong and belongs on the state before it.
3. **A step's hand-off still leaves from its first screen** (D-253 item 1): chaining is how a step's *own*
   states join up, and it never moves the exit.

**Status:** decided by founder; `design/graph.json` corrected. `S3b → S3c` replaces `S3 → S3c`; no other edge
changed.

---

## 2026-12-10 — A row is labelled with its screen, not with a count

**Decision, founder.** *"we need to label the rows also according to the screen numbers so the row containing
screen s3 should be labelled s3 etc."*

A step's frame carried a step number, 1…12 — a second numbering of the same thing, and one nobody reads. The
frame now carries **the id of the step's first screen**: the row holding `S3` says `S3`, the row holding `S11`
says `S11`, and the plan sheet's three lines are all under `S5`. The frame's note stays beside it.

The reason is that the screen id is what every other document in the repo already uses — `SESSIONS.md`,
`BRIEFS.md`, `QUESTIONS.md`, `design/graph.json` — so a label that repeats it makes the canvas and the register
speak the same language, and one that counts instead introduces a translation nobody needs.

**Status:** decided by founder; `scripts/graphview.py` changed. The id is printed in the ink a name deserves,
where the number was nearly invisible.

---

## 2026-12-10 — A pinch holds the point under the cursor, and only that point

**Correction, from the founder.** *"now pinching zooms in and out but for some reason it also scrolls which needs to be
fixed."*

D-254 item 4 claimed a pinch held the point under the cursor still. It did not. `zoomTo` passed the cursor's world
point to `anchorTo`, and `anchorTo` **centres** what it is given — correct for a button, where the middle of the
window is the right thing to hold, and wrong for a pinch, where the content was being dragged from the cursor
toward the centre of the window on every event. That reads as the canvas scrolling while it zooms, and it was the
whole of the reported fault.

The two operations are now separate functions with separate names, because they are not the same operation:

- **`centreOn(wx, wy)`** puts a world point in the middle of the view — `fit`, `reset`, and the `−`/`+` buttons.
- **`zoomTo(z, wx, wy, vx, vy)`** puts a world point back at the viewport offset it already had, so the drawing
  grows around the cursor and the picture does not move. `vx`/`vy` default to the centre, which is what makes the
  buttons keep working without a second code path.

A second, smaller fault was fixed with it: a pinch with the cursor over the info box or the zoom control fell
through to the **browser's own page zoom**, because those two panels are fixed siblings of the canvas rather than
children of it and never reached the canvas's handler. A document-level listener now takes ctrl+wheel for the whole
page while the canvas is the active view, and leaves a plain wheel alone.

**Measured after the fix:** six consecutive pinch steps with the cursor at (150, 700), reading the exact scale from
the transform rather than the rounded percentage — the world point under the cursor moved by at most **0.015 pt**,
which is rounding. Pinch over the legend is taken; a plain wheel over the legend is not; pinch on the canvas is
taken; a plain wheel on the canvas is not.

**Status:** defect confirmed by measurement and fixed; nothing else on the canvas changed.

---

## 2026-12-10 — Every corner is a socket, and a link picks the pair that fits

**Decision, founder.** *"make the transparent circles on the top left of the screens on every corner of each screen
and then make the lines connecting the screens connect to whatever nearest corners make sense for instance on s3b
it should be top right and s3c it should be top left."*

One socket on the top-left corner could only describe a flow that always leaves the same way. A screen has four
corners and a link has a direction, so the corner is something to **choose**, not something to fix.

### The rule

1. **Four sockets, one per corner**, on every screen, always — 13 pt rings, transparent, joined to the screen's
   own corners by grid placement rather than by arithmetic that can drift.
2. **The corner pair is scored, not guessed.** All sixteen pairs are candidates, and each is scored on: how many
   of the link's samples land inside **another screen** (a hundredfold penalty — a line through a screen is not a
   short line, it is a wrong one), then the distance travelled, then a preference for the corner the link *ought*
   to use: **down** `bl → tl`, **across** `tr → tl`, **back up** `tl → bl`. A clean pair always beats a tidy one,
   and a tidy one beats nothing.
3. **A blocked link bows rather than sits behind a screen.** If no pair is clean, the same pair is retried with its
   control points pushed sideways — `S5`'s hand-off to `S6` needs this, because `S5`'s own fourteen panels stand
   between it and `S6`. The bow is drawn from the gutter, which is 56 pt of frame, so the link clears the block
   without leaving the step it belongs to.
4. **A variant is no longer drawn as if its action were unknown.** The branch style keeps its thinner, greyer,
   arrowed line but loses the dashes: dashes mean *no document names this action*, and `S3b → S3c` has a name.

### Verified

Every one of the seventeen links was sampled at 120 points and tested against every screen: **0 links pass
through a screen.** The spine reads `bl → tl` for all eleven hand-offs, `S11 → S10` reads `tl → bl` because it goes
back up the page, and all six variants read `tr → tl` — including the founder's own example, `S3b.tr → S3c.tl`.

**Status:** decided by founder; routing rebuilt by assistant. No screen, word or step changed.

---

## 2026-12-10 — Every link curves, by an amount proportional to its own length

**Decision, founder.** *"maintain the curvature style you had on the lines tho, every line should be curved the
proper amount for its respective distance."*

Choosing corners (D-258) had a side effect nobody asked for: when two corners lined up — which is most of them,
since a row is horizontal and the spine is vertical — the curve collapsed to a **straight line**, and a column of
`bl → tl` hand-offs read as a rule down the page rather than as a route. The old sheet had every link arcing.

### The rule

1. **The bow is proportional to the distance covered.** `bow = distance × 0.3`, floored at 14 so the shortest hop
   is still visibly a hop, and capped at 70 so a long link does not swing out of its own step. Short variant hops
   therefore curve a little and the hand-offs curve more — 29 pt of rise across a 130 pt gap, 52 pt across the
   350 pt one.
2. **The bow is perpendicular to the travel and always the same way**: **up** for a link going across,
   **left** for one going down, which keeps every cable on one side of its route and puts the label on the
   outside of the arc.
3. **The control points sit at 40 % and 60 % of the span**, so a link leaves its corner travelling in the
   direction it is going instead of doubling back, and the curve is symmetric.
4. **A blocked link shifts its bow rather than losing it.** The fallback is the same curve pushed 55 pt the other
   way, so it stays curved in every case.

### Verified

All seventeen links sampled at 140 points: **none passes through a screen**, and **none is effectively straight**
— the smallest bow is 29.2 pt, and the flat-line check (deviation from the straight chord) returns no link under
3 pt.

**Status:** decided by founder; `_curve` in `scripts/graphview.py` rebuilt. No screen, corner choice or label
changed.

---

## 2026-12-10 — A socket is drawn only where a line lands, and the screen's edge is 3 pt

**Decision, founder.** *"only show/have the transparent circles on the corners appear on the corner(s) that have
lines; circles that arent connected to anything shouldnt be visible. also the very thin light grey outline on the
edge of the screens should be 2pts wider/more thick (in the outwards direction, as to not mess up the screen
content/grid etc)."*

### The rule

1. **Four corners are candidates; only the used ones are drawn.** D-258 put a ring on all four corners of every
   screen so the drawing could show what it was *able* to connect. That is a promise the drawing cannot keep: a
   ring with nothing on it says a line could arrive there and does not say why none has. The sockets are now
   computed from the edges — a corner carries a ring only because some link chose it.
2. **An unconnected screen therefore has no rings at all.** The thirteen panels of the plan sheet
   (`S5b`…`S5n`) show none, which is the canvas saying the same thing as its legend, in the drawing rather than
   in a sentence: nothing reaches them.
3. **The screen's own edge goes from 1 pt to 3 pt, drawn outward.** It is a `box-shadow` spread, not a border, so
   it grows outward from the screen's box and costs no layout — no cell moves, no baseline shifts, and the
   content inside is untouched.

### What the drawing now shows

Thirty-two rings against thirty-one screens, because the corners that carry one are the ones with a route:
`S3` has three — `tl` from `S2`, `tr` to `S3b`, `bl` to `S4` — while `S3c` has exactly one, at its top-left,
which is the whole of its participation in the flow. No screen uses a bottom-right corner at all, which is what
the geometry implies: the page is read down and across, never back to the right.

**Status:** decided by founder; sockets and the screen edge changed in `scripts/graphview.py` and
`scripts/paper.py`. The 3 pt edge applies to the row drawing too, since the screens are the same screens.

---

## 2026-12-10 — The bow softens: 0.18 of the span, capped at 48

**Decision, founder.** *"also the curvature of the curved lines is too strong now."*

D-259 made the bow `distance × 0.3`, floored at 14 and capped at 70. With corners (D-258) the spans it multiplies
shrank — a variant hop is 130 pt between adjacent corners, not the 532 pt it used to be across whole screens — so
the same factor produced a much tighter arch over a much shorter gap, and the arc read as a hoop rather than as a
route.

### The rule

The factor is **0.18**, the floor **10** and the cap **48**. Measured on the drawn links: a 130 pt variant hop now
rises **17.5 pt** instead of 29, and a 350 pt hand-off rises **36 pt** instead of 52. The properties D-259 set are
unchanged — the bow is still proportional to the distance, still perpendicular to the travel, still up for a link
going across and left for one going down, and still shifted rather than flattened when a screen blocks it.

**Why the number moved and the shape did not:** the curvature is a curve of the *distance*, so changing the layout
that produces the distances changes the arcs without anyone touching the factor. That is what happened between
D-253 and D-258, and it is why the factor is now written down with the spans it was judged against.

**Status:** decided by founder; one constant changed in `_curve`. Verified at 140 samples per link: no link crosses a
screen, and every link still curves — the smallest rise is 17.5 pt.

---

## 2026-12-10 — A corner ring sits on its corner, and the canvas's words get a size

**Decision, founder.** *"some of the circles and lines arent actually connecting in the middle properly for instance
the circles at the bottom left of screens into the line coming up from the screen below them doesnt connect fix all
of these potential cases across it all. the words labelling the action/curved lines, the screen labels, etc need to
be larger font size."*

### The fault

The rings were positioned with `justify-self`/`align-self` **and** a `translate(-50%,-50%)`. Those two do not
compose: `align-self:end` already puts the box's *edge* on the corner, so translating it back by half its own
height moved its centre a further half **above** the corner. Top-left looked right because `start`+`start` leaves
the box's own corner on the corner, which the translate then centres correctly; every other corner was displaced
by half a ring — `bl` sat 13 pt high, `tr` 13 pt left, `br` both. That is exactly the reported symptom: a line
ending precisely on the bottom-left corner arriving at a ring that had floated above it.

### The rule

1. **A ring is centred by a negative margin of half its border box, one rule per corner**, so its centre is the
   corner it names in both axes. `box-sizing:border-box` is declared too: without it `width:13px` excludes the 1 pt
   border, the box is 15 pt, and half of it is 7.5 — which leaves a √2 px offset that is invisible at 40% zoom and
   wrong at 100%.
2. **The canvas's words are one size larger**: a link's gesture label 11 → **14**, a step's screen id and its note
   13 → **16**, a screen's caption 12.5 → **15**, the legend 12.5 → **14**.
3. **The room under a screen is measured, not guessed.** `captionHeight` went 130 → **250**, because the tallest
   caption in the drawing is 247.5 world pt (`S7c`) and the old allowance would have let a line's screens touch the
   captions above them.

### Verified

In a real browser, at 100 %: every one of the **32 rings sits 0.00 px from the corner it names**, and **all 34 link
endpoints land 0.00 px from a ring centre** — no unmatched endpoint. Regenerated after the caption change: no link
crosses a screen, and every endpoint is still exactly on a corner.

**Status:** fault confirmed and fixed; type and spacing changed. No screen, word, corner choice or route changed.

---

## 2026-12-10 — A row runs consecutively, frames are outlines, and the words go up again

**Decision, founder.** *"including the continue, swipe up hold, etc pieces of text. and the text you just adjusted
should still be a bit bigger. also you can get rid of the background color of the frames around each screen section
nd just have it be a grey outline similar to the outline of each screen (and be transparent when there are any words
covering it) also screen s7 and all screens should all be using the visual format and format of consequtive screens
not all stemming from the main screen but from the one in front of them."*

### The rules

1. **A row is consecutive screens.** Every screen in a line joins the one in front of it, not the line's first
   screen: `S3 → S3b → S3c`, `S7 → S7b → S7c`, `S10 → S10b`, `S11 → S11b`. This supersedes the choice/sequence
   distinction of D-255 — where a variant was a *choice* it branched from the anchor — in favour of one shape for
   every row, which is also the shape that never claims a route skipping a state.
2. **A step still leaves the page from its first screen** (D-253 item 1). Chaining is how a line's own screens join
   up; it does not move the exit.
3. **A frame is an outline, not a box.** `background` removed; a 1 pt border in the same ink as a screen's own edge
   (`#FFFFFF3D`). The id and the note keep a page-coloured chip, so the outline is **broken wherever a word crosses
   it** — the label reads as painted over the edge rather than sitting in a tab.
4. **Every word the canvas owns is one step larger again**: a link's gesture label (including `continue`,
   `swipe up · hold`) 14 → **17**, a step's id and note 16 → **19**, a screen's caption 15 → **18**, the legend
   14 → **16**.
5. **The room under a screen is measured, not guessed.** The allowance went 250 → **395**, because at 18 pt the
   tallest caption is 378 world pt (`S7c`) — measured in the browser, not estimated.

### Verified after the change

33 rings (one more than before, because `S7c` now joins `S7b` and `S7b` needs an exit of its own), every ring
**within 0.02 px** of the corner it names, **0** endpoints off a ring, and no link crossing a screen. The caption
allowance fits the tallest caption with 17 pt to spare.

**Status:** decided by founder; frames, type, spacing and the `S7c → S7b` edge changed. No screen, word, corner
choice or route changed otherwise.

---

## 2026-12-10 — Screens are numbered by frame and lettered by route

**Decision, founder, in two parts.** *"we are going to get rid of the 'S' before the screen names and just have the
label 'Screen '. so it will just be 'Screen 3' and then variants will be 'Screen 3a' etc rather than 'S3a'."* Then,
sharpened: *"screen numbers are only to describe/identify the major sections of screens (ie the ones that get all put
in the same frame together). the letters next to each button will then also be the label (like '5b' or whatever) of
the corresponding/subsequent screen. the first screen in every frame will have the 'A' letter next to it to show that
it is a screen in itself. then all the lettering to label the buttons will start with b, then go down the alphabet…
if a screen is accessible from two different buttons within the app, those corresponding buttons will just be
labelled with the number and letter of the screen they go to."*

### The rule

1. **A number is a frame, not a screen.** A frame is a major section of screens — everything drawn inside one box —
   and it carries only its number: `5`.
2. **A screen is the frame's number plus a letter**: `Screen 5A`. The first screen in a frame is always `A`, and
   that `A` is the screen's own label, not a button's.
3. **A button that opens a menu or a screen carries a red bold uppercase letter**, and the screen it opens carries
   the same letter as its own. Letters run down the alphabet inside the frame, and a screen opened twice from
   different places is labelled the same both times — the button quotes the destination, so a route can be read
   from either end.
4. **Only navigational controls are lettered.** The colour swatches, `Title` and `Description` carry none: choosing a
   colour does not change the screen, and a text field is not a screen.
5. **The red is one token, `color.route` `#E5484D`** (added to `design/tokens.json` and `tokens.md`), so a red mark
   on this canvas never means *warning* or *destructive* anywhere else.

### What changed in the canvas

Every id is now `NA`-form: `S3`→`3A`, `S3b`→`3B`, `S5`→`5A`, `S11b`→`11B`. A frame's label is its number alone
(`5`), and each screen's caption reads `Screen 5A`. The letters are **provisional and positional** for now — they
follow the old drawing order — because assigning them by *route* is a change to the order the screens are reached,
which is the founder's to give and is the next session's work on frame 5.

### Also, from the same instruction

- **The canvas's words are now the screens' own size**: captions, step ids, step notes and link labels all 22 pt,
  matching `type.size.statement` inside the screens. The legend stays smaller because it is chrome, not a label.
- **Each line pays only for its own captions.** The pitch was one allowance sized for the longest note in the
  drawing, which left ~350 pt of nothing under a one-line caption; a line's height is now its own tallest caption
  plus the gap, so a frame hugs its content.

**Status:** decided by founder; ids, framing, type and pitch changed. `D-1…D-263` and `SESSIONS.md` keep the old
`Snn` ids — they are history and are not rewritten.

---

## 2026-12-10 — The capsule gets drawn, and every frame keeps an inch for comment

**Decision, founder.** *"put the continue buttons on… also add a inch-high space at the bottom of each frame (going across
the whole frame not limited/separated to the screens) where i will be able to add lots of commentary about whats going on
in the frame."*

### The capsule

`continue` had **never been drawn**. Four beats declared `("button", "continueButton", "C-005")`, the `.cap` style
existed, and `buttons = []` was created and joined into every figure — but no `elif kind == "button"` branch was ever
written, so the item fell through the chain in silence. Screens 1A, 2A, 3C and 7C were missing the only control they
have, and the red route letters had nothing to attach to.

The branch now draws it at life size from `chrome.button.height` (44), outline only (D-136), its right edge on the
`x = 9` line from `design/layout.json`, and its label's baseline on the grid — the capsule centred on the text's
optical middle, half a cap height above that baseline, which is the rule the counter's badge already follows (D-143).

### The band

**72 pt of empty frame at the foot of every frame, spanning its full width**, kept for the founder's commentary. It is
inside the outline and holds nothing: a place to write, not a thing to draw. A frame's height is now its content plus
108 (`74` above for the label, `34` below) **plus the band**, so the reserved room is the same on every frame however
many screens it holds, and it reads across the whole frame rather than under each screen separately.

**Status:** decided by founder; both drawn. `commentBand` is a `design/graph.json` value (72) so the depth is one number.

---

## 2026-12-10 — The invented names come off; a screen is called what it is

**Decision, founder.** *"get rid of your weird titles/labels like 'the premise' 'the star' etc that arent adding real
information just being weird across the whole thing."*

Three layers of naming had accumulated on the canvas, and none of them was the founder's: a **frame note** ("the
first dub", "what a plan is"), an **internal beat name** shown after the screen's id ("Screen 1A · premise"), and a
**38-line `ROLES` table** of one-line summaries feeding the row headers. All three were the assistant's paraphrase of
the screen sitting underneath it, which is the one thing a reader does not need and cannot verify.

### The rule

1. **A frame is labelled with its number and nothing else** — `5`, not `5 · the plan sheet, and every panel it opens`.
2. **A screen's caption is its name and its provenance**: `Screen 5A`, then the copy slot and manifest element each
   part of it comes from (`C-002 · left.line1`). Those are facts a reader can check against `COPY.md` and
   `design/layout.json`.
3. **The summaries are deleted, not hidden.** `ROLES` and the `note` fields are gone from the generator and from
   `design/graph.json`, so nothing can render them again, and one link's provenance stopped quoting a role line that
   no longer exists.
4. **The head of a row keeps only the screen and its variant count** in the row drawing.

**Status:** decided by founder; three layers removed. Nothing about a screen's name, position or content changed.

---

## 2026-12-10 — The commentary band becomes a section you can see

**Decision, founder.** *"add that section attached/below each frame for me to add commentary in eventually as we work
on this. im just trying to get everything visually arranged correctly beforehand."*

D-265 reserved 72 pt at the foot of every frame and put it **inside** the frame's outline, where an empty band and an
empty frame look identical — the room existed but could not be seen, so the layout could not be judged.

### The rule

The reservation is now its own box, **attached under the frame**: same left and right edges, the frame's own 1 pt
ink, square where it meets the frame and rounded at its foot, no top edge of its own so the two read as one frame
with a footer. One horizontal rule separates them. It holds nothing — it is a place to write, and what goes in it is
the founder's to fill as the work goes on.

Its depth stays one number, `commentBand` in `design/graph.json` (72 pt), so the section is the same height on a
one-screen frame and on the fourteen-panel one, and changing it changes every frame at once.

**Status:** decided by founder; drawn. Nothing about a screen, a frame or a link changed.

---

## 2026-12-10 — The commentary section is taller, and a caption can no longer run into it

**Decision, founder.** *"make that element a little bit taller also on screen 3c the long subcaption is spilling into
the description/text commentary box, the text commentary box should start below any text like that."*

### The fault

The caption's height was estimated by counting its **total characters** and dividing by 36 to the line. But a caption
is not one paragraph: every note starts on a **forced line break**, so `7C` is 464 characters in seven pieces and
renders far taller than 464/36 lines. The estimate ran under the truth on the longest captions, the pitch was built
from the estimate, and the frame's commentary box was placed from the pitch — so a six-note caption ran straight into
it. Measured: `11A` overflowed by 75 pt, `7C` and `7A` and `7B` by 42, `11B` by 9.

### The rule

1. **Each piece wraps on its own**, and the height is the sum of the wrapped lines of the pieces — a structural
   count, not a character count.
2. **32 characters to the line and 11 pt of air**, chosen by measuring all 31 captions in a browser rather than by
   eye. The tightest caption (`11A`) now clears its own allowance by **44 pt**, which is enough that a different
   system font on another machine cannot wrap a note into the section below it.
3. **The commentary section is 100 pt deep** (from 72), so there is room for real prose rather than a line or two.

Because the frame's pitch is derived from the same function, the fix moves the frame's foot with the text: the section
cannot start above a caption, whatever the caption says.

**Status:** decided by founder; the estimate corrected and the band deepened. `commentBand` stays one value in
`design/graph.json`.

---

## 2026-12-10 — Frames are 92 pt apart, and the section is paid for

**Decision, founder.** *"a bit more space/margin between frames."*

`stepGap` was 130 and stayed 130 when the commentary section moved **outside** the frame in D-267, so the space a frame
reserves grew by 100 pt while the gap between frames did not: measured, a commentary box ended **12 pt** above the next
frame's top edge. `stepGap` is now **210**, which leaves **92 pt** of clear page between every section and the frame
below it, on all eleven gaps.

The lesson is D-261's, one layer along: a value that measures a *gap* has to be re-measured when the thing it separates
grows, and this one was two decisions behind.

**Status:** decided by founder; one number in `design/graph.json`.

---

## 2026-12-10 — A deeper arc, and the vertical label moves inside it

**Decision, founder.** *"make the arc line's curvature slightly more (while remaining an even curve with even radius no
oval) so that its label doesnt interesect/cross over with the frames of other screens etc."*

### The fault

A hand-off's label sat **outside** its arc — to the left of it — which put the label within a few points of the frame's
own border. A rotated 22 pt word is 26 pt across the page, so the label crossed the border of the very frame it
belonged to. Measured on the old geometry, the label's own extent straddled the frame's left edge.

### The rule

1. **The bow deepens a little**: `0.18` of the span → **`0.24`**, floor 12, cap 48 → **62**, giving a hand-off an apex of
   46.5 pt instead of 36.
2. **The curve stays an even arc.** One cubic with symmetric control points at 40 % and 60 % of the span and equal
   perpendicular offsets — a circle-like bow, never an oval, which is what asymmetric control points would make.
3. **A vertical label sits inside its arc, not outside it**: between the curve and the screen, where the only thing
   behind it is gutter. It is **29.5 pt** clear of the frame border on every hand-off, so its 26 pt width can no longer
   reach the edge, and 7 pt clear of its own curve.

Verified across all seventeen links and all eleven vertical labels: nothing crosses a screen, and no label comes nearer
than 29.5 pt to a frame border.

**Status:** decided by founder; `_curve` and the label offset changed. No link, screen or route changed.

---

## 2026-12-10 — The audit's blockers: four screens painting black, a sheet that was never filled, and 65 shared ids

**Decision, founder.** *"examine everything thoroughly and critically to ensure that what we have created is a robust
system… not that a rule is just applied to a specific screen… ready for many changes and should stay robust and visually
coherent."*

An independent read of the two generators found defects that were **already in the committed page**, not merely risks.
Each was confirmed against the generated HTML before it was touched.

### Fixed

1. **Four screens painted black.** The card branch rebound `base` — the page's own background colour — to a list of
   gridline numbers, so `10A`, `10B`, `11A` and `11B` emitted `fill="[274, 314, 354, 394]"` and fell back to SVG's
   initial black. The identical fault had been found and fixed on the sheet branch as `base_y`; it survived 1,000 lines
   later.
2. **The demonstrated sheet was never filled.** `filled = which == "S5b"` compared against the id from **before** the
   D-264 rename, so it could never be true: `5B` drew empty, with no red swatch, no `math`, no `study` — C-071 and
   C-072 were never drawn, and `6A`'s note described a colour that screen never chose. It compares on the id's letter
   now, and the branch validates its copy slot instead of discarding it.
3. **65 of 147 SVG ids were duplicated.** Every figure is emitted **twice** (rows and canvas) and the branches kept
   hand-written id spaces (`uid = "S6"`, `"blob"`, `"S7b"`), so `bornplanet-…` was defined six times and a gradient
   could be answered by another screen's — the exact fault D-207 records. Ids are now the screen plus the branch, and
   the canvas copy is suffixed at the embedding boundary. 0 duplicates, 0 unresolved references.
4. **A missing token is now a build error.** 103 call sites still pass a hard-coded fallback, and several copies are
   already stale (`arc.radius` 210 against the token's 450, `chrome.calendar.width` 336 against 352, `color.sheetPlan`
   `#E3AC83` against `#DBAD8B`). No fallback is reachable today, so `token()` raises instead of reverting the drawing
   to an abandoned value.
5. **The page depended on the machine's clock.** `date.today()` and `strftime('%b')` meant the sheet changed daily and
   its month name changed with the locale, while three other places hard-coded `Dec` and `8`. One `DEMO_DATE` feeds
   all of them; two runs are byte-identical, and no longer only within one day.
6. **Notes no longer attach to the wrong screen**: a sentence appended in `born` put "styled as the System's planets
   are" on `11A`, the one screen where the planet is not. `steps[].n` — read by nothing, counted from 1 where its index
   counted from 0 — is deleted.

### Recorded, not fixed, and why

`paper.py` is one 2,200-line `main()` with 23 per-kind branches and ~2,000 lines of shared mutable locals; the canvas
layer is clean by comparison (no screen ids in it, deterministic, config-driven). The remaining structural debts are
listed in `SESSIONS.md` with their cost, and the first of them — **two inventories** (`BEATS` and `graph.json`) with
no cross-check, so a new screen can silently vanish from the canvas — is the one to fix before the next screen is
added.

**Status:** decided by founder, audited and repaired by assistant. Nothing about a screen's design changed.

---

## 2026-12-10 — One inventory, one computed answer, and a build that stops when they disagree

**Decision, founder.** *"proceed and make sure everything is SIMPLE because we arent trying to code up a storm here we
are just trying to ensure visual consistency and ability when moving forward after this to only focus on the content of
the screens and not how they are logically/visually arranged and labeled."*

The audit's three structural risks, each answered with the smallest thing that makes a silent fault loud.

### The rule

1. **The page and the canvas are compared before anything is drawn.** `BEATS` and `graph.json` are two lists of the same
   screens; a screen added to one only used to vanish in silence from the other. `paper.py` now refuses to generate if
   they differ, naming what is missing and from where, and `scripts/check.sh` makes the same comparison so the fault is
   caught before a commit rather than at generation.
2. **The unreachable set is computed from the edges.** `graph.json`'s hand-kept `unlinked` list restated what `edges`
   already said, so adding an edge would have left the legend still claiming the screen was unreachable. The legend now
   counts screens no edge touches: 13, derived.
3. **A frame is an index on its screens.** The `steps` array existed to hold a note per frame and to count them; the
   notes are gone (D-266) and the count is now `sorted({n["step"] …})`. `graph.json` is `canvas`, `nodes`, `edges`.
4. **An unlisted section count stops the build** instead of falling into a default that moves a panel's box 60 pt
   (the `grid_line` table).

Nothing here is new machinery: two comparisons, one derived list, one raised `KeyError`, one array deleted.

**Status:** decided by founder; four small changes. What remains — `paper.py`'s single 2,200-line `main()` with 23
branches — is recorded in `SESSIONS.md` as debt with its cost, and is not worth paying until a screen actually needs a
kind that does not exist.

---

## 2026-12-10 — No frames: a row ends in its own commentary box

**Decision, founder.** *"remove the frames entirely and just put a box to type in to the right of every row, next to the
right of wherever that row's content ends."*

The frame was doing two jobs — naming a group and giving its commentary a place — and a third it was never asked for:
drawing a box around every group, which made a page of screens read as a page of boxes. It is gone, and the commentary
sits **at the end of the row it is about**.

### The rule

1. **Nothing is boxed but the screens and the commentary.** The `.rank` frame, its number label and the section at its
   foot are all deleted, along with `commentBand` and `stepGap`.
2. **Every row ends in one commentary box**, placed at that row's own right edge plus one gutter — so a one-screen row
   has its box at 702 pt and a five-screen row at 2,830, immediately after wherever that row's content stops.
3. **The box is as tall as the row it belongs to** (screen plus that row's own captions), so the note and its subject
   are the same object to the eye and there is nothing to measure.
4. **A group is read from the screen ids**, which is where it always was: `Screen 5A`…`Screen 5N` are one frame
   because they share a number, and no drawing is needed to say so.

`noteWidth` (560) is one value in `design/graph.json`, beside `gapX`, `gapY`, `margin` and `maxLine`.

**Status:** decided by founder; the frame layer deleted. Fourteen rows, fourteen boxes, nothing else changed.

---

## 2026-12-10 — The commentary box is a screen's width and a third of its height

**Decision, founder.** *"boxs to type in on the right side smaler both in height and width; same width as the screens but
1/3rd the hright."*

Anchored to the screen it sits beside rather than to numbers of its own: **width `402`** (the screen's) and **height
`874 / 3` `≈ 291`**. `noteWidth` is deleted from `design/graph.json` — the box now carries no value that could drift from
the canvas, so changing the canvas changes the boxes.

**Status:** decided by founder. The canvas config is `gapX`, `gapY`, `margin`, `maxLine`.

---

## 2026-12-10 — The boxes say `comments:`, and they start where a fourth screen would

**Decision, founder.** *"label it comments: on the inside top left of it where the text will start being written to just
clarify what the boxes are. make all of those comment boxes minimum the same position left as it is on 3a (positioned as
if it would be the 4th screen) on all the screens except where there are more than three screens in which case it will
move natually according to how previously described."*

### The rule

1. **Each box is labelled `comments:` inside its top-left**, where the writing begins, in the same 22 pt the screens'
   captions use and a muted ink, so it reads as a field's label rather than as content.
2. **A box starts no earlier than a fourth screen's slot** — `margin + 3 × (screen + gap)` = **1,766 pt**, which is
   where row 3A's box already sat. A row of one or two therefore does not tuck its notes against its content, and the
   boxes form a readable column down the page.
3. **A row of more than three lets its box move out** to the slot after its own content, as before: four screens puts it
   at 2,298 and five at 2,830. The rule is `max(3, screens)`.

**Status:** decided by founder. No other geometry changed; the canvas is 3,402 pt wide.

---

## 2026-12-10 — A commentary box fills the band from its own row to one right edge

**Decision, founder.** *"make it so in those screens where there is now either 1 or two screens' worth of gap between the
comment box and the first screen, adjust the width of the comment box so that the whole area, first box to the right of
the screen and second and third is horizontally filled."*

D-275 item 2 pushed every box out to a fourth screen's slot, which left a hole **between** a short row and its notes —
two screens' worth for a one-screen row, one for a two. This supersedes that item.

### The rule

1. **A box begins immediately after its own row's last screen**, one gutter away, so nothing sits between a row and its
   notes.
2. **Every box ends on one common right edge** — `margin + widest row × (screen + gap) + box width`, which is 3,232 pt
   here — so the band is filled rather than holed, and the boxes still read as one column down the page because their
   right edge agrees.
3. **The box's width is therefore the remainder**: 2,530 pt beside a one-screen row, 1,466 beside three, 934 beside
   four, 402 beside five. Wide rows are unchanged; short rows absorb the slots beside them.
4. `maxLine` decides the right edge, so adding a wider row moves every box's right edge together rather than breaking
   the column.

**Status:** decided by founder; supersedes D-275 item 2. The `comments:` label and the height rule stand.

---

## 2026-12-10 — The box grows leftwards only

**Decision, founder.** *"you extended them further right than they already were which i didnt want. just those screens
that had space between their comment box and the screens. keep the other logic."*

D-276 gave every box one common right edge at the widest row's end, which pulled the three-screen and narrower rows
**rightwards** past where they had been. That was not asked for.

### The rule

A box's **right edge never moves**. It is where it has always been: the fourth screen's slot for a row of three or
fewer, and the row's own next slot for a wider one. Only the empty space **between** a short row and its notes is taken
up, so the box grows leftwards to meet its row:

| screens in the row | left | width | right |
|---|---|---|---|
| 1 | 702 | 1,466 | 2,168 |
| 2 | 1,234 | 934 | 2,168 |
| 3 | 1,766 | 402 | 2,168 |
| 4 | 2,298 | 402 | 2,700 |
| 5 | 2,830 | 402 | 3,232 |

Rows of three or more are exactly as they were; only the two shapes that had a hole are filled. The canvas is 3,402 pt
wide, unchanged.

**Status:** decided by founder; supersedes D-276. The `comments:` label and the height rule stand.

---

## 2026-12-10 — A screen-wide box is two thirds tall; a filled one stays a third

**Decision, founder.** *"make it so all of the boxes that are only 1 screen widths' wide 2/3rds of a screen tall rather
than 1/3rd."*

A box that is already a screen wide (the rows of three, four and five) is now **582 pt tall — two thirds of a screen**,
so it has room for real prose. The boxes that were widened to fill a hole keep a third (291 pt), because they already
absorbed a slot or two and a taller one would start competing with the row it annotates.

The rule is read off the box's own width, not off the row: `width <= one screen` → two thirds, otherwise one third. So
it follows `maxLine` and the row shapes automatically, with no second table to keep.

---

## 2026-12-10 — Half, not two thirds

**Decision, founder.** *"1/2 not 2/3rds actually."*

A commentary box that is already a screen wide is **437 pt tall — half a screen** — not 582. The widened boxes keep a
third. Supersedes D-278's height only; everything else about the boxes stands.

---

## 2026-12-10 — Resuming must be cheap: the canvas is named where a session already looks

**Decision, founder.** *"okay lets compact and make sure as we continue our work we are not wasting any money."*

A session's cost is the size of the context re-read on **every** turn, so the cheapest thing the repo can do is make the
first read short. `AGENTS.md` is loaded anyway; its canon map now names the canvas — `design/graph.json` and
`scripts/graphview.py`, the `D-251`→`D-279` range, and the one sentence that matters for the work ahead: **a screen is
data in two lists, and the checks fail if they disagree.** `PROGRESS.md`'s resume list is rewritten to match, because it
still pointed at a current-truth table that stops at `D-120`.

**Status:** decided by founder; two files, no code.

---

## 2026-12-10 — The canvas is where flow is designed, and the notes say so

**Decision, founder.** *"make sure our plan/notes are updated as we will continue to design screens' logic/flow in this
space we just built."*

Until now the canvas was a *view* — a picture of screens somebody had already specified. It is now the **instrument**:
a screen's flow is designed by telling which controls lead where, and that telling is recorded as `edges` and
`color.route` letters. Three notes were brought in line so no future session re-derives it:

- `AGENTS.md`'s canon map gains the rule in one sentence: **a transition is an edge, a screen-changing control carries
  the `color.route` letter of the screen it opens**, and neither needs code.
- `FLOWS.md` §4, which has been empty since it was created, now says **where its compiled transitions live**:
  `design/graph.json`'s `edges`. Prose compile there when a narration needs it; the edge list is the machine-readable
  form of the same thing, and the two must not disagree.
- `PROGRESS.md`'s **What is next** is rewritten: the work is screen flow, frame 5 is the worked example, and it is
  unblocked apart from its order.

**Status:** decided by founder; three documents, no code.

---

## 2026-12-10 — A section opens a panel over the sheet, and the sheet keeps its place

**Decision, founder.** *"to answer your question, the former"* — asked whether a section's submenu opens over the
sheet or replaces it.

Every panel in frame 5 — the gate menu, the two sides of the time card, the month view, the time wheel, the punishment
and unit menus, the charge — opens **over the sheet**, which stays whole behind it, dimmed and holding its place.
Nothing is navigated away from. So `5B…5N` are not a stack walked down and climbed back up: they are one screen with a
panel in front of it, and closing a panel returns exactly the sheet that was underneath.

This is what makes thirteen missing edges writable at all: each one is `5A → panel` opened by a control, and
`panel → 5A` closed by choosing or dismissing, never a chain of panels leading away from the sheet.

**Status:** decided by founder, in answer to the first question of frame 5's narration; the edges and `color.route`
letters are compiled from the founder's walkthrough, not yet written.

---

## 2026-12-10 — The canvas's reference box folds away

**Decision, founder.** *"make the top right panel in the samples/ghost expandable/retractable."*

The box in the canvas's top right — the key list, the meaning of a line, and the unreachable screens — is a
**reference, not something read every session**, so it is a `<details>` whose summary is a one-line chip that stays
in the corner. Open it is what it was; closed it is `the canvas` and a chevron, and the drawing under it is
unobstructed. The state is kept in `localStorage` (`planetc.legend`, so it survives the reload), and **`I`** toggles
it from the keyboard beside `V`, which changes the view. Nothing about the drawing changed: same screens, same
links, same boxes.

Two smaller things that fell out of it: a drag begun inside the legend or the zoom control no longer pans the
canvas, because pointer capture on the canvas was swallowing those clicks; and the box's own hint line now names
`I`, so the control is discoverable without this entry.

**Status:** decided by founder; `scripts/graphview.py` only, no manifest and no screen touched.

---

## 2026-12-10 — A three-screen row gets two slots of commentary

**Decision, founder.** *"make the comment boxes that are three wide just two boxes wide, still arranged closeish
to the screens to the boxes' left."*

The box beside a row of three moves out **one slot**: 402 wide → **934**, the same width the box beside a two-screen
row already is, ending on a slot's own right edge (2,700) like every other box. It still **begins one gutter after its
own last screen**, so it stays beside the row it is about instead of sliding out to a common right edge — D-277's rule
holds, only the slot count for three changes: `max(3, count)` plus one when the row is three wide.

What follows from the width rules already in force, and is worth naming because it was not asked for: a box is half a
screen tall only while it is a screen wide (D-279), so these two boxes go from 437 to **291 — a third**, the same as
the widened ones. If a three-screen row's notes want the half-screen height instead, that is one line and a new rule.

Verified: the two three-screen rows (frame 3 and frame 7) are 934 × 291 ending on 2,700, the four-screen row already
ended there, and **no link passes through any of the fourteen boxes**.

**Status:** decided by founder; `scripts/graphview.py` only — no screen, link, string or manifest value changed.

---

## 2026-12-10 — Gen is the host, and her introduction is the fifth beat

**Decision, founder.** *"the next screen in the onboarding/tutorial screen is to introduce the user to the concept
of the app's personified host, Gen."* — asked whether that makes Gen a decided character rather than the concept
`BRIEFS.md` B4 describes: **"Yes — Gen is decided, record it."**

So the app has a **host, and her name is Gen**. Her **face is the mark** — the blended purple-over-deep-blue circle
that B4 drew as "a placeholder for a face the product has not chosen to have" — and her **voice is the first person**,
which the two lines that screen already carried state plainly: `I make plans. You take Ws` and `Swipe down again to
make your own or tell me what you want to do.` What B4 left as an open question ("whether the app speaks in the first
person, whether that voice is the founder's or a character's, whether it has a name") is now answered: a character,
with a name, in the first person.

Three things this does **not** decide, and the entry states them so nothing later is read into it:

- **The create path is still open.** The screen offers a conversation as one way to make a planet, but Gen's
  introduction `5A` **leads nowhere** until the founder narrates the way out, so `Q-57` (does an AI-authored create
  path exist) stays deferred. Gen is a host the app has; how much of the app she does is not yet told.
- **The app still does not speak aloud.** D-91 and Q-41 stand: Gen is text on a screen, not a voice.
- **Nothing about her is drawn beyond what was already there** — no portrait, no new mark, no new string. The screen
  is the concept screen, relabelled and re-placed.

**Status:** decided by founder. Recorded here; `BRIEFS.md` B4 keeps its status line as a historical entry about what
the screen was for when it was a rival, and points at this decision for what it is for now.

---

## 2026-12-10 — The sequence is renumbered: 11B becomes 5A and everything from the sheet moves down one

**Decision, founder.** *"5 we will replace with screen 11b and push the other screens down so 5 becomes 6 etc."* —
asked where the plan sheet goes: **"Sheet to 6, but 5A leads nowhere yet."**

The onboarding acquires a beat and every later frame moves down one. This is the whole map, because a renumber that
is not written down is a renumber somebody will get wrong:

| Was | Is | What it is |
|---|---|---|
| — | **5A** | Gen's introduction (was `11B`, the concept screen) |
| `5A…5N` | **`6A…6N`** | the plan sheet, all fourteen panels |
| `6A` | `7A` | the planet born |
| `7A/7B/7C` | `8A/8B/8C` | the arc, its wide variant, the throw scored |
| `8A` | `9A` | `good luck.` |
| `9A` | `10A` | the System moment |
| `10A/10B` | `11A/11B` | the planet card, both shapes |
| `11A` | `12A` | the main screen, with the bar |

Consequences, each deliberate:

- **`4A → 5A` is a dashed link.** The sequence continues into Gen's introduction and nothing names the action that
  makes it; `4A`'s old edge pointed straight at the sheet with *second swipe*, which is the sheet's gesture and not
  Gen's.
- **The sheet is unreachable for now** — `6A` has no edge into it, and `5A` has none out. The unreachable list the
  legend prints goes from 13 to 14. That is the honest state, not a fault: the way out of `5A` is the next thing the
  founder narrates.
- **`11A → 11B`, the edge that made the concept a variant of the main screen, is deleted.** A screen in the sequence
  cannot also be a variant of the screen twelve beats later.
- **The ids are data**: `design/graph.json`'s nodes and edges, and `BEATS` in `scripts/paper.py`. Nothing about a
  screen's drawing changed, and `check.sh` proves the two lists still agree.

**Status:** decided by founder; data only. `PROGRESS.md`, `QUESTIONS.md` and `AGENTS.md`'s references to the old
numbers are corrected in the same pass.

---

## 2026-12-10 — The commentary boxes are filled, and a box grows to fit its prose

**Decision, founder.** *"tighten the prose and grow box to fit the words if needed."*

Each row's box now carries the founder's commentary for that row, in his voice and tightened — his structure, his
claims, his register, with the repetition cut. The prose lives in `design/graph.json`'s **`notes`**, keyed by the
row's **first screen** (`0A`, `1A`, `2A`, `3A`, `4A`), so a note is data beside the screens it is about and the
generator carries it without code.

**The height rules are now floors, not heights.** A box is half a screen beside a narrow row and a third beside a wide
one (D-279, D-284), and where the prose needs more the box grows and **pushes the rows below it down** — so a row is
never shorter than its own commentary. The estimate wraps each paragraph on its own at 12.2 px to the character, the
same method the captions use, and over-provisions rather than letting a note run into the row beneath: measured, the
canvas is 18,868 pt tall, no box overlaps a screen, and the tightest row still clears the next by 769 pt.

One truth the tightening preserves on purpose: the founder writes the app's strings (D-107) and this does not change
that — commentary about the design is not user-facing copy, and the entry says so because the difference is easy to
lose.

**Status:** decided by founder; `design/graph.json`, `scripts/graphview.py`, no screen touched.

---

## 2026-12-10 — `We make plans. You take Ws`

**Decision, founder.** *"\"We make plans\" not I make plans"*

C-103 is **`We make plans. You take Ws`**, superseding the 8 Dec `I make plans. You take Ws` on screen `5A` — and it
is the whole of the change; C-105 keeps its `me`, because the two are not the same grammatical person on purpose. The
plans are **joint**: Gen and the user make them together, which is what gives her a reason to be on the screen at all.
The offer to stop making them by hand is **hers alone**, so she asks in the singular. One slot in `COPY.md`, one string
in `Copy.generated.swift`, and a corrected note on C-105's row that now names its screen rather than a concept.

Read against D-285, this sharpens rather than contradicts it: Gen's voice is **the first person plural when she speaks
for the pair, and singular when she offers**, which is a more useful description of a host than "the first person".

**Status:** decided by founder; `COPY.md` and the generated Swift. No drawing changes — the line is one word shorter
and fits its 322 pt measure as it did.

---

## 2026-12-10 — The bar comes off Gen's screen, and a copy of it waits at the foot of the canvas

**Decision, founder.** *"make a copy of screen 5a and put it on the bottom. then remove the bottom bar and all of the
associated elements."* — asked which screen carried the bar, and where the copy goes: **it was `5A`**, and **a new row
at the bottom of the canvas**.

Two changes, and they are one thought:

- **`5A` loses the tab bar and every element of it** — the hairline at 756, the five glyphs at 798 and their two levels
  of opacity. It came with 11B's figure and was never asked for on this beat: an onboarding screen should not wear the
  app's chrome. The mark and Gen's two lines are all that is left.
- **`13A` is a copy of that screen**, in a frame of its own after `12A`, at the foot of the canvas. It keeps the bar,
  because the copy was taken before the bar came off, and it is deliberately empty of anything new — a place to build
  the next beat into rather than a proposal. It has no edges, so it joins the list the legend prints from the edges
  (14 unreachable screens: the thirteen sheet panels and this one).

The canvas therefore now runs 32 screens in 16 rows, and `13A` is the first frame created for construction rather than
for narration — which is exactly what D-281 said the canvas was for.

**Status:** decided by founder; `design/graph.json` (one node), `scripts/paper.py` (one element removed, one beat
added). No token, string or link changed.

---

## 2026-12-10 — 2A draws the picker's ten discs, and none of them were being drawn at all

**Decision, founder.** *"add the proper color swatches to screen 2a based on work we did on the previous canvas to
this one."*

**The swatches declared on `2A` had never been drawn.** `BEATS` carried `("swatches", "left.swatches")`,
`design/layout.json` carried the element at 24 / 360 with a note about "the five colourways", the token set carried
eleven swatch colours — and `scripts/paper.py` had no branch for `kind == "swatches"` at the top level, so the item
fell through every `elif` and the screen rendered three lines of copy and nothing else. Fixed by drawing it, not by
declaring it again.

The grid is **the plan sheet's own**, because the question 2A asks is the question 6A's first section answers and the
person must recognise one in the other: **ten discs, five to a row, the upper row stepped half a pitch** (D-181), a
28 pt disc 32 apart with the rows 34 apart, every disc wearing the hairline edge that stops the first reading as a
hole in the ground (D-197), and the same ten colours in the same order — the surface's pale blue first, then
`color.swatch.2` … `color.swatch.10`. The block sits on the 24 gutter beneath 2A's third phrase: top row 40…196,
bottom row 24…180.

**One drift is recorded rather than fixed:** `chrome.swatch.gap` says 16, which against a 28 pt disc means a 44 pt
pitch, while the sheet renders **32**. 2A copies the drawing, so the two grids agree today; which of the two numbers
is right is the founder's to say, and it is not a change to make quietly on a sheet that has been judged.

**Status:** decided by founder; `scripts/paper.py` (the missing branch), `design/layout.json` (its note). No token,
string or position changed.

---

## 2026-12-10 — 2A is five big discs of the app's own colourways, the sun's blue chosen

**Decision, founder.** *"on have five of them, different colors as the current swatches, big circles laid out with
appropriate margins side-by-side, the blue of the current sun/star included/selected."*

**`2A` asks a different question from the plan sheet, so it gets a different control.** The sheet's colour row picks
the colour *a plan* is made in, drawn small because it sits inside a form; `2A` asks what colour *you* are, and your
colour is the colour of the star you throw at. Supersedes D-290's ten-disc grid on this screen only — the sheet keeps
its row.

- **Five discs, not ten** — one per colourway, and there are five: `color.planet.1…5`, the very tokens the sun and
  the planets are already painted with. No second palette: a personalised colour that is not the sun's colour would
  be two sources of truth for one product.
- **The first one is the sun's own blue** (`#5B8DEF`) and it is **chosen** — a hairline ring 4 pt clear of the disc,
  in the muted ink, the sheet's own way of saying a swatch is in force (D-188).
- **Big, and derived rather than sized by a new token:** five 58 pt discs and four 16 pt gaps across the measure the
  copy is set on, so the row is **symmetric about 201** and lands on the 24 gutter at both ends. Centres 53 · 127 ·
  201 · 275 · 349. A literal `58` would have been a value with no rule behind it; `(402 − 48 − 64) / 5` is the rule.
- **Placed where the ten were**, on the element's own y (top 514), so the third line keeps its air above and
  `continue` its air below.

**Status:** decided by founder; `scripts/paper.py` and one note in `design/layout.json`. The pitch drift D-290 recorded
is now the sheet's alone — `2A` no longer copies it.

---

## 2026-12-10 — The five discs come in a little, and the screen gives them room

**Decision, founder.** *"slightly smaller, slightly more margins on each side of the screen."*

Two numbers move and nothing else: the row's margin goes **24 → 32** (`chrome.field.margin`'s own value, so the discs
now stand where a form's content stands), and the disc falls out of the arithmetic at **58 → 54.8**, since the size is
the measure minus the margins and the gaps, divided by five. Centres **59.4 · 130.2 · 201 · 271.8 · 342.6** — still
symmetric about the axis, still 16 apart, still on the gutter at both ends.

The 32 is a **layout value, not a code one**: `design/layout.json`'s `left.swatches` now carries x = 32, so the number
lives where the other placement values live and the generator reads it rather than holding it in the drawing code.

**Status:** decided by founder; `design/layout.json` and its generated Swift and markdown.

---

## 2026-12-10 — Gen moves to the x = 2 line, says her name, and her two sentences sit on baselines

**Decision, founder.** *"move the 'gen' circle 40pt to the right and put a text (starting at x=4y=18) saying \"I'm Gen.\"
then put a line space between you take dubs and swipe down again sentences, start it on baselines."*

Three changes on `5A`, all of them placement:

- **The mark moves 40 pt right**, its left edge from the x = 1 line to the **x = 2 line** (40 → 80), so its centre is
  120 and its right edge sits on **x = 4** — the x her name begins on, one line above it.
- **`I'm Gen.`** (new slot **C-106**, the founder's own string) starts at **x = 4, line 18**: left 160, baseline
  **154** screen (720 pt up from the page's foot), in the onboarding's own face and muted ink.
- **A blank line between the two sentences, and both on baselines.** A baseline is legal only on the 4 pt rhythm
  (D-118), which on this 874 pt screen with a 34 pt foot band means **a baseline is a multiple of 4** — so the pair is
  snapped, not nudged: **392** and **448**, one *double* lead apart, the empty line sitting between them. Each line's
  box is set at `baseline − 22 × 0.945`, the offset the placed copy uses everywhere.

The copy at `13A` follows, because it is the same drawing.

**Status:** decided by founder; `scripts/paper.py`, `COPY.md` (C-106), the generated Swift. No token changed.

---

## 2026-12-10 — Only the mark moved; and a prompt on the y = 6.5 line

**Decision, founder.** *"also i only wanted the gen circle to move rightwards, not the text below it"* — and, in the
same instruction, a new element: *"add a 'type something...' word with subtle blue/purple gradients line under it
centered at y=6.5"*.

**The words go back to the x = 1 line** (left 40), where they were before D-293 moved them with the mark. The mark
alone stands on x = 2 (left 80, centre 120), so the sentences hang 40 pt to its left; the baselines D-293 snapped —
**392** and **448**, one empty line between — are unchanged, and so is `I'm Gen.` at x = 4 on line 18.

**The prompt** is new: **C-107 `type something...`**, body size (a placeholder is not narration, D-117), centred on the
axis **201** with its baseline on the **y = 6.5 line** — 260 pt up from the page's foot, screen 614 — and a rule
**10 pt beneath the words**: 240 pt wide, centred, **blue `#5B8DEF` to purple `#A96BFF`** — the mark's own two colours —
with both ends fading to nothing so it dissolves rather than stopping dead, at 0.85 opacity between.

One deliberate compromise, stated because it bends a rule: **the placement is inline in `scripts/paper.py` (201 and
260), not an element in `design/layout.json`.** The register admits an element only once a Swift view places it —
`check.sh` fails on an orphan — and Gen's screen has never been built in Swift, unlike the sheet and the System. The
two numbers are named and commented, and they move into the register unchanged the day `5A` reaches the render.

**Status:** decided by founder; `scripts/paper.py` (the mark's left edge, the words' left edge, a new `prompt` branch),
`COPY.md` (C-107), the generated Swift. `13A` follows, being the same drawing plus the bar.

---

## 2026-12-10 — The prompt hangs on x = 2 with Gen, and its rule stops at its own edges

**Decision, founder.** *"the bar under type something less saturated and have solid side edges, and the type something
text should be left justified on x=2"*

- **`type something...` is left-justified on the x = 2 line** (80), not centred: it shares a left edge with the mark,
  so the prompt reads as Gen's own line rather than a caption floating mid-screen. Its baseline stays on y = 6.5.
- **The rule under it takes the same left edge** — 80…320 at 240 wide, 10 pt below the words — so text and rule start
  on one line rather than the rule being centred under centred words.
- **Muted, and solid at both ends.** The colours become the picker's own **`color.swatch.2` `#6196BD`** and
  **`color.swatch.6` `#8F75B6`** — the mark's two hues taken down a quarter twice over (D-189) — and the fade to
  transparent at each end is gone. A line that dissolves reads as an effect; a line that stops on its edges reads as
  somewhere to type.

**Status:** decided by founder; `scripts/paper.py` only. No copy, token or manifest value changed.

---

## 2026-12-10 — D-295 reverted: the prompt is centred again, and half as loud

**Decision, founder.** *"revert the type something change just make the previous one you had lighter"*

D-295 is undone in full and the earlier shape is back, one step lighter:

- **`type something...` centred on the axis again**, its baseline still on the y = 6.5 line.
- **The rule centred with it** — 240 pt, 81…321 — in the mark's own **blue `#5B8DEF` into purple `#A96BFF`**, fading
  to nothing at both ends, which is what D-295 had replaced with muted colour and hard edges.
- **Lighter than it ever was:** the solid span sits at **0.5 where D-294 had 0.85**. It reads as the hint of an edge
  rather than as an underline.

**Status:** decided by founder; `scripts/paper.py` only, and the D-295 entry is left standing as the record of a
version that was tried and put back.

---

## 2026-12-10 — Gen's screen has a light above it, in the plan sheet's own blue

**Decision, founder.** *"add a slight, subtle, smooth-fading glow coming from the top of the screen on screen 5a the
same color as the sheet on 6a"*

`5A` (and its copy at `13A`) gains a glow from the top edge, drawn as **one radial gradient in `color.sheet`
`#B6C8D8`** — the very colour 6A's surface is filled with — anchored at the top edge's centre, **cx 201, cy 0, r 560**,
with four stops at **0.20 · 0.085 · 0.025 · 0**. A gradient rather than a blurred shape: the sheet's own glow is a
blurred path at 0.30, and a blur would only approximate the fall-off this asks for. The screen therefore has a source
of light without having an object casting it, and it is the same light the sheet stands in.

**Status:** decided by founder; `scripts/paper.py` (one new branch, and the item added first on both Gen screens so
everything else stands in front of it). No token or copy changed.

---

## 2026-12-10 — The light is a pool at the top edge, out before her name

**Decision, founder.** *"smaller, fades out before the im gen words"*

The glow's radius drops **560 → 140** and the fall-off tightens with it: 0.20 at the centre, **0.085 at 0.4 of the
radius, 0.025 at 0.75**, nothing at 1 — so at y = 133, where `I'm Gen.` begins, it is **0.001**, which is to say gone.
`I'm Gen.` and the mark below it sit in the dark above the pool rather than inside the fall-off, and the light reads as
a source at the screen's edge instead of a wash over the whole surface.

**Status:** decided by founder; `scripts/paper.py` only.

---

## 2026-12-10 — The light is purple, lies across the whole top edge, and belongs to 4A

**Decision, founder.** *"make it wiiide radius so it covers the whole top side of the screen but has a bit of a curve
to it yaknow? also remove it from screen 5 and put it on screen 4a. and make it purple"*

Three changes to D-297's glow:

- **It moves to `4A`** and comes off `5A` and `13A`. On `4A` it is the first thing drawn, so the copy, the count and
  the star stand in front of it.
- **It is purple** — `color.blob.purple` `#A96BFF`, the mark's own light purple, rather than the sheet's blue.
- **It is wide and curved.** The gradient is stretched `rx / ry = 1.867` along x and its centre sits **70 pt above the
  top edge**, so the light reaches **80 pt down in the middle and 34 pt at each side** — a sky with a horizon rather
  than a band ruled across the screen. It covers the full width: the fall-off reaches ±280 from the axis, i.e. from
  −79 to 481, past both edges. Stops **0.30 · 0.12 · 0.03 · 0** keep the fade smooth with nothing blurred to hide an
  edge, and the scale lives on the gradient, so the shape and the fall-off are one object.

**Status:** decided by founder; `scripts/paper.py` only. Supersedes D-297 and D-298's placement and colour; their
radii are moot.

---

## 2026-12-10 — The light goes a good distance down the screen, and keeps its curve

**Decision, founder.** *"just make it covering the whole top screen but thats a good distance from the top etc"*

The ellipse grows and its centre lifts: **rx 400 · ry 320**, centred **80 pt above** the top edge. So the light reaches
**240 pt down the axis and 197 pt at each side** — the whole top of the screen rather than a strip along its edge, with
**43 pt of curve** between the middle and the edges where a band would have none — and it spans **−199 … 601**
horizontally, well past both sides. The fall-off stops **0.30 · 0.12 · 0.03 · 0** and the purple are unchanged.

**Status:** decided by founder; `scripts/paper.py` only.

---

## 2026-12-10 — Shorter: 150 pt down the axis, still across the whole width

**Decision, founder.** *"less big/long"*

D-300 pulled in: **rx 320 · ry 220**, centred **70 pt above** the edge. The light now reaches **150 pt down the axis
and 101 pt at each side** — **49 pt of curve** between them — and still runs **−119 … 521** horizontally, past both
edges. Covering the width is what the glow is for; covering that much of the screen was not. Stops and purple unchanged.

**Status:** decided by founder; `scripts/paper.py` only.

---

## 2026-12-10 — The light is the mark's purple, half way to the page

**Decision, founder.** *"make the color slightly more similar to the background color"*

The glow's colour is now **`color.blob.purple` `#A96BFF` mixed half toward `color.base`**, which gives **`#5A3B88`** —
the same hue at half the distance from black. Rendered at the same stops (0.30 · 0.12 · 0.03 · 0) it reads as light on
this background rather than as another object in front of it.

Mixed rather than hand-picked: if the purple or the page's black moves, the glow follows both without a third hex
appearing anywhere in the file.

**Status:** decided by founder; `scripts/paper.py` only, derived from two tokens that already exist.

---

## 2026-12-10 — A bit nearer the page still: 0.62

**Decision, founder.** *"a bit moreso"*

The mix goes **0.5 → 0.62** toward `color.base`, so the glow is **`#472F6B`** where it was `#5A3B88`. Same hue, a little
further from the mark and nearer the black. Stops, shape and placement are untouched.

**Status:** decided by founder; `scripts/paper.py` only — the mix amount is the one number.

---

## 2026-12-10 — `It's me, Gen.`, and 4A asks for a swipe down in its own sentence

**Decision, founder.** *"replace \"I'm Gen\" with \"It's me, Gen.\" and then replace the text on 4a with \"To plan dubs and
earn more points, swipe down.\" keep the text effects"*

Two strings, in the founder's own words:

- **C-106** becomes **`It's me, Gen.`** — she arrives rather than introduces herself, which is what the screen shows. The
  slot is unchanged in place (x = 4, line 18) and in type.
- **C-011** becomes **`To *plan* dubs and earn more points, swipe _down_.`** — the same two effects the sentence has
  carried since 6 Dec (`plan` italic, `down` underlined), kept deliberately, on wording that now says **`dubs`** where
  it said `Ws` and no longer counts the swipes. The held break before `points` goes with the words that needed it; the
  line wraps on its own measure the way every other placed sentence does, still centred, still on the 7-cell baseline.

**Status:** decided by founder; `COPY.md` and the generated Swift. No layout, drawing or token changed.

---

## 2026-12-10 — `We make plans, you take Ws` and Gen's second sentence, verbatim

**Decision, founder.** *"\"We make plans, you take Ws\" \"Swipe down again to make it yourself or tell me wtm is and I
can\""*

- **C-103** becomes **`We make plans, you take Ws`** — one sentence now, comma-joined, `you` lowercase. The joint voice
  of D-288 stands; the second half is the consequence rather than a new sentence.
- **C-105** becomes **`Swipe down again to make it yourself or tell me wtm is and I can`**, taken **exactly as written,
  `wtm` included**. `wtm` is not a word and the sentence stops after `I can`, so this is recorded as the founder's text
  rather than tidied into a guess: D-107 says the founder writes every string, and a transcription that silently
  completed the sentence would be the assistant writing it.

**Open, and mine to flag:** if `wtm` is shorthand — for `what it is`, or for something longer — say the word and the
register takes the real wording; nothing else changes but the one string.

**Status:** decided by founder; `COPY.md` and the generated Swift. `5A` and `13A` both follow.

---

## 2026-12-10 — A full stop after `I can`

**Decision, founder.** *"but add a period after that last sentence too"*

**C-105** ends **`...tell me wtm is and I can.`** — a full stop, and nothing else changes. D-305's warning stands: the
sentence is bound by its own punctuation rather than by a finished thought.

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — `tell me wtm and I can.`

**Decision, founder.** *"remove the \"is\" from that sentence"*

**C-105** reads **`Swipe down again to make it yourself or tell me wtm and I can.`** — `is` out, the full stop and
everything else as it was.

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — `Swipe down again to make it or tell me wtm and I can.`

**Decision, founder.** *"remove the word yourself"*

**C-105** loses `yourself` and nothing else: **`Swipe down again to make it or tell me wtm and I can.`**

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — The screens sit on pure black

**Decision, founder.** *"make the backgrounds of all of the screens not that darkk blue but a pure black, leave all
other content untouched"*

`color.base` goes **`#0B0B10` → `#000000`**. It is one token and every screen's ground is painted from it, so all 32
screens change together and nothing else in a drawing does — the same elements, positions, inks and strings.

Two consequences, both followed rather than prevented, and both stated because the instruction was to leave other
content untouched:

- **The canvas page itself is now lighter than the screens it holds** — the page is `#08080C` and unchanged, so the
  screens read as black panels on a near-black field. If that is unwanted, the page's two hexes are `paper.py`'s and
  `graphview.py`'s CSS, not this token.
- **`4A`'s purple light moves with it**, from `#472F6B` to **`#402961`**, because D-302 defined it as the mark's purple
  mixed 0.62 *toward `color.base`* — the light is defined relative to the background on purpose, and the background
  moved. Any other reading would need the glow to hold a hex, which is the thing that decision avoided.

**Status:** decided by founder; `design/tokens.json` and everything generated from it.

---

## 2026-12-10 — A third more light on 4A, and the same shape

**Decision, founder.** *"mow make the purple glow on top of screen 4 more noticeable still subtle"*

The four stops go **0.30 · 0.12 · 0.03 · 0 → 0.40 · 0.165 · 0.04 · 0**. Same colour, same ellipse, same fall-off — a
third more light at every point, which is the difference between a wash you notice and a shape you read. Still nothing
blurred: the gradient is the whole of the effect.

**Status:** decided by founder; `scripts/paper.py` only.

---

## 2026-12-10 — `Swipe down to make it or tell me wtm and I can.`

**Decision, founder.** *"remove the word again"*

**C-105** loses `again` and nothing else: **`Swipe down to make it or tell me wtm and I can.`**

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — Gen's screen is the purple 4A's light fades into, and the light comes from her foot

**Decision, founder.** *"now make the background of the gen screen the dame purple that the fade on s4 fades into.
except have it be a bit closer to black, and have the fade on screen 4 be mirrored onto the bottom of s5 so that it
fades smoothly/subtly into the darker purple"*

Three things on `5A` (and `13A`, which is its copy):

- **Her ground is `#2D1D44`** — the colour 4A's light is, **`#402961`**, taken a further **0.30 toward `color.base`**.
  Both are derived: `color.blob.purple` mixed 0.62 toward the page gives the light, and that light mixed 0.30 further
  gives the ground. So the two screens are one room with one lamp, and hers is the darker half.
- **The light is mirrored onto her foot** — the same ellipse, the same `#402961`, the same stops **0.40 · 0.165 ·
  0.04 · 0**, turned over: its centre sits **70 pt below the bottom edge** instead of 70 above the top, so it rises 150
  pt up the axis and 101 at the sides and curves the same way. It fades *into* the darker purple rather than out of a
  black, which is what makes the join read as depth instead of as a band.
- **Nothing else on the screen moved** — the mark, her two sentences, `It's me, Gen.` and the prompt all stand as they
  were.

The mirrored light is `("glow", "bottom", …)`, one branch serving both directions, so the shape cannot drift between the
top of one screen and the foot of another.

**Status:** decided by founder; `scripts/paper.py` only (a `_mix` helper, a `ground` branch, and the glow's `side`).

---

## 2026-12-10 — Gen's ground is a purple you can only just see

**Decision, founder.** *"okay the purple needs to be WAY darker more close to black, just slightly off from black, super
dark purple … the pruple thats on the background, just for clarification"*

The **background** only: her ground goes from `#2D1D44` to **`#0D0813`** — the same derivation, `color.blob.purple` mixed
**0.80** toward `color.base` (it was 0.30 past the light). A purple that reads as black until something black is next to
it, which is what the light at her foot needs in order to read as light at all.

The light itself, the mark, her three sentences and the prompt are untouched.

**Status:** decided by founder; `scripts/paper.py` — one number in the derivation.

---

## 2026-12-10 — Almost the black: `#050308`

**Decision, founder.** *"way darker."*

Gen's ground goes **`#0D0813` → `#050308`** — the same derivation at **0.92** of the way from the light to `color.base`.
Three points of red, three of green, eight of blue: not a colour so much as the memory of one. Lighter than this read
as a surface; this reads as the room the light is in.

**Status:** decided by founder; `scripts/paper.py` — one number in the derivation.

---

## 2026-12-10 — The light is the shape the numbers describe: the paint surface is the screen

**Decision, founder.** *"and now make the purple gradient on the bottom actually mirrored to the way the one on s4
looks"* — a fault, once measured.

**Both lights were being clipped by their own element.** The gradient was elliptical — `r` 220 stretched 1.455 along x
— but it was painted into a **circle of radius 220**, so the light could only exist inside that disc: the 320 pt
horizontal extent never appeared, and near the screen's edge the light narrowed to a lens instead of lying across the
full width. The two ends of the app were therefore not mirror images of one another; they were two different crops of
the same cut-off shape.

**The fix is the paint surface.** The gradient is now applied to **a 402 × 874 rect** — the screen itself — so the only
edge the light has is its own fall-off. Measured after the change, and now exactly mirrored:

| | on the axis | at the sides |
|---|---|---|
| `4A`, from the top edge | **150 pt** down | **101 pt** down |
| `5A`, from the foot | **150 pt** up | **101 pt** up |

Same ellipse, same stops, same colour; each is the other turned over. The boundary dips down the axis on `4A` and rises
up the axis on `5A`, which is what a mirror does — a curve that *sags* at the foot would not be a mirror but a different
construction, and is not drawn.

**Status:** decided by founder, in answer to a question about which way the curve should run; `scripts/paper.py` — one
element, no numbers changed.

---

## 2026-12-10 — The plan sheet's bottom edge hangs from the top of Gen's screen

**Decision, founder.** *"put the bottom of the sheet on 61 (the curve and the slightly filled in blue color (below y=6)
onto the top of 5a"* — asked where it lands and which side is blue: **the curve 244 pt down from the top, the blue
above it.**

`5A` (and `13A`) now carries **the sheet's own edge, not a lookalike**: the identical path 6A draws — straight from the
top corners, `rise` of `width × 0.09` at the right, a quadratic through `depth + rise × 0.15` at the axis — cut short at
**244 pt**, filled with the same two stops of pale blue (`#8FA5BA` into `#B6C8D8`) and backed by the same **0.30 glow**
blurred `glow / 3`. So the surface runs from the very top edge and its curve bulges down to about **237 pt** in the
middle, 244 at the left corner and 208 at the right, exactly as the sheet's does 454 pt further down.

What that does to what is already on the screen, stated because it was not asked: **`It's me, Gen.` (baseline 154) now
sits on the blue**, and **the mark (210…290) straddles the curve** — its top 30 pt on the surface, the rest in the dark
room. Her two sentences and the prompt stay wholly in the dark. If either should cross cleanly, the lever is the 244,
or the element itself.

**Status:** decided by founder; `scripts/paper.py` — one new branch, using the sheet's own numbers and colours.

---

## 2026-12-10 — The sheet's edge is a band at the top: its foot on y = 19.5

**Decision, founder.** *"now move it way up tho so the bottom of it is only at y=19.5"*

The ledge's depth goes **244 → 94 pt**, which puts its **deepest point — the left corner — on the y = 19.5 line**:
19.5 × 40 = **780 pt up from the page's foot**, 94 from the top edge. The curve runs from there through ~**88 pt** at
the axis to **58 pt** at the right corner, keeping the sheet's own `rise` and sweep. Below the line, everything is the
dark room again: the mark, `It's me, Gen.`, her two sentences and the prompt are all in it, and nothing straddles.

**Status:** decided by founder; `scripts/paper.py` — one number.

---

## 2026-12-10 — The sheet's edge is a line on y = 2.5, 2 pt, unfilled

**Decision, founder.** *"make the bottom of it at 2.5 and make it only a 2pt outline not filled in"*

The ledge becomes **an edge and nothing else**: its foot on the **y = 2.5 line** (100 pt up from the page's foot, screen
774), kept at the sheet's own rise, and drawn as a **2 pt stroke in `color.sheet` `#B6C8D8` with no fill and no glow**.
What was a surface hanging from the top is now a line across the room, 100 pt above the floor, curving the way the sheet
cuts.

Everything else on Gen's screen is now in the open: no element is inside a filled band, because there is no band.

**Status:** decided by founder; `scripts/paper.py` — the branch's three numbers and a stroke.

---

## 2026-12-10 — The edge stays at the top: foot on y = 20.5, still a 2 pt outline

**Decision, founder.** *"no you changed it to be at the bottom it should have stayed at the top remember just moved up
by 1 unit"*

D-318's move to the foot was wrong: the ledge **still hangs from the top edge**, and `2.5` was read as **20.5** — the
y = 19.5 line D-317 put it on, **one unit up**. So the curve's foot sits on the **y = 20.5 line**: 820 pt up from the
page's foot, **54 pt down from the top edge**, running through ~**48 pt** at the axis to **18 pt** at the right corner.
It keeps D-318's drawing — **fill `none`, a 2 pt stroke in `#B6C8D8`, no glow** — so what crosses the top of Gen's
screen is a line rather than a surface.

**Status:** decided by founder; `scripts/paper.py` — the depth expression and nothing else.

---

## 2026-12-10 — The form goes dark, and the plan's colour becomes an outline

**Decision, founder.** *"make the sheets and sections of all of the variants of screen 6 (and their corresponding
colors etc) themed dark like the rest, still keeping their colros through outlines and dark gradients etc, stay
consistent, make a system that i will be able to critique effectively."*

The sheet (`6A`, `6B`) and all fourteen panels (`6C…6N`) are drawn from **one function, `_theme(tone, base)`**, so the
system is a table rather than a set of choices made screen by screen. Nothing in it is a new hex: every value is either
the plan's own colour or `color.text`, mixed toward `color.base`.

| role | how it is made | `6A` — the app's blue `#B6C8D8` | `6B…6N` — the plan's own `#DBAD8B` |
|---|---|---|---|
| `surface_far` → `surface_near` | tone 0.90 → 0.80 toward black | `#121416` → `#24282B` | `#16110E` → `#2C231C` |
| `box_far` → `box_near` | tone 0.86 → 0.76 | `#191C1E` → `#2C3034` | `#1F1813` → `#352A21` |
| `edge` | tone 0.45 — the box's outline and **every pill** | `#646E77` | `#785F4C` |
| `hair` | tone 0.62 — **the dividers between sections** | `#454C52` | `#534235` |
| `glow` | tone 0.60, drawn at 0.30 behind the surface | `#495056` | `#584538` |
| `ink` / `ink_muted` | the app's text, 0.08 / 0.45 toward black | `#DFDFE1` / `#858587` | same |

Five things this settles, which are the things to critique:

1. **The surface is a dark gradient with the plan's tint**, not a lit plate — `#121416` at the top of `6A` to `#24282B`
   at its foot, and warmer at every step on `6B`, so which plan you are editing is legible in the ground itself.
2. **The plan's colour survives as an outline**: the box, every pill and every toggle's ring are `edge`, one hairline,
   one value, so the form reads as drawn *in* the plan's colour rather than filled with it.
3. **The dividers are `hair`** — the tone at 0.62 — so the six sections are separated by the plan's colour, faintly.
4. **The words are the app's own text**, `#DFDFE1`, at one size and two inks: full for a value, `0.55` opacity for a
   default or an unavailable option. No new type, no new colour.
5. **The swatch grid keeps every colour it had**, and the first disc is now the plan's colour itself rather than a
   painted surface — so the picker is the one place on the form that is not monochrome, and it is the one that should be.

**Not themed here, and named so the omission is deliberate:** the planet card (`11A`, `11B`) is still a light card with
`color.sheetInk` type, and the tab bar's ink is unchanged. Both are outside frame 6.

**Status:** decided by founder; `scripts/paper.py` — one new function and the two branches that draw frame 6.

---

## 2026-12-10 — Four palettes, one per panel, to be judged rather than argued

**Decision, founder.** *"everything needs to be much darker, and the sections' gradients shouldnt be so identical to
their sheets'; maybe even not have a gradient etc at all … change up these variables according to my wants in order to
do experiments on each of these variants and i will tell you which i like and then we apply that to all of them."*

Everything drops closer to the black, and the panels become **a board of four experiments** instead of one treatment
repeated twelve times. `_theme` takes a **preset**, and `PANEL_PALETTE` says which panel wears which — re-lettering the
whole board is editing that one table.

| | the rule | surface | box | edge | hair | glow |
|---|---|---|---|---|---|---|
| **A** · flat, barely there | no gradient; the box a shade above the sheet | tone 0.975 | 0.94 | 0.66 | 0.86 | 0.10 |
| **B** · deep gradient | the sheet darkens toward its foot; box a shade above | 0.985 → 0.93 | 0.95 → 0.90 | 0.58 | 0.78 | 0.16 |
| **C** · box darker than sheet | the surface lifts, the box sinks into it, outline stronger | 0.94 → 0.88 | 0.985 → 0.96 | 0.50 | 0.74 | 0.14 |
| **D** · outline only, no fill | nothing is filled: the black ground *is* the sheet | none | none | 0.52 | 0.70 | none |

Where each one is, and every panel's caption now says so:

| panel | screen | palette |
|---|---|---|
| gate set · date picker · punishment menu | `6C` `6G` `6K` | **A** |
| gate menu · time wheel · goal wheel | `6D` `6H` `6L` | **B** |
| time, one-off · repeat locked · unit menu | `6E` `6I` `6M` | **C** |
| time, one-on · repeat unlocked · charge | `6F` `6J` `6N` | **D** |

**The sheets wear B**, the middle of the four, so `6A` and `6B` stay recognisably the same form as the panels they open
— `6A`'s surface now runs `#030303 → #0D0E0F` and `6B`'s `#030302 → #0F0C0A`. The words are `#D0D0D3`, dimmed one
step from before.

**How this is judged, and what happens next:** say a letter, or a letter for the sheet and another for the panels, and
that preset becomes the default for all fourteen — or name the variable instead (*"A but with C's darker box"*) and the
presets get re-cut. Nothing in a preset is a hex: each is four amounts and two flags on the one `_theme` function, so a
change moves every panel at once.

**Status:** decided by founder; `scripts/paper.py` — `PRESETS`, `PANEL_PALETTE`, and `_theme`'s preset argument.

---

## 2026-12-10 — The dark end holds: most of every surface is the far colour

**Decision, founder.** *"gradients need to happen quicker or just darker in general because the majority of the
sheets/spaces its should be darker than they are … retain the variants for me to keep looking but just adjust all of
them according to directions"*

All four presets stay exactly as lettered, and every one of them gets darker in both ways at once:

- **A hold point.** The gradient is no longer a straight top-to-bottom ramp: the surface is **the far colour for the
  first 55 % of its height** and only then turns toward the near one — `hold = 0.55` on the gradient presets, `0` on
  the flat ones, where the two stops are already identical. So the lighter end is a foot rather than a half, which is
  what "happen quicker" asks for in the only way a gradient can do it.
- **Every amount moves toward the black.** Surfaces `A 0.985 · B 0.99→0.95 · C 0.96→0.91`; boxes
  `A 0.955 · B 0.965→0.925 · C 0.99→0.975`; edges and hairlines up by ~0.04 so the outline still separates a sheet from
  its box at these values. `6A` now runs **`#020202` → `#090A0B`**, its box `#060708` → `#0E0F10`; `6B`
  **`#020201` → `#0B0907`**. `D` stays unfilled and untouched, being the control.

The lettering of the board is unchanged, so the answer is still a letter: **A** `6C 6G 6K`, **B** `6D 6H 6L`, **C**
`6E 6I 6M`, **D** `6F 6J 6N`, with the sheets on **B**.

**Status:** decided by founder; `scripts/paper.py` — four number sets and one shared stop offset.

---

## 2026-12-10 — The sheet is behind every panel, and it is the same sheet every time

**Decision, founder.** *"add the sheet behind all of these variants so that now includes 6f, 6g, 6k, 6n, 6j, etc"*

Every panel now stands on **the sheet**, and the sheet is **constant** — preset **B**, the treatment `6A` and `6B` wear:

- the surface path is drawn on all fourteen, `#020201` held for the first 55 % of its height and turning to `#0B0907`
  at the foot, with B's glow behind it;
- what a letter varies is now **the section only** — its fill, its outline, its dividers — never the ground.

Two consequences, both the point of the change: `6F`, `6J` and `6N` had **no sheet at all** (preset D fills nothing), and
`6G`, `6K` had one too dark to see. Either way the four experiments were being judged against four different grounds,
which is not an experiment. Under a common sheet, `D`'s "outline only" now means what it says — **the box is absent and
the sheet is not** — and A, B, C differ purely in how the section sits on identical ground.

**Status:** decided by founder; `scripts/paper.py` — the panel branch takes its surface from a fixed preset and its
section from `PANEL_PALETTE`. The lettering is unchanged.

---

## 2026-12-10 — The top of Gen's screen is the bottom of the plan sheet, in the sheet's own style

**Decision, founder.** *"now on screen 5a make the top curve not look like that but instead match the exact style of the
way the bottom of the sheet on 6a looks"*

D-318's bare 2 pt outline is replaced by **the sheet's own construction**: the surface 6A draws, hung upside down from the
top edge and cut short —

- the **same path**, straight from the top corners with `rise = width × 0.09` and the same quadratic;
- the **same fill**, preset B's gradient with the dark end held for the first 55 % — `#020202` → `#090A0B`;
- the **same 0.30 glow** behind it, in the sheet's blue blurred `glow / 3`;
- no outline at all, because the sheet's surface has none either.

Its foot still sits on the **y = 20.5 line** — 54 pt down — so what Gen's screen wears is the *top* of a sheet whose
bottom you have already seen on `6A`: same surface, same light, same curve, opposite end.

**Status:** decided by founder; `scripts/paper.py` — the `ledge` branch rebuilt on `_theme(…, "B")`.

---

## 2026-12-10 — Every sheet wears a 1 pt edge in the colour it is selected as

**Decision, founder.** *"add a 1k outline to the edge of all the sheets incl on screen 5a in the color the sheet is
selected as and then also make the outlines of the sections within a tiny bit brighter (to match the color that the
sheet is selected on the swatch)"*

- **The sheet's own edge** is now drawn: a **1 pt stroke in the tone itself, unmixed** — `#B6C8D8` on `6A` and on Gen's
  ledge (`5A`), `#DBAD8B` on `6B` and on all fourteen panels. It is the one place in the form where the swatch's colour
  appears at full strength, and it separates a sheet from the black behind it without brightening the surface. Because a
  sheet fills the screen, that outline also runs along the top and both sides — a frame, by the same rule.
- **The sections' outlines come up a step** — the `edge` role brightened by 0.08 on every preset: **A** 0.70 → **0.62**
  (`#534235`), **B** 0.62 → **0.54** (`#655040`), **C** 0.54 → **0.46**, **D** 0.56 → **0.48** (`#725A48`). So a box's
  outline now reads as a dim version of the same colour the sheet is edge-lit with, rather than a separate grey.

The dividers (`hair`) are untouched: they stay the quieter of the two, which is what keeps six sections readable without
turning the form into a grid of rules.

**Status:** decided by founder; `scripts/paper.py` — three paths gain a stroke, four presets lose 0.08.

---

## 2026-12-10 — Only the bottom edge is outlined, and in a hairline

**Decision, founder.** *"bottom outlines are too thick and shouldnt be outlinging the sides just the bottom edge of the
sheet"*

D-325 stroked **the whole surface path**, which is a shape that fills the screen — so the outline ran down both sides and
across the top, reading as a frame rather than as the sheet's edge, and at 1 pt it was heavier than everything else in
the form.

Both faults fixed in one move: the edge is now **a path of its own — the curve alone, `fill: none`** — stroked at
`chrome.separator.width`, **0.5 pt**. The sheet and the panels take it from the same curve their fill closes on, and
`5A`'s ledge from its own, so all three still wear the colour they are selected as (`#B6C8D8` blue, `#DBAD8B` plan) on
exactly one edge.

**Status:** decided by founder; `scripts/paper.py` — three strokes become three curves.

---

## 2026-12-10 — Frame 6 gains the typing screen, and everything after it moves one letter

**Decision, founder.** *"so on 6a it starts with the screen and then 6b the user selects the orange color and the
background etc changes to that orange (dark) which is freat. then we should actually make a new screen that will be the
user typing in the Title section … block out the proper amount of space where the ios keyboard will be on the bottom and
then make an orange line similar to the line on sceen 5a next to text above it saying \"Title?\", add that as 6c after 6b
adjust everything else labels accordingly"* — asked what is above the keyboard and what the field shows: **"the whole
sheet and title except the sheet and other sections arent lifted theyre just blurred and then a separate line to type the
title appears"**, and the field reads **`Title?`**.

**`6C` is new**: the sheet, exactly where it stands, **blurred** — the SVG in one group at a `feGaussianBlur` of 7, the
placed words one by one at `blur(7px)`, because they are HTML in a layer above the drawing — and two things drawn over it
in focus:

- **the keyboard's space blocked out**: 336 pt of the foot, `_mix(tone, base, 0.965)`, with one hairline along its top.
  The 336 is the figure to correct when the keyboard is measured on a device; nothing else depends on it.
- **the field, one line above the keyboard**: `Title?` on the form's 32 pt margin, over a **338 pt rule in the plan's
  own orange**, drawn with 5A's shape — transparent at both ends, 0.55 through the middle — 26 pt under the keyboard's
  top and 1.5 pt tall.

The sheet on `6C` is `filled` like `6B`, so it is the same dark orange form: the colour chosen on `6B` is the colour the
new screen is typed into.

**Everything after it moves one letter**: old `6C…6N` become **`6D…6O`**, in `BEATS` and in `design/graph.json`, so frame
6 is now fifteen screens and the canvas draws it as three lines of five. The presets' lettering (A `6D` `6H` `6L`, B
`6E` `6I` `6M`, C `6F` `6J` `6N`, D `6G` `6K` `6O`) follows the panels they are keyed to, not the numbers.

**Status:** decided by founder; `scripts/paper.py` and `design/graph.json`, with the unreachable count in `PROGRESS.md`
now 15 of 33.

---

## 2026-12-10 — The keyboard's space is filled with a drawing of the keyboard

**Decision, founder.** *"put a pic of a darkgrey or grey ios keyboard where it should be on 6c"*

The 336 pt band on `6C` is no longer empty: it carries **a drawing of the iOS keyboard**, so the composition can be
judged with the space occupied rather than with a hole in it.

- **Its shape is iOS's own on a 402 pt screen**: four rows of keys, the second indented half a key, `⇧` and `⌫` at the
  ends of the third, and `123` · 🌐 · `space` · `return` along the foot, with the home indicator below them.
- **Its colour is the system's dark grey, mixed toward the page** so it sits in the app's black rather than on top of
  it: letter keys `#282829`, the special keys `#141415`, glyphs `#C6C6C8`, all derived — nothing here is a new hex.
- Key height 42, gap 6, pitch `width / 10`, one 5 pt radius on every key: the platform's geometry at this size, not a
  hand-feel.

**This is a picture of a keyboard, not the keyboard.** The real one is glass, arrives from the platform, and is not ours
to draw (D-38, `DESIGN.md` §7); the drawing exists so the screen can be read. When `6C` is built it disappears and the
system's own takes its place.

**Status:** decided by founder; `scripts/paper.py` — the typing block gains a keyboard.

---

## 2026-12-10 — The keyboard is drawn from measurements, not from a look

**Decision, founder.** *"make sure most modern and correct spacing to the bottom of the keyboard and has the autocorrect
bar and is completely accurate to what it would actually look like in current ios to have the keyboard up"*

D-328's keyboard was a plausible QWERTY. It is now the measured iPhone 17 / 16 Pro keyboard at 402 × 874 on iOS 26, taken
from a screenshot-measured reference (the `aere-keyboard` measurement notes, which measure simulator screenshots at 3×
with a key-measuring tool; Apple publishes no numbers):

| | measured | where it is on `6C` |
|---|---|---|
| platter top | **546** (so the keyboard is **328 pt** tall, not the 336 that stood in) | the band's top hairline |
| suggestion bar | **52 pt**, two 1 pt hairlines × 24 pt tall at x **133** and **268** | the autocorrect bar, empty because nothing is typed |
| rows | four on a **54 pt** pitch, tops at **598 · 652 · 706 · 760** | the letter rows |
| letter key | **33.5 × 43**, 39.5 pitch, 6 pt gap, **6.7** side margin, 9.5 corner | rows 1–3 |
| row 2 | nine keys **centred**, a half pitch either side (x 26.25) | `a…l` |
| shift · delete | **45.3** and **45.7** wide | the ends of row 3 |
| bottom row | `123` **92.7** · `space` **191.3** · `return` **93** | row 4, the last row's foot at **803** |
| chin | **71 pt** — the system's globe and mic, then the home indicator | below the keys, exactly as iOS puts them |

Colours are the system's dark set rather than the app's derived ones, because this is the platform's object and not ours:
platter `#222223`, letter keys `#6B6B6B`, system keys `#474747`, glyphs `#F2F2F5`.

**What this fixes beyond the look:** the previous drawing ended its rows 69 pt short and had no autocorrect bar, so the
whole lower half of the screen was wrong. The field now sits 26 pt above a keyboard that is where the keyboard actually
begins, and the space from the keys to the screen's foot is the chin iOS draws, not leftover.

**Still true, and unchanged by the accuracy:** this is a picture. At build time `UIKeyboardLayoutGuide` gives the frame
and the system's own glass keyboard takes the space (`BUILD.md` §10, `DESIGN.md` §7).

**Status:** decided by founder; `scripts/paper.py`. The 328 replaces the 336 wherever the band is described.

---

## 2026-12-10 — The title field is grey, centred, and 60 pt clear of the keyboard

**Decision, founder.** *"make that title/ word on 6c a bit grey and centered. and raise the text and the line element up
60pt"*

Three changes to `6C`'s field, and one fault found on the way:

- **`Title?` is grey** — the form's second ink, `ink_muted` **`#747476`** — so it reads as a prompt rather than as words
  somebody has typed.
- **It is centred** on the rail rather than hung on the left margin, over its own rule.
- **The rule and the word rise 60 pt**: the rule from 86 to **26 pt** above the platter's top… i.e. it now sits at
  **y = 460** where it sat at 520, and the word's baseline with it, so the field is clear of the keyboard instead of
  tucked against it.
- **A fault fixed rather than copied**: the word carried `color="#D0D0D3"` — a hex **in quotes**, which CSS ignores, so
  the paragraph had been inheriting its colour instead of using the form's. It now emits `color:#747476` like every other
  placed word.

**Status:** decided by founder; `scripts/paper.py` — the typing block's three lines.

---

## 2026-12-10 — Frame 6 is a narrated order, and the two text fields are centred

**Decision, founder.** *"now will be doing these in a order in which they'll appear hypothetically … after 6c next
screen in the series should be a copy of 6b, because our hypothetical user … has typed in their title, now returned to
planet create screen. next screen after that is siimlar to 6c but has 'description?' because its the description field.
then going up the list to each field and goign through each possible screen"* — and, asked what the returned sheet shows,
**"it shows `study`, the demonstrated title"**, with three further instructions carried in the same answer: the Description
and Title **labels are centred in their sections** on `6A`; **`6B` has nothing typed in them** either, differing from `6A`
only in the colour; and the returned sheet shows **`study` in the middle of the Title section with the original title box
removed**.

Four things, one idea — **the frame is one person filling a form, screen by screen**:

- **The two text fields are centred.** `Description?` and `Title?` sit in the middle of their bands, not left of a value
  column, because they are fields with nothing in them yet rather than rows of label-and-value. When words arrive they
  take the label's place: `study`, centred, **no label and no box**.
- **Nothing is typed on `6A` or `6B`.** The old demonstration — `study` in the Title, `math` in the Description — was
  the second drawing of the sheet, and it goes: `6B` differs from `6A` in **the colour alone**, as the narration says.
- **`6D` is the sheet coming back** after `6C`, keyboard gone, `study` alone in the Title band.
- **`6E` is the second field**: the same moment as `6C` one section up — form blurred, keyboard up, `Description` over
  its rule.

The stage is now **data**: a `STAGE` table keyed by the screen's id says whether the colour is chosen, which field is
being typed, and what has been typed. Adding the next moment in the series is one row there and one `BEATS` entry.

**And everything from old `6D` down moved two letters**: the panels are now **`6F…6Q`**, so frame 6 is seventeen screens,
drawn as three lines of five and a line of two. The presets follow their panels: A `6F 6K 6O`, B `6G 6L 6P`, C `6H 6M 6Q`,
D `6I 6N`.

**Status:** decided by founder; `scripts/paper.py` and `design/graph.json`. `PROGRESS.md`'s counts follow: 35 screens,
17 with no line to them.

---

## 2026-12-10 — The labels are one grey that carries the planet's colour, and the order runs up the form

**Decision, founder.** *"make the description and title labels the same darker color that the \"gate?\" and time\" etc
labels are. and all those labels should change color based on the planet theme color selected. but should be mostly just
a grey tone. continue withe everything, including all of the ordering of the slides correctly like i asked"*

**One label role, derived from the tone.** Every section label — `Gate?`, `Time?`, `charge`, `Description?`, `Title?`,
and every panel's title and row label — is `_mix(tone, #8E8E96, 0.72)`: **72 % of a neutral grey, 28 % of the colour the
planet was chosen in**. So the labels agree with each other, sit darker than any value, and move with the theme:

| sheet | label ink |
|---|---|
| `6A`, the app's blue `#B6C8D8` | **`#999EA8`** — a cool grey |
| `6B` and every orange sheet | **`#A49793`** — a warm grey |

Values and controls keep `ink` (`#D0D0D3`), so the two ranks of word on a panel cannot swap places.

**And the order now runs up the form**, which is the order the narration fills it in: after the title and the description
(the two text fields, bottom of the sheet) the series climbs — **charge · time · gate** — each field followed by the
screens it opens. `6A → 6B → 6C` (title typed) `→ 6D` (the sheet, `study` in place) `→ 6E` (description typed) `→ 6F`
charge `→ 6G…6O` the time card and its menus `→ 6P 6Q` the gate and its menu.

The presets followed their panels, not their numbers: **A** `6P 6M 6O`, **B** `6Q 6N`, **C** `6H 6L`, **D** `6F 6I`.
Frame 6 is seventeen screens in four lines.

**Status:** decided by founder; `scripts/paper.py` and `design/graph.json`. One fault found on the way: `_theme`'s new
`label` role collided with the *preset's* name for itself, so every panel's caption had been printing a hex where its
palette letter should be — the colour is now `label_ink` and the captions read `palette D · outline only, no fill` again.

---

## 2026-12-10 — A second return: the sheet with both text fields in it

**Decision, founder.** *"after description the next screen screen f should be going back to the main planet creation
screen witht he description filled in and then the next going to charge, then time menus, then gate"*

The series gains its second return and the panels move one letter:

| | |
|---|---|
| `6C` | the title being typed — form blurred, keyboard up |
| `6D` | the sheet back, `study` alone in the Title band |
| `6E` | the description being typed — the same moment, one section up |
| **`6F`** | **the sheet back again, `study` and `math`, each alone in its own band** |
| `6G` | charge |
| `6H…6P` | the time card and its menus |
| `6Q 6R` | the gate and its menu |

So **each text field's typing screen is followed by the sheet returning with that field filled**, and the form climbs from
there: charge, then time, then gate. `math` is the demonstrated description (C-072), `study` the demonstrated title
(C-071) — the two words the sheet has carried since 8 Dec, now arriving in the order the narration reaches them.

Frame 6 is **eighteen screens in four lines**; the presets followed their panels once more (A `6M 6O 6Q`, B `6N 6R`,
C `6I 6K`, D `6G 6J`).

**Status:** decided by founder; `scripts/paper.py`, `design/graph.json`, and `PROGRESS.md`'s counts — 36 screens, 18 with
no line to them.

---

## 2026-12-10 — Three greys for every word, and the due line is the brightest thing in its row

**Decision, founder.** *"on 6i the time screen with due date switched on the due date time should be very visible its
invisible right now. should be more visible than it is on 6h where it is greyed out. make sure the text colors across all
of this are consistent. i actually dont want the colors of any text in here matching the backgrounds; i want it all
consistent and appropriate dark greys and light greys etc."*

**The due line was black.** `example_when` drew `Dec 8 · 11:59 pm` in **`#000000`** — the ink it needed on the old *pale*
sheet, and invisible on the dark one. So the only state that matters, the values in force, read as an empty row. It now
takes the value ink at weight 500, and the switched-off twin takes the muted ink, so the pair differs by **rank** rather
than by presence:

| | `6H`, due date off | `6I`, due date on |
|---|---|---|
| `Dec 8 · 11:59 pm` | **`#70707A`** — the darkest text on the screen | **`#ECECF0`** — the brightest thing in its row |

**And text stops taking its colour from the sheet.** D-332 mixed 28 % of the planet's colour into the labels, which on a
dark tinted ground is how a word disappears; the tone now lives in the surface, the outline, the dividers and the glow,
and **never in a glyph**:

| rank | value | used for |
|---|---|---|
| label | **`#A0A0A8`** | `Gate?`, `Time?`, `Color:`, `charge`, `Description?`, `Title?`, every panel title and row label |
| value | **`#ECECF0`** | a chosen gate, a due date in force, `study`, `math` |
| muted | **`#70707A`** | the same line out of force, and anything the form is only offering |

Three greys, one rank each, the same on every screen and every palette — so legibility is a property of the form rather
than a judgement made per panel. Anything that must be *dimmer still* is dimmed by opacity (`.muted` .78, `.off` .5),
never by a fourth grey.

**Status:** decided by founder; `scripts/paper.py` — the theme's three text roles, the due line, and the swatch label.

---

## 2026-12-10 — Controls speak in three greys, and none of them is the planet's colour

**Decision, founder.** *"same goes with all the buttoms, capsules, etc etc in here"* — the same rule D-334 gave the words,
now for everything a person can touch.

Every control in frame 6 — a pill, a filled pill, a segmented control's selected half, a toggle, an option row, a wheel's
knob — is drawn from **three neutral values**, and no control takes the sheet's tint:

| role | value | where |
|---|---|---|
| `ctrl` | **`#5A5A66`** | every control's hairline: pill borders, segment outline, the toggle's outline and its knob |
| `ctrl_on` | **`#C7C7D0`** | the state a control takes when it is chosen: the segmented control's inner pill, a switch that is on |
| `ctrl_fill` | **`#2A2A31`** | the ground under a **filled** pill — a value that is set, in place of a bare outline |

Two consequences worth naming. **A filled pill now has a ground**, so "this is set" reads as a control rather than as a
box waiting to be filled. And **the switch that is on fills with `ctrl_on` and puts a dark knob on it**, which is the
opposite of the off state in value rather than merely in position — off is a grey outline with a grey knob.

The planet's colour therefore lives in exactly four places in this form, all of them surfaces: **the sheet's ground, its
1 pt bottom edge, the dividers between sections, and the light behind it.** Everything drawn *on* the form — every word,
every control — is one of six greys, so the two systems never compete.

**Status:** decided by founder; `scripts/paper.py` — three values, the CSS controls that take them, and the two SVG pills.

---

## 2026-12-10 — The two due-date screens close up at the foot

**Decision, founder.** *"on 6h 6i time screens, lift the bottom of the boxcontainer up 20px as well as the month date
time element 20px. delete the divider line above it. keep everything else same"*

On `6H` and `6I` only:

- **The box's foot rises 20 pt** — 320 → **300** tall, its top unchanged at 194, so the box now ends at 494.
- **The due line rises 20 pt with it** — `Dec 8 · 11:59 pm` moves from 434 to **414**, and since content is centred in
  its band, the words are 20 pt higher rather than 10.
- **The divider above it is deleted.** The line is no longer a section of its own: it belongs to the toggle above it, and
  a rule between a control and the thing it controls was the one thing in the panel that said otherwise.

Nothing else on either screen changed — the segment, the toggle, the title, the colours and the type are as they were.

**Status:** decided by founder; `scripts/paper.py` — one `lift_last` and one condition on the dividers.

---

## 2026-12-10 — The values come down off white, and `study` loses weight

**Decision, founder.** *"make all the white text not so bright white, and make the \"study\" big text thinner"*

- **The value ink drops from `#ECECF0` to `#C9C9D2`** — still the brightest text in the form, no longer white. The other
  two ranks are untouched (`#A0A0A8` labels, `#70707A` not in force), so the three-step order holds with every step
  moved away from the page's own glare rather than away from each other.
- **`study` is set at weight 300**, where it was 400. It is the only word on the sheet drawn at the wordmark size (28 pt),
  and at that size a 400 reads as a heading competing with the form; at 300 it holds its section without raising its
  voice. The rule is size-driven, not word-driven: anything above the body size is set light, so `math` and every other
  value keep their 400.

**Status:** decided by founder; `scripts/paper.py` — one hex and one weight.

---

## 2026-12-10 — `study` at 350, and the gate capsules lose their ground

**Decision, founder.** *"set study at weight 350. on the gate? screen the camera, select capsules shouldnt be so filled in
nearily at all if any"*

- **`study` is weight 350.** The system face is variable, so the value between D-337's 300 and the body's 400 is
  available and it is the one the wordmark size wants: less than a heading, more than a whisper.
- **A filled pill carries no ground.** D-335 gave `.pill.fill` the `ctrl_fill` `#2A2A31`; on `6Q` that made `camera` and
  `select` read as blocks rather than as words in a shape. The class keeps its name and its layout and loses the fill:
  **the outline alone says this value is set**, which is what it said before, and the pill no longer competes with the
  sheet behind it.

**Status:** decided by founder; `scripts/paper.py` — one weight and one CSS property.

---

## 2026-12-10 — The star is three blues now, and it is the same star everywhere

**Decision, founder.** *"make the star/sun throughout the app (the blue 80pt circle) and moodier and darker blue with
dradients"*

The sun was **one flat `#5B8DEF` disc** — the same on every screen, and the brightest thing on any of them. It is now
**one gradient, drawn in one place** (`_sun_orb`), so the app has a single star rather than one per screen:

| stop | value | reads as |
|---|---|---|
| 0 — the core, up and to the left (cx .38, cy .32) | **`#6B98F1`** | light landing on the body |
| 0.55 — the middle | **`#3B5C9B`** | the colour itself, taken down |
| 1 — the rim | **`#192743`** | a deep navy edge |

Plus a **1 pt edge in `#192743`**, because a sphere that fades to black without an outline dissolves into the page rather
than sitting on it.

**Where it lands, with no second implementation:** the three onboarding beats that show the sun alone (`3A` `3B` `4A`),
and the System itself — the planet's birth (`7A`), every arc screen that lifts the same body (`8A…8C`), and the main
screen (`12A`) — all take the same function, keyed per figure so the ids stay unique (D-271).

The **planet** keeps its own flat colour; only the star is graded, which is what makes the sun read as the light source
rather than as the largest planet.

**Status:** decided by founder; `scripts/paper.py` — one helper and the two places that drew `{planet}` flat.

---

## 2026-12-10 — The star is dark, off-centre, and shaded on one side

**Decision, founder.** *"i want it like much darker in color and more prononced gradient and unevenly"*

D-339's sun was a symmetric radial in three blues. It is now **two passes, and much darker**:

1. **A radial with an off-centre hotspot** — centre .34/.26 but **focus .28/.18**, so the light sits in the upper left
   rather than in the middle, and the three stops spread wider: **`#476EBA`** at the core (the old `#5B8DEF` taken 22 %
   toward black), **`#263B64`** at 42 %, **`#090E18`** at the rim (90 %). A body you only see because the page behind it
   is blacker still.
2. **A diagonal shade clipped to the disc** — nothing at the top left, **0.28** at the half, **0.66** at the bottom
   right. One gradient cannot make a sphere look weighted; two can, and the second is what makes the light uneven
   instead of merely directional.

The 1 pt rim goes back to `#090E18` at 0.7, so the edge is a suggestion rather than an outline.

Still **one function, one star**: `_sun_orb(uid, planet, cx, cy, r)` now emits the whole disc — defs, fill, shade and
rim — and the two call sites pass it a position. `3A` `3B` `4A`, `7A`, `8A…8C` and `12A` all take it.

**Status:** decided by founder; `scripts/paper.py` — the helper rebuilt, the call sites simplified.

---

## 2026-12-10 — The star gets its blue back twice: as a ring and as a bloom inside it

**Decision, founder.** *"add an outline around the sun with the original blue color it was and then add a second small
gradient within it of the same blue color"*

D-340 made the sun a dark, weighted body. Two additions bring its own colour back without brightening the body:

- **An outline in `#5B8DEF`, unmixed, 1.5 pt at 0.9.** The one place the star's original blue appears at full strength —
  which is what makes it a star rather than a dark hole in the page, and what ties it to the colourway chosen on `2A`.
- **A second, smaller gradient inside it, in the same blue**: a soft radial bloom offset up and to the left (centre
  −16 % / −20 % of the radius, `r` at 58 %), running 0.55 → 0.18 → 0 through the disc, **clipped to the rim** so it
  cannot spill. So the body now has a light *within* it, not only a lit side.

The order matters and is: dark gradient → diagonal shade → **bloom** → **ring**. The bloom sits under the ring so the
edge stays a clean line, and the ring is the brightest thing on the disc.

**Status:** decided by founder; `scripts/paper.py` — two gradients and one circle in `_sun_orb`, so every screen that
shows the star takes it.

---

## 2026-12-10 — The second gradient arrives from the other corner

**Decision, founder.** *"second gradient should be coming in from the different/another directions"*

D-341's bloom was a radial spot in the upper left — the same corner the shade starts from, so two lights were arriving
from one place. The second gradient is now **directional and from the opposite corner**:

| | travel | where it lands |
|---|---|---|
| the **shade** | `(0,0) → (1,1)` | deepest at the **bottom right**, 0.66 |
| the **blue** | `(0,1) → (0.85,0.1)` | enters at the **bottom left**, 0.5 → 0.14 → 0 |

They cross. The blue arrives where the shade is only a third as deep, so it is not swallowed, and the disc reads as lit
from two places rather than as carrying one soft spot. Still clipped to the disc, still under the 1.5 pt `#5B8DEF` ring.

**Status:** decided by founder; `scripts/paper.py` — one gradient and one rect in `_sun_orb`.

---

## 2026-12-10 — The planet is made the way the star is, harder

**Decision, founder.** *"now do a similar thing to the planet on 7a that we did to the sun, except more extremeish
gradients and darker"*

`_sun_orb` became **`_orb`** — one function that draws any body from the same three gradients — and the planet is now
that function at harder numbers. The sun and the planet differ only in their arguments, so they cannot drift apart:

| | the star | **the planet** |
|---|---|---|
| body: core · mid · rim toward black | 0.22 · 0.58 · 0.90 | **0.35 · 0.68 · 0.94** — `#8E705A` → `#46372C` → `#0D0A08` |
| diagonal shade, top left → bottom right | 0 · 0.28 · 0.66 | **0 · 0.45 · 0.85** |
| second light, entering bottom left | 0.5 · 0.14 | **0.62 · 0.20** |
| ring, in the body's own colour | 1.5 pt | 1.5 pt, `#DBAD8B` |

The planet was a **flat two-stop radial** in `#DBAD8B` — a bright dot. At 50 pt across on a black field it now reads as a
body: dark enough that its own colour survives only as the ring and as the light arriving from the lower left, which is
the same grammar the star speaks, one step further.

**And it reaches every screen that shows a planet**, because they all run through `born`: the birth itself (`7A`), the
three arc screens (`8A…8C`) and the main screen (`12A`).

**Status:** decided by founder; `scripts/paper.py` — `_orb` generalised, `_sun_orb` a thin wrapper, the planet's two
gradients replaced by one call.

---

## 2026-12-10 — The planet is darker again and lit from three sides of its own

**Decision, founder.** *"gradient on the planet still more dark and coming from different random sides"*

Two changes to the planet only:

- **Darker again**: the body's three stops go `0.35 · 0.68 · 0.94` → **`0.45 · 0.78 · 0.96`**, i.e. `#DBAD8B` taken so far
  toward black that the disc runs **`#785F4C` → `#30261F` → `#090706`**, and the shade deepens to **0.55 · 0.90**.
- **Lit from different sides, one per light.** `_orb` now takes a *list of lights*, each a direction and a strength, and
  draws one gradient per light inside the clip. The sun keeps the single light D-342 gave it (−47°, 0.5); **the planet
  gets three**, at 0.62 · 0.34 · 0.18.

**"Random" is derived, not random.** A genuinely random angle would move every planet's lighting each time the page is
rebuilt — the same class of fault as the date-dependent drawing D-271 records. `_side_light` takes the angle from
**the figure's own id** (`sum(ord) * 37`, stepped by 131 per light), so `7A`, `8A`, `8B` and `12A` are each lit
differently, irregularly, and **identically every build**.

**Status:** decided by founder; `scripts/paper.py` — `_orb` takes a light list, `_side_light` derives the angles, the
planet passes three.

---

## 2026-12-10 — Every gradient reaches its dark end early

**Decision, founder.** *"each gradient fade to dark much more quickly"*

All three of `_orb`'s gradients are re-timed, so the light is a crown and the dark is the body:

| gradient | was | now |
|---|---|---|
| the body | core → mid at **0.42** → rim at 1 | core → mid at **0.18** → rim at **0.5**, held flat to 1 |
| the diagonal shade | 0 at 0.1 → deep at 1 | **0** at 0.02 → deep at **0.3**, held flat to 1 |
| each light | strength at 0 → gone at 1 | strength at 0 → **gone by 0.5** |

So the body is at its middle value by a fifth of its radius and at its rim colour by half of it — a small bright
crown over a surface that is dark almost everywhere, rather than a disc with a gradient across it. The sun and the
planet both take it, being the same function.

**Status:** decided by founder; `scripts/paper.py` — the stop offsets in `_orb`.

---

## 2026-12-10 — The sun was never meant to be re-timed

**Decision, founder.** *"correct for the planet, but the sun was to remain unchanged!"*

D-345 retimed **all** of `_orb`'s gradients, and `_orb` serves both bodies — so the star lost the spreads it had been
judged with. The timing is now a **flag on the function, not a property of it**:

| | the star (unchanged) | the planet |
|---|---|---|
| body | mid **0.42** → rim at the edge | mid **0.18** → rim at **0.5**, held |
| shade | 0 at 0.1 → deep at 1 | 0 at 0.02 → deep at **0.3**, held |
| each light | strength at 0 → gone at 1 | gone by **0.5** |

So `5A`'s neighbours — `3A`, `3B`, `4A` — and the System's own sun are exactly as they were at D-342, and only the
planet is the fast one (`fast=True` at its one call site).

**Status:** decided by founder; `scripts/paper.py` — `_orb` rebuilt with the flag, the sun's call unchanged.

---

## Correction to D-345

D-345's table describes the **planet's** timings; the sun keeps the numbers it had. Both bodies still share one
function, which is why one flag was enough to separate them.

---

## 2026-12-10 — The planet's ring keeps its colour dark

**Decision, founder.** *"lets have the outside outline of the planet be darkened (kept its color), just darkened a good
bit"*

`_orb` gains a **`ring_a`**: the ring is the body's own colour mixed that far toward black, so the outline still says
which plan this is without drawing a bright edge around a body that is dark nearly everywhere.

- **the planet: `ring_a = 0.45`** — `#DBAD8B` becomes **`#785F4C`** at the rim.
- **the sun: `ring_a = 0`**, i.e. unchanged at `#5B8DEF`, because the ring at full strength was the decision that made
  the star read as a star (D-341) and nothing here touches it.

**Status:** decided by founder; `scripts/paper.py` — one parameter, one call site.

---

## 2026-12-10 — The planet's ring steps back, the star's steps forward

**Decision, founder.** *"a little bit lighter. and make the outline of the star slightly brighter/more saturated too"*

- **The planet's ring: 0.45 → 0.33 toward black**, `#785F4C` → **`#93745D`**. Still clearly darker than the colourway,
  no longer so dark that the edge disappears into the body it draws.
- **The star's ring gets its own colour and full opacity**: `_orb` now takes `ring_colour` and `ring_opacity`, and the sun
  passes **`_mix(#5B8DEF, #3F7FFF, 0.4)` = `#5087F5` at 1.0** — the same hue pushed toward a cleaner blue, undimmed. It
  is the one fully-lit line on any screen, which is the job the ring has had since D-341.

The planet keeps `ring_a` (its own colour darkened) rather than a second hand-picked hex: the two rings differ in *how
they are derived*, not in which of two unrelated colours each one happens to be.

**Status:** decided by founder; `scripts/paper.py` — one default lowered, two parameters added.

---

## 2026-12-10 — The planet's crown is brighter, its fall-off unchanged

**Decision, founder.** *"lets make the brights of the bright sections of the planet be brighter but still fade into dark
so quickly"*

Only the **first** stop moves: the planet's core comes from **0.45 → 0.15** toward black, so the body's brightest point is
`#BA9376` — nearly the colourway itself — while everything after it is untouched:

| stop | value |
|---|---|
| 0 — the crown | **`#BA9376`** (was `#785F4C`) |
| 0.18 | `#30261F` |
| 0.5 → 1 | `#090706` |

So the light is brighter where it lands and dies just as fast: a small bright spot on a body that is dark from a fifth of
its radius outward. Raising it further is `0.05`; the fall-off would not move.

**Status:** decided by founder; `scripts/paper.py` — one argument.

---

## 2026-12-10 — The planet fades into a very dark red, and takes longer to get there

**Decision, founder.** *"lets not have it fade into black, have it fade into a veryyy dark shade of dred, near black.
and the orange can fade slower"*

`_orb` gains **`rim_target`** — the colour a body darkens *toward* — and **`body_at`**, which overrides where the body
turns over. The planet passes both; the sun passes neither and is untouched.

| | the planet now |
|---|---|
| darken toward | **`#2A0A0D`**, a very dark red, instead of black |
| 0 — the crown | `#C09578` |
| **0.34** — where the orange finally turns | `#5C3830` |
| **0.86** — where it bottoms out | **`#351415`** |

So the body holds its orange for the first third of its radius (it was a fifth), then falls into a red that is nearly
black rather than into the page's own black — which keeps the planet in its own colour family all the way out. Its ring
follows the same target, so the edge is `#A17761` rather than the grey-brown it became when mixed toward black.

**Status:** decided by founder; `scripts/paper.py` — two parameters on `_orb`, two arguments at the planet's call.

---

## 2026-12-10 — The burst wears the planet's edge, the star's shadow goes pale, and both directions come from the id

**Decision, founder.** *"adjust the burst on 8c color to match the outline of the planet. also also make the blackpart of
the sun not black but instead ultralight-almost white chartreuse. and randomized direction of the two gradients"*

Three changes, one of them a reversal of what the star was:

1. **`8C`'s burst is the planet's outline colour.** The rays and rings of the vanish were `born_colour` `#DBAD8B`; they
   now take the same `_mix(born_colour, #2A0A0D, 0.33)` the body's ring wears — **`#A17761`** — so the planet and the
   pieces it comes apart into are visibly one object.
2. **The star's shade is no longer black.** It is **`#F0FFD6`**, an ultralight chartreuse almost white, at the same
   stops (0 · 0.28 · 0.66). The far side of the star is therefore **lit rather than shadowed** — the disc reads as a
   light source with a bright counter-side instead of a sphere with a dark half. The planet keeps its black shade
   (`shade_colour` defaults to black and only the sun passes the chartreuse).
3. **Both gradients get their direction from the figure's id.** The shade was a fixed 45°; it and the light are now
   `_side_light(uid, n)` angles, so `3A`, `4A`, `8A` and `8C` each light and shade their sun differently — irregular, and
   identical on every build, which is the rule D-344 set for the planet's lights.

`_orb` carries both as parameters: **`shade_colour`** and **`shade_angle`**. The planet passes neither.

**Status:** decided by founder; `scripts/paper.py` — one derived colour for the burst, two parameters on `_orb`, the sun's
call.

---

## 2026-12-10 — The star is blue again, and more so

**Decision, founder.** *"on the sub make the blue way moreso"*

The sun's three body stops come back toward its own colourway, and the light it carries gets stronger:

| | was | now |
|---|---|---|
| core | `#476EBA` (0.22) | **`#5686E3`** (0.05) |
| mid at 0.42 | `#263B64` (0.58) | **`#3B5C9B`** (0.35) |
| rim | `#090E18` (0.90) | **`#192743`** (0.72) |
| the light it carries | 0.5 | **0.7** |

The pale chartreuse shade and the ring stay exactly as D-351 left them: the far side is still lit rather than dark, and
what has changed is **how much blue there is to be lit**. The fall-off keeps the sun's timing (D-346) — mid at 0.42, rim
at the edge — so the planet's fast curve is untouched.

**Status:** decided by founder; `scripts/paper.py` — four numbers in `_sun_orb`.

---

## 2026-12-10 — `7B`: the arc screen with the arc taken away

**Decision, founder.** *"copy 8a and put it next to 7a for a 7b screen but remove the blue/orange arc from the screen"*

A second screen in frame 7, **`7B`**, is `8A` with **one item removed**:

| | `8A` | **`7B`** |
|---|---|---|
| the System, lifted (`born … lift`) | ✓ | ✓ |
| the dub | ✓ | ✓ |
| the counter | ✓ | ✓ |
| **the arc** | ✓ | **— taken away** |

So `7B` is what the System looks like once a planet is up and a dub is in hand, with nothing to aim along: sun, planet,
orbit, count and dub at rest. It sits beside `7A`, in the same row and on the same lift.

Verified by counting paths in the drawing: `8A` renders **three** (the dub and the arc's two pieces), `7B` renders **one**
(the dub), `7A` renders none (no dub yet). Frame 6's counts are untouched; `PROGRESS.md` now reads 37 screens, 19 with no
line to them.

**Status:** decided by founder; `scripts/paper.py` and `design/graph.json`.

---

## 2026-12-10 — `7B`'s System sits 40 pt lower than `8A`'s

**Decision, founder.** *"on 7b move the system (planet sun etc) down 40pt"*

The `born` item's lift now **carries an offset**: `lift` is the standard raise and **`lift-40`** puts the same System 40 pt
lower, because the sun, the orbit, the planet and everything hanging off them are all placed from that one number.

| | the sun's centre |
|---|---|
| `7A`, unlifted | 354 |
| **`7B`, `lift-40`** | **274** |
| `8A`, `lift` | 234 |

So the whole group moves as one — the centre of the sun, the oval and the planet's position on it — and only `7B` moves.

**Status:** decided by founder; `scripts/paper.py` — the lift parses a signed tail, and one `BEATS` item uses it.

---

## 2026-12-10 — `You`, and a sentence that offers to do it

**Decision, founder.** *"\"Swipe down again or tell me wtm is and I'll make it. and capitalize the You on that screen too,
screen 5a"*

Both are `5A`'s copy, and both are the founder's own words:

- **C-103** becomes **`We make plans, You take Ws`** — `You` capitalised, the one word changed.
- **C-105** becomes **`Swipe down again or tell me wtm is and I'll make it.`** — as written: `again` returns, `wtm is`
  returns (D-307 had taken the `is` out), and the offer is now Gen's to carry out rather than a capability she stops
  short of. This supersedes the sentence that D-306…D-311 trimmed word by word; the register keeps one line for it.

`13A` follows, being the same drawing.

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — A comma after `again`, and she makes *the plans*

**Decision, founder.** *"comma after again and then I'll make \"the plans.\" not \"it\""*

**C-105** reads **`Swipe down again, or tell me wtm is and I'll make the plans.`** — the comma splits the two ways of
starting, and the offer names its object instead of pointing at one.

**Status:** decided by founder; `COPY.md` and the generated Swift.

---

## 2026-12-10 — `6C`'s background goes further out of focus, quieter, and nearer the camera

**Decision, founder.** *"on 6c make the background blurr morebut also more subtly and less saturated and then make the
background more zoomed in compared to the foreground (title, line under it, and keyboard obviously). als make the globe
and microphone signs on the bottom left and right of the keyboard lower because theyre too high right now"*

The sheet behind `6C`'s field takes three effects at once, and the foreground takes none of them:

| | before | now |
|---|---|---|
| blur | 7 pt | **12 pt**, and with a `saturate 0.5` pass after it, because blur alone leaves the colours shouting through the softness |
| scale | 1.0 | **1.12 about the screen's centre**, so the background reads as further away than the field that sits on it |
| scrim | none | **`color.base` at 0.18** over the blurred group, so the background recedes rather than competes |

The placed words are HTML above the drawing, so they take the same three effects in CSS — inside **a full-size wrapper**,
because a transformed element becomes the containing block for its absolutely positioned children and without that the
rows would have re-anchored to the top-left corner.

**The globe and the mic drop 20 pt** (818 → 838), which is where they sit on screen relative to the keys rather than
floating in the chin's upper edge. The keyboard, the `Title?` line and its rule are untouched.

**Status:** decided by founder; `scripts/paper.py` — the typing block's three effects and one y.

---

## 2026-12-10 — The background zooms sideways, not proportionally

**Decision, founder.** *"okay not as much desaturation. also the zoom shouldnt be proportional, we should actually only
zoom in a TINY bit in the upwards direction and zoom in a lot more in horizontally so it appears a little bit
stretched"*

Two corrections to D-357:

- **Saturation comes back up**: `saturate 0.5` → **0.8**. The blur already does most of the quietening; taking half the
  colour out as well made the sheet behind the field look grey rather than dark.
- **The zoom is no longer uniform**: `scale(1.12)` becomes **`scale(1.2, 1.03)`** — a lot horizontally, a tiny amount
  vertically — so the background is **stretched wide** rather than simply brought nearer. That is a different optical
  effect: a proportional zoom reads as distance, a wide one reads as something out of focus and too close to the glass.

Applied to both halves of the background — the SVG group and the HTML wrapper — since they must stay registered with one
another.

**Status:** decided by founder; `scripts/paper.py` — two numbers in the typing block.

---

## 2026-12-10 — More blur across, more stretch

**Decision, founder.** *"more extreme horizontal blur, more stretched"*

- **The background's blur becomes anisotropic**: `stdDeviation="12"` → **`"26 12"`** — twice as far across as down. An
  SVG filter can blur on the two axes separately; CSS cannot, so the **HTML rows** take `blur(18px)` and lean on the
  stretch to read the same way as the drawing beneath them.
- **The stretch goes further**: `scale(1.2, 1.03)` → **`scale(1.35, 1.02)`**. Nearly all of the zoom is horizontal, and
  the vertical is now a fingerprint rather than a zoom.

Together the two say *out of focus and too near* rather than *further away* — which is the difference D-358 was reaching
for and this one lands.

**Status:** decided by founder; `scripts/paper.py` — two numbers in the typing block.

---

## 2026-12-10 — Less of it: `20 10` and `1.26`

**Decision, founder.** *"less so"*

D-359 pulled back a step rather than reversed: blur **`26 12` → `20 10`** (CSS `18px` → `14px`) and stretch
**`1.35, 1.02` → `1.26, 1.02`**. Same character — out of focus, too near, wide rather than deep — at two thirds of the
strength.

**Status:** decided by founder; `scripts/paper.py` — three numbers.

---

## 2026-12-10 — And a little less again: `16 9`, `1.18`

**Decision, founder.** *"sitll a bit less"*

Blur **`20 10` → `16 9`** (CSS `14px` → `12px`) and stretch **`1.26, 1.02` → `1.18, 1.02`**. The direction is unchanged;
the amount is now closer to D-357's starting point than to D-359's extreme.

**Status:** decided by founder; `scripts/paper.py` — three numbers.

---

## 2026-12-10 — More blur both ways, less stretch: wonky rather than stretched

**Decision, founder.** *"in needs more horizontal blur but still a bit more vertical blur to match it proportionally so it
doesnt look to stretched, just zoomed in on wonky"*

The **blur** goes up on both axes — **`16 9` → `26 16`** (CSS `12px` → `16px`) — so the background is further out of focus
in every direction. The **stretch** comes down — **`1.18, 1.02` → `1.12, 1.05`** — so the two axes are now within 7 % of
each other instead of 16 %.

The read changes with them: less *stretched*, more *too close and slightly wrong* — which is what "wonky" asks for, and
what a heavier blur on a nearly-proportional zoom gives without any distortion to explain it.

**Status:** decided by founder; `scripts/paper.py` — three numbers.

---

## 2026-12-14 — Gen's screen has its two ways out: swipe up to the System, swipe down to the plan sheet

**Decision, founder.** *"on the gen screen (5a) the user can either swipe up to return to the System screen or swipe down to access the planet-creation screen on 6"*

`5A` is no longer a dead end, and `6A` is no longer unreachable. Two edges join `design/graph.json`:

| From | To | Trigger | Where it goes |
|---|---|---|---|
| `5A` | `12A` | **swipe up** | back to **the System** — the main screen, complete, with the tab bar (`12A`) |
| `5A` | `6A` | **swipe down** | **the planet-creation screen**, the plan sheet at frame 6 (`6A`) |

- **Neither is a button**, so neither carries a `color.route` letter (D-264 rule 4): a swipe is a gesture, and the link's own label is the gesture. The route letter stays for a control that quotes the screen it opens.
- **"Return" is the founder's word** — `5A` is entered from the onboarding sequence, and swiping up comes back to the app's home instead of continuing into the form.
- **What opens `5A` from `4A` is still unnamed** (`4A → 5A`, dashed), and what the `type something...` prompt does is still open (Q-57). Neither is answered here, and neither is invented.
- `6A` now has both an edge in (from `5A`) and its existing edge out (`save` → `7A`). The sheet's twelve panels (`6G…6R`) still have no edges.

**Status:** decided by founder; `design/graph.json` (two edges), the sheet's `5A` marker note and the canvas legend follow. `12A` read as "the System screen" — the only screen on the canvas captioned as the whole System with its bar; a correction names the other id.

---

## 2026-12-14 — The way into Gen, the way out of the form, and the panels that open over the sheet

**Decision, founder.** *"swipe down on 4a goes to 5a, yes."* · *"save ... is swiping down (likely for the second or third time) again on the planet create screen, which will then return the user to the home screen along with the recently created planet."* · *"gate opens fate, time time, charge charge, and then their respective values (whether thats an integer or option)."*

- **`4A → 5A` is `swipe down`** — the gesture 4A's own copy (`C-011`) promises. The edge is no longer dashed.
- **`6A → 7A` is `swipe down`**, not a `save` button — there is no button. Swiping down on the planet create screen (the second or third time, after the colour and the fields) saves the planet and returns to the home screen with the new planet on it (`7A`).
- **Panels open from their own section**: the **gate** control opens the gate panel, **time** opens the time panel, **charge** opens the charge panel; and a value inside (an integer or an option) opens its own panel. The panel is drawn **over** the sheet, which stays whole and dimmed behind it (D-282), and it returns to the sheet.
- **Still open, and asked**: the founder's later sentence — *"the way that the plan sheet is accessed is always by swiping up on the gen screen"* — contradicts `5A → 6A` being `swipe down` (D-363, and `C-105`'s *Swipe down again*). The panel-to-screen mapping for the twelve panels (`6G…6R`) is named by section and not yet screen by screen.

**Status:** decided by founder; `design/graph.json` edges `4A → 5A` and `6A → 7A` updated. The panel edges wait on the contradiction above.

---

## 2026-12-14 — The create form: nothing required, a percentage penalty, and the controls the founder chose

**Decision, founder.** Answers in one batch to the create form's open rules.

- **Title is not required** — a planet saves with nothing typed into it at all. The old `Q-17` answer (required, save disabled) is **superseded**.
- **A time set with the date cleared clears the time with it** (`Q-18`).
- **Goal count is 1–7 for every unit** — the unit carries day/week/month/year (`Q-47`).
- **`custom` penalty is a percentage** — a slider of the proportion of the points earned on that planet, **minimum 10 %, maximum 90 %** (`Q-48`). **`6N` carries only `all lost` and `custom`**; `day(s) missed lost` (C-080) moves under the `custom` submenu, beside the slider. The submenu is a new screen and is not drawn yet.
- **Sheet takes any chosen swatch's colour**, derived — mixed toward white as the red is (`Q-31`).
- **Title field**: autocorrect off, `.words` capitalisation (`Q-38`).
- **Time minute interval**: quarter-hours, now; built the way the iOS element suggests (`Q-36`).
- **Time picker is our own wheel now**; **everything becomes native iOS elements at build** — the sheet draws our representation for design, and the build uses the platform elements (`Q-37`).
- **`Title?` and `Description?` keep their question marks** (`Q-55`). **`due date`** is the toggle's label (`Q-46`).

**Status:** decided by founder; `6N`'s third option removed in `scripts/paper.py`; the `custom` submenu screen is owed and not drawn. `design/tokens.md` and tokens unchanged apart from the panel width entry in D-366.

---

## 2026-12-14 — The sun's one place is the System's, and a panel is 306 wide

**Decision, founder.** *"lets do the system's position, wherever we hae the sun's position and wherever it changes position on samples/ghost right now is correct."* · *"306"* · colour row *"stays exception for now"*.

- **The manifest's `sun` element moves to the System's position** — from 520 up to **576** pt up from the page's foot, the System's `sun.y` (0.34 of 874 = 576.84) snapped to the 4 pt rhythm (577 is off it, 576 is the nearest legal value). `sun.y` in the token set is now the retired source and the manifest holds the one position. Everywhere the sun already shifts on the sheet (the `lift` offsets) stays as drawn.
- **`chrome.field.panelWidth` 304 → 306**, giving **48 pt** margins either side of 402, on the rhythm.
- **The colour row stays the exception** to the two-column rule (`Q-54`).

**Status:** decided by founder; `design/layout.json`, `design/tokens.json`, `design/tokens.md` and the generated Swift updated, sheet regenerated.

---

## 2026-12-14 — Behaviour answers, and Gen's typed path is planned and parked

**Decision, founder.** The remaining batching answers.

- **The sky does not move** beyond one slow drift (`Q-10`).
- **A sun tap wobbles** — `burst` is superseded; animation waits, design only (`Q-09`).
- **A broken streak is the label dropping to `1×`**, and it may read `multiplier lost` where it fits (`Q-04`).
- **The onboarding demonstration planet carries no gates** (`Q-03`).
- **The `type something...` path exists in the plan**: Gen will process natural language (via the tool the founder names, *cactus needle 3*) and fill the create screen `6A` for the user. **Planned, not built, nothing now** — the screens are the work.
- **Dynamic Type is pinned, not capped at a scale** — D-48 as written (`Q-26`, `Q-33`).
- **Sync waits up to 3 s behind the fade, then local data silently**; with no iCloud account the app works and the log's empty state says the data is on this phone only (`Q-21`, `Q-22`).
- **A spent planet says nothing on a whole spent day** — `Q-05` is D-91 restated; nothing new.
- **Bundle id, container and team can wait** for signing (`Q-28`).

**Status:** decided by founder; `QUESTIONS.md` updated. The `6A` fill-by-Gen path is `Q-57`, deferred but now planned.

---

## 2026-12-14 — Confirmed: swipe down opens the sheet, and the gate's two screens chain

**Decision, founder.** *"i meant swipe down from the gen screen to access the plan sheet, not swipe up, sorry."* · *"6q is the screen that should be opened aftrer tapping on the gate control, 6r is the options that open up when histting the select button on 6q."*

- **`5A → 6A` is `swipe down`**, as D-363 had it — the D-364 question is closed, `swipe up` is not a route to the sheet. The contradiction is resolved in favour of the earlier answer and C-105's *Swipe down again*.
- **The gate chain is `6A → 6Q → 6R`**: tapping the gate control on the sheet opens **`6Q`** (the gate set screen), and tapping `select` on `6Q` opens **`6R`** (the gate options). Unlike the other panels this is a chain, because the options are opened from `6Q` itself.
- **The charge control opens `6G`** (the charge wheel), per D-364's "charge opens charge".
- Still unnamed: which time screen the time control opens (`6H`/`6I`), and which panel each value inside a panel opens (`6J`, `6K`, `6L`, `6M`, `6N`, `6O`, `6P`), and the return gesture from every panel.

**Status:** decided by founder; `design/graph.json` gains `6A → 6G`, `6A → 6Q` and `6Q → 6R`.

---

## 2026-12-14 — The custom penalty screen is drawn, and the panel map is closed

**Decision, founder.** *"yes to your other questions, build it with as much consistency towards the other pages as possible."* — with the slider *"a track with a value above it"*.

- **New screen `6S`, the `custom` submenu** (frame 6): `day(s) missed lost` as a centred option, and a percentage slider — a horizontal track across the rail with its knob at the mid-point and **`50%` above it**, centred. No title, like every submenu of a submenu (8 Dec); it is the same dark panel, same box, same inks as the others.
- **`6N → 6S`** on tapping `custom`. `6S → 6A` on tapping outside.
- **The panel map, as confirmed**:
  - `6A → 6I` tap time · `6I → 6J` tap date · `6I → 6K` tap time row · `6I → 6M` tap Streak · `6I → 6O` tap Goal · `6I → 6P` tap unit · `6I → 6N` tap Punishment
  - `6A → 6G` tap charge · `6A → 6Q` tap gate · `6Q → 6R` tap select
  - **every panel returns to the sheet (`6A`) on tapping outside**
- `6H` (due date off) remains unreachable — it is a state of the time panel, not a destination named yet.

**Status:** decided by founder; `6S` drawn in `scripts/paper.py` (new `percent_slider` row) and `design/graph.json` gains the node and 19 edges.

---

## 2026-12-14 — `6S` gets its layout: the toggle row and the slider's own label

**Decision, founder.** *"the days missed lost should be left justified and have a toggle next to it. and then the slider should have a label properly describing."*

- **`6S` row 1**: `day(s) missed lost` **left-justified** (not in the label column — the phrase is too long for it), with a **toggle** on the right, drawn off.
- **`6S` row 2**: the slider gets its **own label**, left-justified, the value **`50%`** right-aligned above the track, and the track across the rail with its knob at the mid-point.
- The label's words are a new copy slot, **`C-108` `percent lost`** — the assistant's draft, since the founder asked for a descriptive label and has not worded one; open to his own words.

**Status:** decided by founder; `scripts/paper.py` (`toggle_off_long`, `percent_slider`), `COPY.md` C-108, `Copy.generated.swift` regenerated.

---

## 2026-12-15 — `6S` gets its labels on their own lines

**Decision, founder.** *"the labels need to have their own line and have proper spacing, as compared to all the other consistent screens."*

`6S` becomes **four standard 80 pt sections**, matching the goal menu's caption pattern: the caption row `day(s) missed lost`, then its toggle row; the caption row `percent lost`, then the slider row — value `50%` right-aligned above a track across the rail with its knob at the mid-point. No label shares a line with its control, and the long phrase no longer overflows its row.

**Status:** decided by founder; `scripts/paper.py` (`punishmentCustom`), sheet regenerated.

---

## 2026-12-15 — `6S` is two sections, closed up like `6I`'s foot

**Decision, founder.** *"there should only be two sections though it should be spaced/designed somewhat similarly to the bottom section of 6i."*

`6S` has **two** sections: the `day(s) missed lost` caption with its toggle beneath it, then a hairline, then the `percent lost` caption with `50%` and the track beneath it. **No hairline between a caption and the row it names** — the rule now holds for the goal menu too — and the box closes up **20 pt at the foot**, as `6I`'s bottom section does.

**Status:** decided by founder; `scripts/paper.py` (divider rule, `punishmentCustom` lift), sheet regenerated.

---

## 2026-12-15 — `6S` reorders: slider on top, `day(s) missed` with its toggle

**Decision, founder.** *"make the slider the top section and days missed section. remove the word lost and put the toggle back on the same line as the label. and on the section with the slider, move the slider up to have the correct margin against the bottom of the section. and put the label above the dot and remove the % sign"*

- **Slider section first**, `day(s) missed` second.
- **`day(s) missed lost` → `day(s) missed`** (`C-080` updated); the toggle is back on the **same line** as the label, left-justified.
- **The slider's value is `50`, no `%`**, set **above the knob** (centred on it) rather than in the right column, and the track is lifted so its bottom margin inside the section matches the row's side margins.

**Status:** decided by founder; `scripts/paper.py`, `COPY.md` C-080, `Copy.generated.swift` regenerated.

---

## 2026-12-15 — `6S` flips back: `day(s) missed` on top, and the track lifted to its label

**Decision, founder.** *"actually switch the order agian, percent lost on the bottom. you still did not correct the disance the slider should be from the botrom of it's section. raise it up coxmpared to the line below it, closer to its 'percent lost' label"*

- **`day(s) missed` with its toggle is the top section**; `percent lost` and the slider are the **bottom** section.
- **The track is raised** — from 24 pt above the box's foot to **34 pt**, closing the gap to the value (`50`) and the `percent lost` caption and opening the margin against the bottom line.

**Status:** decided by founder; `scripts/paper.py` (`punishmentCustom` order, `percent_slider` track_y), sheet regenerated.

---

## 2026-12-15 — `6S`'s slider rises 40 pt and its number sits below the track

**Decision, founder.** *"days missed section should be the correct/standard height. move the slider up 40 pts and hae the number sit below not above it"*

- The slider track goes up **40 pt** — from 46 to **6 pt** below the top of its row — and the value `50` sits **below** the track instead of above it.
- The `day(s) missed` section is one standard 80 pt section tall; the panel stays 240 pt on the 3-section line (top 234). The founder's line about its height is taken up in the reply — if the section is meant to read taller, the number is the one thing to change.

**Status:** decided by founder; `scripts/paper.py` (`percent_slider`), sheet regenerated.

---

## 2026-12-15 — The view controls move into the canvas card, on one shared state

**Decision, founder.** *"whenever i press v to access the top menu to try to turn the frid labels, most of the variants on s6 dissapear. please make a better implementation of the on/off for gfrid, labels, and other stuff by adding the conrrols to the expandable card, and making them work without bugs like this one. invesigate thoroughly"*

- **The view controls now live in the expandable canvas card (`#glegend`)** as a `.gctl` row — grid off / 40 pt / 20 pt, labels units/points and on/off, baselines `B` — while the rows view's top bar keeps the same buttons. Both sets are drawn from **one state object** and a single delegated click handler, so they cannot disagree and no control goes stale.
- **The state is shared and persisted** (`localStorage` `planetc.view`): cell, units, labels, baselines survive a reload.
- **`paint()` no longer rebuilds the rulers for a labels or baselines toggle.** Rulers are rebuilt only when the cell or the unit changes, into a fragment, and every shot is guarded (`panel`/`rt`/`rl` may be absent in the duplicated copies). Labels and baselines are CSS-only switches. An exception in one copy can no longer abort the loop halfway and leave the later screens' state half-applied.
- **Investigation:** the headless reproduction (clicking the card's controls, the top bar, keys, `V` between views, reload) kept all 19 frame-6 screens and every ruler at every step, with no page errors — the old code's clear-and-refill of every `.shot` on every keypress and its unguarded `querySelector` were the only paths by which a partial repaint could strand a screen; both are gone.

**Status:** decided by founder; `scripts/paper.py` (unified controller, bar markup), `scripts/graphview.py` (`#gcontrols` in the card, CSS), sheet regenerated.

---

## 2026-12-15 — The vanished variants were a row-grouping fault; labels are simply on with the grid

**Decision, founder.** *"when i turned the labels on the many variants of 6 dissapeared. when i press v the labels and top menu that we used to be using for this purpose still appear, but when i pres the button for this on the expandable card nothing seems to happen. labels should always exist when the gridlines are showing. make everything as simple and robust as possible"*

- **Root cause of the disappearing variants, found:** the row drawing attached each variant to *whatever row came last in `BEATS`*, not to its own frame. When `6H…6S` were appended after `13A` in the list, the row drawing gave all twelve to `13A`'s row — they were never beside `6A` at all; the toggle only made it visible. **Rows now group by frame number** (`6H` always joins `6A`'s row), and the `6H…6S` entries are moved next to `6G` in `BEATS`. The row header now reads `6A · 19 variants`.
- **The labels on/off control is gone.** Labels are part of the grid: whenever the gridlines are showing the rulers are drawn, and nothing can hide them. The `L` key and the labels button are removed; `G` (cell) and `U` (units/points) remain, with `B` baselines.
- **The card's controls are grid off / 40 pt / 20 pt, ruler units/points, baselines `B`** — the same state as the rows bar, one delegated handler, persisted. Pressing 40 pt now shows grid and labels together in the canvas card.

**Status:** decided by founder; `scripts/paper.py` (frame grouping, controls simplified, BEATS order), `scripts/graphview.py` (card controls), sheet regenerated.

---

## 2026-12-15 — The rulers show on the canvas too, at their true size

**Decision, founder.** *"it seems to me like the ruler doesnt show up even if i click it on the option menu etc. doesnt show up on start if i turn gfridlines on. it turned on at some point as i was messing with it, but the number sizes were smaller than they had been before"*

- **The ruler existed but was `display:none` on the canvas** — `graphview.py` hid `.rt`/`.rl` in graph view. The page opens on the canvas, so pressing 40 pt there drew the gridlines with no numbers; the numbers only appeared after `V` switched to the rows, which is the "turned on at some point".
- **Both ruler tracks now show on the canvas**, absolutely positioned in the gutters outside each screen (`top:-16px` / `left:-22px`), so the screen's corner is still the node's corner and every link endpoint is unchanged.
- **The ruler numbers are counter-scaled by the canvas zoom** (`--z`, set in `scale()`): `9.5px / z` and `scale(1/z)` — the same **9.5 px on screen at any zoom** instead of shrinking with the drawing (at 72 % they were 6.8 px).
- Verified at 72 %: ruler `i` computes `13.19px` in world space, renders at 9.5 px; `--z: 0.72`; no page errors.

**Status:** decided by founder; `scripts/graphview.py` (CSS + `--z`), sheet regenerated.

---

## 2026-12-15 — Every panel box spans the sheet's own grid lines: x = 1 to x = 9

**Decision, founder.** *"screens after 6f, the boxcontainers often aren't horizontally wide/correctly spaced to the gridline"*

- **`chrome.field.panelWidth` 306 → 320**, the eight cells the sheet's own box on `6A` already spans: edges on **x = 40 and x = 360** (grid lines 1 and 9). Every panel from `6G` to `6S` now has the same left and right edge as `6A`'s form box; `px` is anchored at 40 instead of centred at 48.
- The inner rails follow the box: `40 + 32 = 72` on the left and `360 − 40 = 320` on the right, the same rails `6A` uses.
- **`6J` (the month view) keeps its own wider 352 pt box**, centred — seven day columns need the room; flagged as the remaining exception.

**Status:** decided by founder; `design/tokens.json`, `design/tokens.md`, `scripts/paper.py`, generated tokens and sheet regenerated.

---

## 2026-12-15 — The rulers scale with the grid again; the zoom is left as it was

**Decision, founder.** *"it feels like the zoom in/out feature changed when you trued to fix the grid labels. it shouldnt have. and the labels should stay the exact same size propotionally to the grid no matter the zoom i saw weird stuff/artifacts when zoomed out. investigate"*

- **The counter-scaling is reverted.** D-378 made the ruler numbers `9.5px / z` with a `scale(1/z)` transform, which kept them 9.5 px on screen — but in world units that font grows as `1/z` (237 px at 4 % zoom), so at low zoom the label boxes exploded across the canvas and stretched the scroll area: the "weird stuff/artifacts when zoomed out". The rulers now keep the sheet's own 9.5 px **in world units** and scale with the world transform, exactly proportional to the gridlines at every zoom.
- **`scale()` is back to what it was before D-378** — the `--z` custom property it set is gone; nothing about zoom, fit, reset, the buttons or the wheel changed.

**Status:** decided by founder; `scripts/graphview.py`, sheet regenerated. Measured: 72 % start, 5 % after twelve zoom-outs, 100 % on reset, no page errors, rulers scale with the grid.

---

## 2026-12-15 — The canvas's world box is its content's box, so panning left works

**Decision, founder.** *"now the screen is impossible to scroll/view the left side of it properly, even on refresh i cant scroll left past b variant screens. investifgate why"*

- **Root cause found in `graphview.py`: `rightmost` was never updated.** `world_w = rightmost + margin` therefore stayed at its initial `0 + 170`, so `#world` was set to **170 × z px wide** — 122 px at 72 % — while every node, note and link actually sits out to x ≈ 3232. The canvas's horizontal scroll range came entirely from children *overflowing* a 122 px box, which browsers compute differently (and with transforms unreliably); the world box itself claimed there was nothing to scroll. `rightmost = max(rightmost, right)` now gives the world its real width (3402 px), so the scroll/pan range is the content's own box: left to 0 shows `6A`, right to the end shows the last row, and zoom scales that box properly.
- **The opening zoom is unchanged** — the default stays `0.72`; only `F` uses the real width to fit the whole canvas, which it can now do.
- Verified in a 1280 × 800 window: world 2449 × 16200 at 72 %, scrollLeft reaches 0 by dragging from the far right, `6A` at x = 122 fully visible; 19 % zoom collapses to viewport, 176 % gives 10512 px of scroll range; no page errors.

**Status:** decided by founder; `scripts/graphview.py` (`rightmost`, `reset`), sheet regenerated.

---

## 2026-12-15 — The world box keeps its unscaled size; the transform is the only zoom

**Decision, founder.** *"it seems like maybe its something to do with the zoom. and its still happening, this time worse"*

Second fault in the same function, found once the first box fix made it visible: `scale()` set the world box to **`W * z`** and *then* applied `transform: scale(z)` — the box rendered at **`W * z²`**. Zoomed in (300 %) that is 30618 px wide instead of the drawing's 10206, i.e. 20 000 px of empty scroll to the right and below, and the scroll position the zoom held was computed against a range three times larger than the content; zoomed out (72 %) the box rendered at 1764 against a 2449 drawing, so the range fell back to overflowing children. That is why the failure moved with the zoom and got worse.

The box is now set to the **unscaled** `W × H` and the transform alone does the scaling, so the scroll range is exactly the drawing's own extent at every zoom: 2449 × 16201 at 72 %, 3402 × 22501 at 100 %, 10206 × 67503 at 300 %. Verified: 300 % pinch, horizontal wheel and drag all return to scrollLeft 0 with `6A` at x = 122; `F`, `1`, `0` and the zoom buttons behave as before.

**Status:** decided by founder; `scripts/graphview.py` (`scale`), sheet regenerated.

---

## 2026-12-15 — `6S`: the track on y = 11.5, and `percent lost` gets its own toggle

**Decision, founder.** *"move the line of the slider on 6s to y=11.5. also put a toggle next to percent lost in the same way it is on da(s) missed, but toggle it on"*

- **The slider track sits on the y = 11.5 grid line** (460 pt up from the page's foot; 414 px down from the top), with `50` below it.
- **`percent lost` carries a toggle on its own line**, left-justified like `day(s) missed`, drawn **on**; its section keeps the slider beneath it with no hairline between them.
- Fixed in the same pass: the toggle's on/off was read from `control.endswith("on")`, which is false for `toggle_on_long`; it now tests `startswith("toggle_on")`.

**Status:** decided by founder; `scripts/paper.py`, sheet regenerated.

---

## 2026-12-15 — `C-108` reads `% points lost`

**Decision, founder.** *"make the caption \"% points lost\""*

`C-108` becomes **`% points lost`**, on the toggle row above the slider on `6S`, superseding the assistant's `percent lost`.

**Status:** decided by founder; `COPY.md`, `Copy.generated.swift`, `scripts/paper.py` regenerated.

---

## 2026-12-15 — The score gate is a typed field, not a keypad screen; no gate screens now

**Decision, founder.** *"we can just think of the score as a text/numvber field where the user types it in with their keyboard, we dont need to design a 'keypad' screen. and we arent going to design camera screen right now either"*

- **The word `keypad` retires as a screen.** The score gate is a **text/number field** the user types into with the system keyboard — at build the platform's native element does it (D-365). No custom keypad screen exists to design; D-62/D-63/D-198's keypad rules (the `0` key, backspace at one digit, straight-to-keypad) described a screen that is not being built. `Q-08` and `Q-16` are waived; `Q-14` keeps only the open part — whether the field is focused straight after the shutter.
- **The camera screen is not being designed right now** either. The gate screens are out of scope for the moment.

**Status:** decided by founder; `PLAN.md` and `QUESTIONS.md` updated.

---

## 2026-12-15 — Audit of frame 6 and earlier: two `continue` edges corrected, the rest named

**Question, founder.** *"are you sure that theres nothing left to connect or question about s6 and earlier?"*

Two edges were attached to the wrong screen — the `continue` button is drawn on `3C` and `8C`, not on `3A`/`8A` (`C-005`). `3A → 4A` is corrected to **`3C → 4A`** and `8A → 9A` to **`8C → 9A`**; the sources already said "Screen 3C/7C draws C-005".

What is genuinely still open or unconnected, frame by frame:

| Where | What is missing |
|---|---|
| `0A → 1A` | the hand-off out of the wordmark has no trigger — dashed |
| `6A → 6B` | how a colour is chosen (tap a disc?) and whether it is a state or an edge |
| `6A/6C/6D/6E/6F` | how typing Title/Description moves between the sheet and the keyboard states (`6C`, `6E`) and back (`6D`, `6F`), and whether the keyboard-return key is named |
| `6H` | due date **off** is unlinked: `6I → 6H` by the toggle, `6H → 6I` back |
| `6L` | Streak **on** (locked) is unlinked: `6M → 6L` by the Streak toggle, `6L → 6M` back |
| `6S` | what the two toggles do when flipped (default `day(s) missed` off, `% points lost` on is drawn); whether both can be on; the slider's default `50` is the assistant's |
| `5A` | the `type something...` path: planned as Gen filling `6A` (`Q-57`), not built — does sending lead to `6A` today? |
| `7B` | a variant with no line to it; `9A → 10A` and `10A → 12A` are dashed |

**Status:** the two edge origins corrected in `design/graph.json`; the rest are questions for the founder.

---

## 2026-12-15 — `0A` loads into `1A` by itself; the rest of the flow settled by the assistant's best logic

**Decision, founder.** *"0-1a will happen after the 0a (loading screen) finishes loading and then will go right into the user onboarding without a click (1a). settle everything else with best logic"*

- **`0A → 1A` is `automatic`** — the loading screen hands over to the onboarding on its own, no tap.
- **Everything the audit listed is now connected**, on the assistant's best logic (each edge's `source` says so, and all are the founder's to overrule):
  - **Sheet states**: `6A → 6B` tap a colour · `6B → 6C` tap Title? · `6C → 6D` return · `6D → 6E` tap Description? · `6E → 6F` return · and a sheet state saves with **`6B/6D/6F → 7A` swipe down**, since no field is required.
  - **Due date**: `6I → 6H` tap the due-date toggle off · `6H → 6I` tap it on.
  - **Repeat / Streak**: `6I → 6M` is the segment's **repeat** (not the Streak toggle, which is not on 6I); `6M → 6L` tap Streak on · `6L → 6M` tap Streak off; the Goal / unit / Punishment rows live on **6M**, so `6M → 6O`, `6M → 6P`, `6M → 6N` replace the three edges that wrongly started at 6I.
  - **`7A → 7B`** as a variant (the same System with the arc removed).
  - **`9A → 10A` and `10A → 12A` are `automatic`** — the `good luck.` beat closes into the System moment, which settles into the main screen.
- **`5A`'s typed path**: the single `5A → 6A` edge is kept with the gesture label; `type something...` and send goes to the same sheet with Gen filling it (`D-367`), planned and not built (`Q-57`).
- **`6S`'s two toggles are independent switches**: `day(s) missed` off and `% points lost` on is the drawn state; either can be on or off, both off is no penalty, and the slider applies while `% points lost` is on. `50` stays the provisional value the sheet shows.
- **Only `13A` remains unlinked** — it is the placeholder copy of Gen's screen at the foot of the canvas.

**Status:** decided by founder; assistant's logic on the rest; `design/graph.json` (57 edges), sheet regenerated.

---

## 2026-12-15 — Every frame-6 panel carries the `6C` blurred sheet behind it

**Decision, founder.** *"see how on 6c the background is blurred? add that blurred background effect to all s6 submenu variants"*

All frame-6 panels (`6G…6S`) now draw the **filled sheet (`6F`) out of focus** behind the panel box, using `6C`'s exact treatment: SVG `feGaussianBlur 26 16` + `saturate 0.8`, the HTML words through `blur(16px) saturate(0.8)`, both scaled `1.12 × 1.05` about the screen's centre, with the 0.18 page scrim over it. The blurred copy is lifted from the finished `6F` figure with every id suffixed per panel (`-bg6S`, …), so the copies cannot answer each other's gradients.

The old flat `panelsurf` path stays as the fallback when `6F` is absent; the panel box and its rows sit unchanged in focus above the blur.

**Status:** decided by founder; `scripts/paper.py` (panel branch), sheet regenerated.

---

## 2026-12-15 — The swatches on the blurred backgrounds go 30 % darker

**Decision, founder.** *"make the blurred color swatches on these backgrounds all darker in color(s). leave rest the same"*

On the blurred sheet behind the frame-6 panels only, the ten colour discs (`r="14"`) are mixed **30 % toward black** (`#DBAD8B → #9A7961` etc.), so they recede under the blur instead of glowing through it. The rings, the rest of the sheet and the `6A…6F` sheets themselves are untouched.

**Status:** decided by founder; `scripts/paper.py` (background extraction), sheet regenerated.

---

## 2026-12-15 — Every frame-6 panel is the transparent, outline-only panel

**Decision, founder.** *"it appears to me as if the subfields are darker and rthe sub-subfieds (like 6n) are more transparent. make all of them the transparent version."*

All twelve panels (and `punishmentCustom`, which had no palette row) now wear **preset D, outline only** — nothing is filled, so the blurred sheet behind shows through the panel box on every one of them. The four-palette experiment (A/B/C/D) is retired in favour of the transparent version.

**Status:** decided by founder; `scripts/paper.py` (`PANEL_PALETTE`), sheet regenerated.

---

## 2026-12-15 — The transparent panel is the flat, barely-there one (`A`), not the unfilled outline (`D`)

**Correction, founder.** *"there were two versions of the transparency you had, i asked you to only use one of them across the board, but you chose the wrong one"*

`D-390` put all frame-6 panels on preset **D** (outline only, no fill). The transparent version meant was preset **A** — the flat, barely-there panel that `6N` wore: a faint translucent fill on the box with the subtle edge and glow. `PANEL_PALETTE` and the default are now all **`A`**; `D` is not used.

**Status:** decided by founder, superseding D-390's choice; `scripts/paper.py`, sheet regenerated.

---

## 2026-12-15 — Panel outlines and section breaks brighten

**Decision, founder.** *"make the outlines and section breaks (dividing lines) slightly brighter, especially the section dividing lines"*

Preset `A` (all frame-6 panels): **edge `0.62 → 0.54`** (box outlines, pills, toggle rings) and **hair `0.88 → 0.70`** (the section dividers) — the dividers take the larger step so they read over the blurred sheet.

**Status:** decided by founder; `scripts/paper.py` (`PRESETS["A"]`), sheet regenerated.

---

## 2026-12-15 — Outlines and dividers brighter still

**Decision, founder.** *"both brighter still"* — preset `A`: **edge `0.54 → 0.44`**, **hair `0.70 → 0.48`**; everything else unchanged.

**Status:** decided by founder; `scripts/paper.py` (`PRESETS["A"]`), sheet regenerated.

---

## 2026-12-15 — The outside outline brighter again

**Decision, founder.** *"outside brighter again"* — preset `A`: **edge `0.44 → 0.30`** (the panel box's own outline); dividers stay at `0.48`.

**Status:** decided by founder; `scripts/paper.py` (`PRESETS["A"]`), sheet regenerated.

---

## 2026-12-15 — The outside outline is the swatch colour itself

**Decision, founder.** *"make the outside lines as bright as the original swatch color itself"*

Preset `A`: **edge `0.30 → 0.0`** — the panel box's outline (and the pill/toggle outlines that share the role) is now the unmixed `color.sheetPlan` tone, `#DBAD8B`. Dividers and everything else unchanged.

**Status:** decided by founder; `scripts/paper.py` (`PRESETS["A"]`), sheet regenerated.

---

## 2026-12-15 — The dividers come back down a little

**Decision, founder.** *"and now the dividing lines a little darker"* — preset `A`: **hair `0.48 → 0.58`**. Outlines stay at the full swatch colour.

**Status:** decided by founder; `scripts/paper.py`, sheet regenerated.

---

## 2026-12-15 — The sheets take the panels' line colours

**Decision, founder.** *"apply these line colors to the 6b, 6d, screens etc. and apply to 6a too just in the swatdhe's color"*

The sheet screens `6A…6F` (and the keyboard states `6C`/`6E`) now use the same line treatment as the panels: box outline at the **unmixed tone** (`0.0`) and section dividers at **`0.58` toward black**. `6A`, with no colour chosen, draws its outline in the sheet's own blue (`color.sheet`); `6B` and the later states draw it in the chosen swatch's colour (`color.sheetPlan`, `#DBAD8B`). Surface, box fill, glow and words unchanged.

**Status:** decided by founder; `scripts/paper.py` (sheet branch theme override), sheet regenerated.

---

## 2026-12-15 — The Plans tab enters the canvas: a messaging-shaped list of preview bars

**Decision, founder.** *"plans tab is a great thing to work on next. although we are calling it the plans tab right now, it will serve/look more like a standard messaging screen with horizontal bars of minimal/preview content that can be clicked on to fully expand. do your best to design this in the design language we have already been using. use our currently created objects within the app for your example plan. then add another example plan as well."*

**Frame 14, two screens** — the assistant's first design of it, in the existing language (black ground, 320 pt rail at 40…360, 22 pt statement, wordmark header, capsule, the `W` badge, the swatch's own colour as outline, dividers at 0.58 toward black):

- **`14A` the list** — header `Plans` (28 pt) left on the rail, `new plan` as an outline capsule top right (`C-012`). Two preview bars, full rail width, 80 pt tall, 16 pt apart, radius 20, faint filled surface in the planet's colour with its full-strength outline. Each bar: the planet's disc (14 pt) at the left, the **title** (22 pt) with the **description** beneath it (17 pt, muted), the **gate mark** (camera / score) and the **`W` charge badge + digit** at the right.
  - **Plan 1** — `study`, description `math`, colour `color.sheetPlan` `#DBAD8B`, charge 1, camera gate, `Dec 8 · 11:59 pm`.
  - **Plan 2** — `math`, description `study`, colour `swatch.2` `#6196BD`, charge 7, score gate, `1 time per day`.
- **`14B` one bar expanded in place** — the first bar grows to 176 pt: title + charge on line 1, description, a divider, `Due:` left / value right, a divider, `Gate:` with its mark. The second bar stays collapsed beneath.
- **Tab bar** now takes the live tab as an argument: `14A`/`14B` light **Plans**, `12A`/`13A` keep System live.
- **Edges**: `12A → 14A` tap Plans · `14A → 14B` tap a bar · `14B → 14A` tap the bar again.

**Status:** decided by founder as the next surface; the screen itself is the assistant's design to be reacted to (values provisional, D-250), drawn in `scripts/paper.py`, nodes/edges in `design/graph.json`.

---

## 2026-12-15 — Plans rows go full width, and a plan opens its own screen

**Decision, founder.** *"the entries on the plans screen shouldnt be bubbles but should go across the whole screen and only be separated from each other by a line. and then tapping on a plan should enter the user into an entirely new screen with the swatch on top left, study top middle, and a details button to hypothetially contain the other information"*

- **`14A` loses the bars** — the two entries are **full-width rows** (x = 0…402), no outline or fill, separated by a single neutral hairline (`#2A2A33`). Content stays: disc at the left, title with the description beneath, gate mark and `W` charge at the right. `new plan` capsule and the header unchanged.
- **`14B` is a new screen** instead of an expansion in place: **swatch disc top left**, the planet's name (`study`) **top-middle**, a **`details` capsule top right** — the rest of the ground empty, awaiting the details screen. Tab bar stays with Plans live. `14A → 14B` is `tap a plan`; `14B → 14A` is `swipe back` (best logic).

**Status:** decided by founder; `scripts/paper.py` (plans branch), `design/graph.json` edges, sheet regenerated.

---

## 2026-12-15 — Plans list starts at y = 740; `14B`'s three header elements share one centre line

**Decision, founder.** *"list should start closer to the top. y=740 is a good height. put the left and right elements on 14b the same height."*

- **`14A`'s list starts on the y = 740 line** — 134 px down from the top edge (was 152): the first row sits there, 80 tall, the hairline at 214, the second row at 214–294.
- **On `14B` the swatch (left), the name (middle) and the `details` capsule (right) sit on the wordmark's own centre line** — `54 + 28 × 1.41 / 2 ≈ 73.7` down — so all three agree in height; the `14A` header's capsule takes the same line.

**Status:** decided by founder; `scripts/paper.py` (plans branch), sheet regenerated.

---

## 2026-12-15 — The Calendar is based on Apple Calendar; drag creates and moves

**Decision, founder.** *"what major design are you going to most closely base our app around and why? also, drag to create/move should be a thing; when the user drags to create it should bring up the planet create screen with the time they selectred/dragged to already filled in."*

- **Primary reference: Apple Calendar** — same platform, the month → tap-day → day-view model, a Today control showing the real date, chevrons, a bottom add button, and the least chrome of the big calendars, which suits the app's black, type-led language. Notion Calendar is borrowed for surface discipline only (1 px low-opacity rules, tabular time numerals, one family); streak grids for evidence marks (hit / missed / pending without relying on colour alone).
- **Drag to create is in**: dragging in the day timeline picks a **time point** (a plan has a time, not a duration; default 15 min snap) and releasing opens **`6A` with that date and time already filled in**.
- **Drag to move is in**: a scheduled occurrence drags vertically to a new time (month: its mark to another day). Only future scheduled occurrences move; a hit occurrence is log evidence and does not move — dragging changes the plan's schedule.

**Status:** decided by founder; `research/CALENDAR-APPS.md` §3.0/§3.0b updated.

---

## 2026-12-15 — Duration enters the model and the screens; the Calendar is built

**Decision, founder.** *"figure out the cleanest way to implement duration into the screens we already have, ask me if you have any questions or want feedback on your ideas/rthought process. and continue with the calendar screen; build out the systrem as you have planned it"*

**Duration, cleanest implementation** — a scheduled occurrence is a **time and a duration**, one field on the sheet's Time section, default **30 min**:
- `6I` / `6H` (the time panel) gain a **`Duration` row** showing `30 min`; tapping it opens **`6T`**, a new five-option menu: `15 min · 30 min · 45 min · 1 hr · 2 hr` (same centred-option style as `6N`/`6P`, palette A). `6I → 6T` tap Duration; `6T → 6A` tap outside.
- `11A`'s due line now reads `Dec 8 · 11:59 pm · 30 min`.
- **The day view draws duration as block height**; the month cell does not show it.
- Drag-create becomes a **range**: press in empty time and drag, the ghost shows start · duration (drawn `17:00 · 30 min`, 30 min tall); release opens `6A` with the date, time and duration filled. Drag-move moves the start and keeps the duration.

**The Calendar frame 15, built as planned:**
- **`15A` month** — `December` header + `Today` capsule; `M T W T F S S` (C-104 rotated to Monday); the 7 × 6 square-cell grid across the whole screen; day numerals; today ringed on the 8th; marks under each date — filled dot (pending), dot with a tick (hit), hollow ring (missed), and `+N` overflow beside the dots; sample data from the frame-6 objects (`study` warm on the 8th hit; `math` blue each day from the 7th, hit/missed/pending; an overflow day on the 15th).
- **`15B` day** — `Dec 8` header + `Today`; hour gutter `15:00`…`00:00` in tabular-ish numerals, hour hairlines; `math` 19:30–20:30 (60 min, pending) and `study` 21:15–22:00 (45 min, hit, tick); the now line at 20:00.
- **`15C` drag-create** — the same day with a dashed `17:00 · 30 min` ghost and its label; a variant of `15B`; `15C → 6A` on release.
- **Edges**: `12A → 15A` tap Calendar · `15A → 15B` tap a day · `15B → 15A` swipe back · `15B → 15C` variant · `15C → 6A` release.

**Questions put back to the founder** (in the reply): whether drag sets the duration too or only the start; whether dragging an occurrence's edge resizes its duration; that options are 15/30/45 min/1 hr/2 hr; whether a repeating planet's duration applies to all its occurrences (assumed yes); and whether the Plans preview should ever show the time.

**Status:** built as the assistant's proposal (D-250); sheet regenerated.

---

## 2026-12-15 — Calendar drag rules: drag sets duration, edges resize, and a move-one-or-all prompt

**Decision, founder.** *"drag should set duration too. dragging a planet's edge will increase its duration. those are good options. when dragging any event on the calendar, after dragging it the user should be prompted whether or not they want to move just that event or all events in the planet. duration should work the same way. no time/duration on the plans page"*

- **Drag-create sets start and duration**: dragging down in empty time defines a range (start → release = duration, snapped), and release opens `6A` with date, time and duration prefilled. The five options (`15 min · 30 min · 45 min · 1 hr · 2 hr`) stand.
- **Dragging an occurrence's edge resizes it** — the duration grows or shrinks from that edge.
- **After any drag — move or resize — a prompt asks whether to apply it to just that event or to all events in that planet.** A one-shot planet has one event (nothing to ask, or a single choice); a repeating planet with multiple occurrences gets the choice: move/resize **just this occurrence** or **all occurrences**.
- **`15A`/`14A` Plans page**: no time or duration shown there — Plans stays title, description, charge and gate marks.

**Status:** decided by founder. The prompt's two option labels are the founder's copy (`D-107`); the prompt surface itself is to be drawn once worded. `research/CALENDAR-APPS.md` §3.0b updated to match.

---

## 2026-12-15 — The three move/resize prompts, drawn as `15D`–`15F`

**Decision, founder.** *"the prompts should be "Change time for all events?" and then yes no options and "Change duration for all events?" with yes/no. also "Change date for all events?" if the date is being changed continue with everythng"*

- **`15D`** — `Change time for all events?` over the dimmed day view (`15B`), `yes` / `no` capsules.
- **`15E`** — `Change duration for all events?` over the dimmed day view.
- **`15F`** — `Change date for all events?` over the dimmed month view (`15A`).
- The prompt is a black 320 × 200 box on the rail (x = 40…360), radius 20, outlined in the swatch tone; the question centred at 22 pt; two 128 × 44 outline capsules below — `yes` left, `no` right. The view underneath is dimmed (0.55 scrim on the SVG, 0.28 opacity on its words). All three are variants of their views: `15B → 15D`, `15B → 15E`, `15A → 15F`.

**Status:** decided by founder; `scripts/paper.py` (calendar branch prompt overlay), `design/graph.json` nodes/edges, sheet regenerated.

---

## 2026-12-15 — The prompts say "in the series?", take two lines, and wear the theme's ink and box

**Decision, founder.** *"Say .. in the series? in the question box, make the text colors more cxonsistent color to our theme, and make the outline the same look as the boxcontainers on screen 6. also the text should take up two lines"*

- Wording becomes **`Change time for all events in the series?`**, **`Change duration for all events in the series?`**, **`Change date for all events in the series?`** — set on **two lines**, the break before `in the series?`.
- The prompt box takes the **frame-6 box container look**: the flat panel box fill (`_mix(sheetPlan, base, 0.955)`, `#0A0806`-like), a **0.5 pt outline in the unmixed swatch colour** `#DBAD8B`, radius 20, at 320 × 220 (x = 40…360, y = 328…548). The capsules share the swatch outline.
- Text is the **app's own ink** `#C9C9D2` (not the near-white page default) for the question and `yes` / `no`.

**Status:** decided by founder; `scripts/paper.py` (prompt overlay), sheet regenerated.

---

## 2026-12-15 — Prompt outlines at true hairline; `color.text` becomes the light grey everywhere

**Decision, founder.** *"the ouitlines also need to be the same thickness as the aforementioned boxcontainer lines, the boxcontainers i was mentioning have thinern lines. and lets change any/all bright white text, all around the app, to the light grey color you just changed that \"change time for all events\" text to"*

- **The prompt box and its capsules are drawn in an inline SVG overlay** at the separator's `0.5 pt` stroke — the same hairline as the frame-6 box containers. A CSS `border: 0.5px` snapped to a whole pixel in the browser, which is why it read heavier.
- **`color.text` becomes `#C9C9D2`** (was `#F2F2F5`): the app's bright white ink is now the same light grey the prompts use, wherever `color.text` is read — wordmark, sheets, calendar, Plans. The inline `#F2F2F5` ink fallbacks and the sheet glyph are updated to match. Page chrome (the workbench around the screens) is untouched.

**Status:** decided by founder; `design/tokens.json`, `design/tokens.md`, `Tokens.generated.swift`, `scripts/paper.py`, sheet regenerated.

---

## 2026-12-15 — The missing screens named and drawn: details, the states, the Shop

**Decision, founder.** *"now think critically about every screen that needs/could need to be made regarding the information we need to hink about in the calendar and system and the whole app. draw all, label, order correctly, explain why /what they are (in clear language) under them."*

**What was missing, critically, and now drawn:**

| Screen | What it is and why it is needed |
|---|---|
| **`14C` details** | `14B`'s `details` capsule had nowhere to go. This is the planet's full information as full-width rows — `Gate?`, `Time?`, `Duration`, `charge`, `score history ›` — one place for everything that does not fit on the calendar or the card, and the only route into the score history |
| **`16A` System, N = 0** | the first-launch state the canon names (PLAN undesigned #10): the sun, the counter at 2, no planets — what the app is the moment onboarding ends |
| **`16B` System, one spent planet** | a spent planet is a state every user hits daily (D-49, D-86): orbit and planet dimmed to 35 % while the sun and counter stay live |
| **`16C` month, empty** | December with no planets: the grid and the today ring only — the calendar before any plan exists |
| **`16D` day, empty** | the day timeline with nothing scheduled: the plain 15:00–midnight grid |
| **`17A` Shop** | the whole Shop tab (D-68): total points at the top — a `W` tile and the 64 pt gold numeral — and the log rows below, title left and points right, nothing between |
| **`17B` Shop, empty log** | the Shop with no log yet: total 0, the rule and no rows |

Order on the canvas follows the app: frame 14 (the planet's screens), frame 16 (the states the canon names — System, calendar), frame 17 (the Shop). Every new screen carries a plain-language note under it saying what it is and why.

**Named but deliberately not drawn** (and why): the camera and score gates — camera deferred by the founder (D-385), score is a typed field with no screen of its own; **Profile** — deferred by D-89; the **25-plan cap refusal** — waiting on the founder's words (Q-01); the **score-history sheet** — opens from `14C`'s last row, its content is the next thing to specify; the **launch fade / sync waiting / no-iCloud** states — waiting on `Q-21`/`Q-22` wording and the launch fade's timing; **Shop log-row variants** (photo / score / both / neither) and **photo deletion** — the next Shop detail.

**Status:** drawn as the assistant's critical inventory (D-250), notes in `scripts/paper.py`, nodes/edges in `design/graph.json`, sheet regenerated.

---

## 2026-12-15 — `16B`'s sun is the System's size, and a spent planet loses its colour as well as its light

**Decision, founder.** *"is there a reason why the sun is bigger on 16b than before? also lets not just make the planet darker when completed but also lose its saturation"*

- **The sun on `16B` was 66 pt radius** (the `sun.diameter` token, 132) where the born/System screens draw `avatar.diameter 56 × 1.35 / 2 = 37.8`. Fixed to the same `avatar × 1.35 / 2` — the System's own sun, as on `7A`/`12A`.
- **A spent planet is dimmed and desaturated**: the orbit + planet group is at 35 % opacity **and** passes through `feColorMatrix saturate 0.22`, so it loses its colour as well as its light when it has paid for the day (D-49, D-86).

**Status:** decided by founder; `scripts/paper.py` (spent branch), sheet regenerated.

---

## 2026-12-15 — The log row cases and the score-history sheet

**Continuation** of the critical inventory (D-407) — the two next surfaces it named.

- **`17C` Shop log rows** — the four content cases side by side: **photo + score**, **score only**, **photo only**, **neither** — full-width rows with a 44 pt photo thumbnail placeholder (44 × 44, radius 8, outlined in the faint), the title left and the points right in gold; `17A → 17C` variant.
- **`18A` score history** — opened from `14C`'s `score history ›` row: the planet's disc and the word `score history` as a sheet title, then one full-width row per throw — date left (`Dec 8`), points right in gold (`2`). `14C → 18A` tap score history, `18A → 14C` swipe back.
- **`18B` empty score history** — a planet with no throws yet: the header and nothing beneath it; a variant of `18A`.

**Status:** built as the assistant's continuation (D-250); `scripts/paper.py` (shop rows branch, history branch), `design/graph.json`, sheet regenerated.

---

## 2026-12-15 — The short wordings for the empty states and the cap refusal

**Decision, founder.** *"writr the wordings to be as short and clear as possible"*

Short and plain, lowercase, with full stops like the rest of the app's copy:

| Slot | Words | Where |
|---|---|---|
| `C-109` | `no throws yet.` | the Shop's empty log (`17B`) |
| `C-110` | `no scores yet.` | the score history's empty state (`18B`) |
| `C-111` | `saved on this phone only.` | the log's empty state when there is no iCloud account (`Q-22`) |
| `C-112` | `25 planets is the limit.` | the cap refusal at 25 planets (`Q-01`) |
| `C-113` / `C-114` | `complete` / `delete` | the cap refusal's two buttons |

`C-109` and `C-110` are drawn on `17B` and `18B`; the rest are in the register ready for their screens.

**Status:** decided by founder (assistant's drafts, per the delegation); `COPY.md`, `Copy.generated.swift`, `scripts/paper.py`, sheet regenerated.

---

## 2026-12-15 — The one-move view becomes a clickable skeleton of the app (`samples/ghost/move.html`)

**Decision, founder.** *"we need to 100% revamp the 'one-move view' sheet. the sheet should be emulating as close as reasonably possible to how the app would feel if it were actually usable, meaning, that the buttons to take to different screens etc should all send the user to the correct places etc. By 'Vasically' i mean that some of the various elements (scrollers, sliders, etc) should remian static and do not need to be made functional for this view sheet. the idea is to provide an accurate general idea/skeleton ofd the way the app moves in order for me to surface any inconsistencies, find inspiration, etc."*

- **`samples/ghost/move.html`**, generated by `scripts/paper.py` beside the sheet: one 402 × 874 screen at a time in a phone frame, with a small HUD showing the current screen id, a `back` button (history stack) and `?s=<id>` to open on any screen.
- **Hotspots are invisible until hover** (a faint outline) and navigate exactly as the canvas's `design/graph.json` edges do: `0A → 1A` by its own load, the `continue` capsules, the tab bar's four live tabs, every sheet row to its panel, panel options back to the sheet, the Calendar's day tap, the Plans rows and `details`/`score history`, the Shop, the score-history sheet, the prompts' yes/no, drag-create's ghost to `6A`. Tab bar: Calendar → `15A`, Plans → `14A`, System → `12A`, Shop → `17A`.
- **Static on purpose**: scrollers, sliders, toggles, swipes and drags are not wired — the sheet is a skeleton of movement, not a working app (a drag on the day's empty area is represented by a hotspot to `15C`).
- Verified headlessly: the full onboarding chain `0A → 1A → 2A → 3A → 3B → 3C → 4A → 5A → 6A → 6B → 6C → 6D → 6E → 6F → 7A → 8A → 8B → 8C → 9A → 10A → 12A → 11A → 12A → 15A → 15B → 15C` lands on every named screen, no page errors.

**Status:** decided by founder; `scripts/paper.py` (prototype output), `samples/ghost/move.html`.

---

## 2026-12-15 — The moving view gets a back button outside the screen

**Decision, founder.** *"add a button beside the top right (outside) of the screen that lets the user go back. in the normal uxui (post onboarding) this will ofc exist on-screen but right now it also needs a button outside od the screen to navigate"*

- **`samples/ghost/move.html`** now carries a `‹ back` button **outside the phone frame, beside its top-right corner**, fixed at `left: calc(50% + 214px); top: 68px`. It pops the click-history stack, is disabled when there is nothing to go back to, and `Esc` / `Backspace` also go back.
- The in-app back control for post-onboarding screens stays a design item for the screens themselves; the outside button is the prototype's own navigation.

**Status:** decided by founder; `scripts/paper.py` (prototype template), `move.html` regenerated.

---

## 2026-12-15 — The outside back button sits top-left, not top-right

**Correction, founder.** *"top left not top right"* — `‹ back` is fixed beside the frame's **top-left** corner (`right: calc(50% + 214px); top: 68px`).

**Status:** decided by founder; `scripts/paper.py`, `move.html` regenerated.

---

## 2026-12-15 — Hovering a hotspot outlines it and changes nothing else

**Decision, founder.** *"make it so that anything selectable in this doesnt change color,( the outline is good, but the buttons (including the screens where the whole screen is the button to progress) need to not change the color behind them when hovered over)"*

The prototype's `.hot:hover` keeps the **faint outline only**; its `#FFFFFF0D` background wash is removed, so a button — or a whole-screen hotspot — shows its edge and never changes the colour behind the text or drawing.

**Status:** decided by founder; `scripts/paper.py` (prototype CSS), `move.html` regenerated.

---

## 2026-12-15 — Prototype routes tightened; `5B` Gen text entry added; home button outside

**Decision, founder.** *"add a durable button on the outside to take the user back to the base localhost:8766. align the functional buttons more closely to their respective visual elements. also the button for description doesnt lead to the description entry screen but the Title entry and when I click the title section to try to add the title it does do anything/goes nowhere. also on the system screen(s) the card should not be attached to the sun but attached/accessed by clicking on the planet. on the system screen the ^gen button on the top should lead to 5a. also on 5a, the top portion of the screen should lead to 6a when clicked on. and the bottom 5a should lead to a text entry screen similar to 6c but in the correct visual language for screen 6. clicking on the upper half of the screen or either the sun or the planet on 7a should NOT move the user to 8a; only swiping up (right now we can represent that by a clikc on the bottom half of the screen)."*

- **New screen `5B`** (frame 5): Gen's text entry — the bottom of `5A` opens the measured iOS keyboard with `type something...` in focus above a blue-to-purple rule; the whole Gen screen behind goes out of focus exactly as `6C` blurs its sheet. `5A → 5B` tap the prompt; `5B → 6A` send; `5B → 5A` tap above. `5A → 12A` is removed (the top of 5A now leads to `6A`, the bottom to `5B`).
- **Prototype hotspot coordinates are measured, not guessed**: the sheet rows on `6A`/`6B`/`6D` now sit exactly on `Color`, `Gate?`, `Time?`, `charge`, `Description?`, `Title?` — Description → `6E`, Title → `6C`. Panel rows on `6H`/`6I`/`6L`/`6M`/`6N`/`6O`/`6Q`/`6R`/`6T` aligned to the drawn rows; `14B`'s details capsule, `14C`'s rows, `15A`'s grid, `15B`'s header and the tab bar follow the same rule.
- **System screens**: the card opens from **the planet** (centred (312, 301), lifted to (312, 181) on the arc screens) on `7A`, `7B`, `8A`, `8B`, `8C`, `12A`, `16B` — never the sun. The **`^ gen` mark** at the top of `12A` opens `5A`. On `7A`/`8A`/etc. only the **bottom half** advances (swipe up); the upper half, sun and planet do nothing else.
- **Outside the frame**: a durable **`⌂ base`** link beside `‹ back`, at the frame's top-left, going to `/` (`localhost:8766`), plus the earlier back button.
- Validated: every hotspot target exists; `6A→6C`, `6A→6E`, `5A→6A`, `5A→5B`, `7A→11A`, `12A→5A`, `16B→11A` all resolve; no page errors.

**Status:** decided by founder; `scripts/paper.py` (`kb` branch, `BEATS` 5B, prototype), `design/graph.json`, sheet and `move.html` regenerated.

---

## 2026-12-15 — The moving view, the canvas and the sheet are kept in agreement by a check

**Decision, founder.** *"ensure that what we build in the move canvas is logically and correctly reflected in our other workspaces like samples/ghost"*

- **`design/graph.json` gained a `tabbar` map** (`calendar → 15A`, `plans → 14A`, `system → 12A`, `shop → 17A`) — one home for the tab bar's destinations; the prototype's `tabs()` reads it from there.
- **Every hotspot the prototype offers is now a recorded edge**, and every named edge is offered: the sheet's Title/Description rows (`6A/6B → 6C/6E`, `6D → 6E`), the coloured sheet's gate/time/charge rows, the panel picks and returns (`6H→6M/6T/6J`, `6L/6M→6I`, `6O→6P` fixing the wrong `6M→6P`, `6P→6M`, `6R→6Q`, `6T→6I`), the planet-opens-card edges on every System screen (`7A, 7B, 8A, 8B, 8C, 12A, 16B → 11A`), `11A/11B → 12A`, `12A → 5A` gen, `13A`'s two ways, the prompt answers (`15D/15E → 15B`, `15F → 15A`), `15C → 15A`, `16C → 15B`, `16D → 15A`, `18B → 14C`, `6H → 6A`, `14A → 6A` new plan. Self-target hotspots were removed.
- **`scripts/check.sh` section 20** now fails if any hotspot target does not exist, any hotspot has no edge in `graph.json` (other than the tab bar map), any named non-variant edge has no hotspot in the moving view, or a tab target is missing. `check.sh` is clean.

**Status:** decided by founder; `design/graph.json`, `scripts/paper.py`, `scripts/check.sh`, `samples/ghost/index.html` and `move.html` regenerated.

---

## 2026-12-15 — Every swatch is selectable; the plan's colour is the chosen swatch everywhere, durably

**Decision, founder.** *"on 6b make it so that after the user selects a color (right now the only color to select other than the light blue is orange) and then the elements turn orange, when they click on a field and then return to the menu, the menu it returns to is 6b, not 6a, because the color change needs to stay durable throughout the dub creation process. also, big task: make it so all of the color swatches are selectable and function all the same ways as the orange one, everything the same except everything that turned orange (menus, planet, etc) should turn to the user's selected color. but following the same darkness/lightness and shading and everything else we hae going on."*

- **All ten swatches (`color.swatch.1…10`) are selectable** on `6A` and `6B`; choosing any of them sets the plan's colour. The orange `#DBAD8B` was only ever a representative: the plan's tone is **the chosen swatch**, and every element derived from it — the sheet surface and box fills, the outlines and dividers, the blurred backgrounds, every panel, the planet's body, shade, crown and ring, the arc/burst colour, and the planet's disc in Plans and Calendar — is the same mix of that colour toward the same targets at the same ratios (same darkness, lightness and shading).
- **Durable through the creation flow**: once a swatch is chosen the sheet is `6B`; closing any panel returns to **`6B`**, not `6A`. `6A` (light blue, no colour chosen) only shows before a choice, or when starting a new planet from outside the flow.
- **The selection ring follows the chosen swatch** on `6A`/`6B`.
- **In the prototype (`samples/ghost/move.html`)** the choice recolours every screen at runtime: colours derived from `#DBAD8B` are mapped by the same derivation (mix toward black, `#2A0A0D`, `#30261F`) to the chosen swatch; the swatch discs themselves keep their own colours. The static sheet still draws the orange representative — the moving view demonstrates the dynamic behaviour.
- In the build, `color.sheetPlan` is therefore read as *the selected swatch's colour*, derived at runtime the same way the orange token was; token values stand as the representative.

**Status:** decided by founder; `scripts/paper.py` (prototype swatch hotspots, recolouring, durable sheet), `move.html` regenerated.

---

## 2026-12-15 — The gate panel starts empty and grows a row per chosen gate

**Decision, founder.** *"also on 6q, the gate? menu should actually start only with the 'select' button to open to the 6r menu, no "camera" option already selected. and then when the user clicks on the select button to access 6r for the first time, none of the options should be blank, and the n when any of them are selected they should return their RESPECTIVE text (not only camera) to the middle section of what is currently 6q. and then the select button will still work as intended where it will bring up 6r (with the button that had already been selected darkened) but the other 2/3 buttons are available for selection and when pressed, add a new section under the first gate. the select section will move down to make room."*

- **`6Q` starts empty**: title `Gate?` and only the `select` field — no gate set. `select → 6R`.
- **`6R` offers all three** (`camera`, `comment`, `score`), none disabled on first opening. Choosing any returns **its own word** into the chosen row of `6U` — the prototype substitutes the selected word, so any of the three works, not only camera.
- **The panel grows**: `6U` (one gate + `select`), `6V` (two gates + `select`, moved down), `6Y` (all three set). `select` reopens the menu with the chosen gate(s) darkened: `6W` (one darkened), `6X` (two darkened). New edges: `6R → 6U`, `6U → 6W`, `6W → 6V`, `6V → 6X`, `6X → 6Y`, and the ✕ removals `6U → 6Q`, `6V → 6U`, `6Y → 6V`; the stale `6R → 6Q` edge removed.
- The prototype marks used options dark by word, and resets the gates when a new planet starts from outside the creation flow.

**Status:** decided by founder; `scripts/paper.py` (panels, `BEATS`, prototype), `design/graph.json`, sheet and `move.html` regenerated, check clean.

---

## 2026-12-15 — `8C`'s continue leads to `7C`, the 7A System with the planet greyed out

**Decision, founder.** *"ater hitting continue on 8c it goes blank, to a 9a screen. it should go back to a variant of 7a where the planet's saturation is greyed out"*

- **New screen `7C`** (frame 7, a variant of `7A`): the System after the throw — sun, counter, and the planet **greyed out** (saturation 0, opacity 0.5). `8C → 7C` is the `continue`; the old `8C → 9A` edge is removed. `7C → 12A` on a tap (best logic back to the main System).
- `7C` is drawn by the `spent` branch in its `grey` mode; `16B` keeps the dimmed-and-desaturated spent planet for the daily spent state.

**Status:** decided by founder; `scripts/paper.py` (`spent` grey mode, `BEATS` 7C, prototype), `design/graph.json`, sheet and `move.html` regenerated.

---

## 2026-12-15 — The sheet's `Gate?` row carries the chosen gate word(s)

**Decision, founder.** *"your recent changes to 6q gate screen system etc were perfect, i just need you to add the gate(s)/(word label of the gate) of whatever gates the user selects to replace the 'select' text on the right side of the "Gate?" section"*

- In the prototype, choosing gates in `6R`/`6W`/`6X` replaces the right-hand value of the **`Gate?` row on the sheet (`6A…6F`)** with the chosen gate word(s) — `camera`, `comment`, `camera score`, or all three — instead of `select`; clearing/resetting the new planet restores `select`.
- Three words drop to 17 pt so they sit inside the row's 80 pt; one or two stay at 22 pt and wrap if needed.
- The gate screens (`6U`, `6V`, `6Y`, `6W`, `6X`) now count as part of the creation flow in the prototype, so the chosen colour and gates persist when the sheet is returned to.

**Status:** decided by founder; `scripts/paper.py` (prototype), `move.html` regenerated.

---

## 2026-12-15 — Penalty and goal selections work; every sub-menu has an on-screen back chevron

**Decision, founder.** *"make the "all lost" button to select the penalty options functional as we have planned it to be. same with the goal section buttons. and in all sub/sub-sub menus, add a button in the top left of the screen to go back to the previous screen the user was on"*

- **Penalty**: `6N`'s `all lost` sets the penalty and returns to `6M`; `custom` opens `6S`, and closing `6S` sets the penalty to `custom` and returns to `6M`. The repeat panel's `Penalty:` row shows the chosen word. (`6N → 6M` and `6S → 6M` added; `6S → 6A` removed.)
- **Goal**: `6O`'s unit opens `6P`; picking `day`/`week`/`month`/`year` sets the unit and returns to `6M`, updating the `Goal` row (`1x / month`), the `6O` value, and darkening the chosen unit in `6P`.
- **Back chevron in every sub/sub-sub menu**: a 0.5 pt two-stroke chevron drawn at the screen's top-left outside the panel box (`M 38 34 L 27 46 L 38 58`) on every panel `6G`–`6X`; in the prototype its hotspot (`16,22,36,48`) calls the history back so it returns to whatever screen the user came from.
- Choices reset when a new planet starts from outside the creation flow.

**Status:** decided by founder; `scripts/paper.py` (panel branch chevron, prototype state/routes), `design/graph.json`, sheet and `move.html` regenerated, check clean.

---

## 2026-12-15 — Sub-menu choices sync through one declarative state; goal unit fully durable

**Decision (assistant audit, from the founder's task).** *"fix the goal unit selection so 6P sets `day`/`week`/`month`/`year` and returns to 6M with the unit shown in the Goal row and reflected in 6O's button too… audit every other sub-menu option for a choice that fails to reflect on the button or section it belongs to."*

- **One state object and one `applyChoices()` sync** in the moving-view prototype: colour, gates, penalty, goal unit, duration, time mode, due-date toggle and the custom-penalty switches all live in `state`; every screen control is derived from it. `resetChoices()` clears them when a new planet starts from outside the creation flow.
- **Goal unit (`6M` / `6O` / `6P`)**: the `6O` unit button was being overwritten on the blurred sheet's `Gate?` row because the selector matched the background copy. It is now scoped by `data-role="goal-unit-btn"`; `6M`'s unit uses `data-role="goal-unit"`; `6P` marks the unit in force dark, and all four rows (including the current unit) set the unit and return to `6M`. The `6O` unit hotspot now covers the whole button.
- **Duration (`6T` / `6H` / `6I`)**: choosing a duration sets `state.duration`, updates the `Duration` row on both `6H` and `6I`, marks the chosen option dark in `6T`, and returns to the time panel it was opened from (due-off `6H` or due-on `6I`).
- **Time segment, due-date toggle and the sheet (`6H`, `6I`, `6L`, `6M`, `6A…6F`)**: the one-time hotspot on `6L`/`6M` now sits on the left half of the segment (it was over the repeat half); the repeat half opens `6M`; the due-date toggle is remembered; the sheet's `Time?` row shows `one time` or `repeat` and reopens whichever time panel the remembered choices call for. New recorded edges: `6A/6B → 6M`, `6A/6B → 6H`, `6M/6L → 6H`, `6T → 6H`.
- **Gates**: the `✕` on a chosen gate pill in `6U`/`6V`/`6Y` now removes that gate from state as it returns to the shorter panel; reopening `6R` also darkens any gate already chosen; the sheet's (and panels' blurred) `Gate?` row follows the remaining gates.
- **Custom penalty (`6S`)**: its two toggles are now clickable and stay on `6S`; they persist in state and reset only with a new planet. The `Penalty:` row on `6M` shows `all lost ▾` or `custom ▾`; `6N` darkens the penalty in force.
- **Left as design decisions** (not wired): `6J`/`6K` date/time pickers have no selectable day/wheel hotspots yet; `6G` charge wheel has no selectable charge options (drawn 1/2 only); `6S`'s percentage slider has no step/range interaction and its value is not surfaced on `6M`.

**Status:** decided (assistant audit); `scripts/paper.py`, `design/graph.json`, `samples/ghost/index.html` and `move.html` regenerated; `scripts/check.sh` clean.

---

## 2026-12-15 — Option A built: the semantic mockup copy (`samples/mockup/`)

**Decision, founder.** *"lets continue with your option a recommendation, do everything to build it in the most robust way"* — after research on prototype architectures, Option A: semantic action regions on the drawings + one reducer state + DOM hit-testing, in a separate copy leaving `samples/ghost/move.html` intact.

- **`scripts/paper.py` now emits `data-act` action regions** (`<div class="act" data-act="…">`, hidden on the sheet) inside the drawing branches where the geometry is already known — no coordinate map exists: tab bar (`tab:<name>`), continue capsules (`continue`), sheet rows (`sheet:gate|time|charge|description|title`, `save`), each of the ten swatches (`colour:#hex`), every panel row (segments `time-mode:*`, toggles `toggle-due/streak/custom-day/custom-pct`, `gate-select/pick/remove`, `duration:*`, `penalty:*`, `unit:*`, `open-*`), the panel back chevron (`back`) and outside (`panel-outside`), Plans rows/capsules (`new-plan`, `plan-row`, `details`), Calendar cells/header/prompts/drag-create (`goto:*`, `prompt:*`, `today`), System planet (`goto:11A`), gen mark (`goto:5A`), swipe-up halves, etc. Copies of the blurred sheet behind panels have their `.act` elements stripped so decoration never answers a click.
- **`scripts/mockup.py` + `scripts/mockup.js`** generate `samples/mockup/index.html`: the same figures and CSS, a ~250-line dependency-free runtime with one state object (`choice`, `gates`, `penalty`, `goalUnit`, `duration`, `timeMode`, `due`, `streak`, `customDay`, `customPct`), one delegated click listener on `[data-act]`, one `reflect()` that syncs every derived label/selector/colour/ring/option across all screens, graph tabbar map and continue-edge lookup, a history back stack (`‹ back` outside top-left, `Esc`) and `⌂ base` home link. `?s=<id>` deep links.
- **`scripts/check.sh` section 21** verifies every `data-act` token is a known action, every `goto:`/`tab:` target exists, and no coordinate hotspot map exists (`const HOT`) in the generated mockup. `samples/index.html` links the new copy beside `move.html`.
- Verified with real mouse clicks: swatch → `6B`, gate row → `6Q`, select → `6R`, option → `6U`; colour recolour, gates, duration, goal unit, penalty, custom toggles, tabs, Plans/calendar/history routes and `8C → 7C` all work; no page errors; check clean.

**Status:** decided by founder; built and committed. `samples/ghost/move.html` left untouched for comparison.

---

## 2026-12-16 — The sheet's Time? value; the repeat panel rebuilt with Specific day(s)?, Days, and a separate Streak box

**Decision, founder.** *"we need to adjust what should appear next to the Time? Field on the planet create screen... if 'one time' is selected without a due date, 'anytime' should appear... if 'due date' is turned on, then the date and time the planet is due should appear... for our edits on the repeat side... below the title section but above/on top of the other sections we need to add a section containing a 'Specifc day(s)?' toggle. when that toggle is turned off, the goal and penalty sections will still be there... if the toggle is turned on then the 'goal' field will be replaced by a 'Days' field section that when clicked on, will offer a menu (horiontally arranged MTWTFSS letters) with any number or combination of days able to be selected. penalty section will stay the same on either. ... the Streak toggle section should have its own boxcontainer with its top at y=7.5, same style as the others. the streak toggle wont actually change anything about the contents above it. if the specific days toggle is turned off, the user's 'goal' (1x per week etc)should be displayed next to the Time? field. if specific days is turned on, then the day(s) that it is set for should be displayed (the 3/4 letter format ie mon, tues if less than 3 days a week were chosen but if 4+ days a week were chosen just use the first letters). then if the streak toggle is turned on, a fire emoji should appear to the left of whatever appears on the right of the Time? field section."*

**Time? row on the sheet (`6A…6F`)**, driven by state in the mockup:
- `one time` + due date off → **`anytime`** (`C-115`);
- `one time` + due date on → **`Dec 8 · 11:59 pm`** (the due date and time);
- `repeat` + Specific day(s)? off → the goal, e.g. **`1x per week`**;
- `repeat` + Specific day(s)? on → the chosen days: fewer than 3 days in 3/4-letter form (`mon, tues`), 4+ as first letters (`M T W T F S`);
- **streak on → `🔥 ` prefixed** to whatever the value is; off → no fire.
The static sheet default is `Dec 8 · 11:59 pm`.

**The repeat panel rebuilt** (`6M` specific off, `6L` specific on):
- New row below the title/segment: **`Specific day(s)?`** toggle (`C-116`). Off: Goal (`1x / week`) and Penalty as before. On: Goal is replaced by **`Days`** (`C-117`) showing the chosen days; Penalty stays.
- New screen **`6Z`**, the days menu: title `Specific day(s)?`, horizontal **M T W T F S S**; any combination selectable (selected circled); `6L → 6Z` on the Days field, `6Z → 6L` on outside.
- **The Streak toggle now sits in its own box container**, top at **y = 7.5**, same box style, below the main box — and it changes nothing above it (the old locked Goal/Penalty are gone; `6L` is no longer a locked variant but specific-days on). Streak on/off is reflected in the sheet's Time? value via the fire prefix.
- Mockup state gains `specificDays`, `days`, `goalCount`, `streak`; actions `toggle-specific`, `open-days`, `day-toggle:<i>`; `toggle-streak` no longer changes screen. Graph edges: `6M ↔ 6L` (Specific day(s)?), `6L → 6Z`, `6Z → 6L`.
- Copy added: `C-115 anytime`, `C-116 Specific day(s)?`, `C-117 Days`.

**Status:** decided by founder; `scripts/paper.py`, `scripts/mockup.js`, `design/graph.json`, `COPY.md`, sheet and mockup regenerated; check clean.

---

## 2026-12-16 — Menu audit: gate flow, history, prompts, days rules, and the Goal wheel wired

**Founder answers.** Exactly **3 selected days** show initials (`M W F`); 1–2 show names. **No days selected is allowed** — when the last day in the Days menu is deselected, **Specific day(s)? turns off** and the repeat panel returns to Goal (6M); pressing Specific with no days opens the Days menu and the first selected day turns it back on. The **Goal count wheel on 6O is wired 1–7** (tap upper/lower number or mouse wheel; reflected on Goal row and sheet Time? value). An **outside tap on a yes/no prompt dismisses to its parent screen** (15D/15E → 15B, 15F → 15A) and blocks the dimmed controls.

**Fixed from the audit:**
- **Gate flow**: `gate-select` now opens the right menu by count (`0 → 6R`, `1 → 6W`, `2 → 6X`); picking an already-chosen option is a no-op (stays on the menu); removal acts are emitted by row index (`gate-remove:0/1/2`) so removing a gate chosen out of static order removes the right one.
- **Repeat panel returns**: Penalty (`6N`) and custom penalty outside (`6S`) return to the repeat variant actually open (`6L` when Specific day(s)? is on, else `6M`); graph edges updated, stale `tap Streak` triggers replaced by `tap Specific day(s)?`.
- **History cleanliness**: `time-mode`, `toggle-due`, and `toggle-specific` no longer push history (they are states of one panel, so `‹ back` no longer lands on a contradicting variant). `new-plan` clears history.
- **Date and time rows are live**: tapping the date on `6H`/`6I` opens `6J`, tapping the time opens `6K`.
- **Prompt scrim + layering**: prompts now have a full-screen `prompt:outside` region; action layering is explicit (base 6, tab bar 7, prompt scrim 8, prompt answer 9), so prompts block tabs/underlying controls, `13A`'s tab bar beats its whole-screen gestures, and `10A`'s visible tab bar is live.
- **Deep links**: `?s=` seeds state consistent with the target (`6H` due off, `6L/6Z` repeat + specific, `6M…6S` repeat, `6U/6W` camera, `6V/6X` camera+comment, `6Y` all three, `6S` custom penalty).
- **Cleanup**: `6Z` added to the panel list; dead duplicate `sheet:*` reducer cases removed; Goal count displayed from state (`goal-count` role) on 6M.
- **Verified**: title/description row clicks on 6A (save region does not overlap); gate pick/remove orders; penalty return from 6L; due/repeat/specific back behaviour; empty-days toggle-off; 3-day initials; Goal wheel 1–7; prompt outside; tab clicks on 13A/10A; check clean.

---

## 2026-12-16 — New iOS app workspace: native controls, fully connected, old workspace kept

**Founder.** *"build an entirely new version of the app (accessed through the main planetc design workspace menu. dont delete the old, just build something new... prioritize using apple's ios tools, buttons, styles etc etc etc as much as possible. make everything we've built connect in a functional way and every slider, etc needs to be working with apple's tools and styles. if you need to, build it in swift and render."*

**What was built.** A separate workspace at `ios-app/`, linked from the main menu as **iOS app → New build — native controls, every flow connected**. The old sheet, mockup, render pass and calendar lab are untouched.

It is an interactive single-file iOS-styled build using native form controls and iOS visual language (SF-style type, grouped inset lists, 12 pt cards, translucent tab bar, sheet with grabber, system blue/green/red/gold, segmented controls, switches, steppers, sliders, native date and time pickers, selects and text fields). Chosen over a Swift render because the founder needs every control working interactively; the existing Swift render path remains for the reference pass.

**Connected and working:**
- **System** — live sun + planets from state, points counter, score history screen.
- **Plans** — list from state, 25-plan limit, detail screen, edit, delete.
- **Create / edit sheet** — 10 colour swatches; Camera/Comment/Score gate switches; one-time vs repeat segmented control; native date/time pickers; duration slider (15–120 min, live label); Specific day(s)? switch with M T W T F S S chips and the empty-selection rule (last day off turns Specific off and restores Goal); Goal stepper 1–7 + unit select; Streak switch; penalty select + custom `day(s) missed` / `% points lost` switches and 5–100% slider with live label; Charge stepper 1–10; Title/Description; Cancel discards, Save/Add persists to localStorage.
- **Calendar** — month grid with prev/next, today, colour marks from real events, month/day segmented control; day timeline 15:00–24:00 with event blocks, greyed past, now line, tap event to edit, drag on the timeline to create a timed plan, Add event button.
- **Shop** — live points balance, working purchase buttons, purchase log.
- **Persistence** — state survives reload under `planetc.ios.v1`.

Verified with headless Chromium: create with repeat/specific days/streak/custom penalty, empty-days toggle-off, goal stepper, duration and percentage sliders, save/detail/edit/delete, calendar marks/day events/drag-create/edit, shop purchase, reload persistence; no console errors. Decision count 426; check clean.

---

## 2026-12-16 — D-426 rejected; iOS app rebuilt faithful to the canonical screens (D-427)

**Founder.** The first iOS-app attempt changed what was built ("System tab needs to be in the middle... contents of this tab are not even close... same goes for most of the 'ios app' attempt").

**D-426 is superseded.** `ios-app/` has been rewritten from the canonical truth (`scripts/paper.py`, `samples/ghost/figures.json`, `scripts/mockup.js`, `design/graph.json`, DECISIONS through D-425), not from a generic iOS template. The old sheet, mockup, render pass and calendar lab remain untouched.

**Now matching the canonical design:**
- **Tab bar:** five columns in canonical order — Calendar, Plans, **System (centre)**, Shop, Profile — with the canonical hairline bar and glyph-only marks. Profile remains deferred (D-89).
- **System (12A/16A/7C):** no heading, no grouped list, no shop rows. Black ground, `gen` chevron mark top centre → 5A, `W` tile + gold counter top-right, sun at (201, 298) r=37.8 with the canonical radial lighting, tilted orbit ellipse (rx 130, ry 54.6, −18°), planets r=25 from plan state (first at the canonical 311.955, 301.123), planet tap → 11A/11B card (title, description, Due/Goal line, gate, charge `W`). 7C greyed planet (saturate 0, opacity .5).
- **Onboarding:** 0A wordmark, 1A premise copy, 2A "You're the star" + five colour discs, 3A/3B/3C dub sequence (sun, W diamond, drop, counter), 4A swipe-down copy + purple glow, 5A Gen intro copy + prompt, 5B typing with keyboard platter → 6A.
- **Plan sheet 6A–6F:** canonical 320 × 500 form box at x=40, y=94 with `Color:` (10 swatches in the two-row canonical positions), `Gate?`, `Time?`, `charge`, `Description?`, `Title?` rows; title/description are real editable native text fields; save → 7A (planet born) → arc sequence → 7C → 12A.
- **Panels 6G–6Z:** canonical panel shapes/titles/row layout/positions over the blurred sheet: 6H/6I Time with iOS segmented one time/repeat, due-date switch, live date/time values, Duration → 6T; **6J interactive mini calendar**, **6K three-column time wheel** (hour/minute/ampm, tappable), 6M/6L repeat with Specific day(s)? switch, Goal/Days row, Penalty, separate Streak box at y=574; 6Z days M T W T F S S with the empty-selection rule (3+ days initials, 1–2 names); 6N/6S penalty with working native percentage slider (10–90, value above) and switches; 6O goal wheel 1–7 + 6P units; 6G charge wheel 1–10; 6Q/R/W/X/U/V/Y gate add/reopen/remove flow; 6T durations.
- **Plans 14A/B/C:** `Plans` + `new plan` capsule; full-width 80 pt rows from y=134 with disc, title, description, gate marks, `W` badge + charge; 14B disc/title/`details`; 14C rows Gate?/Time?/Duration/charge/score history → 18A.
- **Calendar 15A/15B/15C:** `December` / `Dec 8` headers, Today capsule, Monday-first 7-column grid with today ring and plan-derived marks (pending/hit/missed), day timeline 15:00–24:00 with hour rules, event blocks (colour fill/stroke/bar, tick on hit), 20:00 now line; drag empty timeline to create (opens sheet prefilled); drag an event for time or duration → exact `Change time/duration for all events in the series?` prompt with yes/no applying, prompt scrim blocks underlying controls.
- **Shop 17A/B:** total block with `W` tile + gold numeral (points derived from history), divider, log rows; empty `no throws yet.` — no invented products/purchases.
- **Score history 18A/B:** disc + `score history`, dated rows with gold points, empty `no scores yet.`
- **Connected state:** plans drive System planets, Plans rows, cards, calendar events/marks and details; history drives points shown on System and Shop; create/edit persists in localStorage.

Verified headless: onboarding, sheet/panels (gate add/reopen/remove, repeat/days/empty rule, goal/charge wheels, time wheel, date picker, duration, penalty slider 50→70), save → 7A → arcs → 7C → 12A, five tabs with System centre, Plans/14B/14C/18A, calendar day events + drag-create + event move prompt, Shop, card 11A; no console errors, check clean.
