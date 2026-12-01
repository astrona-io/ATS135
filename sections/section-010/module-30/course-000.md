# Feature Branches And Pull Requests

When several people work on one repository, they rarely commit straight to `main`. Each change gets its own branch, the branch goes to the server, and a teammate reviews it before it joins `main`. This keeps `main` working while the change is still being written.

This module shows that workflow from your side: a feature branch, a pull request on the lab Git server, and two commands that move commits between branches. `git rebase` moves your branch onto the newest `main`, and `git cherry-pick` copies one single commit to another branch.

## What you will learn

After this module, you can:

- explain what a feature branch and a pull request are, and why teams use them;
- push a feature branch and open a pull request on the lab Git server;
- update `main` and rebase a feature branch onto it;
- push a rebased branch safely with `git push --force-with-lease`;
- copy one commit to another branch with `git cherry-pick`;
- stop a rebase or a cherry-pick that runs into a conflict.

## How the module is laid out

You start with **Feature Branches And Pull Requests**, which pushes a branch and opens a pull request for it. **Rebase** moves the branch onto a newer `main` and updates the pull request. A graded lab follows. **Cherry-Pick** closes the module with a way to copy one commit instead of a whole branch.

## Before you start

You need to make commits, create and switch branches with `git switch`, and read `git log --graph`. You should know that `git pull` brings the server's commits into your branch, and that `git push -u origin <branch>` sends a new branch to the server and links it to its remote copy.

## Your playground

Your playground is a small Ubuntu virtual machine with Git 2.43 installed and your Git identity already set. A small Git server, Gitea, runs inside the machine on `http://localhost:3000` and on SSH port `2222`, with the account `student` (password `student-password`) and the repository `student/bridge`.

Your home folder holds the repository `bridge` with three commits. Its remote `origin` points to `student/bridge` over SSH, your SSH key is already on the server, and your `main` tracks `origin/main`. To play a teammate, you make a second clone of the same repository on the pages.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
