#!/usr/bin/env bash
# Runs inside the lab VM from /opt/astrona-lab, as the astrona user.
# Builds the starting state of the lab as student.
set -euo pipefail
lab="ats-135-lab-010-01-01"
if [[ "$(cat /etc/astrona-lab 2>/dev/null)" != "$lab" ]]; then
  printf 'Refusing to run outside the lab VM %s\n' "$lab" >&2
  exit 1
fi
lab_directory="$(cd "$(dirname "$0")/.." && pwd)"
source "$lab_directory/bootstrap/helpers.sh"
workspace=/home/student/relay-135-010-01-01
student_git_identity
install_gitea
clear_student_keys
sudo rm -rf "$workspace"
new_repository "$workspace"
commit_file "$workspace" relay.md "Nova Reyes" nova@starfleet.example 2026-06-01T08:00:00+00:00 "Add the relay plan" <<'FILE'
# Relay station

Orbit: 400 km
FILE
commit_file "$workspace" antennas.md "Kai Okafor" kai@starfleet.example 2026-06-02T09:30:00+00:00 "Add the antenna list" <<'FILE'
# Antennas

- high-gain dish
- backup whip
FILE
# The team's copy of the same history on the lab Git server.
server_repository relay
admin_push "$workspace" relay main
