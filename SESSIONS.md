# Sessions

Append-only. One row per working session. The **Outcome** column says what changed
in the repo; the decision range is the durable record.

| Date | Topic | Decisions | Outcome |
|---|---|---|---|
| 2026-11-23 | Bootstrap, then undo | D-1…D-6 | Web scaffold built, then deleted; all technical decisions voided |
| 2026-11-25 | Stack, description, feedback protocol | D-7…D-44 | SwiftUI / iOS 26 / Codemagic chosen; founder's 9-screen description recorded; economy, targeting, lifecycle; feedback protocol fixed |
| 2026-11-26 | Gap hunting, then the model | D-45…D-93 | Two planet classes; day boundary; payout once per day; the 1×/1.5×/2×/3× ladder; gates as ritual; calendar as plans-with-marks; the 25 cap; logs; edition and deletion rules. Model closed |
| 2026-11-26 | Design phase method | — | `PROCESS.md` §2c: five artifacts, statuses, elicitation protocol. `research/TIME.md`, `HAPTICS.md`, `SHIPPING.md` |
| 2026-11-26 | The gesture | D-94…D-99 | Onboarding never replays over restored data; the gesture is swipe · hold · aim · swipe · gate · swipe; a gate opens only when payment is still owed; backgrounding cancels the throw; camera full-screen vs keypad sheet; the dub stalls part-way and resumes |
| 2026-11-26 | Housekeeping | — | Repo published private; `PROGRESS.md`, `README.md`, `COPY.md`, `EDGE-CASES.md`, `INVARIANTS.md`, `THIRDPARTY.md`, `SESSIONS.md` brought in line with 93 decisions |
| 2026-11-26 | Gesture and gates | D-94…D-99 | `swipe · hold · aim · swipe · gate · swipe`; no gate when a planet pays nothing; backgrounding cancels; two gate treatments |
| 2026-11-26 | Writing directives | — | Moved to the **global** `~/.pi/agent/AGENTS.md` — a project file only loads inside its own directory, which is why a fresh session ignored them. §2c here is now a pointer |
| 2026-11-27 | The design-phase plan, and an audit of the canon | D-100 | `PROCESS.md` §2d: eleven work packages, the readiness bar for lifting D-23, and the D-23/D-40 deadlock with three exits. Audit findings: stale decision counts, stale statuses, no schema invariants, no state or device matrix, `COPY.md` at 33 strings. `PROGRESS.md` Next rewritten to the package order. Second pass corrected the losers in place: the truth table's D-2/D-3/D-4/D-5/D-6 rows, the 20 s death, the flat 1.5×, `PLAN` §2's "1 per dub, always" and "always names the planet", §2b's duplicate payout row, and two closed questions still billed as open. D-101 resolves INV-010 against the onboarding script. D-102 interleaves copy with structure; D-103 records that the founder writes the copy and takes the design decisions. `INVENTORY.md` opened as artifact 1: 83 surface × state rows |
| 2026-11-27 | Process review, workplan, element ledger | — | `PROCESS-REVIEW.md`: the eleven-package plan audited against the playbook, Apple's HIG, the DTCG token spec and the spike/ADR/Shape Up literature; six defects (no reachable `done`, tokens after the surfaces, copy asked for blind, the judgeable artifact after the judgements, three homes for open, drifted counts) and a proposed method. `WORKPLAN.md`: seventeen sessions S0–S16 over five zoom levels (L1 surface · L2 region · L3 element · L4 micro-part · L5 state and behaviour) and six instruments (rule · board · question · wireframe · token · SwiftUI sample), with every rule hole and micro-detail mapped to the session that closes it. `USER-FACING.md`: the ledger seeded at 172 rows — 10 regions, 61 elements, 44 micro-parts, 57 behaviours, 19 flagged rule hole — each with its session. `samples/` gitignored as the browser-board harness. Adopted at the end of the session as D-104…D-108: D-23 narrowed (one throwaway spike, one built reference screen), seven artifacts with a readable definition of done, the session order with the language frozen first, copy split by length-determinacy with the founder writing every word, one register and two scripts. `PROCESS.md` §2c/§2d rewritten to method; `WORKPLAN.md` is now the plan; `README`/`PROGRESS` point at it |

## Rule

- Add one row per session, in the same commit as the change it describes.
- The decision range is the record. Do not restate decisions here.
- `PROGRESS.md` is updated in the same session.
