#!/usr/bin/env bash
# Five-line handoff. Reads the repo; changes nothing.
set -euo pipefail
cd "$(dirname "$0")/.."

phase=$(sed -n 's/^\*\*Phase:\*\* *//p' PROGRESS.md 2>/dev/null | head -1)
next=$(awk '/^## Next/{f=1;next} f&&/^[0-9]+\./{sub(/^[0-9]+\. */,""); print; exit}' PROGRESS.md 2>/dev/null)
blocked=$(awk '/^## Blocked/{f=1;next} f&&/^- /{print;exit}' PROGRESS.md 2>/dev/null)
last=$(git log -1 --format='%h %s' 2>/dev/null || printf 'no commits')
dirty=$(git status --porcelain 2>/dev/null | wc -l | tr -d ' ')
sessions=$(find sessions -maxdepth 1 -name '20??-??-??-*.md' 2>/dev/null | wc -l | tr -d ' ')

printf 'Phase:       %s\n' "${phase:-unknown}"
printf 'Last:        %s\n' "$last"
printf 'Uncommitted: %s file(s)\n' "${dirty:-0}"
printf 'Sessions:    %s\n' "${sessions:-0}"
printf 'Next:        %s\n' "${next:-none recorded}"
printf 'Blocked:     %s\n' "${blocked:--}"
