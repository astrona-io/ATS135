# Push A Branch And Fix A Rejected Push — Solution

You solve this lab with `git push -u`, one rejected `git push`, `git pull` and a final `git push`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check passes as you finish its task.

## Step 1: look at the starting state

The terminal starts in another folder. Move into the repository and list the branches with their upstreams:

```sh
cd ~/orbit-135-010-02-01
git branch -vv
```

```text
  checklist c48c7e3 Add the pre-flight checklist
* main      3270a22 [origin/main: ahead 1] Add the docking step
```

`checklist` has no brackets, so it has no upstream. `main` tracks `origin/main` and is one commit ahead of it, as far as your repository knows. The graph shows both local commits:

```sh
git log --oneline --graph --all
```

```text
* 3270a22 Add the docking step
| * c48c7e3 Add the pre-flight checklist
|/  
* a8c3028 Add the crew list
* 46af376 Add the orbit plan
```

## Step 2: push the branch (check `branch-pushed`)

Push `checklist` to `origin`. `-u` also sets the upstream, which the next step needs:

```sh
git push -u origin checklist
```

```text
remote: 
remote: Create a new pull request for 'checklist':        
remote:   http://localhost:3000/student/orbit/pulls/new/checklist        
remote: 
To ssh://localhost:2222/student/orbit.git
 * [new branch]      checklist -> checklist
branch 'checklist' set up to track 'origin/checklist'.
```

`* [new branch]` shows that the server now has the branch `checklist`.

## Step 3: check the upstream (check `upstream-set`)

The last line of the push already set the upstream. Check it:

```sh
git branch -vv
```

```text
  checklist c48c7e3 [origin/checklist] Add the pre-flight checklist
* main      3270a22 [origin/main: ahead 1] Add the docking step
```

`[origin/checklist]` is the upstream. If you pushed without `-u`, set it now with `git branch --set-upstream-to=origin/checklist checklist`.

## Step 4: push main and fix the rejection (check `main-pushed`)

You are on `main`. Push it:

```sh
git push
```

```text
To ssh://localhost:2222/student/orbit.git
 ! [rejected]        main -> main (fetch first)
error: failed to push some refs to 'ssh://localhost:2222/student/orbit.git'
hint: Updates were rejected because the remote contains work that you do not
hint: have locally. This is usually caused by another repository pushing to
hint: the same ref. If you want to integrate the remote changes, use
hint: 'git pull' before pushing again.
hint: See the 'Note about fast-forwards' in 'git push --help' for details.
```

The server's `main` has the teammate's commit, which your `main` lacks. Fetch it and look at the status:

```sh
git fetch
git status
```

```text
From ssh://localhost:2222/student/orbit
   a8c3028..9f18058  main       -> origin/main
On branch main
Your branch and 'origin/main' have diverged,
and have 1 and 1 different commits each, respectively.
  (use "git pull" if you want to integrate the remote branch with yours)

nothing to commit, working tree clean
```

Merge the teammate's commit into your `main`. `--no-rebase` picks a merge, and `--no-edit` keeps the suggested merge message:

```sh
git pull --no-rebase --no-edit
```

```text
Merge made by the 'ort' strategy.
 supplies.md | 3 +++
 1 file changed, 3 insertions(+)
 create mode 100644 supplies.md
```

```sh
git log --oneline --graph -5
```

```text
*   0e60856 Merge branch 'main' of ssh://localhost:2222/student/orbit
|\  
| * 9f18058 Add the supplies
* | 3270a22 Add the docking step
|/  
* a8c3028 Add the crew list
* 46af376 Add the orbit plan
```

Your merge commit has a different ID, because it depends on the time of the merge. Now push again:

```sh
git push
```

```text
To ssh://localhost:2222/student/orbit.git
   9f18058..0e60856  main -> main
```

The push moved the server's `main` forward without force. `git status` now says "Your branch is up to date with 'origin/main'."

## Step 5: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To undo the merge before you push, run `git reset --hard ORIG_HEAD`. After the push, the merge is shared, so leave it in place.

## Common pitfalls

> [!WARNING]
> - `git push --force` would delete the teammate's commit from the server, and the `main-pushed` check fails. Pull first, then push.
> - A plain `git pull` on diverged branches stops with "Need to specify how to reconcile divergent branches." Add `--no-rebase` or `--rebase`.
> - Pushing `checklist` without `-u` leaves it without an upstream, and the `upstream-set` check stays red.
