# Connect A Repository To The Lab Server Over SSH — Solution

You solve this lab with `ssh-keygen`, one `curl` call, `git remote add` and `git ls-remote`. Keep `astrona submit --watch` running in a second terminal: it grades the lab again and again while you work and records nothing. Each check passes as you finish its task.

## Step 1: look at the starting state

The terminal starts in another folder. Move into the repository and look at its history:

```sh
cd ~/relay-135-010-01-01
git log --oneline
```

```text
90c5bea Add the antenna list
fd4b5f6 Add the relay plan
```

`git remote -v` lists the remotes. It prints nothing, because the repository has none yet:

```sh
git remote -v
```

## Step 2: create a key pair (check `ssh-key`, first half)

`ssh-keygen -t ed25519` creates an Ed25519 key pair. `-C` adds a comment to the public key:

```sh
ssh-keygen -t ed25519 -C "student@lab.example"
```

Press Enter at each question to keep the file `~/.ssh/id_ed25519` and to use no passphrase. The end of the output looks like this; your fingerprint and the picture below it differ:

```text
Your identification has been saved in /home/student/.ssh/id_ed25519
Your public key has been saved in /home/student/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:6W8Cs8p1b6Kbo8Ps2uTppF8B1BcimrhXgo2vCKmlRAA student@lab.example
```

`id_ed25519` is the private key; it stays here. `id_ed25519.pub` is the public key, the one the server needs.

## Step 3: add the public key to the server (check `ssh-key`)

The lab Git server has no browser tab, so send the key to its API with `curl`. `-u` logs in as `student`, `-d` sends the title and the content of the public key as JSON, and `-w` prints the HTTP status code:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -H 'Content-Type: application/json' -d "{\"title\":\"lab\",\"key\":\"$(cat ~/.ssh/id_ed25519.pub)\"}" http://localhost:3000/api/v1/user/keys
```

```text
201
```

`201` means the server saved the key. The server lists every public key of an account at `/<account>.keys`. Check that yours is there:

```sh
curl -s http://localhost:3000/student.keys
```

```text
# Gitea isn't a key server. The keys are exported as the user uploaded and might not have been fully verified.
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAINw8uFOTB2MG7oo4QkCdP84BWtxcrNXV1eTiwVOksuJJ
```

Your key differs. It matches the middle part of `~/.ssh/id_ed25519.pub`.

## Step 4: add the remote (check `origin-remote`)

`git remote add` saves the name `origin` with the SSH address in the repository's settings:

```sh
git remote add origin ssh://git@localhost:2222/student/relay.git
git remote -v
```

```text
origin	ssh://git@localhost:2222/student/relay.git (fetch)
origin	ssh://git@localhost:2222/student/relay.git (push)
```

## Step 5: connect over SSH (check `ssh-connection`)

`git ls-remote origin` connects to the server and lists its branches:

```sh
git ls-remote origin
```

On the first connection, SSH asks whether to trust the server's host key. Type `yes` and press Enter. Your fingerprint differs:

```text
The authenticity of host '[localhost]:2222 ([127.0.0.1]:2222)' can't be established.
ED25519 key fingerprint is SHA256:dqIC0+jRVLbXfOnDNH8Kkrm7a8oYIF7P5nrExFfTic0.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[localhost]:2222' (ED25519) to the list of known hosts.
90c5beaf66383326aa7f529c531075c2dde50067	HEAD
90c5beaf66383326aa7f529c531075c2dde50067	refs/heads/main
```

The server's `main` is `90c5bea`, the same commit as your own `main`. Run the command again: this time it asks nothing, because SSH saved the host key in `~/.ssh/known_hosts`.

```sh
git ls-remote origin
```

```text
90c5beaf66383326aa7f529c531075c2dde50067	HEAD
90c5beaf66383326aa7f529c531075c2dde50067	refs/heads/main
```

## Step 6: submit

When `astrona submit --watch` shows every check passing, stop it with Ctrl+C and run `astrona submit`. This grades the lab for real, ends the attempt and removes the lab.

To undo the remote at any time, run `git remote remove origin`. To start the key over, delete both files with `rm ~/.ssh/id_ed25519 ~/.ssh/id_ed25519.pub` and create a new pair.

## Common pitfalls

> [!WARNING]
> - Send the `.pub` file. If you send the private key, the server rejects it, and you must create a new key pair, because the private key is no longer secret.
> - `error: remote origin already exists.` means `origin` is already set. Fix its address with `git remote set-url origin ssh://git@localhost:2222/student/relay.git`.
> - `Permission denied (publickey).` means the server has no copy of your public key. Repeat the `curl` step and check the status `201`.
