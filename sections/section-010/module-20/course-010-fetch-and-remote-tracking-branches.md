# Fetch And Remote-Tracking Branches

Your teammates push their commits to the server while you work. Your repository does not notice: Git never downloads anything by itself. When you want to see what changed, you ask for it, and you can look at the new commits before they touch your own branch.

This page shows where Git keeps what it last saw on the server, how `git fetch` updates it, and how `git pull` brings the new commits into your branch.

## Remote-tracking branches

Move into the `bridge` repository of your playground:

```sh
cd ~/bridge
```

`git branch -a` lists all branches, local and remote:

```sh
git branch -a
```

```text
* main
  remotes/origin/main
```

`main` is your local branch. `remotes/origin/main`, short `origin/main`, is a remote-tracking branch: a read-only name in your repository that records where `main` was on the remote `origin` the last time Git talked to it. You cannot commit to it; only `git fetch`, `git pull` and `git push` move it.

`git branch -vv` (very verbose) shows each local branch with its upstream in square brackets:

```sh
git branch -vv
```

```text
* main 650b187 [origin/main] Set the launch window
```

The upstream of a branch is the remote-tracking branch it compares itself with. Here, `main` compares itself with `origin/main`. That comparison is what `git status` reports:

```sh
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

"Up to date" means that `main` and `origin/main` point to the same commit. It does not mean that Git checked the server just now.

## A teammate pushes

To see a teammate's commit arrive, play the teammate yourself in a second clone. Go to your home folder and clone the server's repository into `kai-bridge`:

```sh
cd ~
git clone ssh://git@localhost:2222/student/bridge.git kai-bridge
```

```text
Cloning into 'kai-bridge'...
```

Set the teammate's name and email address in this clone only. Without `--global`, `git config` writes the setting into the repository's own `.git/config`, so your global identity stays as it is:

```sh
cd kai-bridge
git config user.name "Kai Okafor"
git config user.email kai@starfleet.example
```

Open `flight-plan.md` in `nano` and add these lines at the end:

```text

## Supplies

- water for 30 days
```

Commit the change. `-a` stages every changed tracked file first:

```sh
git commit -am "Add the supplies"
```

```text
[main 0a140a2] Add the supplies
 1 file changed, 4 insertions(+)
```

Your commit ID is different, because it depends on the time of the commit, and so are the IDs on the rest of this page. A clone's `main` already has `origin/main` as its upstream, so a plain `git push` knows where to send it:

```sh
git push
```

```text
To ssh://localhost:2222/student/bridge.git
   650b187..0a140a2  main -> main
```

The server's `main` now has a fourth commit.

## Fetch: download without changing your work

Go back to your own repository and ask for its status:

```sh
cd ~/bridge
git status
```

```text
On branch main
Your branch is up to date with 'origin/main'.

nothing to commit, working tree clean
```

Git still says "up to date", because it has not talked to the server. `git fetch` downloads the new commits from the remote and moves the remote-tracking branches. It does not change your local branches or your files:

```sh
git fetch
```

```text
From ssh://localhost:2222/student/bridge
   650b187..0a140a2  main       -> origin/main
```

The line says that `origin/main` moved from `650b187` to `0a140a2`. Now the status compares against the new position:

```sh
git status
```

```text
On branch main
Your branch is behind 'origin/main' by 1 commit, and can be fast-forwarded.
  (use "git pull" to update your local branch)

nothing to commit, working tree clean
```

![Diagram: after git fetch, origin/main points to the new commit 0a140a2, while main still points to 650b187](images/fetch-and-pull.svg)

The drawing shows the state after the fetch: the new commit is in your repository, but only `origin/main` points to it.

Before you take the new commit, you can look at it. `git log origin/main` shows the history of the remote-tracking branch:

```sh
git log --oneline origin/main
```

```text
0a140a2 Add the supplies
650b187 Set the launch window
4c793af Add the crew list
ae05030 Add the flight plan
```

`git diff main origin/main` shows what the new commit changes compared with your branch:

```sh
git diff main origin/main
```

```text
diff --git a/flight-plan.md b/flight-plan.md
index 3afbd3d..0521b4e 100644
--- a/flight-plan.md
+++ b/flight-plan.md
@@ -2,3 +2,7 @@
 
 Destination: Europa
 Launch window: 2026-04-10 to 2026-04-14
+
+## Supplies
+
+- water for 30 days
```

## Pull: fetch and merge in one step

`git pull` runs `git fetch` and then merges the upstream into your current branch. The fetch already happened, so only the merge is left:

```sh
git pull
```

```text
Updating 650b187..0a140a2
Fast-forward
 flight-plan.md | 4 ++++
 1 file changed, 4 insertions(+)
```

"Fast-forward" means that your branch had no commits of its own, so Git only moved `main` forward to `0a140a2` and updated your files. No merge commit was needed. This time your local branch and your working tree changed.

A pull that went wrong can be undone. Before it moves a branch, Git saves the old position as `ORIG_HEAD`, and `git reset --hard ORIG_HEAD` moves the branch back there. It also throws away uncommitted changes in your files, so use it only with a clean working tree:

```sh
git reset --hard ORIG_HEAD
```

```text
HEAD is now at 650b187 Set the launch window
```

The commit is still on `origin/main`, so the next `git pull` brings it back. Run it now, so the next pages match:

```sh
git pull
```

```text
Updating 650b187..0a140a2
Fast-forward
 flight-plan.md | 4 ++++
 1 file changed, 4 insertions(+)
```

You now know that `origin/main` records the server's `main` as Git last saw it, that `git fetch` updates only these remote-tracking branches, and that `git pull` fetches and then merges into your branch. Use `git fetch` when you want to look first, and `git pull` when you are ready to take the commits.

## Common pitfalls

> [!WARNING]
> - "Your branch is up to date" compares with `origin/main` as Git last saw it. Run `git fetch` first when you want the server's current state.
> - You cannot work on `origin/main` itself. `git switch origin/main` fails; to look at its files, use `git log` and `git diff`, or merge it with `git pull`.
> - `git reset --hard ORIG_HEAD` throws away uncommitted changes. Commit or put them away before you undo a pull.
