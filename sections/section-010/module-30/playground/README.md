# Feature Branches And Pull Requests Playground

Author README for the ungraded playground. The guide is in `docs/overview.md`.

The playground runs one QEMU VM from the `24.04-cks` image of
[qcow2-base-image](https://github.com/astrona-io/qcow2-base-image), which
ships git 2.43.0. The image reference is set once, in `config.yaml`.
`bootstrap/setup.sh` runs inside the VM as the `astrona` user. It sets
student's Git identity, installs the lab Git server (Gitea 28.4.0, pinned and
checked against its SHA-256, HTTP on 127.0.0.1:3000 and SSH on
127.0.0.1:2222), and creates `/home/student/bridge` with three commits at
fixed dates (`ae05030`, `4c793af`, `650b187`), pushed to the server
repository `student/bridge`. student's SSH key is on the server, `bridge` has
the remote `origin` over SSH, and `main` tracks `origin/main`. The pages make
a second clone, `~/kai-bridge`, to play a teammate. The helper functions of
`scripts/ci/lab-files/vm-helpers.sh` are inlined, because astrona copies only
this file into the VM.

The learner logs in as `student` with
`astrona ssh astro-ats-135-playground-010-03`. `validate.sh` only checks that
the example repository and the server answer; the playground grades nothing.

Not run end to end on a VM yet: the outputs on the pages were captured with
git 2.43.0 and Gitea 28.4.0 in an Ubuntu 24.04 container built the same way.
