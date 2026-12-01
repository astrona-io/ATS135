# Fetch, Pull And Push

Once your repository has a remote, commits travel in two directions. Your teammates' commits come down to you, and your commits go up to the server. Git never does either by itself: you run one command to download and another to upload, and each one tells you exactly what moved.

This module shows the three commands that move commits, and the branch names Git uses to remember what it last saw on the server. It also shows what happens when two people push to the same branch, and how to fix it without losing anybody's work.

## What you will learn

After this module, you can:

- explain what a remote-tracking branch such as `origin/main` is, and read `git branch -vv`;
- download new commits with `git fetch` and look at them before you use them;
- explain the difference between `git fetch` and `git pull`;
- push a new branch with `git push -u`, and explain what an upstream branch is;
- read a rejected push, integrate the remote commits with `git pull`, and push again without forcing.

## How the module is laid out

You start with **Fetch And Remote-Tracking Branches**, which downloads a teammate's commit and compares it with your own. **Push And Upstream Branches** sends a new branch to the server and links it to its remote copy. **Rejected Pushes** pushes after a teammate pushed first, and fixes the rejection. A graded lab follows the last part.

## Before you start

You need to make commits, switch branches with `git switch`, and read `git log` and `git status`. You should also know what a remote is: another copy of the repository, usually on a server, that your repository knows by a short name such as `origin`.

## Your playground

Your playground is a small Ubuntu virtual machine with Git 2.43 installed and your Git identity already set. A small Git server, Gitea, runs inside the machine on `http://localhost:3000` and on SSH port `2222`, with the account `student` (password `student-password`) and the repository `student/bridge`.

Your home folder holds the repository `bridge` with three commits. Its remote `origin` points to `student/bridge` over SSH, your SSH key is already on the server, and your `main` tracks `origin/main`. To play a teammate, you make a second clone of the same repository on the pages.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
