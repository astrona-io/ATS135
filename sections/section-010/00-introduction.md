# Working With Others

So far, every commit you made stayed on your own computer. Real projects are shared: a team keeps one copy of the repository on a server, and each person sends their commits there and picks up the commits of everyone else. This section shows how that works with Git.

The section starts with remotes. A remote is another copy of your repository, usually on a server, that your repository knows by a short name such as `origin`. You learn how to add, list, rename and remove remotes, and how Git proves who you are to the server: with a user name and a password or token over HTTPS, kept by a credential helper, or with an SSH key pair.

Next, you send and receive commits. `git fetch` downloads new commits without changing your work, `git pull` downloads them and merges them in, and `git push` sends your commits. You learn what an upstream branch is, why the server rejects a push when a teammate pushed first, and how to fix that without losing anybody's work.

Last, you work the way most teams do: each change on its own feature branch, offered to the team as a pull request. You learn to bring a branch up to date with `git rebase`, and to copy a single commit to another branch with `git cherry-pick`.

Every playground and lab in this section has its own Git server running inside the virtual machine, so you can push, pull and open pull requests without an account anywhere else.

## What you will learn

When you finish this section, you will be able to:

- List, add, rename and remove remotes with `git remote`, and explain what `origin` is.
- Connect to a server over HTTPS with a credential helper, or over SSH with a key pair.
- Explain the difference between `git fetch` and `git pull`, and read remote-tracking branches such as `origin/main`.
- Push a new branch with `git push -u`, and explain what an upstream branch is.
- Fix a rejected push by integrating the remote commits first, without forcing.
- Work on a feature branch, open a pull request, and bring the branch up to date with `git rebase`.
- Copy one commit to another branch with `git cherry-pick`.
