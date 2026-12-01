# Push And Upstream Branches

A branch you create exists only in your repository. Nobody else can see it, and if your computer breaks, it is gone. To share it, you push it to the server. The first push of a new branch needs one extra option, and that option saves you typing on every push after it.

This page pushes a new branch, explains the upstream link that `-u` creates, and shows how to delete the branch on the server again.

## A new branch has no upstream

In `~/bridge`, make a new branch `crew-roster` and switch to it:

```sh
cd ~/bridge
git switch -c crew-roster
```

```text
Switched to a new branch 'crew-roster'
```

Open `crew.md` in `nano` and add this line at the end:

```text
- Mara Lind, navigator
```

Commit the change:

```sh
git commit -am "Add the navigator"
```

```text
[crew-roster 34c6bf1] Add the navigator
 1 file changed, 1 insertion(+)
```

Your commit ID differs, here and on the rest of the page. Now try a plain push:

```sh
git push
```

```text
fatal: The current branch crew-roster has no upstream branch.
To push the current branch and set the remote as upstream, use

    git push --set-upstream origin crew-roster

To have this happen automatically for branches without a tracking
upstream, see 'push.autoSetupRemote' in 'git help config'.

```

Git refused, and nothing was sent. A plain `git push` sends the current branch to its upstream, and `crew-roster` has none yet. Git does not guess which remote and which branch name you want.

## Push with -u

`git push <remote> <branch>` names both. `-u`, the short form of `--set-upstream`, also records the remote branch as the upstream of your local branch:

```sh
git push -u origin crew-roster
```

```text
remote: 
remote: Create a new pull request for 'crew-roster':        
remote:   http://localhost:3000/student/bridge/pulls/new/crew-roster        
remote: 
To ssh://localhost:2222/student/bridge.git
 * [new branch]      crew-roster -> crew-roster
branch 'crew-roster' set up to track 'origin/crew-roster'.
```

Lines that start with `remote:` are messages from the server, not from Git. This server suggests a pull request, a request to merge the branch, which hosting services also offer. `* [new branch]` says that the server now has a branch `crew-roster`. The last line is the upstream link.

![Diagram: git push -u sends crew-roster to the server, creates origin/crew-roster locally and makes it the upstream of crew-roster](images/push-upstream.svg)

The drawing shows the three things `-u` leaves behind: the branch on the server, the remote-tracking branch `origin/crew-roster`, and the link between your branch and it.

`git branch -vv` shows the link for every branch:

```sh
git branch -vv
```

```text
* crew-roster 34c6bf1 [origin/crew-roster] Add the navigator
  main        0a140a2 [origin/main] Add the supplies
```

Git saves the link as two settings in `.git/config`. `git config --get-regexp` lists all settings whose name matches a pattern:

```sh
git config --get-regexp '^branch\.'
```

```text
branch.main.remote origin
branch.main.merge refs/heads/main
branch.crew-roster.remote origin
branch.crew-roster.merge refs/heads/crew-roster
```

`branch.crew-roster.remote` names the remote, and `branch.crew-roster.merge` names the branch on that remote. `git clone` set the same pair for `main`.

## Later pushes need no options

With the upstream set, `git status` compares your branch with it. Add one more line to `crew.md` in `nano`:

```text
- Leo Park, medic
```

Commit it, then look at the status:

```sh
git commit -am "Add the medic"
git status
```

```text
[crew-roster 8bf67a7] Add the medic
 1 file changed, 1 insertion(+)
On branch crew-roster
Your branch is ahead of 'origin/crew-roster' by 1 commit.
  (use "git push" to publish your local commits)

nothing to commit, working tree clean
```

"Ahead by 1 commit" means you have one commit the server does not have. A plain push is enough now:

```sh
git push
```

```text
remote: 
remote: Create a new pull request for 'crew-roster':        
remote:   http://localhost:3000/student/bridge/pulls/new/crew-roster        
remote: 
To ssh://localhost:2222/student/bridge.git
   34c6bf1..8bf67a7  crew-roster -> crew-roster
```

`34c6bf1..8bf67a7` shows that the server's branch moved forward from the old commit to the new one.

## Delete the branch on the server

When a branch is merged or no longer needed, delete it on the server with `git push <remote> --delete <branch>`:

```sh
git push origin --delete crew-roster
```

```text
To ssh://localhost:2222/student/bridge.git
 - [deleted]         crew-roster
```

Your local branch is still there, and it still points to the deleted upstream:

```sh
git branch -vv
```

```text
* crew-roster 8bf67a7 [origin/crew-roster: gone] Add the medic
  main        0a140a2 [origin/main] Add the supplies
```

`gone` means the upstream no longer exists. `git branch --unset-upstream` removes the link:

```sh
git branch --unset-upstream
git branch -vv
```

```text
* crew-roster 8bf67a7 Add the medic
  main        0a140a2 [origin/main] Add the supplies
```

`crew-roster` has no brackets any more. To clean up completely, switch back to `main` and delete the local branch. `-D` deletes it even though its commits are not merged into `main`, so use it only for work you no longer need:

```sh
git switch main
git branch -D crew-roster
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
Deleted branch crew-roster (was 8bf67a7).
```

To put a deleted remote branch back, push the local branch again with `git push -u origin crew-roster` before you delete it locally.

You now know that a new branch has no upstream, that `git push -u origin <branch>` pushes it and records the upstream, and that later pushes and status reports use that link. You can also delete a branch on the server and clean up the link.

## Common pitfalls

> [!WARNING]
> - Forgetting `-u` on the first push works, but leaves the branch without an upstream, so the next plain `git push` fails again. Run `git branch --set-upstream-to=origin/<branch>` or push once more with `-u`.
> - `git push origin --delete <branch>` deletes the branch on the server for the whole team. Check the name before you press Enter.
> - Lines that start with `remote:` come from the server. They are not errors.
