# The App as a System — Research Notes

**Status: research only. Nothing ratified.** Third file in the set:
`2D-ANIMATION.md` (character art + runtimes), `MOTION.md` (interface motion),
this one (typography, colour, layout, icons, data, time, notifications,
product, release).

Compiled 2026-11-25. `**(unverified)**` = no substantiating source. Where a
number comes from a vendor selling the thing being measured, it is marked
**(vendor claim)**.

---

## 1. Typography

### The numbers that matter

Apple's platform defaults and minimums: iOS/iPadOS **17 pt default, 11 pt
minimum**; macOS 13/10; tvOS 29/23; visionOS 17/12; watchOS 16/12.
`[developer.apple.com/design/human-interface-guidelines/typography.md]`

**Dynamic Type, iOS — Body**: 14 (xSmall) → 15 → 16 → **17 (default)** → 19 →
21 → 23 → **28 (AX1)** → 33 → 40 → 47 → **53 (AX5)**. Large Title: 31 → 32 →
33 → **34** → 36 → 38 → 40 → **44** → 48 → 52 → 56 → **60**.

That is a **3.1× spread** on body text. Any layout that only works at 17 pt is
broken for a real fraction of users.

Apple's rules for large sizes, verbatim in substance:
- Increase the size of **meaningful interface icons** as text grows (SF Symbols
  scale automatically).
- Keep truncation to a minimum — "display as much useful text at the largest
  accessibility size as at the largest standard size"; avoid truncating inside
  scrollable regions unless the user can open a separate view.
- **Adjust the layout** at large sizes: stack horizontally adjacent views
  vertically; let rows grow in height; reduce column count.
- Maintain the hierarchy — keep primary elements toward the top at every size.
- Prioritise rather than scale everything: "when someone increases text size to
  read tabbed-window content they do not expect tab titles to enlarge."

### Tracking

Apple publishes per-point-size tracking in 1/1000 em. SF Pro: 6 pt +41, 12 pt 0,
17 pt **−26**, 20 pt −23, 24 pt +3, 28 pt +14, 34 pt +12, 48 pt +8, 96 pt 0.
The important consequence: **the system font dynamically adjusts tracking at
every size**, so a design-tool mockup with fixed tracking is wrong at most
sizes. Apple says adjust tracking in mockups, and access the font by API rather
than by name.

### Font families and the bundling prohibition

Apple ships SF Pro, SF Pro Rounded, SF Compact, SF Compact Rounded, SF Mono, SF
Arabic, SF Hebrew, SF Armenian, SF Georgian and New York. **They are reserved
for system use — do not bundle them.** Retrieve through APIs
(`.font(.system(.largeTitle, design: .rounded))`,
`UIFont.preferredFont(forTextStyle:)`) — retrieving by name loses dynamic
properties (language coverage, spacing, hyphenation).
`[…/technologyoverviews/managing-the-fonts-for-your-app.md]`

Custom fonts: register at launch with Core Text at `.process` scope. For a
widget extension, the `.appex` can read the containing app's bundle, so register
from `Bundle.main.bundleURL` minus two path components. System-wide install
(`.persistent`) triggers a permission prompt on iOS. The system font picker
exists partly for privacy — it means the app never enumerates installed fonts,
which would enable fingerprinting.

`ScaledMetric` is the SwiftUI mechanism for scaling non-text metrics (icon sizes,
paddings) with the text size.

### Android is not a linear scale any more

Android 14+ supports **200% font scaling** with a **non-linear curve** — large
text scales more slowly than small text. Consequences, stated explicitly:
- Use `sp` for text, always.
- **Do not use `sp` for padding**, and do not assume `4sp + 20sp == 24sp`.
- Use `TypedValue.applyDimension` / `deriveDimension`, which apply the curve.
- **`scaledDensity` is no longer accurate**; `fontScale` is informational only.
- Define `android:lineHeight` in `sp`, not `dp`, or line height stops scaling
  and text looks cramped.
- `FontScaleConverter.isNonLinearFontScalingActive(fontScale)` if you need to
  branch.

`[developer.android.com/about/versions/14/features]`

### Type scales

Material 3 baseline (Roboto): display 57/64, 45/52, 36/44; headline 32/40,
28/36, 24/32; title 22/28, 16/24, 14/20; body 16/24, 14/20, 12/16; label
14/20, 12/16, 11/16. 13 baseline styles + 15 emphasized = 30 in the 1.5.0
constructor. In Material Web, **tracking is no longer its own token** — it is
folded into the type styles; `-tracking` variants are explicitly unsupported.

### Numerals

`font-variant-numeric: tabular-nums` wherever numbers must align vertically —
tables, financial lists, **timers, counters, progress values**, and any number
that changes in place, because proportional numerals make the row jitter.
`proportional-nums` reads better in running prose. `slashed-zero` for
identifiers where 0 and O are confusable.
`[developer.mozilla.org/…/font-variant-numeric]`

### Licensing — OFL 1.1, the five conditions

Text unchanged since 26 Feb 2007. You may use, study, copy, merge, embed,
modify, redistribute and sell modified and unmodified copies, subject to:
1. **Neither the font nor any component may be sold by itself.**
2. Bundling with software is fine **provided each copy carries the copyright
   notice and this licence** (standalone text file, human-readable header, or
   machine-readable metadata that the user can view).
3. **No Modified Version may use the Reserved Font Name(s)** without written
   permission — this applies to the primary user-visible name.
4. Copyright holder / author names may not be used to promote a Modified
   Version.
5. The font software, modified or unmodified, **must be distributed entirely
   under OFL** and no other licence. (Documents made with it are unaffected.)

Automatic termination on breach; provided AS IS. Only the English original is
authoritative. `[openfontlicense.org/open-font-license-official-text]`

### Subsetting

