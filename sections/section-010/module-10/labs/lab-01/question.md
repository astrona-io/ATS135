# Connect A Repository To The Lab Server Over SSH

The repository `~/relay-135-010-01-01` holds the relay station notes. The team keeps the same history on the lab Git server as `student/relay` (HTTP `http://localhost:3000`, SSH port `2222`, account `student`, password `student-password`). Your repository has no remote, and you have no SSH key.

1. Create an SSH key pair in `~/.ssh` and add its public key to the account `student` on the lab Git server.
2. Add the remote `origin` with the SSH address of `student/relay`: `ssh://git@localhost:2222/student/relay.git`.
3. Connect to `origin` over SSH, so that `git ls-remote origin` lists the server's `main` without asking you anything.

You are done when `astrona submit --watch` shows every check passing. Do not change the commits of the repository.
