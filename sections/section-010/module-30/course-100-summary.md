# Summary

A feature branch holds one change and keeps it away from `main` until the change is ready. You create it from an up-to-date `main`, commit on it and push it with `git push -u origin <branch>`. A pull request is a feature of the hosting service, not a Git command: it asks the team to review the branch and merge it into a base branch such as `main`. It follows the branch, so every later push shows up in it.

`git rebase <base>` applies the commits of the current branch again on top of `<base>`, as new commits with new IDs. To bring a feature branch up to date, pull `main`, switch to the branch and rebase it onto `main`. The server still has the old commits, so push the rebased branch with `git push --force-with-lease`, which refuses to delete commits you have not fetched. Rebase only your own branches, never a shared branch such as `main`.

`git cherry-pick <commit>` copies the change of one commit to the current branch as a new commit. `-x` adds the original commit ID to the message. A rebase or a cherry-pick that stops with a conflict can be finished with `--continue` after you fix and stage the files, or stopped with `--abort`, which restores the state from before.

Key facts to remember:

- A rebased or cherry-picked commit is a new commit with a new ID.
- After a rebase, push with `--force-with-lease`, not with `--force` and not after a pull.
- `git reset --hard ORIG_HEAD` undoes a rebase you have not pushed.
- `--abort` stops a rebase or a cherry-pick and restores the branch.

<!-- astrona:playground:destroy -->
