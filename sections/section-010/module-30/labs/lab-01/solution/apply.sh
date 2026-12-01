#!/usr/bin/env bash
# The reference solution. Runs inside the lab VM from /opt/astrona-lab, as
# the astrona user; every command the learner types runs as student.
set -euo pipefail
lab="ats-135-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/beacon-135-010-03-01
student_git "$workspace" switch main
student_git "$workspace" pull
student_git "$workspace" switch signal-timer
student_git "$workspace" rebase main
student_git "$workspace" push -u origin signal-timer
as_student curl -s -o /dev/null -w '%{http_code}\n' -u student:student-password -X POST \
  -H 'Content-Type: application/json' \
  -d '{"head":"signal-timer","base":"main","title":"Add the signal timer"}' \
  http://localhost:3000/api/v1/repos/student/beacon/pulls
