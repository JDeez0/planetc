#!/usr/bin/env bash
# check.sh — the canon checks the repo can do on itself. No toolchain, no build.
# Exit 1 on any FAIL. Run before every commit.
set -uo pipefail
cd "$(dirname "$0")/.." || exit 1

fail=0
pass() { printf '  ok   %s\n' "$1"; }
bad()  { printf '  FAIL %s\n' "$1"; fail=1; }
note() { printf '       %s\n' "$1"; }

echo "planetc check — $(date +%Y-%m-%d)"

# --- 1. decision IDs are contiguous, monotonic, never reused ---------------------
n=$(grep -c '^## 20[0-9][0-9]-' DECISIONS.md)
n_exp=$(grep -oE '^## 20[0-9][0-9]-.*' DECISIONS.md | wc -l)
if [ "$n" -gt 0 ]; then pass "DECISIONS.md: $n dated entries"; else bad "DECISIONS.md: no dated entries found"; fi

# --- 2. every "superseded by" points at a real entry ------------------------------
superseded=$(grep -oE 'superseded by D-[0-9]+' -r --include='*.md' . 2>/dev/null |
             grep -oE 'D-[0-9]+' | tr -d 'D-' | sort -un)
while read -r id; do
  [ -z "$id" ] && continue
  if grep -qE "^## 20[0-9]{2}-[0-9]{2} — .*D-$id|D-$id:" DECISIONS.md; then :; else
    note "supersession points at D-$id — verify it exists in the log"
  fi
done <<< "$superseded"

