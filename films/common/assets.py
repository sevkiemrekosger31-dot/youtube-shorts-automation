"""Keep recordings on one rolling branch, so a paid take is reused and the history stays small."""
import json, os, shutil, subprocess, sys, tempfile
from pathlib import Path

BRANCH = 'film-assets'
ROOT = Path(__file__).resolve().parents[2]
BUILD = Path(os.environ.get('FILM_BUILD_ROOT') or ROOT / 'build')


def git(*a, cwd=ROOT, **k): return subprocess.run(['git', *a], cwd=cwd, check=True, capture_output=True, text=True, **k).stdout.strip()


def pull(slug):
    """Copy the saved recording of one film into its build folder."""
    try:
        git('fetch', '--depth=1', 'origin', f'+refs/heads/{BRANCH}:refs/remotes/origin/{BRANCH}')
        names = git('ls-tree', '-r', '--name-only', f'origin/{BRANCH}', f'{slug}/').splitlines()
    except subprocess.CalledProcessError:
        print('No saved recordings yet'); return 0
    dest = BUILD / slug / 'voice'; dest.mkdir(parents=True, exist_ok=True)
    for n in names:
        data = subprocess.run(['git', 'show', f'origin/{BRANCH}:{n}'], cwd=ROOT, check=True, capture_output=True).stdout
        (dest / Path(n).name).write_bytes(data)
    print(slug, len(names), 'saved files'); return len(names)


def push(slug, keep):
    """Replace the branch with a single commit that holds only the films still to come."""
    with tempfile.TemporaryDirectory() as tmp:
        tmp = Path(tmp); url = git('remote', 'get-url', 'origin'); auth = []
        if os.environ.get('GH_TOKEN'):
            url = f"https://x-access-token:{os.environ['GH_TOKEN']}@github.com/{os.environ['GITHUB_REPOSITORY']}.git"
        subprocess.run(['git', 'init', '-q', '-b', BRANCH, str(tmp)], check=True)
        for other in keep:
            if other != slug and pull(other): shutil.copytree(BUILD / other / 'voice', tmp / other)
        shutil.copytree(BUILD / slug / 'voice', tmp / slug)
        (tmp / 'README.md').write_text('Narration takes for upcoming KarmaVibe films. Rebuilt automatically.\n')
        for a in (['config', 'user.name', 'github-actions[bot]'], ['config', 'user.email', '41898282+github-actions[bot]@users.noreply.github.com'], ['add', '-A'], ['commit', '-qm', 'Narration for upcoming films']):
            git(*a, cwd=tmp)
        r = subprocess.run(['git', 'push', '-q', '--force', url, f'HEAD:refs/heads/{BRANCH}'], cwd=tmp, capture_output=True)
        if r.returncode: raise RuntimeError('Could not save the recording')
    print('Saved recording', slug)


def upcoming():
    order = json.loads((ROOT / 'films/queue.json').read_text())
    try:
        git('fetch', '--depth=1', 'origin', '+refs/heads/film-log:refs/remotes/origin/film-log')
        rows = json.loads(git('show', 'origin/film-log:films.json'))
    except subprocess.CalledProcessError:
        rows = []
    done = {r['film'] for r in rows}
    return [f for f in order if f not in done]


def free(today=None):
    """Waiting films whose structure has rested for 30 days on the day they could go out."""
    sys.path[:0] = [str(ROOT), str(ROOT / 'films/common')]
    import release, spacing
    left = upcoming()
    try:
        rows = json.loads(git('show', 'origin/film-log:films.json'))
    except subprocess.CalledProcessError:
        rows = []
    day = max(filter(None, [release.due(rows), today or release.datetime.now(release.TZ).date()]))
    last = spacing.seen(json.loads((ROOT / '.karmavibe/history.json').read_text()), rows)
    out = []
    for f in list(left):                                  # one every three days: later films have more time to rest
        ready, n = spacing.order(left, str, last, day)
        if not n: break
        out.append(f'{ready[0]} ({day})'); left.remove(ready[0]); day += release.timedelta(days=release.EVERY)
    return out


if __name__ == '__main__':
    if sys.argv[1] == 'pull': pull(sys.argv[2])
    elif sys.argv[1] == 'push': push(sys.argv[2], upcoming())
    elif sys.argv[1] == 'upcoming': print(' '.join(upcoming()))
    elif sys.argv[1] == 'free': n = free(); print(len(n), 'films can go out on time without a gap:', ', '.join(n) or 'none')
