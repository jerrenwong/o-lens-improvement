#!/bin/bash
# o9 commit with a private index on local disk (the normal git commit is too slow on /workspace). usage: commit.sh "msg" path...
set -e
export GIT_INDEX_FILE=/dev/shm/o9_git_index
b=refs/heads/worktree-o9-asked-reader; p=$(git rev-parse $b)
git read-tree $p; msg=$1; shift; git add -f "$@"
s=$(printf '%s\n\nCo-Authored-By: Claude Opus 5.6 <noreply@anthropic.com>\n' "$msg" | git -c user.name="$(git log -1 --format=%an $p)" -c user.email="$(git log -1 --format=%ae $p)" commit-tree $(git write-tree) -p $p)
r=$(git rev-parse --git-common-dir)/$b; [ "$(git rev-parse $b)" = "$p" ] && printf "%s\n" "$s" > $r  # in place: /workspace can undo git's rename
git log --oneline -1 $b
