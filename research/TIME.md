# Time, recurrence and streaks

Research pass, 26 Nov 2026. Sources at the bottom. What this settles and what it
does not.

## 1. A day is a calendar unit, not 24 hours

RFC 5545 §3.3.6 defines `FREQ=DAILY` as "an interval of a day or more" and treats
a day as a calendar quantity whose exact length varies — it explicitly names the
standard↔daylight discontinuities. The recurrence model is: expand from `DTSTART`,
filter with `BYxxx`, bound with `COUNT` or `UNTIL`. **A rolling 24-hour window is a
different model and is not what RFC 5545 describes.**

Consequence: two implementations that both "do daily" can disagree by an hour,
twice a year, forever.

## 2. What products actually do

| Product | Model |
|---|---|
| **Things 3** | A repeating item is a *template*; each appearance is a copy. Edits to a copy do not stick. Modes: after completion, or daily/weekly/monthly/yearly with selected weekdays. Checklists cannot be completed in the template; a copy cannot repeat; an item inside a repeating project cannot have its own schedule. |
| **Streaks** | Every day / chosen days / N times per week, fortnight, month, year / every few days. **Start of Day** is a user setting: default midnight; set to 2am and the day runs 2am→1:59am, so 1:30am on the 2nd counts as the 1st. |
| **Habitica** | `frequency`, `everyX`, a repeat object of weekday flags, `startDate`, `nextDue`. Cron runs the first time the app is used *after* the custom day start, and before the user's action takes effect. Missed dailies take damage at cron. |
| **Todoist** | `every` computes the next date from the task date; `every!` computes it from the completion date. Only ever schedules future dates — a very late `every` task jumps forward rather than accumulating overdue. Unsupported combos are rejected explicitly (multiple days with different hours; monthly interval + specific weekday). |

Undocumented by all four: **timezone and DST policy.** Every one of those help
centres is silent. That is why these decisions have to be ours.

## 3. Day boundaries, DST, and the hour that does not exist

- Streaks' settable start-of-day is the clearest published precedent for a
  boundary that is not midnight.
- RFC 5545: a local time that does not exist (spring forward) is interpreted
  using the offset **before** the gap — `02:30` becomes `03:30`.
- Foundation disagrees by policy. `Calendar.MatchingPolicy`:
  - `.nextTime` → `02:37` becomes `03:00` (next existing time)
  - `.nextTimePreservingSmallerComponents` → `02:37` becomes `03:37`
  - `.previousTimePreservingSmallerComponents`, `.strict` (searches arbitrarily far)
  - Repeated times (fall back) are resolved by `repeatedTimePolicy`; RFC says the
    **first** occurrence.
- A Swift gotcha worth recording: `nextDate` results are only correct when the
  `DateComponents` are fully qualified (calendar, day, hour, minute, second,
  nanosecond). Under-qualified components produced forward-scan DST shifts and a
  backward month scan that returned `1970-08-31` for September.

So: pick a policy, write it down, and unit-test the two transition days.

## 4. Missed occurrences

There is **no mathematical definition of overdue** in any source. RFC defines the
recurrence set and nothing else; a `VTODO` with no `DTSTART`/`DUE` is simply
associated with each date until completed.

Published behaviours divide:
- **Things** — no overdue by construction (next copy exists only after completion).
- **Todoist** — jumps forward, never accumulates.
- **Streaks** — the 2-Day Rule: one miss tolerated, second consecutive miss resets
  to 0. Vacation Mode records days as *skipped*, which do not break a streak.
- **Habitica** — damage and reset at cron.

An app with no notifications has one more option the others do not: **derive the
streak on open, from stored throw timestamps**, and let "overdue" be a display
state rather than a state transition. That avoids cron entirely, which avoids the
Habitica failure mode below.

## 5. Device clock

- Habitica trusts device time. Documented consequences: changing timezone can run
  cron **twice in a day**; using two devices in different zones runs cron twice
  every day; changing the custom day start re-runs it. Their mitigation is
  procedural ("Rest in the Inn"), not technical.
- No retrieved source documents monotonic-clock checks, DeviceCheck, or App Attest
  used for this purpose. **Treat as unverified.** If we defend against date
  rewinding with `systemUptime`/`mach_absolute_time()`, we land in the
  `NSPrivacyAccessedAPICategorySystemBootTime` privacy-manifest category.
- There is no server (D-10) and no account. A determined user can always win.

## 6. Travel and the date line

Trophy (Streak API, Apr 2026) documents the accepted industry position:
- store UTC, compare **calendar-day strings in the user's current IANA zone**
- never compare UTC dates (a UTC+10 user's "today" started yesterday in UTC)
- never compare 23/24/25-hour arithmetic (fails on both DST days)
- IANA identifiers only — a `+05:30` offset silently loses DST rules
- recompute against the current zone on **every** interaction
- crossing UTC+12→UTC−12 skips a whole calendar day and can read as a two-day gap
  with no activity; **they say there is no universally correct answer**, document
  the behaviour, and handle support tickets case by case

## 7. Checks we will need

- `freak` days: 23-hour and 25-hour local days
- an occurrence inside the skipped hour, and inside the repeated hour
- `BYMONTHDAY=31` in February (`BYMONTHDAY=31` skips the month; `BYSETPOS=-1`
  gives "last day")
- 29 February on a yearly rule
- first weekday per locale (`Calendar.firstWeekday`, one-based, 1 = Sunday)
- a throw at 23:59 local
- a device whose date is set back a day, and back a year

## Sources

- RFC 5545 (iCalendar) — https://www.rfc-editor.org/rfc/rfc5545.html
- `Calendar.MatchingPolicy` — https://developer.apple.com/documentation/foundation/calendar/matchingpolicy
- Things repeating to-dos — https://culturedcode.com/things/support/articles/2803564
- Streaks: start of day — https://streaks.app/help/start-of-day · 2-day rule — https://streaks.app/help/n-day-rule · vacation — https://streaks.app/help/vacation-mode
- Habitica task model — https://deepwiki.com/HabitRPG/habitica/5.1-task-types-and-properties
- Habitica cron/timezone issues — https://github.com/HabitRPG/habitica/issues/5919
- Todoist recurring dates — https://www.todoist.com/help/todoist/features/introduction-to-recurring-dates-YUYVJJAV
- Streak timezone/DST handling — https://trophy.so/blog/streak-timezone-dst-handling

**Unverified:** Apple's own daily/weekly boundary definition (EventKit pages render
as JavaScript shells); whether Things/Todoist/Streaks document DST at all (they do
not, in the retrieved pages); clock-tamper defences in any shipped habit app.
