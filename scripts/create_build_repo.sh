#!/usr/bin/env bash
# Run AT OR AFTER KICKOFF (Sat 12 Dec 2026, 06:00 AoE = 18:00 UTC).
# Creates the fresh PUBLIC build repo next to this folder, with README template, templates,
# progress workflow, and all D-Day labels / milestones / epics / issues.
#
# Usage: scripts/create_build_repo.sh [repo-name]            (default: ionosphere-blindspot)
#        scripts/create_build_repo.sh --dry-run               (preview only, allowed any time)
set -euo pipefail
cd "$(dirname "$0")/.."
PREP="$(pwd)"

if [ "${1:-}" = "--dry-run" ]; then
  python3 scripts/gh_bootstrap.py --repo "you/preview" --plan plan/build_issues.json --dry-run
  exit 0
fi

KICKOFF_EPOCH=1797098400   # 2026-12-12T18:00:00Z
NOW="$(date -u +%s)"
if [ "$NOW" -lt "$KICKOFF_EPOCH" ] && [ "${FORCE:-0}" != "1" ]; then
  echo "It is before kickoff (18:00 UTC, 12 Dec). The rules need the build repo to be created after kickoff."
  echo "Use --dry-run to preview."
  exit 1
fi

NAME="${1:-ionosphere-blindspot}"
OWNER="$(gh api user -q .login)"
REPO="$OWNER/$NAME"
DEST="$(dirname "$PREP")/$NAME"
[ -e "$DEST" ] && { echo "$DEST already exists"; exit 1; }

mkdir -p "$DEST/.github/ISSUE_TEMPLATE" "$DEST/.github/workflows" "$DEST/scripts"
cp dday-kit/README.build.md "$DEST/README.md"
cp .gitignore "$DEST/"
cp .github/ISSUE_TEMPLATE/*.yml "$DEST/.github/ISSUE_TEMPLATE/"
cp .github/pull_request_template.md "$DEST/.github/"
cp .github/workflows/progress.yml "$DEST/.github/workflows/"
cp scripts/update_progress.py "$DEST/scripts/"

cd "$DEST"
git init -b main
git add -A
git commit -m "Kickoff: repo scaffold (declared pre-event tooling only, no project code)"
gh repo create "$NAME" --public --source . --remote origin --push \
  --description "Ionosphere Blindspot — Blind Spot Hackathon 2026"

cd "$PREP"
python3 scripts/gh_bootstrap.py --repo "$REPO" --plan plan/build_issues.json ${WITH_PROJECT:+--project "Ionosphere Blindspot — Build"}
sleep 3
gh workflow run progress.yml --repo "$REPO" || true
echo "Build repo ready: https://github.com/$REPO   (local: $DEST)"