`fonttools subset` with `--no-hinting` gives "sometimes up to **30% smaller**"
fonts, suitable for high-DPI displays. `--flavor=woff2` (needs Brotli). Default
keeps `calt, ccmp, clig, curs, dnom, frac, kern, liga, locl, mark, mkmk, numr,
rclt, rlig, rvrn` plus script-shaping features — use `--layout-features=*` when
unsure. `--desubroutinize` for small CFF subsets (compresses better).
`[fonttools.readthedocs.io/en/latest/subset]`

---

## 2. Colour

### The dark-mode trap

**WCAG 2.x contrast maths overstates contrast for dark colours** "to the point
that 4.5:1 can be functionally unreadable when one of the colours in a pair is
near black; as a result, WCAG 2.x contrast **cannot be used for guidance
designing dark mode**." `[git.apcacontrast.com/documentation/APCA_in_a_Nutshell.html]`

This is the single most consequential colour fact in the whole corpus, because
the draft palette in `design/tokens.json` was built against WCAG ratios.

### APCA's scale

Lc is perceptually uniform — Lc 60 means the same perceived contrast regardless
of lightness. Halving or doubling Lc halves or doubles perceived contrast.
**Polarity is signed: negative = light text on dark (dark mode); positive = dark
text on light.**

| Lc | Use |
|---|---|
| **90** | Preferred for body text. ≥18px/300 or 14px/400. Suggested *maximum* for very large bold (>36px bold) and large colour areas |
| **75** | Minimum for body columns. ≥24px/300, 18px/400, 16px/500, 14px/700. Also minimum for any larger text where readability matters |
| **60** | Non-body content text. ≥48px/200, 36px/300, 24px/400, 21px/500, 18px/600, 16px/700 |
| **45** | Large/heavy text (36px normal or 24px bold) — headlines. Also pictograms with fine detail, smaller outline icons |
| **30** | Absolute minimum for any other text — **placeholder, disabled**. Also large solid semantic non-text (≥5.5px solid) |
| **15** | Floor for any discernible non-text ≥5px solid — dividers, thick focus outlines. **Below this, treat as invisible** |

AAA-equivalent = add Lc 15.

Font-size assumptions: x-height ratio **0.52** (Times New Roman is 0.45, so
needs ~16% larger); weight matched against Helvetica/Arial; "px" means CSS
reference px, **1.278 arc minutes of visual angle**.

Readability science behind it: fluent reading needs ≥**10×** the just-noticeable
difference, preferably **20×**; spot readability needs **3×**. Above critical
contrast, more contrast does **not** improve readability — which is why Lc 90 is
a maximum for huge type.

`[git.apcacontrast.com/documentation/APCAeasyIntro.html]`

WCAG 3 status (Sept 2026 draft): single conformance level with **tags**
(Physical harm / Risk / Barrier / Friction) reporting as **Tiers 1–6**. Not a
standard for years; WCAG 2 will not be deprecated for years after. **Meet
WCAG 2.2 now.** `[w3.org/WAI/standards-guidelines/wcag/wcag3-intro]`

### Colour space

CSS Color 4 (CR draft, 23 Nov 2026) is the technical reference. Gamut volumes in
million Lab units: **sRGB 0.820, display-P3 1.233**, a98 1.310, prophoto 2.896,
rec2020 2.042. So P3 buys ~50% more volume.

Interpolation default is **Oklab** with shorter hue. For gradients, Oklab gives
perceptually even spacing; for "don't gray out" use OkLCh. Legacy color
functions (`rgb()`, `hsl()`, hex, named) interpolate in **gamma-encoded sRGB**
for web compatibility — which is the "muddy midpoint" everyone complains about.

Gamut mapping: clipping is "the simplest and least acceptable" (a hue shift of
69° in the documented example). The three algorithms (Binary Search with Local
MINDE, EdgeSeeker, Ray Trace) all do constant-lightness, constant-hue chroma
reduction in OkLCh. **JND for OkLCh under ΔEOK is 0.02** (ΔE2000: 2).
ΔEOKr2 agrees with ΔE2000 while being far cheaper — use it.

Powerless components matter for animation: interpolating a colour to
`oklch(none 0 none)` animates chroma to 0 while keeping hue and lightness —
i.e. a *grayscale animation* rather than a muddy blend.

### M3 colour architecture (the structural lesson)

Five key colours → 13-tone tonal palettes → roles. Every colour has a paired
`--md-sys-color-on-*` for content. Surface tiers: `surface`,
`surface-dim`, `surface-bright`, `surface-container-lowest/low/[none]/high/highest`,
`outline`, `outline-variant`.

**Elevation in dark themes is tonal** — a lighter surface tone, not a shadow.
Compose exposes `tonalElevation` and `shadowElevation` separately.

Contrast rule: use non-primary over primary, non-primary-container over
primary-container. The documented bad pair is `tertiaryContainer` background
with `primaryContainer` content.

Disabled states: `on-x` colours **with alpha** is explicitly acceptable in M3.

---

## 3. Layout

### Size classes are space, not devices

Apple: "Determine layout based on **size classes, not device type or
orientation** — size classes describe actual space available." The idiom stays
constant when size classes change on resize; the layout must stay recognisable
for the platform.

Practical implication for a phone-first app: with iPhone Mirroring on macOS,
users can freely resize your app's width *and* height. A layout tuned only for
"compact portrait" breaks.

Reflow at large text is a layout rule, not a typography rule: stack horizontally
adjacent views, grow rows, reduce columns, keep primary content at the top.

### Android edge-to-edge is enforced

**Targeting SDK 35 (Android 15) means you draw under the system bars and cutouts
by default.** If you don't handle insets, content is hidden.

Inset types that matter: `statusBars`, `navigationBars`, `systemBars`, `ime`,
**`imeAnimationSource` / `imeAnimationTarget`** (before/after the keyboard
animation), `tappableElement`, `systemGestures`, `mandatorySystemGestures`,
`displayCutout`, `waterfall`. Three unions: **`safeDrawing`** (most common — don't
draw under system UI), **`safeGestures`**, **`safeContent`** (both).

