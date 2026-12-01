# Guided Practice: Fetch, Pull And Push

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with Git 2.43.0. You are logged in as the user `student`, and your Git name and email address are set. A small Git server, Gitea, runs inside the machine: HTTP on `http://localhost:3000` and SSH on port `2222`. It has the account `student` with the password `student-password` and the repository `student/bridge` with three commits.

Your home folder holds the repository `bridge` with the same three commits. Its remote `origin` points to the server over SSH, your SSH key is on the server, and `main` tracks `origin/main`. The terminal starts in another folder, so move into the repository first:

```sh
cd ~/bridge
```

## Things to try

1. Run `git branch -a` and `git branch -vv` and find the remote-tracking branch `origin/main`.
2. Clone the server's repository into `~/kai-bridge`, set a local `user.name` there, and push a commit as the teammate.
3. In `~/bridge`, run `git fetch`, then `git status`, `git log origin/main` and `git diff main origin/main`, and finally `git pull`.
4. Create a branch, commit on it and push it with `git push -u origin <branch>`. Check the upstream with `git branch -vv`.
5. Commit on `main` in both clones and push from `kai-bridge` first. Push from `bridge`, read the rejection, then fix it with `git pull --no-rebase` or `git pull --rebase` and push again.

## Clean up

Delete a test branch on the server with `git push origin --delete <branch>` and locally with `git branch -D <branch>`. Remove the teammate's clone with `rm -rf ~/kai-bridge`. The playground is removed when you finish the module.
