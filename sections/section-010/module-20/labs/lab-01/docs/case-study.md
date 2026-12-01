# Starting Environment

The lab VM runs Ubuntu 24.04 with Git 2.43.0 and the lab Git server (Gitea). The server has the account `student` with the password `student-password` and the repository `student/orbit`. The `student` user has a global Git identity and an SSH key that the server knows.

The repository `~/orbit-135-010-02-01` is a clone of `student/orbit` over SSH. It has a local branch `checklist` with the commit "Add the pre-flight checklist", which the server does not have, and a new commit "Add the docking step" on `main`. After the clone, a teammate pushed the commit "Add the supplies" to `main` on the server. Push the branch with an upstream, and bring both `main` commits together on the server without force.