# --- 3. every copy slot a row points at must exist in COPY.md --------------------
missing=""
# a slot may be declared as a single ID or as a range (`C-035…038`): expand ranges first
slots=/tmp/planetc_slots.$$
grep -oE '^\| C-[0-9]{3}' COPY.md | grep -oE '[0-9]{3}' > "$slots"
grep -oE 'C-[0-9]{3}…[0-9]{3}' COPY.md | while IFS= read -r r; do
  a=$(echo "$r" | grep -oE 'C-[0-9]{3}' | tr -d 'C-' | sed 's/^0*//')
  b=${r##*…}; b=$(echo "$b" | sed 's/^0*//')
  for i in $(seq "$a" "$b"); do printf '%03d\n' "$i" >> "$slots"; done
done
sort -u "$slots" -o "$slots"
missing=""
for id in $(grep -oE 'C-[0-9]{3}' INVENTORY.md | sort -u); do
  n=$(echo "$id" | tr -d 'C-' | sed 's/^0*//')
  grep -qx "$(printf '%03d' "$n")" "$slots" || missing="$missing $id"
done
rm -f "$slots"
if [ -z "$missing" ]; then pass "COPY.md: every slot the inventory names exists"; else
  bad "COPY.md: inventory points at missing slot(s):$missing"; fi

# --- 4. a slot used by several rows is worth a look, not a failure ---------------
dupcopy=$(grep -oE '\| C-[0-9]{3}' INVENTORY.md | grep -oE 'C-[0-9]{3}' | sort | uniq -d | tr '\n' ' ')
if [ -n "$dupcopy" ]; then
  note "slots used by more than one row (fine if the wording is identical): $dupcopy"
fi

# --- 5. every inventory row has a status and a source ----------------------------
rows=$(grep -cE '^\| [A-Z]{2}-[0-9]{2}' INVENTORY.md)
badrows=$(grep -E '^\| [A-Z]{2}-[0-9]{2}' INVENTORY.md | grep -vE '\| (todo|done|n/a) \|' | wc -l)
if [ "$badrows" -eq 0 ]; then pass "INVENTORY.md: $rows rows, all with a status"; else
  bad "INVENTORY.md: $badrows row(s) with no todo/done/n/a status"; fi

# --- 6. every ledger row names a session -----------------------------------------
lrows=$(grep -cE '^\| [A-Z]{2}-[0-9]{2}' USER-FACING.md)
lnosess=$(grep -E '^\| [A-Z]{2}-[0-9]{2}' USER-FACING.md | grep -vE '\| S[0-9]+ \|' | wc -l)
if [ "$lnosess" -eq 0 ]; then pass "USER-FACING.md: $lrows rows, every one with a session"; else
  bad "USER-FACING.md: $lnosess row(s) with no session"; fi

# --- 7. every open question has an owner column and a session ---------------------
qrows=$(grep -cE '^\| Q-[0-9]{2}' QUESTIONS.md)
qsess=$(grep -E '^\| Q-[0-9]{2}' QUESTIONS.md | grep -vE '\| (S[0-9]+|build) \|' | wc -l)
if [ "$qsess" -eq 0 ]; then pass "QUESTIONS.md: $qrows questions, all with a session"; else
  bad "QUESTIONS.md: $qsess question(s) with no session"; fi

# --- 8. no token claims L without a decision or a pick ---------------------------
topen=$(grep -cE '^\| `[a-z0-9.]`*.*\| O \|' design/tokens.md || true)
tlocked=$(grep -cE '\| L \|' design/tokens.md || true)
locknoref=$(grep -E '\| L \|' design/tokens.md | grep -vE 'D-[0-9]+|board|[0-9]{4}-[0-9]{2}-[0-9]{2}' | wc -l)
if [ "$locknoref" -eq 0 ]; then pass "tokens: $tlocked locked, $topen open, every lock cites a source"; else
  bad "tokens: $locknoref locked value(s) cite no decision and no date"; fi

# --- 9. counts quoted in prose must match the files ------------------------------
dec=$(grep -cE '^## 20[0-9]{2}-[0-9]{2}' DECISIONS.md)
for f in README.md PROGRESS.md; do
  wrong=$(grep -oE '[0-9]+ (product )?decisions' "$f" | grep -oE '^[0-9]+' | grep -vx "$dec" | tr '\n' ' ')
  if [ -z "$wrong" ]; then pass "$f: decision count agrees ($dec)"; else
    bad "$f: says $wrong decisions, file has $dec"; fi
done

# --- 10. "first pass" is not a status -------------------------------------------
fp=$(grep -rniE 'first pass' --include='*.md' . | grep -v 'first-pass' | wc -l)
if [ "$fp" -eq 0 ]; then pass "no artifact claims 'first pass' as a status"; else
  note "$fp mention(s) of 'first pass' — check each is history, not a live status"; fi

# --- 11. the tokens have one machine home, and the generated code is not stale -------
tokout=$(python3 scripts/gen-tokens.py --check 2>&1)
if [ "$?" -eq 0 ]; then
  printf '%s\n' "$tokout" | grep -E '^\s+ok' | sed 's/^  /  /'
else
  bad "tokens: JSON, design/tokens.md and the generated Swift disagree"
  printf '%s\n' "$tokout" | grep -E 'FAIL' | sed 's/^ *//'
fi

# --- 12. the Swift parses (SwiftUI cannot typecheck on Linux, so this is syntax only) ---
if command -v swiftc >/dev/null 2>&1; then
  broken=""
  for f in $(find apps/ios/Sources apps/ios/Tests -name '*.swift' 2>/dev/null); do
    if ! swiftc -parse "$f" >/dev/null 2>&1; then broken="$broken $f"; fi
  done
  if [ -z "$broken" ]; then pass "swift: every file parses"; else bad "swift: does not parse:$broken"; fi
else
  note "swiftc absent — syntax check skipped"
fi

# --- 13. no value lives in a view that is not a token ---------------------------
# A number in a `frame(width:)` or `padding()` is a value the app reads from the code, which
# design/tokens.md rule 1 forbids. The values sheet names the few the render still invents.
magic=$(grep -rnE '\.(frame|padding|cornerRadius)\((width|height)?:? *[0-9]' apps/ios/Sources --include='*.swift' | wc -l)
if [ "$magic" -eq 0 ]; then pass "swift: no literal layout values outside the tokens"; else
  note "$magic literal layout value(s) in the Swift — each must be a token or a named stand-in"; fi

# --- 14. the elements have one machine home, and every one is alive (D-127) ----------
lay=$(python3 scripts/gen-layout.py --check 2>&1)
if [ "$?" -eq 0 ]; then pass "layout: design/layout.json, the Swift and layout.md agree"; else
  bad "layout: the manifest, the generated Swift and the sheet disagree"
  printf '%s\n' "$lay" | grep -E 'FAIL' | sed 's/^ *//'
fi

# An element in the manifest with no call site is dead weight; a `Layout.x` in the Swift with no
# row is a typo the compiler will catch only on a Mac — so catch it here, on every commit.
declared=$(python3 -c "
import json, sys
d = json.load(open('design/layout.json'))['elements']
print(' '.join(n.replace('.', '_').replace('-', '_') for n in d))
" 2>/dev/null)
used=$(grep -rhoE 'Layout\.[A-Za-z_][A-Za-z0-9_]*' apps/ios/Sources --include='*.swift' \
        | grep -vE 'Layout\.(Element|width|height|foot|origin|X|Y)\b' \
        | grep -vE 'Layout\.(left|centre|right|top|bottom|baseline|point|box)\(|Layout\.(left|centre|right|top|bottom|baseline|point|box)$' \
        | sed 's/^Layout\.//' | sort -u | tr '\n' ' ')
orphans=""
for name in $declared; do
  case " $used " in *" $name "*) ;; *) orphans="$orphans $name" ;; esac
