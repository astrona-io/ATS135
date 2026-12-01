# Guided Practice: Connect A Repository To A Git Server

This is a playground, not a lab. Nothing is graded. Use it to follow the commands on the module pages.

## Starting state

The virtual machine runs Ubuntu 24.04 with Git 2.43.0. You are logged in as the user `student`, and your Git name and email address are set. A small Git server, Gitea, runs inside the machine: HTTP on `http://localhost:3000` and SSH on port `2222`. It has the account `student` with the password `student-password` and the repository `student/bridge` with three commits.

Your home folder holds the repository `bridge` with the same three commits. It has no remote, and you have no SSH key yet. The terminal starts in another folder, so move into the repository first:

```sh
cd ~/bridge
```

## Things to try

1. Run `git remote -v`, then add the server with `git remote add origin http://localhost:3000/student/bridge.git` and list the remotes again.
2. Ask the server what it has with `git ls-remote origin` and `git remote show origin`.
3. Commit a small change and push it with `git push origin main`, logging in as `student`.
4. Set `credential.helper` to `store`, push again, and look at `~/.git-credentials`.
5. Create a key pair with `ssh-keygen -t ed25519`, send the public key to the server, and test it with `ssh -T -p 2222 git@localhost`.
6. Switch `origin` to `ssh://git@localhost:2222/student/bridge.git` with `git remote set-url` and run `git ls-remote origin` again.

## Clean up

Remove a saved login with `git config --global --unset credential.helper` and `rm ~/.git-credentials`. Switch the remote back with `git remote set-url`, or remove it with `git remote remove origin`. The playground is removed when you finish the module.
