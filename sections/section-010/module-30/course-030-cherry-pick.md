# Cherry-Pick

Sometimes you need one commit from a branch, but not the whole branch. A feature branch may hold a small fix that `main` needs today, while the rest of the branch is still under review. Merging or rebasing would bring every commit of the branch. `git cherry-pick` copies just the commits you name.

This page copies one commit from a feature branch to `main`, marks where the copy came from, and stops a cherry-pick that runs into a conflict.

## A branch with two commits

Start from your playground's `bridge` repository on `main` and create a branch with two commits. Create the branch first:

```sh
cd ~/bridge
git switch -c crew-roster
```

Open `crew.md` in `nano`, add the line `- Mara Lind, navigator` at the end, and commit it:

```sh
git commit -am "Add the navigator"
```

```text
[crew-roster 473c5db] Add the navigator
 1 file changed, 1 insertion(+)
```

Open `flight-plan.md` in `nano` and change the line `Destination: Europa` to this line:

```text
Destination: Europa, moon of Jupiter
```

Commit the second change:

```sh
git commit -am "Name the planet of Europa"
```

```text
[crew-roster 15866f0] Name the planet of Europa
 1 file changed, 1 insertion(+), 1 deletion(-)
```

Your commit IDs differ, here and on the rest of the page. `main` needs only the second commit, the fix in the flight plan.

## Copy one commit

`git cherry-pick <commit>` applies the change of that commit to the current branch and makes a new commit with the same message and author. A branch name stands for its last commit, so `crew-roster` names `15866f0`. Switch to `main` and copy it:

```sh
git switch main
git cherry-pick crew-roster
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
[main 11ec1c1] Name the planet of Europa
 Date: Tue Dec 1 12:05:31 2026 +0000
 1 file changed, 1 insertion(+), 1 deletion(-)
```

The copy is a new commit, `11ec1c1`, with its own ID. The line `Date:` shows the date of the original commit, which the copy keeps. The log shows that only this one commit came over:

```sh
git log --oneline -3
```

```text
11ec1c1 Name the planet of Europa
650b187 Set the launch window
4c793af Add the crew list
```

The navigator commit stayed on `crew-roster`. Your local `main` changed; the server's `main` changes only when you push.

## Mark where the copy came from

The copy does not say that it is a copy. `-x` adds a line with the original commit ID to the message, which helps a reviewer find the source later. To try it, remove the copy first. `git reset --hard HEAD~1` moves `main` back by one commit and throws away uncommitted changes:

```sh
git reset --hard HEAD~1
```

```text
HEAD is now at 650b187 Set the launch window
```

Copy the commit again, this time with `-x`, and look at the full message:

```sh
git cherry-pick -x crew-roster
git log -1
```

```text
[main 14f9162] Name the planet of Europa
 Date: Tue Dec 1 12:05:31 2026 +0000
 1 file changed, 1 insertion(+), 1 deletion(-)
commit 14f91627e08275f5c74ce688bfa21c9023edd58d
Author: Lab Student <student@lab.example>
Date:   Tue Dec 1 12:05:31 2026 +0000

    Name the planet of Europa
    
    (cherry picked from commit 15866f00c93b982c4bf094d25268c7d0e3aa3e09)
```

The last line of the message names the original commit. Use `-x` when you copy a commit from a branch that others can see, such as a shared branch on the server. To undo a cherry-pick that you have not pushed, run `git reset --hard HEAD~1` again.

If the change is already on the branch, there is nothing left to copy. A second cherry-pick of the same commit stops with "The previous cherry-pick is now empty" and suggests `git cherry-pick --skip`.

## Stop a cherry-pick with a conflict

A cherry-pick can run into a conflict when the target branch changed the same lines. Git then stops in the middle:

```text
CONFLICT (add/add): Merge conflict in radio.md
error: could not apply 515b71f... Add the radio check
hint: After resolving the conflicts, mark them with
hint: "git add/rm <pathspec>", then run
hint: "git cherry-pick --continue".
hint: You can instead skip this commit with "git cherry-pick --skip".
hint: To abort and get back to the state before "git cherry-pick",
hint: run "git cherry-pick --abort".
```

This output comes from another example. `git status` says that a cherry-pick is in progress. Either fix the file, stage it with `git add` and run `git cherry-pick --continue`, or give up with `git cherry-pick --abort`, which puts the branch and the files back as they were before. In the other example, the branch was `release-1`:

```sh
git cherry-pick --abort
git status
```

```text
On branch release-1
nothing to commit, working tree clean
```

While a cherry-pick is in progress, Git refuses to switch branches, so finish or abort it first.

You now know how to copy one commit to another branch with `git cherry-pick`, how `-x` records the source, and how to undo or abort a cherry-pick. The copy always has a new ID, so the same change can appear twice in the history if the original branch is merged later; Git usually notices that the change is already there.

## Common pitfalls

> [!WARNING]
> - Cherry-pick copies one commit's change, not the whole file. If the commit builds on an earlier commit that the target branch lacks, the pick can conflict.
> - Do not use cherry-pick to move a whole branch. Merge or rebase it instead.
> - `git reset --hard HEAD~1` throws away uncommitted changes. Use it to undo a cherry-pick only with a clean working tree and only before you push.
