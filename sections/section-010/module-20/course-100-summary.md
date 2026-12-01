# Summary

A remote-tracking branch such as `origin/main` records where a branch was on the remote the last time Git talked to it. You cannot commit to it; `git fetch`, `git pull` and `git push` move it. The upstream of a local branch is the remote-tracking branch it compares itself with, and `git status` and `git branch -vv` report that comparison: up to date, ahead, behind or diverged.

`git fetch` downloads new commits and moves only the remote-tracking branches, so you can look at them with `git log origin/main` and `git diff main origin/main` first. `git pull` fetches and then integrates the upstream into your current branch, which changes your branch and your files. When your branch has no commits of its own, the pull is a fast-forward. `git reset --hard ORIG_HEAD` undoes a pull you have not pushed yet.

A new branch has no upstream. `git push -u origin <branch>` pushes it and records the upstream in `.git/config`, so later pushes need no options. `git push origin --delete <branch>` deletes a branch on the server.

The server rejects a push that would drop commits it has and you lack. The fix is to bring those commits into your branch with `git pull --no-rebase`, which adds a merge commit, or with `git pull --rebase`, which replays your unpushed commits on top, and then push again.

Key facts to remember:

- "Up to date" compares with what Git last fetched, not with the server right now.
- `git fetch` never changes your branches or your files; `git pull` does.
- A rejected push loses nothing; pull, then push.
- Never use `git push --force` on a shared branch to get past a rejection.

<!-- astrona:playground:destroy -->
