#!/usr/bin/env bash
# Trigger the one render run and pull the PNGs back to Linux.
#
#   scripts/render.sh                 # master, workflow ios-render
#   scripts/render.sh some-branch
#   WORKFLOW=ios-render scripts/render.sh
#
# Needs two secrets in the environment (Codemagic → Teams → Personal access tokens, and the app
# id from the Codemagic app URL):
#
#   export CODEMAGIC_API_TOKEN=...
#   export CODEMAGIC_APP_ID=...
#
# A run costs macOS M2 minutes out of 500 free per month (PLANNING.md §3.4). Batch screens into
# one run (AGENTS.md §2b) — this script sends one build, not one per screenshot.
set -euo pipefail

# The two secrets live in one file, outside the repo, readable only by you:
#   ~/.config/planetc/codemagic.env
if [[ -f "$HOME/.config/planetc/codemagic.env" ]]; then
  # shellcheck disable=SC1091
  source "$HOME/.config/planetc/codemagic.env"
fi

: "${CODEMAGIC_API_TOKEN:?set CODEMAGIC_API_TOKEN (Codemagic → personal access token)}"
: "${CODEMAGIC_APP_ID:?set CODEMAGIC_APP_ID (the app id in the Codemagic URL)}"

BRANCH="${1:-master}"
WORKFLOW="${WORKFLOW:-ios-render}"
API="https://api.codemagic.io"
ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
STAMP="$(date +%Y%m%d-%H%M%S)"
DEST="$ROOT/design-notes/renders/$STAMP"

auth=(-H "x-auth-token: $CODEMAGIC_API_TOKEN" -H "Content-Type: application/json")

echo "→ triggering $WORKFLOW on $BRANCH"
build_id="$(
  curl -sS -X POST "$API/builds" "${auth[@]}" \
    -d "$(jq -nc --arg app "$CODEMAGIC_APP_ID" --arg wf "$WORKFLOW" --arg br "$BRANCH" \
      '{appId: $app, workflowId: $wf, branch: $br}')" \
  | jq -r '.buildId // empty'
)"

if [[ -z "$build_id" ]]; then
  echo "no buildId returned — check the token, the app id and that the workflow is named $WORKFLOW" >&2
  exit 1
fi
echo "→ build $build_id"

# Poll. The first run includes `brew install xcodegen`, so allow a long tail.
for attempt in $(seq 1 180); do
  build="$(curl -sS "$API/builds/$build_id" "${auth[@]}" | jq '.build // .')"
  status="$(jq -r '.status // "unknown"' <<<"$build")"
  printf '\r   %s (%s)' "$status" "$attempt"
  if [[ "$status" == "finished" ]]; then
    echo
    break
  fi
  sleep 20
done

# Codemagic reports a good run as `status: finished` and leaves `buildStatus` null, so "success"
# is a set, not a word — checking for the literal string failed every render that worked.
outcome="$(jq -r '.buildStatus // .status' <<<"$build")"
echo "→ outcome: $outcome"
case "$outcome" in
  finished|success) ;;
  *)
  jq -r '"   log: " + (.buildActions[]? | select(.name | test("Render|Tokens|Xcode"; "i")) | "\(.name): \(.status // "")")' <<<"$build" || true
     echo "   open https://codemagic.io/app/$CODEMAGIC_APP_ID/build/$build_id" >&2
     exit 1 ;;
esac

urls="$(jq -r '(.artifacts // .artefacts // [])[] | select(.type? == "file" or .type? == "bundle" or .type? == null) | .url' <<<"$build")"
if [[ -z "${urls:-}" ]]; then
  echo "build succeeded but returned no artifact URLs — check the artifacts glob in codemagic.yaml" >&2
  exit 1
fi

mkdir -p "$DEST"
while read -r url; do
  [[ -z "$url" || "$url" == "null" ]] && continue
  name="$(basename "${url%%\?*}")"
  curl -sSL "$url" -H "x-auth-token: $CODEMAGIC_API_TOKEN" -o "$DEST/$name"
  # Codemagic zips a set of artifacts; unpack so the PNGs sit where you can look at them.
  if [[ "$name" == *.zip ]]; then
    ( cd "$DEST" && unzip -o -q "$name" )
    # the bundle unpacks under artifacts/ (plus an .xcresult and a build log); lift the PNGs out
    if [[ -d "$DEST/artifacts" ]]; then
      mv "$DEST"/artifacts/*.png "$DEST"/ 2>/dev/null || true
      rm -rf "$DEST/artifacts"
    fi
    rm -f "$DEST/$name"
    find "$DEST" -maxdepth 1 -name '*.png' -print
  fi
  echo "   $DEST/$name"
done <<<"$urls"

# Measure the render against the manifest before anyone looks at it. D-191 and D-193 were both
# found this way — by pixels, not by eye — and both were invisible in the sheet.
echo
if python3 "$ROOT/scripts/verify.py" "$DEST"; then
  echo "→ the render agrees with design/"
else
  echo "→ the render disagrees with design/ — see the table above, and trust the render" >&2
fi

echo "→ rendered set is in $DEST"
echo "  Next: a numbered values sheet beside each render (design-notes/values.md), then the"
echo "  founder replies in the form '3 bigger · 6 lower · 4 duller' (AGENTS.md §2b)."
