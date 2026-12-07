---
name: main-checkout
description: Bring the work done in a git worktree over to the repo's main checkout so the user can review it there. Use when the user says "main checkout", "bring the changes to the main checkout", "move it out of the worktree", or invokes /main-checkout.
---

# Main checkout

Work happened in a linked worktree; the user reviews in the main checkout. Move the work there, then stop.

## 1. Locate both sides

```bash
WT=$(git rev-parse --show-toplevel)
MAIN=$(dirname "$(git rev-parse --path-format=absolute --git-common-dir)")
BRANCH=$(git -C "$WT" branch --show-current)
```

If `WT` equals `MAIN`, you are not in a worktree. Check earlier in the conversation for the worktree path, or run `git worktree list`. If more than one worktree could be the one meant, stop and ask which.

## 2. Stash what's in the way

If `git -C "$MAIN" status --porcelain` prints anything, stash it, untracked files included, with a message that says where it came from:

```bash
git -C "$MAIN" stash push -u -m "main-checkout: before bringing over $BRANCH"
```

Never reset or overwrite the main checkout's files. Don't pop the stash afterwards: its changes could collide with the incoming work.

## 3. Move the work

First capture the worktree's uncommitted work:

```bash
TMP=$(mktemp -d)
git -C "$WT" diff --binary HEAD > "$TMP/patch"
git -C "$WT" ls-files --others --exclude-standard -z > "$TMP/untracked"
```

Then check whether the worktree branch has commits the main checkout's current branch lacks: `git -C "$WT" log --oneline "$(git -C "$MAIN" branch --show-current)..HEAD"`.

**Commits exist.** Hand the branch over. A branch can be checked out in only one worktree at a time, so free it first:

```bash
git -C "$WT" switch --detach
git -C "$MAIN" switch "$BRANCH"
```

**No commits.** Stay on the main checkout's current branch.

Either way, carry the uncommitted part:

```bash
[ -s "$TMP/patch" ] && git -C "$MAIN" apply --3way "$TMP/patch" && git -C "$MAIN" reset -q  # --3way stages; unstage so it reviews like normal edits
xargs -0 -I{} sh -c 'mkdir -p "$1/$(dirname "$2")" && cp -p "$0/$2" "$1/$2"' "$WT" "$MAIN" {} < "$TMP/untracked"
```

Apply patches against the main checkout's tree, not by copying whole tracked files, so nothing unrelated is reverted. If `apply --3way` leaves conflicts, report them; do not resolve them silently.

Leave everything uncommitted that was uncommitted. Do not commit, push, or remove the worktree. The user may want it again; worktree cleanup is a separate step.

## 4. Report

One short block:

- what was stashed, if anything (`stash@{0}` and its file list), and how to get it back: `git stash pop`
- branch now checked out in the main checkout (or "stayed on `<branch>`")
- commits brought over, if any (`git log --oneline` range)
- `git -C "$MAIN" status --short`
- anything that didn't apply cleanly