### Window size classes (Android)

Width: compact **<600dp** (99.96% of phones portrait), medium **600–840**
(93.73% of tablets portrait), expanded **840–1200** (97.22% of tablets
landscape), large 1200–1600, extra-large ≥1600.
Height: compact **<480** (99.78% of phones landscape), medium 480–900, expanded
≥900.

They are **not** `isTablet` logic — a foldable or a split screen changes them
dynamically, and they must be passed down as state.

### Platform specifics worth keeping

- **tvOS**: inset primary content **60 pt** top/bottom, **80 pt** sides. Grid
  column widths: 2-col 860, 3-col 560, 4-col 410, 5-col 320, 6-col 260, 7-col
  217, 8-col 184, 9-col 160 pt; 40 pt horizontal spacing.
- **visionOS**: place button centres **≥60 pt** apart; content horizontally
  centred at very large sizes; 3D content inset, not full-bleed.
- **macOS**: avoid critical controls at the bottom of a window (people move
  windows below the screen edge) and behind the camera housing.
- **watchOS**: no more than 3 glyph buttons or 2 text buttons side by side.

---

## 4. Icons

**SF Symbols** — 4 rendering modes (monochrome, hierarchical, palette,
multicolor); 9 weights matching SF; 3 scales (small/medium/large, relative to
cap height); variable colour for value-over-time; gradients (SF 7+); animations:
appear, disappear, bounce, scale, pulse, variable colour, replace, magic replace,
wiggle, breathe, rotate, draw on/off.

Hard rules: symbols **may not be used in app icons, logos, or any trademarked
use**, including "images that are confusingly similar." Apple-product symbols
can be displayed but **not customised**. No replicas of Apple products in custom
symbols. Custom symbols need accessibility labels.

**Material Symbols** — 2,500+ icons, 4 variable axes: **FILL** (0/1), **wght**
(100–700), **GRAD** (thickness, more precise than weight; negative reduces glare
for light-on-dark), **opsz** (20–48dp, adjusts stroke density with size).
**Apache 2.0.** Subsetting matters: full font **295 KB → 1.7 KB** with
`&icon_names=…`; full variable **7.9 MB → 2.6 KB** with axis restriction. Always
add `&display=block` to prevent FOUC.

**Still not covered:** Phosphor, Lucide, Font Awesome, Heroicons licence terms.
That gap has now survived three passes.

---

## 5. Data visualisation

Accessibility is an API shape, not an afterthought:

`AXChartDescriptor(title:summary:xAxis:yAxis:additionalAxes:series:)` with
`AXNumericDataAxisDescriptor(title:range:gridlinePositions:valueDescriptionProvider:)`
and `AXCategoricalDataAxisDescriptor(title:categoryOrder:)`, plus
`AXDataSeriesDescriptor(name:isContinuous:dataPoints:)` and
`AXDataPoint(x:y:additionalValues:label:)`.

The system turns that into an **audio graph**: x = time, y = pitch, additional
numeric = tone length, category = timbre. A custom-drawn chart gets VoiceOver
navigation for free if you supply the descriptor.

**Heatmap implementation** (from two SwiftUI walkthroughs, so: practitioner, not
canonical):
- Normalise every timestamp with `calendar.startOfDay` so 8am and 10pm count as
  the same day.
- Count into a `[Day: Int]` dictionary.
- Cell opacity = `min(value / target, 1.0)`; `target` is either the data max or
  an explicit daily goal.
- Index maths: `column * rows + row`.
- Reference geometry: **2 rows × 15 cols = 30 days** at block 18 / spacing 5 /
  radius 3; **7 × 52 = 364 days**. Cell = `RoundedRectangle` with the empty
  colour behind and the filled colour at the computed opacity on top.
- Clip the stack; wrap in a horizontal `ScrollView` when the range exceeds the
  screen.

**(unverified)** No charting-library comparison and no native golden-image
tooling for charts in this material.

---

## 6. Persistence and migration

### SwiftData

`MigrationStage` has exactly two cases — `lightweight(fromVersion:toVersion:)`
and `custom(fromVersion:toVersion:willMigrate:didMigrate:)`. A
`SchemaMigrationPlan` lists `schemas` and `stages`; SwiftData then handles **any**
path (v4→v5 directly, or v1→v2→…→v5).

Version identifiers are treated as semver: major = breaking, minor = additive,
patch = fix. Typealias the bare model name to the latest version.

**The gotcha that matters for a habit tracker:** making a property `@Attribute(.unique)`
is a **lightweight** migration *only if there are no existing duplicates*. If
duplicates exist, a custom stage is mandatory — and the documented pattern is
exactly what you'd need for deduplicating habit names: fetch old records, track
seen names in a `Set`, `context.delete` duplicates, `try context.save()`.

### Room

`@AutoMigration(from:to:)` requires `exportSchema = true` **and** the database to
have been compiled with the higher version. Ambiguous changes (delete/rename
table or column) fail at compile time and demand an `AutoMigrationSpec` with
`@RenameTable` / `@DeleteTable` / `@DeleteColumn` / `@RenameColumn`.

**`fallbackToDestructiveMigration` permanently deletes all user data** when no
path exists. There is no softer reading of that.

Testing is the strongest part of the contract: schemas export to JSON, **those
files must be committed**, `room3-testing` 3.0.3 provides `MigrationTestHelper`,
and the docs note it "automatically verifies schema changes but data migration
must be validated separately" — so the single-migration test inserts raw SQL at
v1 and checks the data survived. Manual migrations override automated ones for
the same versions.

### Performance (GRDB's published benchmark, 200k-row fetch / 50k-row insert)

Seconds, lower better:

