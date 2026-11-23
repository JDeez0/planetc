#!/usr/bin/env bash
# Project integrity check. Portable: bash + python3.
# Usage: scripts/check.sh [--gate ID]
set -euo pipefail
cd "$(dirname "$0")/.."

fail=0
say() { printf '%s\n' "$*"; }
bad() { printf 'FAIL: %s\n' "$*" >&2; fail=1; }
command -v python3 >/dev/null 2>&1 || { echo "FAIL: python3 is required." >&2; exit 1; }

fast=0
gate=""
while [ $# -gt 0 ]; do
  case "$1" in
    --fast) fast=1; shift ;;
    --gate) gate="${2:-}"; shift 2 ;;
    *) shift ;;
  esac
done

if [ -f .lite ]; then
  required=(
    README.md AGENTS.md PLAN.md DECISIONS.md TECH-DECISIONS.md
    EDGE-CASES.md COPY.md PROGRESS.md SESSIONS.md sessions/TEMPLATE.md
    INVARIANTS.md Makefile
  )
else
  required=(
    README.md AGENTS.md PLAN.md DECISIONS.md TECH-DECISIONS.md
    EDGE-CASES.md QUESTIONS.md USER-FACING.md
    COPY.md SURFACES.md GATES.md CRITICAL-REVIEW.md PROGRESS.md
    SESSIONS.md sessions/TEMPLATE.md sessions/README.md V2-IDEAS.md
    INVARIANTS.md Makefile
  )
fi
for f in "${required[@]}"; do
  [ -s "$f" ] || bad "missing or empty required file: $f"
done

# Scaffold placeholders must be substituted.
if grep -q '{{APP}}' README.md AGENTS.md 2>/dev/null; then
  bad "unsubstituted {{APP}} in README.md or AGENTS.md"
fi

