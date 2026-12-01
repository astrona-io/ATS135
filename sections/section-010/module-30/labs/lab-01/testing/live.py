# The lab's own checks. check.py runs this file with wants(), git(),
# as_student(), gitea() and the other helpers defined.
BRANCH_SUBJECTS = ['Set the timer to 90 seconds', 'Add the signal timer']


def server_branch(name):
    """The commit of a branch of student/beacon on the lab Git server, or None."""
    branch = gitea('/repos/student/beacon/branches/' + name)
    return branch['commit']['id'] if branch else None


if wants('main-updated'):
    require_repository()
    local = resolve('refs/heads/main')
    assert local and local == server_branch('main'), 'The local main differs from main on the lab Git server'

if wants('branch-rebased'):
    require_repository()
    tip = resolve('refs/heads/signal-timer')
    assert tip, 'The branch signal-timer is missing'
    base = server_branch('main')
    assert base in commits(tip), "signal-timer does not contain the server's main"
    added = git('log', '--format=%P|%s', base + '..' + tip).splitlines()
    assert all(len(line.split('|')[0].split()) == 1 for line in added), 'signal-timer holds a merge commit'
    assert [line.split('|', 1)[1] for line in added] == BRANCH_SUBJECTS, \
        'signal-timer does not add exactly its two commits on top of main'

if wants('branch-pushed'):
    require_repository()
    local = resolve('refs/heads/signal-timer')
    assert local and server_branch('signal-timer') == local, \
        'signal-timer on the lab Git server differs from the local signal-timer'

if wants('pull-request'):
    pulls = gitea('/repos/student/beacon/pulls?state=open') or []
    assert any(pull['head']['ref'] == 'signal-timer' and pull['base']['ref'] == 'main'
               and pull['title'] == 'Add the signal timer' for pull in pulls), \
        'No open pull request "Add the signal timer" from signal-timer into main'