| Path | fetch | insert |
|---|---|---|
| raw C | 0.04 | 0.02 |
| GRDB column indexes | **0.06** | **0.06** |
| FMDB | 0.05 | 0.23 |
| SQLite.swift | 0.28 | 0.14 |
| GRDB change tracking | 0.24 | 0.36 |
| Core Data | 0.45 | 0.40 |
| Realm | **0.10** | 0.46 |

Reading: hand-tuned column access is ~**an order of magnitude** faster than
object mapping on insert; Realm's fetch is unusually fast; Core Data costs most
on both.

### Encryption at rest

iOS **Data Protection classes**: A `NSFileProtectionComplete` — class key
derived from passcode + device UID, **discarded ~10 s after lock**. B
`…CompleteUnlessOpen` — per-file key wrapped via ECDH Curve25519 so a file can
still be written while locked; key wiped on close. C
`…CompleteUntilFirstUserAuthentication` — **the default for all third-party app
data**; key stays in memory while locked. D `None` — UID only, fast remote wipe,
not supported on Apple silicon Macs.

SQLCipher: `sqlite3_key` immediately after open, then
`PRAGMA cipher_version` to confirm it's active. **If no key is set it behaves
identically to plain SQLite** — so the test matrix is: correct key opens, wrong
key fails, no key fails, **and the first 16 bytes are not `SQLite format 3`**.

Android: Auto Backup ships databases and shared prefs to Drive, **25 MB per app
quota**, `onQuotaExceeded()` when over, ~nightly but may never run. Cache and
`no_backup` dirs are excluded. Android 12+ uses `dataExtractionRules` with
separate `cloud-backup` / `device-transfer` / `cross-platform-transfer` sections;
rules that both include and exclude resolve to **exclude**.

**Jetpack Security's `EncryptedFile` and `EncryptedSharedPreferences` are
deprecated** as of security-crypto 1.1.0 (stable 30 Jul 2025) in favour of using
**Android Keystore directly**. For a new project in 2026, do not build on them.

---

## 7. Time — the part that breaks streaks

**`Calendar.firstWeekday` is read-write and its meaning is calendar-dependent.**
Weekday units are **one-based**, and for Gregorian/ISO 8601 **1 = Sunday**. The
documented notification example hardcodes `weekday = 3` "// Tuesday" — exactly
the assumption an app should not bake in.

Android makes the wall-clock vs elapsed distinction explicit, and recommends
**elapsed real time wherever possible**: RTC alarms "do not scale well" and
misbehave when the user changes the device time; elapsed time is immune to
timezone and locale.

Alarm delivery bounds, which are hard numbers rather than best effort:
- `setExact()` never fires **before** the trigger; on Android 12+ delivered
  **within one hour**.
- `setWindow()` windows **under 600,000 ms are clipped to 600,000 ms** (10 min).
- All repeating alarms have been **inexact since Android 4.4**.
- Alarms do **not fire in Doze**; cancelled on shutdown; restarting needs
  `RECEIVE_BOOT_COMPLETED` + an explicitly-enabled receiver.
- `setAlarmClock()` is the only method the system never reschedules — at
  significant battery cost.

**(unverified this pass)** RFC 5545 RRULE libraries, non-Gregorian calendar
support, leap seconds, and timezone-travel streak semantics were requested and
**did not come back**. This remains the largest correctness hole for a
day-based app.

---

## 8. Notifications

### iOS — asking in context, and the provisional path

Apple is explicit: request authorization **in a context that helps people
understand why**, with the example of a task tracker asking *after* the person
schedules a first task, and stating that this "provides a better experience than
automatically requesting on first launch."

**Provisional authorization** is the clever one: adding `.provisional` means
**no prompt at all** — the first call grants authorization, status stays
`.provisional`, and notifications are delivered **quietly** (notification-centre
history only, no sound/banner/lock screen), carrying Keep / Turn Off buttons.
Keep → Apple asks Deliver Immediately vs Deliver in Scheduled Summary. Turn Off
→ confirms, then denies.

Because status can change at any time, check
`getNotificationSettings()` before scheduling and branch on
`alertSetting == .enabled` for sound/badge vs badge-only.

**(unverified)** The commonly cited iOS pending-notification cap was **not
confirmed** by any retrieved page. Only the enumeration/removal API is
documented.

### Android — three separate walls

1. **Channels are mandatory since 8.0** and **behaviour is frozen at creation** —
   only name and description stay editable. Importance cannot be changed by the
   app after submission. Mapping: urgent = `IMPORTANCE_HIGH` + heads-up; high =
   `DEFAULT` + sound; medium = `LOW`, no sound; low = `MIN`, no status bar; none
   = `NONE`. Posting without a channel on targetSdk 26+ means **the notification
   does not appear**.
2. **`POST_NOTIFICATIONS`** (13+): if you target 12L or lower, a single "Don't
   allow" is **permanent until uninstall or a targetSdk bump**. Targeting 13+
   gives you control over *when* the dialog appears — so you can prime first.
   Existing apps are **auto-granted** on upgrade.
3. **Exact alarms**: `SCHEDULE_EXACT_ALARM` is **denied by default for new
   installs** targeting 13+. `USE_EXACT_ALARM` is auto-granted but **only for
   calendar/alarm apps** and is subject to Play policy. **Revoking
   `SCHEDULE_EXACT_ALARM` stops the app and cancels all future exact alarms** —
   `canScheduleExactAlarms()` is valid for the app's whole lifetime. Graded
   escalation: `setExact` → `setExactAndAllowWhileIdle` → `setAlarmClock`.

`WorkManager` for everything else: **15-minute minimum** periodic interval,
**10-second minimum** backoff, `LINEAR` gives 10/20/30/40 s, `EXPONENTIAL`
(default, 30 s start) gives ~20/40/80. Expedited work has quotas and cannot be
scheduled for later.

---

## 9. Widgets — the cheapest surface, with a budget

