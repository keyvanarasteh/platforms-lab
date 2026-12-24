#!/usr/bin/env bash
# deploy-page.sh — publish the site to GitHub Pages from your machine.
#
# No build step on GitHub and no workflow: the site is staged locally, committed to an
# orphan `gh-pages` branch and force-pushed with `gh`. GitHub Pages serves that branch.
#
# Usage:
#   scripts/deploy-page.sh                      stage + deploy to the origin repo's Pages
#   scripts/deploy-page.sh --dry-run            stage only, print the folder, push nothing
#   scripts/deploy-page.sh --repo OWNER/NAME    deploy to this repo
#   scripts/deploy-page.sh --branch gh-pages    target branch (default gh-pages)
#   scripts/deploy-page.sh -h|--help
#
# Needs: python3, git, gh (logged in with push access: `gh auth login`).
set -euo pipefail

REPO=""; BRANCH="gh-pages"; DRY=0
while [ $# -gt 0 ]; do
  case "$1" in
    --repo) REPO="${2:?--repo needs OWNER/NAME}"; shift 2 ;;
    --branch) BRANCH="${2:?--branch needs a name}"; shift 2 ;;
    --dry-run) DRY=1; shift ;;
    -h|--help) sed -n '2,/^set -euo/p' "$0" | sed '$d' | sed 's/^# \{0,1\}//'; exit 0 ;;
    *) echo "unknown option: $1 (see --help)" >&2; exit 2 ;;
  esac
done
case "$BRANCH" in master|main) echo "refusing to force-push $BRANCH" >&2; exit 2 ;; esac

ROOT="$(cd "$(dirname "${BASH_SOURCE[0]}")/.." && pwd)"
OUT="$ROOT/build-pages"   # gitignored

need() { command -v "$1" >/dev/null 2>&1 || { echo "missing: $1" >&2; exit 1; }; }
need python3; need git

rm -rf "$OUT"
python3 -B "$ROOT/scripts/build-pages.py" "$OUT"

if [ "$DRY" = 1 ]; then
  echo "==> dry run: $(find "$OUT" -type f | wc -l | tr -d ' ') files in $OUT, nothing pushed"
  exit 0
fi

need gh
gh auth status >/dev/null 2>&1 || { echo "gh is not logged in: run 'gh auth login'" >&2; exit 1; }
if [ -z "$REPO" ]; then
  ORIGIN="$(git -C "$ROOT" remote get-url origin 2>/dev/null)" || { echo "no origin remote: pass --repo OWNER/NAME" >&2; exit 1; }
  REPO="$(echo "$ORIGIN" | sed -E 's#^(https://github.com/|git@github.com:)##; s#\.git$##')"
fi
OWNER="$(echo "${REPO%%/*}" | tr 'A-Z' 'a-z')"; NAME="${REPO##*/}"
URL="https://$OWNER.github.io/$NAME/"
echo "==> target  $REPO ($BRANCH)  ->  $URL"

SRC_SHA="$(git -C "$ROOT" rev-parse --short HEAD)"
(
  cd "$OUT"
  git init -q -b "$BRANCH"
  git add -A
  git -c user.name="$(git -C "$ROOT" config user.name || echo deploy)" \
      -c user.email="$(git -C "$ROOT" config user.email || echo deploy@localhost)" \
      commit -q -m "deploy: site @ $SRC_SHA ($(date -u +%Y-%m-%dT%H:%MZ))"
  git -c credential.helper= -c credential.helper='!gh auth git-credential' \
      push -q --force "https://github.com/$REPO.git" "$BRANCH"
)
rm -rf "$OUT/.git"

gh api -X POST "repos/$REPO/pages" -f "source[branch]=$BRANCH" -f "source[path]=/" >/dev/null 2>&1 ||
  gh api -X PUT "repos/$REPO/pages" -f "source[branch]=$BRANCH" -f "source[path]=/" >/dev/null 2>&1 ||
  echo "==> could not set Pages: choose branch $BRANCH in Settings > Pages" >&2

for _ in $(seq 1 30); do
  st="$(gh api "repos/$REPO/pages/builds/latest" -q .status 2>/dev/null || echo unknown)"
  [ "$st" = "built" ] && { echo "==> live: $URL"; exit 0; }
  [ "$st" = "errored" ] && { echo "Pages build errored: gh api repos/$REPO/pages/builds/latest" >&2; exit 1; }
  sleep 5
done
echo "==> pushed; Pages is still building. It will appear at $URL"
