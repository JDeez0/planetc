#!/usr/bin/env bash
# Install the pre-commit check (docs only; tests stay in CI or manual).
set -euo pipefail
cd "$(dirname "$0")/.."
[ -d .git ] || { echo "FAIL: not a git repository" >&2; exit 1; }
mkdir -p .git/hooks
cat > .git/hooks/pre-commit <<'HOOK'
#!/usr/bin/env bash
set -e
exec bash scripts/check.sh --fast
HOOK
chmod +x .git/hooks/pre-commit
printf 'Installed .git/hooks/pre-commit (fast checks only).\n'
