#!/usr/bin/env bash
# Process counts. Cheap to run; no test suite. Use at a retro or phase close.
set -euo pipefail
cd "$(dirname "$0")/.."

count_lines() { [ -f "$1" ] && grep -c "$2" "$1" || printf '0'; }
count_files() { find "$1" -maxdepth 1 -name "$2" 2>/dev/null | wc -l | tr -d ' '; }

commits=$(git rev-list --count HEAD 2>/dev/null || printf '0')
docs_commits=$(git log --format='%s' 2>/dev/null | grep -c '^docs:' || true)
fix_commits=$(git log --format='%s' 2>/dev/null | grep -cE '^(fix|correct|repair):' || true)
decisions=$(grep -c '^## [0-9]\{4\}-[0-9][0-9]-[0-9][0-9] — ' DECISIONS.md 2>/dev/null || true)
tds=$(grep -c '^## TD-[0-9]' TECH-DECISIONS.md 2>/dev/null || true)
sessions=$(count_files sessions '20??-??-??-*.md')
peak_day=$(find sessions -maxdepth 1 -name '20??-??-??-*.md' 2>/dev/null \
  | sed 's|.*/||; s|-.*||' | sort | uniq -c | sort -rn | head -1)
firstpass=$(grep -rni 'first pass' PROGRESS.md SESSIONS.md sessions/*.md 2>/dev/null | wc -l | tr -d ' ' || true)
mood=$(grep -rniE '\b(quiet|minimal|cleaner|simpler|clean)\b' DECISIONS.md 2>/dev/null | wc -l | tr -d ' ' || true)
open_inv=$(grep -c '^| INV-[0-9].*| open |' INVARIANTS.md 2>/dev/null || true)
edge_open=$(grep '| planned |' EDGE-CASES.md 2>/dev/null | grep -v '{{' | wc -l | tr -d ' ' || true)

printf '%-22s %s\n' 'commits'            "$commits"
printf '%-22s %s\n' 'docs commits'       "$docs_commits"
printf '%-22s %s\n' 'corrective commits' "$fix_commits"
printf '%-22s %s\n' 'decisions'          "$decisions"
printf '%-22s %s\n' 'technical decisions' "$tds"
printf '%-22s %s\n' 'sessions'           "$sessions"
printf '%-22s %s\n' 'busiest day'        "${peak_day:-none}"
printf '%-22s %s\n' '"first pass" uses'  "$firstpass"
printf '%-22s %s\n' 'mood words in decisions' "$mood"
printf '%-22s %s\n' 'open invariants'    "$open_inv"
printf '%-22s %s\n' 'planned edge cases' "$edge_open"