WidgetKit rules worth internalising:
- **40–70 refreshes per day** for a frequently viewed widget — roughly every
  **15–60 minutes**.
- The budget is **per widget instance**, over a **24-hour period tuned to the
  user's usage pattern** — it does **not** reset at midnight.
- Entries should be **≥5 minutes apart**; WidgetKit may coalesce reloads.
- **Exempt from the budget**: containing app in foreground, active audio or
  navigation session, app intent (button tap / switch toggle), an animation, a
  locale change, a Dynamic Type or accessibility change.
- `atEnd` and `after(_:)` policies; `never` when the state can't change until
  the app says so.
- `relevance()` for Smart Stack.

For a habit tracker this is a near-perfect fit: content is fully predictable
until a day boundary, so `atEnd` handles it, and **tap-to-complete is an app
intent, which costs no budget**.

---

## 10. Lifecycle and restoration

`SavedStateHandle` survives **system-initiated** process death, and is lost with
the task stack — force stop, remove from recents, reboot. State must be **small
and lightweight**; durable data belongs in the database.

In Compose, `SavedStateHandle` only writes when the host Activity is **stopped**,
and state is captured only on backgrounding — so updates while backgrounded can
be lost if the process dies first.

iOS `BGTaskScheduler` documents registration, submission, cancellation and
pending-request enumeration — and **no guaranteed cadence**. Treat background
refresh as opportunistic, never as a scheduler.

---

## 11. Onboarding — and how to read the numbers

**Duolingo (vendor claim, Relaunch teardown):** 8.9% MAU→paid vs 2% market
average; ~1,200 experiments/year; **sign-up moved behind the first lesson = +20%
DAU** (endowed progress); soft wall (dismissable, after lesson 1) + hard wall
(after 2–3) = **+8.2% DAU**, and neither worked alone; Weekend Amulet D7
**+2.1%**, D14 **+4%**; growth-mindset copy D14 **+7.2%**; Badges v1 sessions
**+4.1%**, completions **+4.5%**, friend adds **+116%**; 14-day reverse trial.

