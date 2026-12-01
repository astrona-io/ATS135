# Starting Environment

The lab VM runs Ubuntu 24.04 with Git 2.43.0 and the lab Git server (Gitea). The server has the account `student` with the password `student-password` and the repository `student/beacon`. The `student` user has a global Git identity and an SSH key that the server knows.

The repository `~/beacon-135-010-03-01` is a clone of `student/beacon` over SSH. You are on the feature branch `signal-timer` with two commits, "Add the signal timer" and "Set the timer to 90 seconds", which the server does not have. After the clone, a teammate pushed the commit "Add the antenna angle" to `main` on the server. Bring `main` up to date, rebase the branch onto it, push it and open a pull request.
