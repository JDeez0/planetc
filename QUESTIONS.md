# Questions — one register, one home

Every open question in the project, in one table. `PROGRESS.md`, `PLANNING.md` §8 and the
`gap` rows in `INVENTORY.md` point here; none of them keeps its own copy.

**Status:** `open` · `answered` · `deferred` · `waived`. Nothing is `answered` without a
`DECISIONS.md` entry or a value in `design/tokens.md` — a verbal answer is not an answer.

**Session** is the one that cannot proceed without it (`WORKPLAN.md`). A question with no
session is a question nobody owns.

The recommendation column is the assistant's, not a decision. It exists so the question is
never presented as a blank page.

---

## The founder's — meaning, wording, and what the app says

**The voice is not asked about** (D-39, founder: 27 Nov). Nothing here asks the founder to
describe tone, and no draft is produced to react to.

| ID | Question | Session | Status | Recommendation |
|---|---|---|---|---|
| Q-01 | The cap refusal: one sentence, plus its two buttons | S7 | open | Two options at the board, with the cost of each. It is the only refusal in the app |
| Q-02 | The one word a spent planet carries — or nothing at all | S6 | open | Nothing at rest; the dim does the talking. The word exists only in the card |
| Q-03 | Whether the demonstration planet in onboarding carries both gates | S12 | open | Both: the script's throw is described as gated-looking, and three swipes is the harder thing to learn |
| Q-04 | How a broken streak looks, if it is said at all | S6 | open | The multiplier label drops to `1×` and nothing else is said. No "you lost it" |
| Q-05 | Whether a spent planet says anything on a whole spent day | S6 | open | Nothing. D-91 already decided silence; this row only confirms it |
| Q-07 | Who drafts the strings | S1 | **answered** | The founder writes every string (D-107). The assistant states only what each slot must communicate — never a draft |

## The rules the decisions do not answer

| ID | Question | Session | Status | Recommendation |
|---|---|---|---|---|
| Q-08 | `0` on the score keypad: offered, disabled, or absent | S5 | **reopened** | Answered *absent* by D-198, reopened the same day: the keypad is out of the picture until the founder designs the score's origin. Absent is the assistant's suggestion, nothing more |
| Q-09 | The sun's reaction to a tap: burst, or wobble | S3 | open | Burst — it is the payout moment and it already pays on every throw |
| Q-10 | Does the sky move | S3 | open | Static, with one slow parallax drift. A moving sky competes with 25 orbiting bodies |
| Q-11 | The orbit layout: distribution and scale-down for N = 1…25 | S3 | open | One ellipse per planet, angle from a golden-angle sequence, radius band scaled by √N |
| Q-12 | The hold window — how short "very short" is | S4 | open | 120 ms to open the arc; below 90 ms it fires on a scroll |
| Q-13 | The stall point: where a stopped dub sits | S4 | open | 55% of the flight path — past the hand, short of the planet |
| Q-14 | After the camera shutter: straight to the keypad, or look first | S5 | **reopened** | Straight to the keypad was D-198's answer, but the destination is now undecided, so the step is open. The suggestion stands as a suggestion |
| Q-15 | Camera permission denied: what the screen is | S5 | **answered** | A full-screen line and one button to Settings. It is the only blocking state in the app — D-198 |
| Q-16 | Backspace at one digit | S5 | **reopened** | *Nothing happens* was D-198's answer about a keypad that may not exist. Parked with it |
| Q-17 | Is a title required, and what does save do without one | S8 | open | Required. Save is disabled until one character exists, no error message |
| Q-18 | A time set with the date cleared (D-69) | S8 | open | The time clears with the date. A time with no date has no meaning in a day-keyed app |
| Q-19 | Calendar week start: device locale, or pinned | S9 | open | Pinned Monday. The grid is a design object; a moving first column is a different design |
| Q-20 | DST: the skipped hour and the repeated hour | S9 | open | `Calendar` matching policy for both, and the slot is shown at the shifted hour. No warning |
| Q-21 | Failed or slow sync resolution (D-94) | S13 | open | Wait up to 3 s behind the fade, then open on local data with no message. Sync is invisible by design |
| Q-22 | No iCloud account: what the app is | S13 | open | The app works; one line in the log's empty state says the data is on this phone only |
| Q-23 | Clock tampering (EC-TIME-004) | S13 | deferred | Accepted risk. No server exists, and every mitigation costs the honest user |
| Q-24 | Two devices, one offline (EC-DATA-003) | build | deferred | Last writer wins, unverified. Needs a fixture, not a screen |
| Q-25 | Orientation lock | S13 | open | Portrait only. The orbit field is composed for one aspect |
| Q-26 | The Dynamic Type cap value (D-48) | S13 | open | `.large` through `.accessibility1`. Enough to be generous, not enough to break the arc |
| Q-27 | Forced dark, stated as a rule (XC-04) | S13 | open | Forced dark, no light appearance in v1 |
| Q-28 | Bundle identifier, iCloud container id, and team (PLANNING §2.5) | build | open | One line from the founder. `com.jdeez0.planetc` is in `project.yml` as a placeholder; a render does not need it, signing and sync do |
| Q-29 | S2's three statements: right-justified (`COPY.md` C-006) or left (every render so far)? | S1 | **answered** | **Left**, at the gutter, like every other screen (D-121). `COPY.md` C-006 corrected |

## Copy slots the founder has not yet worded

Every `none` row in `COPY.md` is a question, tracked there rather than duplicated here.
The two that are also structural are Q-01 and Q-02.

---

## Rule

- One row per question. No question lives in prose anywhere else.
- **An instrument value is not a question** (D-109). Typeface, scale, numerals, colour,
  spacing, radius and motion are the assistant's provisional set, judged inside a rendered
  screen and overruled by the founder — they never occupy a row here. A row here must be
  something only the founder can answer: meaning, wording, sequence, or a rule the decisions
  left open.
- A question that survives its session becomes a **named debt** in `PROGRESS.md` with an
  owner and a cost — not a line in a backlog.
- `waived` means the question was proved meaningless (see EC-TIME-012/013: no monthly or
  yearly rule exists, so no month-end case does either).
| Q-30 | The sun's one place: the manifest's `sun` element (520 up) or the System's `sun.y` (0.34 of the height, which is 57 pt higher) | S3 | open | The System's. That is the composition that has been rendered and judged; the manifest's element is the one that should move to meet it, so `sun.y` retires into the manifest rather than living beside it. Found when S7 became the first screen to draw both |
| Q-31 | Does the sheet take **any** chosen swatch's colour, and if so how is the colour derived | S8 | open | Yes, derived rather than listed: mix the chosen colour toward white in two steps — 0.62 / 0.45 for the surface, 0.74 / 0.70 for the box — which is exactly how the four red values in `design/tokens.json` were made. Today only the red is written down as tokens, as the worked example; the general rule belongs to the session that decides the create form (D-205) |
