---
title: Solution With A Rebase
order: 2
summary: Fix the rejected push with git pull --rebase instead of a merge commit.
---

# Solution With A Rebase

The rejected push can also be fixed with a rebase instead of a merge. `git pull --rebase` fetches the teammate's commit, then applies your unpushed commit again on top of it. The history stays in one straight line, and there is no merge commit. Your commit "Add the docking step" gets a new ID, which is fine, because it was never on the server.

Do the first steps as in the main solution: push `checklist` with `-u` and see the rejected push of `main`. Then pull with a rebase:

```sh
git pull --rebase
```

```text
From ssh://localhost:2222/student/orbit
   a8c3028..9f18058  main       -> origin/main
Successfully rebased and updated refs/heads/main.
```

Git prints a progress line that the last line overwrites. The graph is now straight:

```sh
git log --oneline --graph -4
```

```text
* 7d5ad9d Add the docking step
* 9f18058 Add the supplies
* a8c3028 Add the crew list
* 46af376 Add the orbit plan
```

Your rebased commit has a different ID, because it depends on the time of the rebase. Push it:

```sh
git push
```

```text
To ssh://localhost:2222/student/orbit.git
   9f18058..7d5ad9d  main -> main
```

The `main-pushed` check passes the same way: the server's `main` holds both commits. To undo the rebase before you push, run `git reset --hard ORIG_HEAD`.
