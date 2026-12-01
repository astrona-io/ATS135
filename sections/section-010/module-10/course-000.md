# Connect To A Remote

A repository on your own computer is only half of the picture. To share work, your repository needs to know where the shared copy lives, and the server needs to know who you are before it accepts your commits.

This module shows how Git keeps a list of remotes, why the first one is usually called `origin`, and the two ways Git proves your identity to a server: HTTPS with a user name and a password or token, which a credential helper can remember for you, and SSH with a key pair.

## What you will learn

After this module, you can:

- list remotes with `git remote -v` and read the details of one with `git remote show`;
- add a remote with `git remote add`, and rename, change or remove it again;
- explain why `git clone` names the remote `origin`;
- push over HTTPS and store the login with a credential helper, and remove it again;
- create an SSH key pair with `ssh-keygen`, give the public key to the server, and connect over SSH.

## How the module is laid out

You start with **Remotes And Origin**, which adds the lab server as a remote and explores it. **HTTPS And Credential Helpers** pushes over HTTP and lets Git remember the login. **SSH Keys** creates a key pair and switches the remote to SSH. A graded lab follows the last part.

## Before you start

You need a repository with a few commits and the commands `git log`, `git status` and `git config` from the earlier sections. You do not need an account on GitHub or any other hosting service: everything happens on a Git server inside your virtual machine.

## Your playground

Your playground is a small Ubuntu virtual machine with Git 2.43 installed and your Git identity already set. It also runs a small Git server, Gitea, which listens only inside the machine: on `http://localhost:3000` for HTTP and on port `2222` for SSH. The server has one account, `student`, with the password `student-password`, and one repository, `student/bridge`, with three commits.

Your home folder holds a repository `bridge` with the same three commits. It does not know about the server yet: it has no remote.

Start your playground now and keep it running while you read:

<!-- astrona:playground -->
