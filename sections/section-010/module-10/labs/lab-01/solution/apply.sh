#!/usr/bin/env bash
# The reference solution. Runs inside the lab VM from /opt/astrona-lab, as
# the astrona user; every command the learner types runs as student.
set -euo pipefail
lab="ats-135-lab-010-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/relay-135-010-01-01
as_student mkdir -p /home/student/.ssh
as_student ssh-keygen -q -t ed25519 -N '' -C student@lab.example -f /home/student/.ssh/id_ed25519
as_student sh -c 'curl -s -o /dev/null -w "%{http_code}\n" -u student:student-password -X POST -H "Content-Type: application/json" -d "{\"title\":\"lab\",\"key\":\"$(cat ~/.ssh/id_ed25519.pub)\"}" http://localhost:3000/api/v1/user/keys'
# The learner answers "yes" to the host key question; the script accepts
# the new host key without asking.
as_student ssh -T -o StrictHostKeyChecking=accept-new -p 2222 git@localhost || true
student_git "$workspace" remote add origin ssh://git@localhost:2222/student/relay.git
student_git "$workspace" ls-remote origin
