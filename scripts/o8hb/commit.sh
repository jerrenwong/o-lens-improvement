#!/bin/bash
# o8hb commit: copy of scripts/o8/commit.sh with its own private index
# Usage: bash scripts/ug1/commit.sh "message" path [path...]
set -e
cd /workspace/o-lens-improvement
ref=$(sed 's/^ref: //' .git/HEAD)
export GIT_INDEX_FILE=/dev/shm/o8hb_git_index
git read-tree HEAD
msg=$1; shift
git add -f -A "$@"
tree=$(git write-tree)
parent=$(cat .git/$ref)
sha=$(printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n' "$msg" | git -c user.name="Jer Ren Wong" -c user.email="jjmsaps@gmail.com" commit-tree "$tree" -p "$parent")
printf '%s\n' "$sha" > .git/$ref
sync
git log --oneline -1