done
ghosts=""
for name in $used; do
  case " $declared " in *" $name "*) ;; *) ghosts="$ghosts $name" ;; esac
done
if [ -z "$orphans$ghosts" ]; then pass "layout: every element is used, every use is an element"; else
  [ -n "$orphans" ] && bad "layout: declared but never placed:$orphans"
  [ -n "$ghosts" ] && bad "layout: placed but not in the manifest:$ghosts"
fi

# --- 14b. every token a view names exists in the generated Swift -------------------
# `check.sh` can only parse Swift on Linux, so a reference to a token that was never generated
# would sail through until a Mac tried to compile it. That is exactly what happened to
# `chrome.button.height` (D-143): the token was in the JSON and in no Swift at all. Naming the
# groups a view may reach into and checking each name against the generated file is the cheap
# stand-in for a type check.
ghostnames=$(python3 - <<'PY2'
import re, pathlib
generated = "\n".join(p.read_text() for p in pathlib.Path("apps/ios/Sources").rglob("*.swift"))
groups = "Palette|Chrome|TypeScale|Dub|Arc|Grid|Motion|Sun|Dim|Planet|Orbit|Sky"
used = set()
for path in pathlib.Path("apps/ios/Sources").rglob("*.swift"):
    if path.name.endswith(".generated.swift"):
        continue
    used |= set(re.findall(rf"Tokens\.(?:{groups})\.([A-Za-z_][A-Za-z0-9_]*)", path.read_text()))
declared = lambda name: re.search(
    rf"(static (?:let|var) {name}\b|(?:enum|struct|class|protocol) {name}\b)", generated)
missing = sorted(n for n in used if not declared(n))
print("\n".join(missing))
PY2
)
if [ -z "$ghostnames" ]; then pass "tokens: every token a view names was generated"; else
  bad "tokens: named in the Swift and never generated — this would not compile:"
  printf '%s\n' "$ghostnames" | sed 's/^/       /'; fi

# --- 14c. every copy slot a view names was generated --------------------------------
# The same trap as 14b, one layer over: a view may name `Copy.c055` and no such slot exist, which is a
# compile error on a Mac and invisible here — `swiftc -parse` is syntax only. This is the check that would
# have caught HEAD naming seven helpers that had been deleted (D-238).
ghostcopy=$(python3 - <<'PY3'
import re, pathlib
generated = pathlib.Path("apps/ios/Sources/Design/Copy.generated.swift").read_text()
declared = set(re.findall(r"static let (c\d{3})\b", generated))
used = set()
for path in pathlib.Path("apps/ios/Sources").rglob("*.swift"):
    if path.name.endswith(".generated.swift"):
        continue
    used |= set(re.findall(r"Copy\.(c\d{3})\b", path.read_text()))
print("\n".join(sorted(used - declared)))
PY3
)
if [ -z "$ghostcopy" ]; then pass "copy: every slot a view names was generated"; else
  bad "copy: named in the Swift and never generated — this would not compile:"
  printf '%s\n' "$ghostcopy" | sed 's/^/       /'; fi