# "First pass" is debt, not a status. Ban it in current documents.
if [ -f PROGRESS.md ] || [ -d sessions ]; then
  if grep -rni 'first pass' PROGRESS.md SESSIONS.md sessions/*.md 2>/dev/null | grep -v 'sessions/TEMPLATE.md' >/dev/null 2>&1; then
    bad 'the phrase "first pass" appears; mark the surface done or name the debt'
  fi
fi

# Whitespace + conflict markers (only inside a git work tree).
if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
  git diff --check >/dev/null 2>&1 || bad "unstaged whitespace errors"
  git diff --cached --check >/dev/null 2>&1 || bad "staged whitespace errors"
  if git grep -qE '^(<<<<<<<|=======|>>>>>>>)' -- . 2>/dev/null; then
    bad "conflict markers found"
  fi
fi

# Decision index contiguous and matching entries.
python3 - <<'PY' || fail=1
from pathlib import Path
import re, sys
p = Path('DECISIONS.md'); text = p.read_text(encoding='utf-8')
head, sep, _ = text.partition('\n---\n')
if not sep:
    print('FAIL: DECISIONS.md has no index separator', file=sys.stderr); sys.exit(1)
nums = [int(m.group(1)) for m in re.finditer(r'^(\d+)\.\s', head, re.M)]
if not nums:
    print('FAIL: DECISIONS.md index has no numbered entries', file=sys.stderr); sys.exit(1)
if nums != list(range(1, max(nums) + 1)):
    print(f'FAIL: DECISIONS.md index is not contiguous: {nums}', file=sys.stderr); sys.exit(1)
entries = len(re.findall(r'^## \d{4}-\d{2}-\d{2} — ', text, re.M))
if entries != len(nums):
    print(f'FAIL: {len(nums)} index rows but {entries} entries', file=sys.stderr); sys.exit(1)
print(f'OK: {entries} decision entries')

# Every decision entry carries a why and a status.
body = text.split('\n---\n', 1)[1]
blocks = re.split(r'(?m)^## \d{4}-\d{2}-\d{2} — ', body)[1:]
missing = []
for i, b in enumerate(blocks, start=1):
    if not re.search(r'\*\*Why[.:]?\*\*', b): missing.append((i, 'Why'))
    if not re.search(r'\*\*Status[.:]?\*\*', b): missing.append((i, 'Status'))
if missing:
    for i, field in missing:
        print(f'FAIL: decision entry {i} missing **{field}**', file=sys.stderr)
    sys.exit(1)
print(f'OK: every decision has Why and Status')
PY

# Technical decision IDs contiguous.
python3 - <<'PY' || fail=1
from pathlib import Path
import re, sys
ids = [int(m.group(1)) for m in re.finditer(r'^## TD-(\d+)\s+—', Path('TECH-DECISIONS.md').read_text(encoding='utf-8'), re.M)]
if not ids:
    print('FAIL: no TD entries', file=sys.stderr); sys.exit(1)
if ids != list(range(1, max(ids) + 1)):
    print(f'FAIL: TD IDs not contiguous: {ids}', file=sys.stderr); sys.exit(1)
print(f'OK: {len(ids)} technical decisions')
PY

# Every session record indexed.
python3 - <<'PY' || fail=1
from pathlib import Path
import re, sys
index = Path('SESSIONS.md').read_text(encoding='utf-8')
index = re.sub(r'<!--.*?-->', '', index, flags=re.S)
linked = set(re.findall(r'\((sessions/[^)]+\.md)\)', index))
records = {str(p) for p in Path('sessions').glob('*.md') if p.name not in {'README.md', 'TEMPLATE.md'}}
missing = sorted(records - linked)
if missing:
    print('FAIL: session records missing from SESSIONS.md: ' + ', '.join(missing), file=sys.stderr); sys.exit(1)
for p in records:
    if not re.match(r'^20\d{2}-\d{2}-\d{2}-[a-z0-9][a-z0-9-]*\.md$', Path(p).name):
        print(f'FAIL: session filename not YYYY-MM-DD-topic.md: {p}', file=sys.stderr); sys.exit(1)
print(f'OK: {len(records)} session record(s) indexed')
PY

# Relative markdown links resolve.
python3 - <<'PY' || fail=1
from pathlib import Path
import re, sys
bad = 0
link_re = re.compile(r'\[[^\]]*\]\(([^)]+)\)')
for md in sorted(Path('.').rglob('*.md')):
    if any(part in {'.git', '.build', 'node_modules'} for part in md.parts):
        continue
    text = re.sub(r'```.*?```', '', md.read_text(encoding='utf-8'), flags=re.S)
    text = re.sub(r'<!--.*?-->', '', text, flags=re.S)
    text = re.sub(r'`[^`]*`', '', text)
    for target in link_re.findall(text):
        target = target.strip()
        if target.startswith(('http://', 'https://', 'mailto:', '#')):
            continue
        path = target.split('#', 1)[0].split('?', 1)[0]
        if path and not (md.parent / path).resolve().exists():
            print(f'FAIL: broken link in {md}: {target}', file=sys.stderr); bad = 1
sys.exit(1 if bad else 0)
PY

# Retired terms (optional file: .checks/retired.txt).
if [ -f .checks/retired.txt ]; then
  while IFS= read -r term; do
    [ -z "$term" ] && continue
    case "$term" in \#*) continue ;; esac
    if git rev-parse --is-inside-work-tree >/dev/null 2>&1; then
      if git grep -nF -- "$term" -- ':!DECISIONS.md' ':!TECH-DECISIONS.md' ':!sessions' >/dev/null 2>&1; then
        bad "retired term in a current document: $term"
      fi
    elif grep -rnF --exclude-dir=.git --exclude=DECISIONS.md --exclude=TECH-DECISIONS.md -- "$term" . >/dev/null 2>&1; then
      bad "retired term in a current document: $term"
    fi
  done < .checks/retired.txt
fi

# Invariants: warn while open; a gate can require them.
if [ -f INVARIANTS.md ]; then
  open_count=$(grep -c '^| INV-[0-9].*| open |' INVARIANTS.md 2>/dev/null || true)
  if [ "${open_count:-0}" -gt 0 ]; then
    say "WARN: $open_count invariant(s) still open in INVARIANTS.md"
  fi
  if grep -q '^| INV-[0-9]' INVARIANTS.md; then
    bad_rows=$(grep '^| INV-[0-9]' INVARIANTS.md | grep -vE '\| (covered|waived|open) \|' || true)
    [ -z "$bad_rows" ] || bad "INVARIANTS.md row without covered/waived/open status"
  fi
fi

# Preview board: only checked when the project has one.
if [ -s design/preview.html ] && [ ! -s design/preview.png ]; then
  say "WARN: design/preview.html has no matching preview.png"
fi

# Gate check.
if [ "$fast" -eq 0 ] && [ -n "$gate" ]; then
  if python3 - "$gate" <<'PY'
import re, sys
from pathlib import Path
gate = sys.argv[1]
text = Path('GATES.md').read_text(encoding='utf-8')
m = re.search(rf'^## GATE {re.escape(gate)}\b(.*?)(?=^## GATE |\Z)', text, re.M | re.S)
if not m:
    print(f'FAIL: gate {gate} not found in GATES.md', file=sys.stderr); sys.exit(1)
body = m.group(1)
open_items = re.findall(r'^- \[ \] (.+)$', body, re.M)
missing_proofs = [p for p in re.findall(r'`(\.proof/[^`]+)`', body) if not Path(p).exists()]
if open_items:
    print('FAIL: gate has unchecked items:', *open_items, sep='\n  ', file=sys.stderr)
if missing_proofs:
    print('FAIL: gate proofs missing:', *missing_proofs, sep='\n  ', file=sys.stderr)
sys.exit(1 if (open_items or missing_proofs) else 0)
PY
  then say "OK: gate $gate"; else fail=1; fi
fi

# Tests.
if [ "$fast" -eq 1 ]; then
  say "SKIP: tests (--fast)"
elif [ -x scripts/test.sh ]; then
  say "Running scripts/test.sh"; scripts/test.sh || bad "tests failed"
elif [ -f Package.swift ] && command -v swift >/dev/null 2>&1; then
  say "Running swift test"; swift test || bad "swift tests failed"
elif [ -f package.json ] && command -v npm >/dev/null 2>&1; then
  say "npm test"; npm test --silent || bad "npm tests failed"
else
  say "SKIP: no test runner found"
fi

if [ "$fail" -ne 0 ]; then say "Checks failed."; exit 1; fi
if [ "$fast" -eq 1 ]; then say "Checks passed (fast)."; else say "Checks passed."; fi
