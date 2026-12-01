# Push A Branch And Fix A Rejected Push

The repository `~/orbit-135-010-02-01` is a clone of `student/orbit` on the lab Git server (SSH `ssh://git@localhost:2222/student/orbit.git`). You have a local branch `checklist` with one commit that is not on the server yet, and one new commit on `main`. A teammate pushed to `main` on the server after you cloned.

1. Push the branch `checklist` to `origin`.
2. Make `origin/checklist` the upstream of your local `checklist`.
3. Push your `main` to `origin`, so that the server's `main` holds both your commit "Add the docking step" and the teammate's commit "Add the supplies".

You are done when `astrona submit --watch` shows every check passing. Do not force a push, and do not change or remove existing commits.
