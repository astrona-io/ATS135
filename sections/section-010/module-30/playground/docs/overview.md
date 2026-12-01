# Guided Practice: Feature Branches And Pull Requests

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with Git 2.43.0. You are logged in as the user `student`, and your Git name and email address are set. A small Git server, Gitea, runs inside the machine: HTTP on `http://localhost:3000` and SSH on port `2222`. It has the account `student` with the password `student-password` and the repository `student/bridge` with three commits.

Your home folder holds the repository `bridge` with the same three commits. Its remote `origin` points to the server over SSH, your SSH key is on the server, and `main` tracks `origin/main`. The terminal starts in another folder, so move into the repository first:

```sh
cd ~/bridge
```

## Things to try

1. Create a feature branch with `git switch -c`, commit a new file on it and push it with `git push -u origin <branch>`.
2. Open a pull request for the branch with the `curl` call from the pages, and find it with `git ls-remote origin 'refs/pull/*'`.
3. Clone the server's repository into `~/kai-bridge`, set a local `user.name` there, and push a commit to `main` as the teammate.
4. In `~/bridge`, pull `main`, rebase your feature branch onto it and push it with `git push --force-with-lease`.
5. Make a branch with two commits and copy only the second one to `main` with `git cherry-pick -x`.

## Clean up

Undo an unpushed rebase with `git reset --hard ORIG_HEAD`, and an unpushed cherry-pick with `git reset --hard HEAD~1`. Stop a rebase or a cherry-pick with a conflict with `git rebase --abort` or `git cherry-pick --abort`. Close a pull request with the `PATCH` call from the pages. The playground is removed when you finish the module.
