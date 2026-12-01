# SSH Keys

A password has to travel to the server every time you log in, and a helper has to store it somewhere. SSH (Secure Shell) works without a password. You prove who you are with a key pair: two files made for each other, of which only one ever leaves your computer.

This page creates a key pair, gives the public key to the lab server, checks the connection and switches the remote `origin` from HTTP to SSH.

## How an SSH key pair works

`ssh-keygen` creates two files. The private key stays on your computer and must stay secret. The public key is safe to share: you give it to every server you want to log in to.

When you connect, the server sends a challenge that only the matching private key can answer. Your computer answers it with the private key, and the server checks the answer with the public key it has on file. The private key itself never travels over the network.

![Diagram: the private key stays in ~/.ssh on the computer, the public key is copied to the student account on the lab server, and git connects over SSH on port 2222](images/ssh-key-pair.svg)

The drawing shows which file goes where: `id_ed25519` stays at home, and only `id_ed25519.pub` is copied to the server.

## Create a key pair

`ssh-keygen -t ed25519` creates a key of the type Ed25519, the type most servers recommend today. `-C` adds a comment to the public key, usually an email address, so you can tell your keys apart later:

```sh
ssh-keygen -t ed25519 -C "student@lab.example"
```

The command asks three questions. Press Enter at each one to keep the suggested file and to use no passphrase:

```text
Generating public/private ed25519 key pair.
Enter file in which to save the key (/home/student/.ssh/id_ed25519):
Created directory '/home/student/.ssh'.
Enter passphrase (empty for no passphrase):
Enter same passphrase again:
Your identification has been saved in /home/student/.ssh/id_ed25519
Your public key has been saved in /home/student/.ssh/id_ed25519.pub
The key fingerprint is:
SHA256:Bnp9lrgBpVN90UG3oZ0mo7li0UwL44jYgPjv0Hr2+sg student@lab.example
The key's randomart image is:
+--[ED25519 256]--+
|        o.  .+oo.|
|. .    +  . . +.+|
|.. .  =  o o + = |
| .  +..=o.*.+ +  |
|  ...o..So+*     |
|   o . . =. .    |
|  . o   .o .     |
|   =o.  . .      |
|  .oE+o          |
+----[SHA256]-----+
```

Your fingerprint and picture differ, because every key is random. If the folder `~/.ssh` already exists, the line `Created directory` is missing. A passphrase encrypts the private key on disk. On your own computer, set one: if somebody copies the file, they cannot use it without the passphrase. The playground skips it to keep the steps short.

List the new files:

```sh
ls -l ~/.ssh
```

```text
total 8
-rw------- 1 student student 411 Dec  1 11:57 id_ed25519
-rw-r--r-- 1 student student 101 Dec  1 11:57 id_ed25519.pub
```

Your sizes and dates may differ, and the folder may hold more files, such as `authorized_keys`. The private key `id_ed25519` has the permissions `-rw-------`: only you can read it. SSH refuses to use a private key that other users can read. The public key ends in `.pub`. Print it:

```sh
cat ~/.ssh/id_ed25519.pub
```

```text
ssh-ed25519 AAAAC3NzaC1lZDI1NTE5AAAAIKn+O50QqFqeRJEImHQZB0MnD/87Xe8FV5sPyjZOQI9G student@lab.example
```

The line has three parts: the key type, the key itself, and your comment.

## Give the public key to the server

The server must have your public key on file before it lets you in. On a hosting service, you paste the line from `id_ed25519.pub` into the SSH keys page of your account settings. The lab server has no browser tab, so you send the key with `curl` to the server's API (Application Programming Interface), the address that programs use to talk to the server.

The command below logs in as `student` with `-u`, sends the title and the key as JSON with `-d`, and prints only the HTTP status code:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -H 'Content-Type: application/json' -d "{\"title\":\"playground\",\"key\":\"$(cat ~/.ssh/id_ed25519.pub)\"}" http://localhost:3000/api/v1/user/keys
```

```text
201
```

The status `201` means "created": the server saved the key under the title `playground`.

## Test the connection

`ssh -T` opens an SSH connection without asking for a shell. The lab server's SSH port is `2222`, set with `-p`, and the user on the server is always `git`. The server finds out who you are from your key, not from the user name:

```sh
ssh -T -p 2222 git@localhost
```

On the first connection, SSH does not know the server yet and asks whether to trust it. Type `yes` and press Enter:

```text
The authenticity of host '[localhost]:2222 ([127.0.0.1]:2222)' can't be established.
ED25519 key fingerprint is SHA256:dqIC0+jRVLbXfOnDNH8Kkrm7a8oYIF7P5nrExFfTic0.
This key is not known by any other names.
Are you sure you want to continue connecting (yes/no/[fingerprint])? yes
Warning: Permanently added '[localhost]:2222' (ED25519) to the list of known hosts.
Hi there, student! You've successfully authenticated with the SSH key named playground.
Gitea does not provide shell access. If this is unexpected, please setup Gitea under another SSH user or use container to deploy.
```

The fingerprint differs on your screen. SSH saved the server's host key in `~/.ssh/known_hosts`, so it does not ask again; if the host key ever changes, SSH warns you, because somebody may be pretending to be the server. The line `Hi there, student!` shows that the server matched your key to the account `student`. The last line is normal: the server accepts Git commands only, not a shell.

## Switch the remote to SSH

The remote `origin` still uses the HTTP address. `git remote set-url` keeps the name and changes the address. The SSH address names the user `git`, the server, the port and the repository:

```sh
git remote set-url origin ssh://git@localhost:2222/student/bridge.git
git remote -v
```

```text
origin	ssh://git@localhost:2222/student/bridge.git (fetch)
origin	ssh://git@localhost:2222/student/bridge.git (push)
```

Hosting services often show SSH addresses in a shorter form without a port, such as `git@github.com:team/project.git`. Both forms work the same way. Check the connection through Git:

```sh
git ls-remote origin
```

Git lists the server's branches as before, now over SSH, and asks for nothing. The commit IDs are those of your own history.

To go back to HTTP, run `git remote set-url origin http://localhost:3000/student/bridge.git`. To stop using a key, delete it from your account on the server (on a hosting service, on the SSH keys page), then delete both key files with `rm ~/.ssh/id_ed25519 ~/.ssh/id_ed25519.pub`.

You now know how a key pair proves who you are, how to create one, give the public key to a server, trust the server's host key and switch a remote to SSH. From here on, every push and fetch in this course runs over SSH.

## Common pitfalls

> [!WARNING]
> - Never share or upload the private key `id_ed25519`. Only the file that ends in `.pub` goes to the server.
> - `Permission denied (publickey).` means the server has no public key that matches your private key. Check that you sent the `.pub` file of the key you use.
> - Do not answer `yes` to the host key question without thinking on a real server. On a hosting service, compare the fingerprint with the one the service publishes.
