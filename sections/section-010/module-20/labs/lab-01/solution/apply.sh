#!/usr/bin/env bash
# The reference solution. Runs inside the lab VM from /opt/astrona-lab, as
# the astrona user; every command the learner types runs as student.
set -euo pipefail
lab="ats-135-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/orbit-135-010-02-01
student_git "$workspace" push -u origin checklist
student_git "$workspace" switch main
# The first push is rejected (fetch first); pull the teammate's commit in.
student_git "$workspace" push origin main || true
student_git "$workspace" pull --no-rebase --no-edit
student_git "$workspace" push origin main
