---
title: Common Mistakes
order: 2
summary: The mistakes that keep a check red in this lab, and how to fix each one.
---

# Common Mistakes

Each mistake below keeps one check red. The fix is always one or two commands.

## The curl call printed 422 or 401

`401` means the login failed: check the user name `student` and the password `student-password` after `-u`. `422` means the server did not accept the key. Usually the JSON is broken, for example because a quote is missing, or the key is already saved. Copy the command again exactly, and check what the server has with `curl -s http://localhost:3000/student.keys`.

## The remote has the wrong address

The `origin-remote` check needs the SSH address of `student/relay`. Look at what you saved:

```sh
git remote -v
```

If the address uses `http://`, names another repository or has a typo, replace it:

```sh
git remote set-url origin ssh://git@localhost:2222/student/relay.git
```

## git ls-remote says "Permission denied (publickey)"

The server has no public key that matches your private key. This happens when you created a second key pair after you sent the first one, or when the `curl` call failed. Send the current `~/.ssh/id_ed25519.pub` again with the `curl` command from the solution.

## git ls-remote says "Host key verification failed"

You answered `no` to the host key question. Run `git ls-remote origin` again and answer `yes`. The `ssh-connection` check connects without a prompt, so the host key must be saved in `~/.ssh/known_hosts`.
