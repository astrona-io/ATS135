# The lab's own checks. check.py runs this file with wants(), git(),
# as_student(), gitea() and the other helpers defined.
SERVER_URLS = {
    prefix + host + ':2222/student/relay' + suffix
    for prefix in ('ssh://git@',)
    for host in ('localhost', '127.0.0.1')
    for suffix in ('', '.git')
}


def own_public_keys():
    """The key part of every ~/.ssh/*.pub file of student."""
    listing = as_student('sh', '-c', 'cat ~/.ssh/*.pub 2>/dev/null', success=False).stdout
    return {line.split()[1] for line in listing.splitlines() if len(line.split()) >= 2}


def origin_url():
    result = git_result('remote', 'get-url', 'origin')
    assert result.returncode == 0, 'The repository has no remote named origin'
    return result.stdout.strip()


if wants('ssh-key'):
    own = own_public_keys()
    assert own, 'No SSH public key in /home/student/.ssh'
    # The server publishes every account's public keys at /<user>.keys.
    listing = command(['curl', '-fsS', 'http://127.0.0.1:3000/student.keys'], success=False)
    assert listing.returncode == 0, 'The lab Git server does not answer'
    server = {line.split()[1] for line in listing.stdout.splitlines()
              if line.startswith('ssh-') and len(line.split()) >= 2}
    assert own & server, 'None of your SSH public keys is on your account on the lab Git server'

if wants('origin-remote'):
    require_repository()
    assert origin_url() in SERVER_URLS, 'origin does not point to student/relay over SSH on port 2222'

if wants('ssh-connection'):
    require_repository()
    assert origin_url().startswith('ssh://'), 'origin does not use SSH'
    result = as_student('env', 'GIT_SSH_COMMAND=ssh -o BatchMode=yes -o ConnectTimeout=10',
                        'git', '-C', WORKSPACE, 'ls-remote', 'origin', 'refs/heads/main', success=False)
    assert result.returncode == 0, 'git ls-remote origin cannot connect over SSH without a prompt'
    remote_main = result.stdout.split()[0] if result.stdout.split() else ''
    assert remote_main == git('rev-parse', 'main'), 'origin lists another main than the local repository'
