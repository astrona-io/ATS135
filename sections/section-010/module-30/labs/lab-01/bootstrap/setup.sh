#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Builds the starting state of the lab as student.
set -euo pipefail
lab="ats-135-lab-010-03-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/beacon-135-010-03-01
student_git_identity
install_gitea
student_ssh_key
seed=/tmp/beacon-seed
sudo rm -rf "$workspace" "$seed"
new_repository "$seed"
commit_file "$seed" beacon.md "Nova Reyes" nova@starfleet.example 2026-08-01T08:00:00+00:00 "Add the beacon plan" <<'FILE'
# Beacon

Colour: red
FILE
commit_file "$seed" power.md "Kai Okafor" kai@starfleet.example 2026-08-02T09:30:00+00:00 "Add the power budget" <<'FILE'
# Power

Battery: 40 Wh
FILE
server_repository beacon
admin_push "$seed" beacon main
as_student git clone --quiet ssh://git@localhost:2222/student/beacon.git "$workspace"
# The feature branch, made from main as it was at clone time.
student_git "$workspace" switch --quiet -c signal-timer
commit_file "$workspace" timer.md "Lab Student" student@lab.example 2026-08-03T10:00:00+00:00 "Add the signal timer" <<'FILE'
# Signal timer

Send the signal every 60 seconds.
FILE
student_file "$workspace/timer.md" <<'FILE'
# Signal timer

Send the signal every 90 seconds.
FILE
student_git "$workspace" add timer.md
fixed_commit "$workspace" "Lab Student" student@lab.example 2026-08-03T11:00:00+00:00 "Set the timer to 90 seconds"
# A teammate's change reached main on the server since then.
commit_file "$seed" antenna.md "Kai Okafor" kai@starfleet.example 2026-08-03T12:00:00+00:00 "Add the antenna angle" <<'FILE'
# Antenna

Angle: 35 degrees
FILE
admin_push "$seed" beacon main
sudo rm -rf "$seed"
