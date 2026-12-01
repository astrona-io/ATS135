# HTTPS And Credential Helpers

Anybody can read a public repository, but a server does not let just anybody change it. Before it accepts a push, the server asks who you are. With an HTTP or HTTPS address, Git answers with a user name and a password, and without help it asks you for both on every push.

This page shows that login, and how a credential helper remembers it for you. It also shows how to remove the saved login again.

## HTTP, HTTPS and tokens

HTTPS (Hypertext Transfer Protocol Secure) is the same protocol web browsers use, with encryption. Hosting services such as GitHub, GitLab and Bitbucket give every repository an `https://` address. Most of them no longer accept your account password for Git. Instead, you create a personal access token on the service's settings page: a long random string that works like a password for Git, and that you can delete at any time.

The lab server in your playground listens on plain HTTP (`http://`), without encryption. That is fine here, because the connection never leaves the virtual machine. Never send a password over plain HTTP to a real server. Apart from the `s`, every step on this page works the same with HTTPS and a token.

## Push and log in

Your `bridge` repository has the remote `origin` with the address `http://localhost:3000/student/bridge.git`. Make a small commit to push. Open `crew.md` in `nano` and add this line at the end:

```text
- Mara Lind, navigator
```

Commit the change. `-a` stages every changed tracked file, so you do not need `git add` first:

```sh
git commit -am "Add the navigator"
```

```text
[main ea75ba2] Add the navigator
 1 file changed, 1 insertion(+)
```

Your commit ID is different, because it depends on the time of the commit. `git push <remote> <branch>` sends the commits of one branch to the remote. Push `main` to `origin`:

```sh
git push origin main
```

Git asks for your user name and then for your password. Type `student` and `student-password`; the password does not show while you type it:

```text
Username for 'http://localhost:3000': student
Password for 'http://student@localhost:3000':
```

After the login, Git prints a few progress lines and then the result:

```text
To http://localhost:3000/student/bridge.git
   650b187..ea75ba2  main -> main
```

The line `650b187..ea75ba2  main -> main` says that the server's `main` moved from commit `650b187` to your new commit. The remote changed; your local repository did not.

A pushed commit is now part of the shared history, and teammates may already have it. Do not try to delete it. To take its change back, make a new commit that reverses it, for example with `git revert`.

## Let a credential helper remember the login

Typing the login on every push gets old fast. A credential helper is a small program that Git asks for the login before it asks you. Git ships two helpers. `store` saves the login in a plain text file, `~/.git-credentials`. `cache` keeps it in memory for a limited time and saves nothing on disk.

The setting `credential.helper` picks the helper. Set `store` for your user account:

```sh
git config --global credential.helper store
```

The command prints nothing. Push again. Nothing new needs sending, but the server still asks who you are, so Git asks you one last time. Type the same user name and password:

```sh
git push origin main
```

```text
Everything up-to-date
```

This time Git handed the login to the helper, and the helper saved it. Look at the file:

```sh
ls -l ~/.git-credentials
```

```text
-rw------- 1 student student 49 Dec  1 11:56 /home/student/.git-credentials
```

The permissions `-rw-------` mean that only you can read the file. Print it to see what it holds:

```sh
cat ~/.git-credentials
```

```text
http://student:student-password@localhost%3a3000
```

The password is in plain text. Anybody who can read your files can read it. The next push does not ask any more:

```sh
git push origin main
```

```text
Everything up-to-date
```

## Use the cache helper instead

The `cache` helper never writes the password to disk. `--timeout` sets how many seconds it remembers the login; `3600` is one hour. The value has a space, so it needs quotes:

```sh
git config --global credential.helper 'cache --timeout=3600'
git config --global credential.helper
```

```text
cache --timeout=3600
```

Setting a new value replaces `store`, but the file `~/.git-credentials` stays until you delete it. On your own computer, the installer often sets a helper that uses the password store of the operating system: Git Credential Manager on Windows, or `osxkeychain` on macOS. Those keep the login encrypted.

## Remove the saved login

To make Git ask again, remove the setting and delete the file:

```sh
git config --global --unset credential.helper
rm ~/.git-credentials
```

Both commands print nothing. Check that the setting is gone. `git config` prints nothing and exits with status 1 when a setting is not set:

```sh
git config --global credential.helper
```

Do the same when a token expires or when you delete it on the hosting service: remove the old login, and Git asks for the new one on the next push.

You now know that an HTTPS remote asks for a user name and a password or token, that a credential helper can remember them, and how to remove a saved login. The other way to log in uses SSH and a key pair instead of a password.

## Common pitfalls

> [!WARNING]
> - Hosting services reject the account password for Git over HTTPS. Use a personal access token in the password prompt.
> - The `store` helper keeps the password unencrypted in `~/.git-credentials`. Do not use it on a shared computer.
> - Never write the password into the remote address (`https://user:password@host/...`). Git saves the address in `.git/config`, and `git remote -v` prints it.
