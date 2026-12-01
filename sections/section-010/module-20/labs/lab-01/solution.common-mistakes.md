---
title: Common Mistakes
order: 3
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. The fix is always one or two commands.

## checklist has no upstream

`git branch -vv` shows `checklist` without brackets. You pushed it without `-u`. Set the upstream now:

```sh
git branch --set-upstream-to=origin/checklist checklist
```

## The pull stopped with "Need to specify how to reconcile divergent branches"

Your `main` and the server's `main` both have a commit the other lacks, and Git wants you to choose how to combine them. Run `git pull --no-rebase --no-edit` for a merge, or `git pull --rebase` for a rebase, then `git push`.

## The pull stopped with a conflict

The teammate's commit adds a new file, so this lab has no conflict unless you changed `supplies.md` yourself. If you did, run `git merge --abort` (after a merge) or `git rebase --abort` (after a rebase), and pull again.

## You forced the push

`git push --force` replaced the server's `main` with yours and deleted the teammate's commit. Your repository still has it as long as you fetched it: run `git log --oneline origin/main` to look. If `9f18058 Add the supplies` is missing from your `main`, merge it back with `git merge 9f18058` and push again.