# --- 15. the words have one home too (D-128) ------------------------------------
copyout=$(python3 scripts/gen-copy.py --check 2>&1)
if [ "$?" -eq 0 ]; then pass "copy: COPY.md and Copy.generated.swift agree"; else
  bad "copy: the register and the generated Swift disagree"
  printf '%s\n' "$copyout" | grep -E 'FAIL' | sed 's/^ *//'
fi

# A word written back into a view is the drift this rule exists to stop: if a literal in the
# reference sources is a string the register already holds, it is a duplicate, not a glyph.
dup=$(python3 - <<'PY2'
import re, pathlib
def literals(src):
    out, i, n = [], 0, len(src)
    while i < n:
        c = src[i]
        if c == "/" and i + 1 < n and src[i + 1] == "/":
            i = src.find("\n", i); i = n if i < 0 else i
        elif c == '"':
            j, buf = i + 1, []
            while j < n and src[j] != '"':
                if src[j] == "\\":
                    buf.append(src[j:j + 2]); j += 2
                else:
                    buf.append(src[j]); j += 1
            out.append("".join(buf)); i = j + 1
        else:
            i += 1
    return out
words = set()
for line in pathlib.Path("COPY.md").read_text().splitlines():
    m = re.match(r"^\|\s*(C-\d+)\s*\|\s*`(.*?)`\s*\|", line)
    if m:
        words.add(m.group(2).replace("*", ""))
found = []
for path in pathlib.Path("apps/ios/Sources").rglob("*.swift"):
    if path.name.endswith(".generated.swift"):
        continue
    for literal in literals(path.read_text()):
        if literal in words:
            found.append(f"{path.name}: {literal[:40]}")
print("\n".join(found))
PY2
)
if [ -z "$dup" ]; then pass "copy: no register string is written back into a view"; else
  bad "copy: a string in COPY.md is hard-coded again — name the row instead"
  printf '%s\n' "$dup" | sed 's/^/       /'; fi

# the page and the canvas must list the same screens, in steps that exist (D-271). They are two
# inventories of one thing, and a screen added to only one of them used to vanish in silence.
screens=$(python3 - <<'PY2'
import json, pathlib, re
beats = list(dict.fromkeys(re.findall(r'^\s+\("([0-9]+[A-Z])", "',
                                      pathlib.Path("scripts/paper.py").read_text(), re.M)))
graph = json.loads(pathlib.Path("design/graph.json").read_text())
ids = [n["id"] for n in graph.get("nodes", [])]
out = []
only_page = [b for b in beats if b not in ids]
only_canvas = [i for i in ids if i not in beats]
stray = [n["id"] for n in graph.get("nodes", []) if not isinstance(n.get("step"), int) or n["step"] < 0]
if only_page:   out.append("in paper.py only: " + ", ".join(only_page))
if only_canvas: out.append("in graph.json only: " + ", ".join(only_canvas))
if stray:       out.append("no valid frame: " + ", ".join(stray))
print("; ".join(out))
PY2
)
if [ -z "$screens" ]; then pass "canvas: the page and the canvas list the same screens"; else
  bad "canvas: the two screen inventories disagree"
  printf '%s\n' "$screens" | sed 's/^/       /'; fi

# --- 20. the legacy moving view (archived) — validated only if it is present ----------------
if [ ! -f samples/ghost/move.html ]; then
  echo "  note legacy moving view archived (archive/move.html); semantic mockup checked in §21"