Provenance discipline: the publisher **sells experimentation software** and its
CTA is its own CRO agents. Independently corroborated elsewhere: **600+**
streak experiments (Lenny interview with Duolingo's retention PM) and the
"continue" → "commit to my goal" copy finding. **Not** corroborated: the 8.9%
and +20% figures.

**Finch (screensdesign teardown):** ten screens — splash, egg selection, hatch
celebration with radial sunburst, pronoun selection for the "birb", naming,
personality trait, conversational name capture. **No numbers at all**, and the
teardown says so explicitly. Its design principles are the useful part: the pet
must clarify the behaviour loop rather than become decoration; goals reduce to
doable actions that can be scaled, replaced, postponed or removed **without
penalty**; rewards are **feedback, not currency**, so the behaviour stays
meaningful without them; subscription extends the routine rather than
threatening the companion.

---

## 12. Habit mechanics — what's actually evidenced

### The engineering (Duolingo "Big Red Button")

An S3 file as a feature flag, chosen over a microservice **because the
microservice added too many dependencies**. Clients check the file; on any error
they ignore it. Multiple files → staged rollout. Access logs identify who was
affected, then **streak repair fills the missed day using the same logic as
streak freeze**. Queried with Athena. Protected **2 million+ streaks**.

Design lesson worth stealing: the failure mode was made harmless by design ("if
clients encounter any errors accessing BRB they simply ignore BRB entirely") and
the repair path reused an existing mechanism rather than inventing one.

### The product lessons (Lenny interview)

1. Streaks are an engaging tool but **cannot compensate for a weak product**.
2. Copy matters enormously — "continue" → **"commit to my goal"** significantly
   increased retention.
3. They **overcomplicated** streaks by tying them to XP; simplifying to "one
   lesson a day" made them work.
4. **Retention is most fragile in the first seven days.**
5. **Letting users opt into a streak duration** gave ownership and increased
   retention — an intentional commitment is more likely to be honoured.
6. Perfecting before shipping causes paralysis.
7. Organise teams around **outcome metrics**, not features.

### The clinical evidence (npj Digital Medicine, Jul 2024)

47 meta-analyses, 507 RCTs, 206,873 participants. Pooled effects: **+1,329 steps
/day**, **+55.1 min/wk** MVPA, **+44.8 min/wk** total PA, **−426 min/wk**
sedentary ("about an hour less per day"), **+0.57** servings fruit/veg/day,
**−103 kcal/day**, **−1.89 kg** body weight, sleep quality SMD **0.56**,
insomnia SMD **−0.90**.

Techniques used by the effective interventions: goal setting, self-monitoring,
feedback, social support — with gamification, personalised messaging and ML as
enhancers.

**Caveats that change how you use this:** **57.4% of the constituent reviews
scored critically low on AMSTAR-2** (31.9% low, 2.1% moderate, 8.5% high).
Meta-analysis obscures heterogeneity; the reviews drew on largely distinct RCT
sets, so subgroup differences couldn't be assessed.

### What is NOT evidenced

Loss aversion, variable-reward schedules, implementation intentions, habit
stacking, the **what-the-hell effect**, streak anxiety as a measured harm, and
notification fatigue. All were in scope; **no usable primary source came back**.
Duolingo's own post does acknowledge, in passing, that **streak anxiety drives
retry traffic during outages** — a first-party acknowledgement of the pressure
the mechanic creates. That is not the same as evidence of harm.

---

## 13. Monetisation

### StoreKit 2 without a server

`VerificationResult.jwsRepresentation` is the App Store's **JWS Compact
Serialization** string — the same value the App Store Server API returns. Its
decoded payload contains **`deviceVerification`** and
**`deviceVerificationNonce`**, used to prove the transaction belongs to *that
device* (via `deviceVerificationID`). That pair is the closest thing to a trust
anchor available with no backend.

**Unit trap:** the JWS payload expresses currency fields in **milliunits**, while
StoreKit uses units. Don't mix them.

### The rules that constrain what you may sell

- Unlocking features, content, levels, or a full version **must** use IAP — no
  licence keys, QR codes, AR markers, crypto wallets.
- Purchased currency **may not expire**; restorable purchases need a restore path.
- **Randomised virtual items for purchase must disclose odds before purchase.**
- A free time-based trial is a **non-consumable at Price Tier 0 named
  "XX-day Trial"**, and before it starts you must state its duration, what stops
  working after, and any downstream charges.
- **Subscriptions: minimum 7 days**, ongoing value, available on all the user's
  devices. Upgrades/downgrades must be seamless with no double-subscription.
- You **may not require** enabling push, location or tracking to access
  functionality, content, or **any compensation including gift cards**.
- You **may not monetise** hardware/OS capabilities (push, camera, gyroscope) or
  Apple services (Music access, iCloud, Screen Time APIs).
- **Custom review prompts are disallowed** (5.6.1) — "use the provided API."
- Existing users losing paid-for primary functionality on a subscription switch
  is a rejection.

### Win-back offers (iOS 18+/macOS 15+)

Max **350** per subscription, **5** per storefront at a time; run **≥3 days**;
eligibility by minimum paid duration (1–24 months or 3/4/5 years) and time since
lapse (**1–24 months**, both required); optional 2–24 month wait after an offer
ends. **Price and identifier cannot be changed after creation.** The offer
image must be App Review–approved and **may not be the app icon or a
screenshot**. Overlapping offers are resolved by Apple (price, duration,
tenure).

### Play Billing

**Billing Library 8+ is mandatory for all new apps and updates by 31 Aug 2026**
(extension to 1 Nov 2026). Version 9.1.0 is current. Removed APIs to know:
`setOldSkuPurchaseToken`→`setOldPurchaseToken`,
`setReplaceProrationMode`/`setReplaceSkusProrationMode`→`setSubscriptionReplacementMode`,
`queryPurchaseHistoryAsync`, parameterless `enablePendingPurchases`,
`enableAlternativeBilling`→`enableUserChoiceBilling`.

**The serverless risk is the 3-day acknowledgement window** — unacknowledged
purchases are **automatically refunded and entitlement revoked**. Without a
backend, `consumeAsync` satisfies it for consumables **with the explicit caveat
that consumption can fail** and the developer must verify no token was used
twice. Subscriptions: `acknowledgePurchase` after checking `isAcknowledged`;
**renewals do not need acknowledgement**. Grant entitlement only when state is
`PURCHASED`. Cache `ProductDetails`? **Explicitly not recommended** — stale
objects break `launchBillingFlow`.

`getBillingConfigAsync` country data **must not be stored** and may not be used
to build or enhance a user profile.

### EU (post-18 Aug 2026 terms, effective 1 Oct 2026)

Apple IAP **26%** (15% for Small Business Programme / after year one of a
subscription); alternative payment processing in-app **20%** (10%); store
services commission on out-of-app offers **15%** (10%), only for sales within
**7 days** of the link tap; **Core Technology Commission 5%** on marketplace and
Web Distribution sales. Replaced: Core Technology Fee, Initial Acquisition Fee,
Store Services Fee. Web Distribution / marketplace operation requires one of:
moderate financial-stability score, public listing, established VC funding,
audited accounts, government/non-profit, **USD 1,000,000 standby letter of
credit**, or **one million first annual installs**.

Child safety: Kids Category alternative payment flows **behind a parental gate**
with no out-of-app offers; under 13 gated and no out-of-app offers; 13–17 both
gated.

### Paywall benchmarks — observational only

Adapty 2026 (78,000 paywalls): median US **2.75%** paywall-view→paid in 30 days,
Europe 1.38%; trial→paid median US **26.2%**; typical pricing **$6.99/wk,
$9.99/mo, $39.99/yr**; **weekly plans = 62% of subscription revenue** (annual
21%, monthly 12%), but Health & Fitness earns **62% from annual**; **79% of
trials are 1–3 days**; 3-day trials win on weekly plans, 7-day on monthly/annual;
**onboarding paywalls convert 0.85% vs 0.23% later**, yet **93% of first
purchases happen on install day** and later paywalls still bring **38% of
revenue** — you need both; hard paywall (no close button) starts **48% more
trials** but **33% fewer direct purchases**, and wins on trials+purchases in 57%
of apps, yet only **11%** of apps use one; **offer before design** — 62% of
localisation tests, 60% of trial tests, 59% of plan-duration tests raised LTV,
vs **35%** for visual/copy changes.

RevenueCat 2025/2026: **82% of trials start on install day**; download→paid
**12.11% hard paywall vs 2.18% freemium** (different metrics — the source says
so); trial→paid 48.7% Travel, 39.9% Health & Fitness; **17–32 day trials 42.5%
vs ≤4 day 25.5%** (association, not causation); **~30% of annual subs cancelled
in month one**; year-one retention fell annual 30.7%→28.4%, monthly
9.7%→8.6%, weekly 2.1%→1.6%; Google Play cancellations: **insufficient usage
32–47%**, billing errors **28.2%** (15.1% App Store).

**No source covers lifetime purchase vs subscription for indie apps.** The
datasets are subscription-only.

---

## 14. Analytics and privacy

**TelemetryDeck** is the only provider documented. Its published list is the
whole schema: anonymised per-install user ID (not traceable), the action
(publisher-defined), **timestamp rounded to the nearest hour**, system version,
app version, build number, distribution channel (App Store / TestFlight), device
type, plus publisher-defined metadata. **IP addresses are never stored — not in
the database, not in logs, nowhere.** Web adds the first three IP triplets for
country inference only.

Retention: "currently no schedule to delete cold-storage events because these
events are not covered by GDPR and have no deletion requirement," with an
expectation of 7–10 years and **no guarantee**. Hosting: Azure Amsterdam, AWS
Frankfurt, Hetzner Falkenstein/Nürnberg. The SDK ships a privacy manifest
already. Their legal position is that **no opt-out is required** — though they
recommend offering one.

**Privacy manifest** keys: `NSPrivacyTracking`,
`NSPrivacyTrackingDomains`, `NSPrivacyCollectedDataTypes`,
`NSPrivacyAccessedAPITypes`. If a tracking domain is listed and ATT permission
is not granted, **requests to that domain fail and the app gets an error**.
Required-reason API: since **1 May 2024**, uploads that don't declare reasons are
**rejected by App Store Connect**. A third-party SDK **cannot rely on the host
app's manifest** to report its own API use.

App Review overlays: 5.1.1(i) privacy policy link in metadata **and** in-app,
naming exactly what is collected, how, all uses, third-party protection parity,
retention/deletion, and how to withdraw consent; 5.1.1(ii) consent required even
for anonymous data, paid functionality **may not depend** on granting access;
5.1.1(iii) data minimisation and out-of-process pickers; 5.1.1(v) usable without
login, in-app deletion, no social credentials.

**Gap:** Aptabase, Plausible, Umami and self-hosted options — none covered.
Event schema design — only fragments (Finch's "log outcomes and recovery, not
every tap"; TelemetryDeck's default parameter set as a de-facto floor).

---

## 15. Release mechanics

**Phased release**: 7 days at **1 / 2 / 5 / 10 / 20 / 50 / 100%**, random sample
of auto-update users, **no notification** to participants. Anyone can manually
download the new version at any time. **Pause up to 30 days, cumulatively, with
no limit on the number of pauses.** Removing from sale kills phased release
permanently for that version, and reinstating makes it available to everyone
immediately.

**Ratings prompt** — the hardest-constrained surface in the app:
- **3 prompts per rolling 365 days per app.** Rolling from each prompt's own
  date, **not** a calendar year. Exceeding it does nothing — no prompt, no error.
- **No guarantee of display even within budget, and no callback either way.**
- A wasted prompt at a bad moment is one of three gone.
- Never on launch or in onboarding; never mid-task; never after an error, failed
  payment or crash; **never from a button** — "because this API may not present
  an alert it should not be called in response to a button tap… a button that
  sometimes does nothing looks broken."
- Good moments: after a task succeeds, after a milestone the app can name, after
  a feature they asked for.
- `SKStoreReviewController` **deprecated in iOS 18** → `requestReview` environment
  value / `AppStore.requestReview(in:)`.
- **No effect in TestFlight.**
- A settings row linking to the write-review page is **unlimited** and is the
  only path that always works.

Metadata: **app name ≤30 characters**; no trademark stuffing, no pricing in
metadata; screenshots must show the app **in use** — not title art, a login page
or a splash screen; previews may only be **video screen captures of the app**;
all creative assets must be 4+ appropriate even if the app is rated higher.

**CI costs (Oct 2026 list prices):** GitHub Actions **$0.062/min** iOS M1
($0.102 M2 Pro, Team+ only), **$0.006/min** Android Linux. EAS **per build**:
$2 (iOS medium) / $1 (Android) at any length; Starter $19/mo. Codemagic
$0.095/min M2, $0.114 M4. Xcode Cloud compute hours: **25 free** with the
developer programme, then $49.99/100 h. Bitrise $99/mo Starter.

Two scenarios: **60 builds/mo each platform ≈ $59.40** (GitHub), $154 (EAS
Starter), $112.50 (Codemagic), $3.60 (Xcode Cloud + GitHub Linux), $99
(Bitrise). **300 builds each ≈ $297 / $874 / $562.50 / $67.99 / $218.**

Self-hosted: base Mac mini M4 **$599**, 4 W idle / 65 W load. Scenario A
electricity **$0.68/mo** → payback **10.9 months** vs GitHub iOS minutes,
**3.9 months** vs EAS Starter. Hidden cost: one build at a time (a 15-min build
means ≤4/hr).

**Hard deadline: Xcode 26 required for every App Store upload since 28 April
2026.**

**(unverified)** No review-time statistics, no common-rejection data, no Google
Play internal-testing or review behaviour, no numeric app-size limits, no age
rating tables, no encryption declaration requirements. Those sections exist in
App Store Connect but weren't retrievable.

---

## 16. The gap register — what four passes have still not bought

Ordered by how much it would hurt to discover the answer late.

### Tier 1 — correctness holes in a day-based app

1. **Timezone-travel streak semantics.** Not covered. What happens when someone
   flies SFO→Tokyo and "today" arrives early, or HNL→Auckland and a day
   vanishes? Duolingo solved this with an internal mechanism they haven't
   published. This is *the* domain bug for this product.
2. **RFC 5545 RRULE.** Requested, not returned. If goals repeat weekly/monthly,
   you need recurrence expansion and its edge cases (Feb 29, "last Friday",
   DST-shifted times).
3. **Non-Gregorian calendars.** Not covered. Only `firstWeekday` and the
   one-based weekday trap came back.
4. **DST transitions** — the 23/25-hour day — were requested and not returned in
   this pass (an earlier pass touched them).

### Tier 2 — legal/licensing, still open after three passes

5. **Phosphor, Lucide, Font Awesome, Heroicons licences.** Still nothing.
   Material Symbols (Apache 2.0) and SF Symbols are now covered.
6. **SFX licensing** (Freesound, Artlist, Soundly) and **Duolingo's sound
   design system** — requested twice, nothing.
7. **Trademark clearance process**, app-name availability, character-art IP.
8. **Privacy policy / ToS generation**, GDPR/CCPA obligations for a no-account
   offline app.

### Tier 3 — evidence that would change product decisions

9. **Behavioural science primary sources**: loss aversion, variable reward,
   implementation intentions, habit stacking, what-the-hell effect, streak
   anxiety, notification fatigue. All requested, all failed.
10. **Permission-priming lift**, activation/time-to-first-value benchmarks,
    onboarding-length-vs-drop-off, hard-vs-soft paywall earnings.
11. **Teardowns with numbers** for Headspace, Calm, Streaks, Habitica,
    Waterllama — only Duolingo (vendor) and Finch (no numbers).
12. **Retention curves** for habit apps.

### Tier 4 — build-quality mechanisms

13. **Test pyramid for a UI-heavy offline app**, UI-test flakiness, device/OS
    matrix for a solo dev, **native golden-image tooling**, crash reporting and
    symbolication, feature flags.
14. **Accessibility verification process** — how to actually audit with
    VoiceOver/TalkBack, scripted a11y tests, what a real audit catches.
15. **Localisation workflow** — ICU MessageFormat, plural/gender, translation
    tooling, pseudolocales, string-expansion testing.
16. **Charts library comparison** and heatmap accessibility beyond
    `AXChartDescriptor`.
17. **Core Haptics API** — returned a JS shell twice.
18. **Offline queue design, error taxonomy, retry/backoff, conflict resolution**,
    security beyond at-rest (keychain, MASVS).
19. **Google Play internal testing, Play review behaviour, numeric size limits,
    age-rating tables, encryption declarations.**

### Tier 5 — category the research cannot settle

20. **What the app actually is.** No amount of research resolves whether this is
    a private journal, a social product, a planner, or a toy. Several of the
    above (onboarding, monetisation, social, notifications) are *unfalsifiable*
    without it, and researching them further is low-yield.

---

## Sources

**Apple**: `design/human-interface-guidelines/{typography,layout,motion,sf-symbols,managing-notifications}.md` ·
`documentation/technologyoverviews/managing-the-fonts-for-your-app.md` ·
`documentation/swiftui/scaledmetric.md` · `documentation/accessibility/axchartdescriptor.md` ·
`documentation/swiftdata/{migrationstage,schemamigrationplan}.md` ·
`documentation/widgetkit/keeping-a-widget-up-to-date.md` ·
`documentation/usernotifications/{unusernotificationcenter,asking-permission-to-use-notifications,scheduling-a-notification-locally-from-your-app,unnotificationrequest,unnotificationcontent/interruptionlevel}.md` ·
`documentation/backgroundtasks/bgtaskscheduler.md` ·
`documentation/storekit/verificationresult/jwsrepresentation-21vgo.md` ·
`documentation/storekit/supporting-win-back-offers-in-your-app` ·
`documentation/bundleresources/{privacy-manifest-files,describing-use-of-required-reason-api}.md` ·
`documentation/foundation/calendar/firstweekday.md` ·
`app-store/review/guidelines` · `support/apps-in-the-eu` ·
`help/app-store-connect/{update-your-app/release-a-version-update-in-phases,manage-subscriptions/set-up-win-back-offers}` ·
`apple.com/newsroom/2026/08/apple-announces-changes-for-apps-in-the-european-union` ·
`support.apple.com/guide/security/data-protection-classes-secb010e978a/web`

**Android/Google**: `about/versions/14/{features,changes/schedule-exact-alarms}` ·
`reference/android/content/res/FontScaleConverter` ·
`develop/ui/compose/{system/insets,notifications/channels,notifications/notification-permission,designsystems/material3}` ·
`develop/adaptive-apps/guides/use-window-size-classes` ·
`develop/ui/compose/layouts/adaptive/window-size-classes` ·
`develop/background-work/{services/alarms,background-tasks/persistent/getting-started/define-work}` ·
`topic/libraries/architecture/viewmodel/viewmodel-savedstate` ·
`training/data-storage/room/migrating-db-versions` ·
`identity/data/autobackup` · `jetpack/androidx/releases/security` ·
`google/play/billing/{integrate,migrate-gpblv8,alternative}` ·
`developers.google.com/fonts/docs/material_symbols`

**Specs / standards**: `w3.org/TR/css-color-4` ·
`w3.org/WAI/standards-guidelines/wcag/wcag3-intro` ·
`git.apcacontrast.com/documentation/{APCA_in_a_Nutshell,APCAeasyIntro}.html` ·
`openfontlicense.org/open-font-license-official-text` ·
`fonttools.readthedocs.io/en/latest/subset` ·
`developer.mozilla.org/en-US/docs/Web/CSS/font-variant-numeric` ·
`raw.githubusercontent.com/material-components/material-web/main/{docs/theming/typography.md,docs/theming/color.md,tokens/_md-sys-typescale.scss}`

**Persistence**: `github.com/groue/GRDB.swift/wiki/Performance` ·
`zetetic.net/sqlcipher/sqlcipher-apple-community` ·
`hackingwithswift.com/quick-start/swiftdata/how-to-create-a-complex-migration-using-versionedschema`

**Product / release**: `relaunch.ai/blog/duolingo-onboarding-teardown-…` (vendor claim) ·
`screensdesign.com/articles/finch-app-onboarding-design` ·
`lennysnewsletter.com/p/behind-the-product-duolingo-streaks` ·
`blog.duolingo.com/{protecting-streaks-from-site-issues,streak-milestone-design-animation}` ·
`nature.com/articles/s41746-024-01172-y` ·
`adapty.io/state-of-paywalls` (vendor benchmark) ·
`rocketshiphq.com/revenuecat-state-of-subscription-apps-2025-summary` (vendor benchmark) ·
`telemetrydeck.com/docs/guides/privacy-faq` ·
`apprankr.in/blog/apple-app-store-review-prompt-three-times-year` ·
`wishkit.io/blog/skstorereviewcontroller` ·
`aipps.dev/articles/ios-android-build-costs-ci-2026-…` ·
`percy.io/blog/snapshot-testing`
