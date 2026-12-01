# The lab's own checks. check.py runs this file with wants(), git(),
# as_student(), gitea() and the other helpers defined.
def server_branch(name):
    """The commit of a branch of student/orbit on the lab Git server, or None."""
    branch = gitea('/repos/student/orbit/branches/' + name)
    return branch['commit']['id'] if branch else None


if wants('branch-pushed'):
    require_repository()
    local = resolve('refs/heads/checklist')
    assert local, 'The local branch checklist is missing'
    assert server_branch('checklist') == local, 'checklist on the lab Git server differs from the local checklist'

if wants('upstream-set'):
    require_repository()
    remote = git_result('config', 'branch.checklist.remote').stdout.strip()
    merge = git_result('config', 'branch.checklist.merge').stdout.strip()
    assert (remote, merge) == ('origin', 'refs/heads/checklist'), 'checklist does not track origin/checklist'

if wants('main-pushed'):
    require_repository()
    local = resolve('refs/heads/main')
    assert local and server_branch('main') == local, 'main on the lab Git server differs from the local main'
    history = git('log', '--format=%an|%s', 'refs/heads/main').splitlines()
    assert 'Kai Okafor|Add the supplies' in history, "main lost the teammate's commit Add the supplies"
    assert any(line.endswith('|Add the docking step') for line in history), 'main lost the commit Add the docking step'
