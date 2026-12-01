# Rebase A Feature Branch And Open A Pull Request — Solution

You solve this lab with `git pull`, `git rebase`, `git push -u` and one `curl` call. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check passes as you finish its task.

## Step 1: look at the starting state

The terminal starts in another folder. Move into the repository and list the branches:

```sh
cd ~/beacon-135-010-03-01
git branch -vv
```

```text
  main         920695a [origin/main] Add the power budget
* signal-timer 74b07ea Set the timer to 90 seconds
```

You are on `signal-timer`, which has no upstream yet. The graph shows its two commits on top of `main`:

```sh
git log --oneline --graph --all
```

```text
* 74b07ea Set the timer to 90 seconds
* ae665b2 Add the signal timer
* 920695a Add the power budget
* 54f3905 Add the beacon plan
```

The teammate's commit does not appear, because your repository has not fetched it.

## Step 2: update main (check `main-updated`)

Switch to `main` and pull:

```sh
git switch main
git pull
```

```text
Switched to branch 'main'
Your branch is up to date with 'origin/main'.
From ssh://localhost:2222/student/beacon
   920695a..56ef603  main       -> origin/main
Updating 920695a..56ef603
Fast-forward
 antenna.md | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 antenna.md
```

Your `main` had no commits of its own, so the pull was a fast-forward to the server's `56ef603`.

## Step 3: rebase the feature branch (check `branch-rebased`)

Switch back to `signal-timer` and rebase it onto `main`:

```sh
git switch signal-timer
git rebase main
```

```text
Switched to branch 'signal-timer'
Successfully rebased and updated refs/heads/signal-timer.
```

Git prints a progress line for each commit, and the last line overwrites them. The graph is now one straight line:

```sh
git log --oneline --graph -5
```

```text
* 0018a80 Set the timer to 90 seconds
* b0622f6 Add the signal timer
* 56ef603 Add the antenna angle
* 920695a Add the power budget
* 54f3905 Add the beacon plan
```

Your two rebased commits have different IDs, because they depend on the time of the rebase.

## Step 4: push the branch (check `branch-pushed`)

The branch is not on the server yet, so a normal push with `-u` works; no force is needed:

```sh
git push -u origin signal-timer
```

```text
remote: 
remote: Create a new pull request for 'signal-timer':        
remote:   http://localhost:3000/student/beacon/pulls/new/signal-timer        
remote: 
To ssh://localhost:2222/student/beacon.git
 * [new branch]      signal-timer -> signal-timer
branch 'signal-timer' set up to track 'origin/signal-timer'.
```

## Step 5: open the pull request (check `pull-request`)

The lab server has no browser tab, so send the pull request to its API with `curl`. `head` is your branch, `base` is `main`:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -X POST -H 'Content-Type: application/json' -d '{"head":"signal-timer","base":"main","title":"Add the signal timer"}' http://localhost:3000/api/v1/repos/student/beacon/pulls
```

```text
201
```

`201` means the server created the pull request. Git can see it as the reference `refs/pull/1/head`, which points to the last commit of your branch:

```sh
git ls-remote origin 'refs/pull/*'
```

```text
0018a80016eef45ae36abd0482895ac3dc10e4d7	refs/pull/1/head
```

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To undo the rebase before you push, run `git reset --hard ORIG_HEAD` on `signal-timer`. To close the pull request, send `{"state":"closed"}` with `-X PATCH` to `http://localhost:3000/api/v1/repos/student/beacon/pulls/1`.

## Common pitfalls

> [!WARNING]
> - Rebasing before you pull `main` changes nothing, because your old `main` lacks the teammate's commit. Pull `main` first.
> - `git merge main` on the feature branch adds a merge commit, and the `branch-rebased` check stays red. Undo it with `git reset --hard ORIG_HEAD` and rebase instead.
> - The title must be exactly `Add the signal timer`, and `head` must be `signal-timer`. A `401` means the login after `-u` is wrong.
