#!/usr/bin/env python3
"""Grade a Git lab: bounded command checks and live.py.

Run with no argument to grade the whole lab, or with an outcome id to grade
one outcome. Each `behavior` entry in requirements.json and each
`if wants(...)` block in live.py belongs to one outcome; an entry without an
outcome is a guard and runs for every outcome. config.yaml lists one
validation script per outcome (validation/validate-<id>.sh), each with its
points. The file prints one `PASS:` or `FAIL:` line.

The lab runs in its own QEMU virtual machine. astrona runs this file inside
the VM as the VM administrator user, and the learner works as the `student`
user. Every run first checks that this VM is the lab's own: vm/install.sh
writes the lab name to /etc/astrona-lab, and it must equal "lab" in
requirements.json. Git commands then run as `student` with `sudo -u student
-H`, so they read the learner's own global Git configuration, in the lab
workspace (requirements.json "workspace", a folder in /home/student).
"""
import json
from pathlib import Path
import subprocess
import sys

DIRECTORY = Path(__file__).resolve().parent
REQUIREMENTS = json.loads((DIRECTORY / 'requirements.json').read_text())
LAB = REQUIREMENTS['lab']
WORKSPACE = REQUIREMENTS['workspace']
STUDENT = 'student'
MARKER = Path('/etc/astrona-lab')
GITEA = 'http://127.0.0.1:3000/api/v1'
SELECTED = sys.argv[1] if len(sys.argv) > 1 else None
MATCHED = set()


def wants(outcome):
    """True when this outcome is being graded (or the whole lab is)."""
    if SELECTED is None or SELECTED == outcome:
        MATCHED.add(outcome)
        return True
    return False


def selected(check):
    outcome = check.get('outcome')
    return outcome is None or wants(outcome)


def command(args, *, success=True, cwd=None):
    result = subprocess.run(args, capture_output=True, text=True, timeout=20, cwd=cwd)
    if success:
        assert result.returncode == 0, 'Required command failed: ' + ' '.join(args[:4])
    return result


def as_student(*args, success=True):
    """Run a command as the student user, with student's HOME and Git settings."""
    return command(['sudo', '-u', STUDENT, '-H', *args], success=success)


def git_result(*args, repo=WORKSPACE):
    """Run git as student in a repository and return the whole result."""
    return as_student('git', '-C', repo, *args, success=False)


def git(*args, repo=WORKSPACE):
    """Run git as student in a repository; fail the check when git fails."""
    result = git_result(*args, repo=repo)
    assert result.returncode == 0, 'git ' + ' '.join(args[:3]) + ' failed in ' + repo
    return result.stdout.strip()


def is_repository(repo=WORKSPACE):
    return git_result('rev-parse', '--git-dir', repo=repo).returncode == 0


def require_repository(repo=WORKSPACE):
    assert is_repository(repo), 'No Git repository in ' + repo


def exists(path):
    return command(['sudo', 'test', '-e', str(path)], success=False).returncode == 0


def read(path):
    """The text of a file in the VM; fails the check when it is missing."""
    result = command(['sudo', 'cat', str(path)], success=False)
    assert result.returncode == 0, 'Missing file ' + str(path)
    return result.stdout


def commits(rev='HEAD', repo=WORKSPACE):
    """Commit hashes reachable from rev, newest first; empty when rev is unknown."""
    result = git_result('rev-list', rev, '--', repo=repo)
    return result.stdout.split() if result.returncode == 0 else []


def resolve(rev, repo=WORKSPACE):
    """The commit hash of rev, or None when rev does not name a commit."""
    result = git_result('rev-parse', '--verify', '--quiet', rev + '^{commit}', repo=repo)
    return result.stdout.strip() if result.returncode == 0 else None


def changed_files(rev, repo=WORKSPACE):
    """The paths that one commit changed compared with its first parent."""
    return git('diff-tree', '--no-commit-id', '--name-only', '-r', '--root', rev, repo=repo).split()


def status_lines(repo=WORKSPACE):
    """`git status --porcelain` lines: two status letters, a space, the path."""
    return git_result('status', '--porcelain', repo=repo).stdout.splitlines()


def gitea(path):
    """GET one path of the lab Git server's API as JSON, or None when it answers 404."""
    result = command(['curl', '-sS', '-o', '-', '-w', '\n%{http_code}', GITEA + path], success=False)
    assert result.returncode == 0, 'The lab Git server does not answer'
    body, _, code = result.stdout.rpartition('\n')
    if code == '404':
        return None
    assert code == '200', 'The lab Git server answered HTTP ' + code
    return json.loads(body)


def behavior_check(check):
    result = command(check['args'], success=not check.get('denied', False))
    output = result.stdout.strip()
    if 'equals' in check:
        assert output == check['equals'], 'Command returned an unexpected value'
    for marker in check.get('contains', []):
        assert marker in output, 'Command did not return the expected result'
    return result


def main():
    if not MARKER.is_file() or MARKER.read_text().strip() != LAB:
        sys.exit('Refusing to run outside the lab VM ' + LAB)
    for check in REQUIREMENTS.get('behavior', []):
        if selected(check):
            behavior_check(check)
    extra = DIRECTORY / 'live.py'
    if extra.exists():
        exec(compile(extra.read_text(), str(extra), 'exec'), globals())
    assert SELECTED is None or SELECTED in MATCHED, 'Unknown outcome: ' + SELECTED
    print('PASS: ' + (SELECTED or 'every outcome'))


if __name__ == '__main__':
    try:
        main()
    except (AssertionError, KeyError, ValueError, OSError, subprocess.SubprocessError) as error:
        print('FAIL: ' + str(error))
        sys.exit(1)
