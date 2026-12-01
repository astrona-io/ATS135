# Starting Environment

The lab VM runs Ubuntu 24.04 with Git 2.43.0 and the lab Git server (Gitea). The server has the account `student` with the password `student-password` and the repository `student/relay` with two commits. The `student` user has a global Git identity but no SSH key pair, and the server has no SSH key for the account.

The repository `~/relay-135-010-01-01` holds the same two commits as `student/relay`, on the branch `main`, and has no remote. Create an SSH key pair, give its public key to the server, and connect the repository to `student/relay` over SSH.
