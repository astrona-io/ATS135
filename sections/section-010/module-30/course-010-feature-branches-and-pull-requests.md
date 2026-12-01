# Feature Branches And Pull Requests

If everybody commits straight to `main`, a half-finished change from one person can break the work of everybody else. Nobody gets a chance to read a change before it lands. Most teams solve both problems the same way: every change starts on its own branch, and it joins `main` only after somebody has looked at it.

This page creates such a branch, pushes it to the lab Git server and opens a pull request for it.

## Feature branches

A feature branch is an ordinary branch that holds one change, such as one new feature or one fix. You create it from `main`, commit on it, and push it. `main` stays as it was until the change is ready. The branch gets a short name that says what the change does.

Move into the `bridge` repository of your playground and create the branch `radio-check`:

```sh
cd ~/bridge
git switch -c radio-check
```

```text
Switched to a new branch 'radio-check'
```

Open a new file `radio.md` in `nano` and add these lines:

```text
# Radio check

Call the station every 6 hours.
```

Stage the new file and commit it:

```sh
git add radio.md
git commit -m "Add the radio check"
```

```text
[radio-check f678095] Add the radio check
 1 file changed, 3 insertions(+)
 create mode 100644 radio.md
```

Your commit ID is different, because it depends on the time of the commit, and so are the IDs on the rest of this page. The commit exists only in your local repository. Push the branch and set its upstream with `-u`:

```sh
git push -u origin radio-check
```

```text
remote: 
remote: Create a new pull request for 'radio-check':        
remote:   http://localhost:3000/student/bridge/pulls/new/radio-check        
remote: 
To ssh://localhost:2222/student/bridge.git
 * [new branch]      radio-check -> radio-check
branch 'radio-check' set up to track 'origin/radio-check'.
```

The server now has the branch `radio-check`. Its `main` did not change. The `remote:` lines come from the server: it offers to open a pull request for the new branch.

## Pull requests

A pull request is a request, stored on the server, to merge one branch into another. GitHub and Gitea call it a pull request; GitLab calls it a merge request. It is not a Git command. It is a feature of the hosting service. The pull request shows the commits and the changes of the branch, and teammates can comment on them, ask for changes and finally merge it.

![Diagram: a feature branch is pushed to the server, a pull request asks to merge it into main, a teammate reviews it and merges it](images/pull-request.svg)

The drawing shows the usual path of a change: branch, push, pull request, review, merge.

On a hosting service, you open the address from the `remote:` lines in a browser and press a button. The lab server has no browser tab, so you send the same request with `curl` to its API (Application Programming Interface), the address that programs use to talk to the server. The command logs in with `-u`, sends the request as JSON with `-d`, and prints only the HTTP status code. `head` is the branch with the change, `base` is the branch it should go into:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -X POST -H 'Content-Type: application/json' -d '{"head":"radio-check","base":"main","title":"Add the radio check"}' http://localhost:3000/api/v1/repos/student/bridge/pulls
```

```text
201
```

The status `201` means "created": the server saved the pull request as number 1. Without `-u` and the login, the server answers `401`, which means "not logged in". If you send the same request a second time, the server refuses it, because a branch can have only one open pull request into the same base:

```text
{"message":"pull request already exists for these targets [id: 1, issue_id: 1, head_repo_id: 1, base_repo_id: 1, head_branch: radio-check, base_branch: main]","url":"http://localhost:3000/api/swagger"}
```

## See the pull request from Git

The server keeps a read-only reference for every pull request, named `refs/pull/<number>/head`, that points to the last commit of the branch. `git ls-remote` lists references on the server, and a pattern limits the list:

```sh
git ls-remote origin 'refs/pull/*'
```

```text
f678095bb8991b31429910dd43ff8f6bdbb67cba	refs/pull/1/head
```

The pull request points to your commit. When you push more commits to `radio-check`, the pull request shows them too: it follows the branch, not one fixed commit.

## Close a pull request

A pull request you no longer want can be closed without merging. On a hosting service, there is a Close button. On the lab server, send the new state with the method `PATCH`:

```sh
curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -X PATCH -H 'Content-Type: application/json' -d '{"state":"closed"}' http://localhost:3000/api/v1/repos/student/bridge/pulls/1
```

```text
201
```

The branch stays on the server and in your repository. To open the pull request again, send the same command with `{"state":"open"}`. Do that now, so the pull request is open for the next steps.

You now know that a feature branch keeps one change away from `main`, and that a pull request asks the team to review and merge it. You pushed the branch with `-u`, opened a pull request and saw it from Git. Your local repository and the server's `main` did not change.

## Common pitfalls

> [!WARNING]
> - A pull request merges a branch that is on the server. Push the branch first; the server cannot open a pull request for a branch it does not have.
> - Do not reuse a merged feature branch for the next change. Start a new branch from an up-to-date `main`.
> - Keep each pull request to one change. A pull request with many unrelated commits is hard to review.
