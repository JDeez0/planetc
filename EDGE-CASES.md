# Edge cases

Named hard cases, each with the expected behaviour and the decision that sets it.
Status: `planned` · `tested` · `waived`, plus `open` where no decision exists yet.
No test harness exists yet (D-23), so no row is `tested`; a row left `open` is a
question, not a case.

A row here is a **case the code must handle**. A row in `INVARIANTS.md` is a **truth
no single screen can see**.

## Time — decided

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-TIME-001 | A throw at 00:00:01 | Counts as the new day. Day = local calendar date, starts at midnight, no setting | D-50 |
| EC-TIME-002 | A repeating planet hit today, app reopened tomorrow | Not dimmed. The dim is computed from `lastPayoutDay == today`, so nothing runs at midnight | D-49, D-58, D-86 |
| EC-TIME-003 | Device timezone changes between two throws | The day key changes with it. `today` is always the device's current zone | D-9, D-50 |
| EC-TIME-004 | Device clock set backwards to re-earn a day | **Undecided.** No server exists; every mitigation is a trade | open |
| EC-TIME-005 | A streak broke overnight while the app was closed | Nothing is stored to update. The streak is recomputed on read, and the planet stays unflashed until touched | D-51, D-60, D-64 |

## Time — policy not yet written

| ID | Case | Expected | Status |
|---|---|---|---|
| EC-TIME-010 | DST spring-forward: a 02:30 slot does not exist | Policy is the assistant's and now has names (`BUILD.md` §5.2): **`.nextTimePreservingSmallerComponents` + `.first`**, so 02:37 shows 03:37, no warning, throw unaffected (INV-012). `.nextTime` — Apple's default — would collapse 02:37 to **03:00**, and `Calendar.date(from:)` cannot express either choice, so it is banned as the slot-to-instant route | open — recommendation made, decision not yet recorded |
| EC-TIME-011 | DST fall-back: 01:30 happens twice | **`.first`** — the slot shows once, on the earlier occurrence, because the second is not a different plan. A day key is a `(y,m,d)` triple, so neither occurrence creates a second day (INV-014) | open — recommendation made |
| EC-TIME-012 | A monthly plan on the 31st, in February | **Waived — moot.** `repeat` is `off / daily / weekly` only (D-82); no monthly rule exists, so there is no `BYMONTHDAY` case | waived |
| EC-TIME-013 | 29 February on a yearly rule | **Waived — moot.** No yearly repeat in v1 (D-82) | waived |
| EC-TIME-014 | Locale week start (Sunday vs Monday) | **Open for the month grid**, not for the rule engine: `Calendar.firstWeekday` is locale-derived and **settable** (`PROCESS.md` §2, `research/TIME.md` §weekdays), so the question is whether the Calendar grid follows the device locale or is pinned. Decided in WP-6 | open |

## Payout — decided

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-PAY-001 | Second throw at the same planet, same day | Pays 0. The throw is allowed and still logged | D-63, D-67 |
| EC-PAY-002 | First throw at a streak planet | Pays 1× on day one of any streak | D-85 |
| EC-PAY-003 | Streak reaches exactly 7 / 30 days | Steps to 2× / 3× on that day's throw | D-81 |
| EC-PAY-004 | Streak breaks | Multiplier drops to 1×, not 1.5×; rebuilds through 1.5× at 2 days | D-83 |
| EC-PAY-005 | Weekly planet | Pays flat 1, forever. No streak, no multiplier | D-82 |
| EC-PAY-006 | Two hundred throws at the sun in a minute | Pays 200. The sun is never spent and never dims | D-73 |
| EC-PAY-007 | A lifetime total after many 1.5s | Ends in `.0` or `.5`, never `.25`. Stored as integer half-points | D-59 |
| EC-PAY-008 | Best case for planet-sourced points in one day | 25 planets × 3 = **75**, and only if all are 30-day streaks | D-76, D-81 |
| EC-PAY-009 | Streak toggle switched on today for a planet hit yesterday | No streak yet. Streak counts consecutive days with a first throw | derived |

