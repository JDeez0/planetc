#!/usr/bin/env bash
# status.sh — the handoff in one screen. Everything printed here is counted, never typed.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

row() { printf '%-26s %s\n' "$1" "$2"; }

echo "planetc — $(date +%Y-%m-%d)"
row "phase" "design — reference screens, one render pipeline (D-23, narrowed by D-104; D-238)"
row "branch" "$(git rev-parse --abbrev-ref HEAD 2>/dev/null)"
echo

echo "ledger (USER-FACING.md)"
row "  rows" "$(grep -cE '^\| [A-Z]{2}-[0-9]{2}' USER-FACING.md)"
row "  not yet locked" "$(grep -E '^\| [A-Z]{2}-[0-9]{2}' USER-FACING.md | grep -vc '| L |' || true)"
row "  locked" "$(grep -cE '^\| [A-Z]{2}-[0-9]{2}.*\| L ' USER-FACING.md || true)"
row "  rule holes" "$(grep -cE '^\| [A-Z]{2}-[0-9]{2}.*rule hole' USER-FACING.md || true)"
echo

echo "inventory (INVENTORY.md)"
row "  rows" "$(grep -cE '^\| [A-Z]{2}-[0-9]{2}' INVENTORY.md)"
row "  wireframe todo" "$(grep -E '^\| [A-Z]{2}-[0-9]{2}' INVENTORY.md | grep -c '| todo |' || true)"
row "  wireframe done" "$(grep -E '^\| [A-Z]{2}-[0-9]{2}' INVENTORY.md | grep -c '| done |' || true)"
row "  gaps" "$(grep -cE '^\| [A-Z]{2}-[0-9]{2}.*\*\*gap\*\*' INVENTORY.md || true)"
echo

echo "copy (COPY.md)"
row "  slots chosen" "$(grep -cE '^\| C-[0-9]{3}.*\| chosen \|' COPY.md || true)"
row "  slots draft" "$(grep -cE '^\| C-[0-9]{3}.*\| draft \|' COPY.md || true)"
row "  slots none" "$(grep -cE '^\| C-[0-9]{3}.*\| none \|' COPY.md || true)"
echo

echo "tokens (design/tokens.md)"
row "  locked" "$(grep -cE '\| L \|' design/tokens.md || true)"
row "  proposed" "$(grep -cE '\| P \|' design/tokens.md || true)"
row "  open" "$(grep -cE '\| O \|' design/tokens.md || true)"
echo

echo "questions (QUESTIONS.md)"
row "  open" "$(grep -cE '^\| Q-[0-9]{2}.*\| open \|' QUESTIONS.md || true)"
row "  answered" "$(grep -cE '^\| Q-[0-9]{2}.*\| answered \|' QUESTIONS.md || true)"
row "  deferred/waived" "$(grep -cE '^\| Q-[0-9]{2}.*\| (deferred|waived) \|' QUESTIONS.md || true)"
echo "  by session:"
grep -E '^\| Q-[0-9]{2}' QUESTIONS.md | grep -E '\| open \|' |
  awk -F'|' '{gsub(/ /,"",$4); print $4}' | sort | uniq -c |
  sed 's/^/    /'
echo

echo "next"
# the next session is the first one whose ledger rows are not all locked
nxt=$(grep -E '^\| [A-Z]{2}-[0-9]{2}' USER-FACING.md | grep -v '| L |' |
      grep -oE '\| S[0-9]+ \|' | tr -d '| ' | sort -t S -k2 -n | head -1)
row "  next session" "${nxt:-none}"
oq=$(grep -E "^\| Q-[0-9]{2}" QUESTIONS.md | grep -E "\| $nxt \|" | grep -c 'open')
row "  open questions there" "$oq"
row "  decisions" "$(grep -cE '^## 20[0-9]{2}-[0-9]{2}' DECISIONS.md)"
row "  last decision" "$(grep -E '^## 20[0-9]{2}-[0-9]{2}' DECISIONS.md | tail -1 | cut -c4-40)"
echo
echo "boards: cd samples && python3 -m http.server 8765   →  http://localhost:8765"
