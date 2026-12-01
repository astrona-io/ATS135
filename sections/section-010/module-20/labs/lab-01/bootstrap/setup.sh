#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Builds the starting state of the lab as student.
set -euo pipefail
lab="ats-135-lab-010-02-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/orbit-135-010-02-01
student_git_identity
install_gitea
student_ssh_key
seed=/tmp/orbit-seed
sudo rm -rf "$workspace" "$seed"
# The shared history, pushed to the lab Git server as the team's repository.
new_repository "$seed"
commit_file "$seed" orbit.md "Nova Reyes" nova@starfleet.example 2026-07-01T08:00:00+00:00 "Add the orbit plan" <<'FILE'
# Orbit plan

Altitude: 420 km
FILE
commit_file "$seed" crew.md "Kai Okafor" kai@starfleet.example 2026-07-02T09:30:00+00:00 "Add the crew list" <<'FILE'
# Crew

- Nova Reyes, commander
- Kai Okafor, engineer
FILE
server_repository orbit
admin_push "$seed" orbit main
as_student git clone --quiet ssh://git@localhost:2222/student/orbit.git "$workspace"
# Local work: a new branch that is not on the server yet ...
student_git "$workspace" switch --quiet -c checklist
commit_file "$workspace" checklist.md "Lab Student" student@lab.example 2026-07-03T10:00:00+00:00 "Add the pre-flight checklist" <<'FILE'
# Pre-flight checklist

- fuel checked
- hatches sealed
FILE
# ... and one unpushed commit on main.
student_git "$workspace" switch --quiet main
commit_file "$workspace" docking.md "Lab Student" student@lab.example 2026-07-03T11:00:00+00:00 "Add the docking step" <<'FILE'
# Docking

Approach at 0.1 m/s.
FILE
# Meanwhile a teammate pushed another commit to main on the server.
commit_file "$seed" supplies.md "Kai Okafor" kai@starfleet.example 2026-07-03T12:00:00+00:00 "Add the supplies" <<'FILE'
# Supplies

- water for 30 days
FILE
admin_push "$seed" orbit main
sudo rm -rf "$seed"
