---
title: Common Mistakes
order: 2
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. The fix is always one or two commands.

## The rebase said "Current branch signal-timer is up to date."

Your local `main` did not have the teammate's commit yet. Switch to `main`, run `git pull`, switch back to `signal-timer` and rebase again.

## You pushed the branch before the rebase

Then the server has the old commits, and the push after the rebase is rejected with `(non-fast-forward)`. The branch is yours alone, so replace it on the server with `git push --force-with-lease`. Do not run `git pull` on the branch: it would merge the old commits back in.

## The branch has a merge commit

`git pull` on `signal-timer`, or `git merge main`, adds a merge commit, and the `branch-rebased` check stays red. If you have not pushed yet, run `git reset --hard ORIG_HEAD` and then `git rebase main`.

## The curl call did not print 201

Check the JSON: the branch names must be `signal-timer` and `main`, and the title `Add the signal timer`. If a pull request already exists for the branch, the server refuses a second one; close the wrong one with `-X PATCH` and `{"state":"closed"}`, or keep it if its title is right.
