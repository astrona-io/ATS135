# Remotes And Origin

Your repository holds the whole history of the project, but it lives only on your computer. Your teammates cannot see your commits, and you cannot see theirs. To share work, the team keeps one more copy of the repository on a server, and each person's repository needs to know where that copy is.

This page shows how Git stores the address of that copy as a remote, how to add one, and how to read what Git knows about it.

## A repository without a remote

A remote is another copy of the same repository that your repository knows by a short name. The name stands for an address, such as `http://localhost:3000/student/bridge.git`. Git commands that talk to a server, such as `git push`, take the short name instead of the long address.

Move into the `bridge` repository of your playground:

```sh
cd ~/bridge
```

`git remote -v` lists the remotes of the current repository. `-v` (verbose) also prints the address of each one:

```sh
git remote -v
```

The command prints nothing. The repository has no remote yet, so Git does not know about the server. You made this repository with `git init`, and `git init` never adds a remote.

## Add the lab server as a remote

The Git server in your playground already holds a copy of `bridge` with the same three commits. Its address is `http://localhost:3000/student/bridge.git`: the server, then the account `student`, then the repository name with `.git` at the end.

`git remote add <name> <address>` saves a new remote in the repository. Call it `origin`:

```sh
git remote add origin http://localhost:3000/student/bridge.git
```

The command prints nothing when it works, and it does not contact the server. It only writes the name and the address into `.git/config`. List the remotes again:

```sh
git remote -v
```

```text
origin	http://localhost:3000/student/bridge.git (fetch)
origin	http://localhost:3000/student/bridge.git (push)
```

Git shows two lines for one remote. The fetch address is where Git downloads commits from, and the push address is where it sends them. Both are the same unless you change one of them.

![Diagram: the local repository bridge has the remote origin, which stores the address of student/bridge on the lab server](images/remotes.svg)

The drawing shows that `origin` is only a name in your repository. The commits of the server stay on the server until a command copies them.

## Why the name is origin

You can give a remote any name, but the first remote of a repository is almost always called `origin`. The reason is `git clone`: when you copy a repository from a server with `git clone <address>`, Git adds the address as a remote and names it `origin`, the place the repository came from. Most guides, scripts and teammates expect that name.

You can see this with a fresh clone. Go back to your home folder and clone the server's copy into a new folder, `bridge-copy`:

```sh
cd ~
git clone http://localhost:3000/student/bridge.git bridge-copy
```

```text
Cloning into 'bridge-copy'...
```

The new repository already has its remote. Check it with `git -C`, which runs a Git command in another folder:

```sh
git -C bridge-copy remote -v
```

```text
origin	http://localhost:3000/student/bridge.git (fetch)
origin	http://localhost:3000/student/bridge.git (push)
```

You do not need the copy any more. Delete the folder to clean up; this removes only your local copy, not the repository on the server:

```sh
rm -rf ~/bridge-copy
```

## Ask the server what it has

`git remote add` did not talk to the server. Two commands do. `git ls-remote <remote>` asks the server which branches it has and which commit each one points to:

```sh
cd ~/bridge
git ls-remote origin
```

```text
650b18726439980fe44d694f16748106c087d327	HEAD
650b18726439980fe44d694f16748106c087d327	refs/heads/main
```

The server's `main` (written in full as `refs/heads/main`) points to commit `650b187`. That is the same commit as your own `main`, so both copies hold the same history. `HEAD` is the branch the server offers by default.

`git remote show <remote>` prints a longer report:

```sh
git remote show origin
```

```text
* remote origin
  Fetch URL: http://localhost:3000/student/bridge.git
  Push  URL: http://localhost:3000/student/bridge.git
  HEAD branch: main
  Remote branch:
    main new (next fetch will store in remotes/origin)
  Local ref configured for 'git push':
    main pushes to main (up to date)
```

The line `main new (next fetch will store in remotes/origin)` says that your repository has not downloaded anything from this remote yet. The last line says that your `main` and the server's `main` hold the same commit.

## Rename, change and remove a remote

Every change to a remote is one `git remote` command, and each one only edits `.git/config`. None of them changes the server.

`git remote rename <old> <new>` gives a remote a new name:

```sh
git remote rename origin upstream
git remote -v
```

```text
upstream	http://localhost:3000/student/bridge.git (fetch)
upstream	http://localhost:3000/student/bridge.git (push)
```

`git remote remove <name>` deletes a remote. Remove it, then add it again under its usual name so the next pages match:

```sh
git remote remove upstream
git remote add origin http://localhost:3000/student/bridge.git
```

When only the address changes, for example because the server moved, keep the name and change the address with `git remote set-url <name> <new address>`. You use that command when you switch to SSH later in this module.

You now know that a remote is a name for the address of another copy, that `git clone` calls it `origin`, and how to add, list, inspect, rename and remove it. Next, the server needs to know who you are before it accepts your commits.

## Common pitfalls

> [!WARNING]
> - `git remote add origin ...` fails with `error: remote origin already exists.` when the name is taken. Use `git remote set-url origin <address>` to change the address instead.
> - `git remote add` does not check the address. A typo shows up only on the first `git ls-remote`, `git fetch` or `git push`.
> - Removing or renaming a remote changes only your repository. The repository on the server is still there.
