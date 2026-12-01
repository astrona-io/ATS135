# Rejected Pushes

Two people can commit to the same branch at the same time. The first one to push wins. When the second one pushes, the server refuses, because accepting the push would throw away the first person's commit. This is not an error in your work. It is the server protecting your teammate's work.

This page makes a push fail on purpose, reads the message, and fixes it in two ways: with a merge and with a rebase.

## Two people commit at the same time

Play the teammate first. In `~/kai-bridge`, get the latest commits, then open `flight-plan.md` in `nano` and add this line at the end:

```sh
cd ~/kai-bridge
git pull
```

```text
Already up to date.
```

```text
- oxygen for 30 days
```

Commit and push it:

```sh
git commit -am "Add the oxygen"
git push
```

```text
[main 2651fe3] Add the oxygen
 1 file changed, 1 insertion(+)
To ssh://localhost:2222/student/bridge.git
   0a140a2..2651fe3  main -> main
```

Your commit IDs differ, here and on the rest of the page. Now be yourself again. Your `bridge` has not fetched Kai's commit. Open `crew.md` in `nano` and add this line at the end:

```text
- Mara Lind, navigator
```

Commit it:

```sh
cd ~/bridge
git commit -am "Add the navigator"
```

```text
[main 68ef67a] Add the navigator
 1 file changed, 1 insertion(+)
```

## The rejected push

Push your commit:

```sh
git push
```

```text
To ssh://localhost:2222/student/bridge.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'ssh://localhost:2222/student/bridge.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

`! [rejected]` means the server kept its `main` as it was. Nothing of yours was sent, and nothing was lost. `(fetch first)` and the hints give the reason: the server's `main` has a commit, Kai's, that your `main` does not have.

![Diagram: your main and the server's main both grew one commit from 0a140a2, so the histories have diverged and the push is rejected](images/rejected-push.svg)

The drawing shows why. A push may only move the server's branch forward, from its current commit to a commit that contains it. Your commit `68ef67a` does not contain Kai's `2651fe3`, so moving `main` to it would drop Kai's commit. The fix is always the same: bring Kai's commit into your branch, then push again.

## A plain pull asks how to combine

Try `git pull`:

```sh
git pull
```

```text
From ssh://localhost:2222/student/bridge
   0a140a2..2651fe3  main       -> origin/main
hint: You have divergent branches and need to specify how to reconcile them.
hint: You can do so by running one of the following commands sometime before
hint: your next pull:
hint: 
hint:   git config pull.rebase false  # merge
hint:   git config pull.rebase true   # rebase
hint:   git config pull.ff only       # fast-forward only
hint: 
hint: You can replace "git config" with "git config --global" to set a default
hint: preference for all repositories. You can also pass --rebase, --no-rebase,
hint: or --ff-only on the command line to override the configured default per
hint: invocation.
fatal: Need to specify how to reconcile divergent branches.
```

The fetch part worked: `origin/main` now has Kai's commit. The merge part stopped, because the branches have diverged, that is, each side has a commit the other lacks, and Git wants you to choose how to combine them. `git status` shows the same:

```sh
git status
```

```text
On branch main
Your branch and 'origin/main' have diverged,
and have 1 and 1 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

nothing to commit, working tree clean
```

There are two ways to combine them. `--no-rebase` makes a merge commit. `--rebase` replays your commit on top of Kai's.

## Fix it with a merge

`git pull --no-rebase` merges `origin/main` into `main`. `--no-edit` accepts the suggested merge message instead of opening an editor:

```sh
git pull --no-rebase --no-edit
```

```text
Merge made by the 'ort' strategy.
 flight-plan.md | 1 +
 1 file changed, 1 insertion(+)
```

`ort` is the name of Git's default merge strategy. The graph shows both commits and the new merge commit that joins them:

```sh
git log --oneline --graph -5
```

```text
*   a17e285 Merge branch 'main' of ssh://localhost:2222/student/bridge
|\  
| * 2651fe3 Add the oxygen
* | 68ef67a Add the navigator
|/  
* 0a140a2 Add the supplies
* 650b187 Set the launch window
```

Your `main` now contains Kai's commit, so a push only moves the server's branch forward:

```sh
git status
git push
```

```text
On branch main
Your branch is ahead of 'origin/main' by 2 commits.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
To ssh://localhost:2222/student/bridge.git
   2651fe3..a17e285  main -> main
```

"Ahead by 2 commits" counts your commit and the merge commit. The push succeeded without any force.

## Fix it with a rebase

The merge keeps both lines of work and adds a merge commit. Many teams prefer a straight history without these small merges. `git pull --rebase` fetches, then takes your own commits off the branch, moves the branch to the remote commit, and applies your commits again on top. The result is a new copy of your commit with a new ID.

To try it, repeat the situation from the start of this page with new lines: Kai commits and pushes another line, and you commit another line without pulling first. Your push is rejected the same way. Before you push, the graph shows the two sides:

```sh
git log --oneline --graph --all -4
```

```text
* 4088dd6 Add the navigator
| * 9309131 Add the oxygen
|/  
* 650b187 Set the launch window
* 4c793af Add the crew list
```

This output comes from a fresh playground in which Kai pushed "Add the oxygen" and you committed "Add the navigator". Your commit names and IDs differ. Now pull with a rebase:

```sh
git pull --rebase
```

```text
Successfully rebased and updated refs/heads/main.
```

```sh
git log --oneline --graph -4
```

```text
* a550c5f Add the navigator
* 9309131 Add the oxygen
* 650b187 Set the launch window
* 4c793af Add the crew list
```

Your commit now sits on top of Kai's with the new ID `a550c5f`. The old `4088dd6` is no longer on any branch. There is no merge commit, and the push moves the server's branch straight forward:

```sh
git push
```

```text
To ssh://localhost:2222/student/bridge.git
   9309131..a550c5f  main -> main
```

Use `--rebase` only for commits you have not pushed yet. It replaces your commits with new copies, and teammates who already have the old copies would end up with both.

To undo a pull before you push, use `git reset --hard ORIG_HEAD` as after any pull. It moves your branch back to where it was before the pull, with your own commit and without the merge or the rebase.

## Do not force

`git push --force` makes the server take your branch as it is, even when that drops commits. In the rejected push above, it would have deleted Kai's commit from the server without a warning to Kai. Never force a push to a shared branch such as `main` to get past a rejection. Pull, then push.

You now know why a push is rejected, how to read the message, and how to integrate the remote commits with `git pull --no-rebase` or `git pull --rebase` before you push again. In both cases no work is lost and no force is needed.

## Common pitfalls

> [!WARNING]
> - A rejected push never loses your commits. Do not delete your branch or clone the repository again; pull and push.
> - `git push --force` on a shared branch deletes your teammates' commits from the server. Never use it to fix a rejected push.
> - A pull can stop with a merge conflict when both sides changed the same lines. Fix the files, `git add` them and finish with `git commit` (after a merge) or `git rebase --continue` (after a rebase), or give up with `git merge --abort` or `git rebase --abort`.