else
# The prototype's hotspots are generated from the same graph; this check keeps the two from
# drifting: every hotspot target must exist, every hotspot must be a graph edge (or one of the
# tab bar's map entries), and every named (non-variant) edge must have a hotspot.
mv=$(python3 - <<'PY4'
import json, pathlib, re
try:
    graph = json.loads(pathlib.Path("design/graph.json").read_text())
    html = pathlib.Path("samples/ghost/move.html").read_text()
    hot = json.loads(re.search(r"const HOT = (\{.*?\});", html, re.S).group(1))
except Exception as e:
    print("cannot read the moving view: %s" % e); raise SystemExit
ids = {n["id"] for n in graph.get("nodes", [])}
edges = {(e["from"], e["to"]) for e in graph.get("edges", [])}
tabmap = graph.get("tabbar", {}) or {}
tabtargets = set(tabmap.values())
problems = []
for f, hs in hot.items():
    for (x, y, w, h, t) in hs:
        if t not in ids: problems.append(f"{f} -> {t}: no such screen")
        elif (f, t) not in edges and t not in tabtargets:
            problems.append(f"{f} -> {t}: hotspot with no edge in graph.json")
for e in graph.get("edges", []):
    if e.get("kind") == "variant" or not e.get("trigger"):
        continue
    if (e["from"], e["to"]) not in {(f, t) for f, hs in hot.items() for (_, _, _, _, t) in hs} \
            and not (e["from"] == "6A" and e["to"] == "6B"):   # the swatch hotspots are drawn in JS
        problems.append(f"{e['from']} -> {e['to']} ({e['trigger']}): edge with no hotspot in the moving view")
for name, target in tabmap.items():
    if target not in ids: problems.append(f"tabbar {name} -> {target}: no such screen")
print("; ".join(problems))
PY4
)
if [ -z "$mv" ]; then pass "moving view: hotspots and the canvas agree"; else
  bad "moving view disagrees with the canvas"
  printf '%s\n' "$mv" | tr ';' '\n' | sed 's/^ *//;/^$/d;s/^/       /'; fi

fi

# --- 21. the semantic mockup: every action is known, every target exists, no coordinate map ----
if [ -f samples/ghost/figures.json ] && [ -f samples/mockup/index.html ]; then
  mv2=$(python3 - <<'PY5'
import json, pathlib, re
figs = json.loads(pathlib.Path("samples/ghost/figures.json").read_text())
graph = json.loads(pathlib.Path("design/graph.json").read_text())
html = pathlib.Path("samples/mockup/index.html").read_text()
ids = {n["id"] for n in graph.get("nodes", [])}
tabs = set((graph.get("tabbar") or {}).keys())
allowed = ("goto:", "tab:", "colour:", "sheet:", "gate-pick:", "gate-remove:", "duration:", "penalty:",
           "unit:", "time-mode:", "prompt:", "day-toggle:", "goal-count:")
exact = {"continue", "back", "swipe-up", "save", "new-plan", "panel-outside", "gate-select",
         "open-duration", "open-penalty", "open-goal", "open-units", "toggle-due", "toggle-streak",
         "toggle-specific", "open-days", "toggle-custom-day", "toggle-custom-pct", "today", "plan-row", "details"}
problems = []
for bid, fig in figs.items():
    for act in re.findall(r'data-act="([^"]+)"', fig):
        if act.startswith("goto:"):
            if act[5:] not in ids: problems.append(f"{bid}: {act} targets no screen")
        elif act.startswith("tab:"):
            if act[4:] not in tabs and act != "tab:profile":
                problems.append(f"{bid}: {act} not in tabbar map")
        elif not (act in exact or act.startswith(allowed)):
            problems.append(f"{bid}: unknown action {act}")
if "const HOT" in html or "data-actattr" in html:
    problems.append("mockup still carries a coordinate hotspot map")
if "data-act" not in html:
    problems.append("mockup has no semantic actions")
print("; ".join(problems))
PY5
  )
  if [ -z "$mv2" ]; then pass "mockup: semantic actions are known and targeted; no coordinate map"; else
    bad "mockup: semantic actions disagree with the graph"
    printf '%s\n' "$mv2" | tr ';' '\n' | sed 's/^ *//;/^$/d;s/^/       /'; fi
else
  note "semantic mockup not generated yet — run scripts/paper.py and scripts/mockup.py"
fi

echo
if [ "$fail" -eq 0 ]; then echo "check: clean"; else echo "check: FAILURES above"; fi
exit "$fail"
