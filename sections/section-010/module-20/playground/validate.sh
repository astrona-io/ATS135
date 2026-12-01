#!/usr/bin/env bash
# Checks that the example repository and the lab Git server are in place.
# Grades nothing.
set -euo pipefail
test -d /home/student/bridge/.git
curl -fsS http://127.0.0.1:3000/api/healthz >/dev/null