## Planets — decided

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-PLAN-001 | One-shot planet receives its dub | Grey → shrink 2 s → gone → flash → counter. Card leaves Plans | D-33, D-34, D-35 |
| EC-PLAN-002 | Repeating planet receives its dub | Plays the sun's hit animation, then dims until tomorrow. Nothing accumulates | D-49 |
| EC-PLAN-003 | 26th planet attempted | `new plan` refuses and asks the user to free one. The only refusal in the app | D-76, D-79 |
| EC-PLAN-004 | Planet deleted after receiving dubs | Card and planet go; log rows stay, with the planet's name as it was | D-71 |
| EC-PLAN-005 | A repeating planet's repeat switched to off | Becomes one-shot: the next dub completes it. Past dubs unchanged | D-72, derived |
| EC-PLAN-006 | A planet retitled | Past dubs keep the old title. History is frozen | D-72 |
| EC-PLAN-007 | An undated planet exists | Sorts above every dated one in Plans | D-65 |
| EC-PLAN-008 | A plan scheduled Tuesday is hit on Sunday | Allowed. The calendar mark sits on Tuesday and states that it was hit on Sunday | D-70, D-78 |

## Throwing — decided

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-THROW-001 | Gate abandoned at the camera | The whole throw is cancelled: no dub, no photo, no score, no point, no log row | D-66 |
| EC-THROW-002 | Gate abandoned at the keypad, after the photo | Same. The photo is discarded with the throw | D-57, D-66 |
| EC-THROW-003 | Throw at a planet already spent today | Allowed, selectable in the arc (dimmed), pays 0, still logged | D-86, D-67 |
| EC-THROW-004 | Throw at the sun without holding | Pays 1. The arc never appears | D-73 |
| EC-THROW-005 | Score keypad submitted empty | **Parked with the keypad** (process correction, 2026-12-07). The claim — that 1–999 with no zero key makes an empty submit impossible — holds only while the score is typed after the throw, which the founder has put in doubt | D-62, parked |
| EC-THROW-006 | Camera gate with the device camera denied | A full-screen state: one line (C-055) and one button that opens Settings. The only blocking state in the app — the throw cannot proceed and the screen says so rather than offering a keypad that could never complete | D-198 |
| EC-THROW-007 | Camera gate, permission not yet asked | The system's own alert appears when the first `AVCaptureDeviceInput` is created — not before — and it does not block the thread. Behind it is the gate's own frame, never a black preview (a black preview also means *denied* and *session not started*, so it cannot be the state) | `API.md` §6, `BUILD.md` §4 |
| EC-THROW-008 | Camera gate with no camera at all (simulator, a render) | A normal drawing state, not an error: the gate frame renders without a preview, so S5 can be judged | `BUILD.md` §4 |
| EC-THROW-009 | Shutter pressed, image not yet returned | The image arrives from an asynchronous delegate callback — `didFinishProcessingPhoto` — so a step exists between shutter and the next screen whether or not one is designed. It cannot be skipped | `API.md` §6, Q-14 |

## Data

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-DATA-001 | Device has no iCloud account | Undesigned. `CKAccountStatus.noAccount` must be handled; a hang is a 2.1 rejection | open |
| EC-DATA-002 | Reinstall: onboarding replays over restored data | **Closed.** The flag travels with the data, so a reinstall over restored data skips onboarding; a device with no iCloud account replays it, which is the only remaining path | D-92, D-94 |
| EC-DATA-003 | Two devices, one offline, both throw | Originals are iCloud records; last writer wins is **unverified** | open |
| EC-DATA-004 | A log row whose planet was deleted | Renders the snapshotted name. No dangling reference | D-71 |

## Log

| ID | Case | Expected | Source |
|---|---|---|---|
| EC-LOG-001 | A day with 200 sun throws | One collapsed row, expandable to 200 individual rows with times | D-80, D-84 |
| EC-LOG-002 | A dub carrying both a photo and a score | One row, both attachments reachable | D-53, D-54 |
| EC-LOG-003 | A photo that should be deleted | No path exists yet. Required for submission | D-52, open |
