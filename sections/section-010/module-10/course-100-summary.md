# Summary

A remote is another copy of your repository, usually on a server, that your repository knows by a short name. `git remote add <name> <address>` saves the name and the address in `.git/config` without contacting the server. `git clone` adds the remote for you and names it `origin`, so `origin` is the usual name of the first remote. `git remote -v` lists the remotes, `git remote show` and `git ls-remote` ask the server what it has, and `rename`, `set-url` and `remove` change only your own repository.

A server checks who you are before it accepts a push. With an HTTPS address, Git sends a user name and a password; hosting services want a personal access token instead of the account password. A credential helper remembers the login: `store` writes it unencrypted to `~/.git-credentials`, and `cache` keeps it in memory for a limited time. Remove the setting `credential.helper` and the file to make Git ask again.

With SSH, a key pair proves who you are. `ssh-keygen -t ed25519` writes a private key that never leaves your computer and a public key that you give to the server. On the first connection, SSH asks you to trust the server's host key and saves it in `~/.ssh/known_hosts`. `git remote set-url` switches a remote from HTTPS to SSH and back.

Key facts to remember:

- A remote is a name for an address; the commits stay on the server until a command copies them.
- `git remote add` fails when the name exists; use `git remote set-url` to change the address.
- Never share the private key, and never write a password into a remote address.
- An SSH address names the user `git`; the server finds your account from your key.

<!-- astrona:playground:destroy -->
