#!/usr/bin/env bash
# Uploads this folder as a PRIVATE GitHub repo and creates all prep labels, milestones, epics and issues.
# Usage: scripts/setup_prep_repo.sh [repo-name]      (default: ionosphere-blindspot-prep)
#        WITH_PROJECT=1 scripts/setup_prep_repo.sh   (also make a Project board; needs: gh auth refresh -s project)
set -euo pipefail
cd "$(dirname "$0")/.."
NAME="${1:-ionosphere-blindspot-prep}"
OWNER="$(gh api user -q .login)"
REPO="$OWNER/$NAME"

command -v gh >/dev/null || { echo "Install the GitHub CLI first: brew install gh"; exit 1; }
gh auth status >/dev/null

if [ ! -d .git ]; then
  git init -b main
  git add -A
  git commit -m "Prep HQ: docs, plans, D-Day kit"
fi

if gh repo view "$REPO" >/dev/null 2>&1; then
  echo "Repo $REPO already exists; pushing."
  git remote get-url origin >/dev/null 2>&1 || git remote add origin "https://github.com/$REPO.git"
  git push -u origin main
else
  gh repo create "$NAME" --private --source . --remote origin --push \
    --description "Private prep HQ for the Blind Spot Hackathon (Ionosphere Blindspot)"
fi

PROJECT_ARGS=()
[ "${WITH_PROJECT:-0}" = "1" ] && PROJECT_ARGS=(--project "Ionosphere Blindspot — Prep")
python3 scripts/gh_bootstrap.py --repo "$REPO" --plan plan/prep_issues.json "${PROJECT_ARGS[@]+"${PROJECT_ARGS[@]}"}"

echo "Filling the README progress section..."
sleep 3
gh workflow run progress.yml --repo "$REPO" || echo "Run the Progress workflow from the Actions tab once."
echo "All set: https://github.com/$REPO"
