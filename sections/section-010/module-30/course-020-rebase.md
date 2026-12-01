# Rebase

While your pull request waits for review, your teammates keep merging their own work into `main`. Your feature branch still starts from the old `main`. Its pull request may then show a conflict, or it may test against code that is already out of date. Many teams ask you to bring the branch up to date before they merge it.

You could merge `main` into your branch, but that adds a merge commit to the pull request every time. This page uses `git rebase` instead, which moves your commits on top of the newest `main` and keeps the history in one straight line.

## The branch falls behind

Play a teammate who adds a commit to `main` on the server. Clone the repository into `kai-bridge` and set the teammate's name and email address in that clone only:

```sh
cd ~
git clone ssh://git@localhost:2222/student/bridge.git kai-bridge
cd kai-bridge
git config user.name "Kai Okafor"
git config user.email kai@starfleet.example
```

Open `flight-plan.md` in `nano` and add these lines at the end:

```text

## Supplies

- water for 30 days
```

Commit the change and push it. Both commands print the usual commit and push lines:

```sh
git commit -am "Add the supplies"
git push
```

Now go back to your own branch and add one more commit there. Open `radio.md` in `nano` and add this line at the end:

```text
Use channel 7.
```

```sh
cd ~/bridge
git commit -am "Name the radio channel"
```

Your branch now has two commits, and the first one is already on the server. `git log --graph --all` shows every branch your repository knows:

```sh
git log --oneline --graph --all
```

```text
* 81360ea Name the radio channel
* f678095 Add the radio check
* 650b187 Set the launch window
* 4c793af Add the crew list
* ae05030 Add the flight plan
```

Kai's commit is missing, because your repository has not fetched it yet. Your commit IDs differ from the ones on this page.

## Update main first

Switch to `main` and pull, so that your `main` has the teammate's commit:

```sh
git switch main
git pull
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
From ssh://localhost:2222/student/bridge
   650b187..c8f0bc6  main       -> origin/main
Updating 650b187..c8f0bc6
Fast-forward
 flight-plan.md | 4 ++++
 1 file changed, 4 insertions(+)
```

Your `main` had no commits of its own, so the pull was a fast-forward. Your feature branch did not change.

## Rebase the feature branch

`git rebase <base>` takes the commits of the current branch that are not on `<base>`, and applies them again, one by one, on top of `<base>`. Each applied commit is a new commit with a new ID. Then the branch name moves to the last new commit.

Switch back to the feature branch and rebase it onto `main`:

```sh
git switch radio-check
git rebase main
```

```text
Switched to branch 'radio-check'
Your branch is ahead of 'origin/radio-check' by 1 commit.
  (use "git push" to publish your local commits)
Successfully rebased and updated refs/heads/radio-check.
```

While it works, Git prints a progress line for each commit, and the next line overwrites it, so only the last line stays on the screen. Look at the graph again:

```sh
git log --oneline --graph --all
```

```text
* c34176d Name the radio channel
* 515b71f Add the radio check
* c8f0bc6 Add the supplies
| * f678095 Add the radio check
|/  
* 650b187 Set the launch window
* 4c793af Add the crew list
* ae05030 Add the flight plan
```

![Diagram: before the rebase, radio-check starts at 650b187; after git rebase main, new copies of its commits sit on top of c8f0bc6, and the old copy is on no branch](images/rebase.svg)

Your two commits now sit on top of Kai's commit, with new IDs. The drawing shows the graph before and after the rebase. The old `f678095` still appears, because the remote-tracking branch `origin/radio-check` still points to it.

## Push the rebased branch

`git status` compares the branch with its upstream:

```sh
git status
```

```text
On branch radio-check
Your branch and 'origin/radio-check' have diverged,
and have 3 and 1 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

nothing to commit, working tree clean
```

The server still has the old copy of your first commit. A plain push is rejected, because moving the branch to the new commits would drop that old commit:

```sh
git push
```

```text
To ssh://localhost:2222/student/bridge.git
 ! [rejected]        radio-check -> radio-check (non-fast-forward)
error: failed to push some refs to 'ssh://localhost:2222/student/bridge.git'
hint: Updates were rejected because the tip of your current branch is behind
hint: its remote counterpart. If you want to integrate the remote changes,
hint: use 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

Do not follow the hint here. A pull would merge the old copy back in, and the branch would hold every commit twice. Dropping the old copy is exactly what you want, so you must allow the server to replace the branch.

`git push --force-with-lease` replaces the branch on the server only if it still points to the commit that your `origin/radio-check` records. If somebody else pushed to the branch since your last fetch, the push fails instead of deleting their commit. A plain `--force` would delete it without a warning:

```sh
git push --force-with-lease
```

```text
remote: 
remote: Visit the existing pull request:        
remote:   http://localhost:3000/student/bridge/pulls/1        
remote: 
To ssh://localhost:2222/student/bridge.git
 + f678095...c34176d radio-check -> radio-check (forced update)
```

`+` and `(forced update)` mark a push that replaced commits. The server reminds you that the branch has an open pull request, and the pull request now shows the new commits:

```sh
git ls-remote origin 'refs/pull/*'
```

```text
c34176d693ab4b9185fc798ab42cb228f14adc30	refs/pull/1/head
```

## Undo a rebase

Before you push, `git reset --hard ORIG_HEAD` moves the branch back to where it was before the rebase, like after a pull. It also throws away uncommitted changes, so use it with a clean working tree:

```text
HEAD is now at 81360ea Name the radio channel
```

When a commit changes the same lines as the new base, the rebase stops with a conflict:

```text
CONFLICT (content): Merge conflict in flight-plan.md
error: could not apply 15866f0... Name the planet of Europa
```

This output comes from another example and is shortened. Either fix the file, stage it with `git add` and run `git rebase --continue`, or run `git rebase --abort`. `--abort` puts the branch back exactly as it was before the rebase started.

You now know how to bring a feature branch up to date: pull `main`, rebase the branch onto it, and push it with `--force-with-lease`. The rebase gives your commits new IDs, so rebase only your own branch, never a branch such as `main` that other people build on.

## Common pitfalls

> [!WARNING]
> - Never rebase `main` or any branch that teammates have pulled. They would have the old commits, and their next pull would bring them back as duplicates.
> - After a rebase, do not run `git pull` on the feature branch. Push with `git push --force-with-lease`.
> - Use `--force-with-lease`, not `--force`. It refuses to delete commits you have not fetched.
