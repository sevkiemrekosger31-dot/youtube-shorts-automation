"""Upload one finished film, set its cover, confirm it. A reservation is logged before the first byte leaves."""
import json, os, re, sys, time
from datetime import datetime, timezone
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path[:0] = [str(HERE), str(HERE.parents[1])]
import release


def metadata(meta, text, plan):
    tags, size = [], 0
    for t in meta['tags']:
        size += len(t) + (3 if ' ' in t else 1)
        if size > 480: break
        tags.append(t)
    return dict(snippet=dict(title=meta['title'], description=text, categoryId='27', defaultLanguage='en', defaultAudioLanguage='en-US', tags=tags),
                status=dict(selfDeclaredMadeForKids=False, containsSyntheticMedia=True, **plan))


def confirmed(plan, status):
    if status.get('uploadStatus') in ('failed', 'rejected', 'deleted'): return False
    if 'publishAt' not in plan: return status.get('privacyStatus') == plan['privacyStatus']
    norm = lambda s: datetime.fromisoformat(s.replace('Z', '+00:00'))
    return status.get('privacyStatus') == 'public' or (status.get('privacyStatus') == 'private' and 'publishAt' in status and norm(status['publishAt']) == norm(plan['publishAt']))


def log(film, **fields):
    for attempt in range(4):
        rows, sha = release.read()
        mine = [r for r in rows if r['film'] == film]
        if fields.get('status') == 'reserved':
            if mine: raise RuntimeError('Already in the log. Nothing uploaded.')
            rows.append(dict(film=film, **fields))
        else:
            mine[-1].update(fields)
        try:
            release.write(rows, sha, f"{film} {fields.get('status')}"); return
        except RuntimeError:
            if attempt == 3: raise
            time.sleep(3 + 4 * attempt)


def main():
    if os.environ.get('PUBLISH') != 'true' or os.environ.get('GITHUB_REF') != 'refs/heads/main':
        raise RuntimeError('Upload not authorized for this run')
    film, day = os.environ['FILM'], os.environ['DAY']
    build = Path(os.environ.get('FILM_BUILD_ROOT') or HERE.parents[1] / 'build') / film
    sys.path.insert(0, str(HERE.parent / film))
    from meta import META
    from youtube import oauth
    from googleapiclient.discovery import build as service
    from googleapiclient.http import MediaFileUpload
    movie, cover, text = build / 'film.mp4', build / 'cover.jpg', (build / 'description.txt').read_text()
    y = service('youtube', 'v3', credentials=oauth(), cache_discovery=False)
    plan = release.delivery(day, datetime.now(timezone.utc), os.environ.get('GITHUB_EVENT_NAME') == 'workflow_dispatch')
    body = metadata(META, text, plan)
    log(film, status='reserved', day=day, run=os.environ['GITHUB_RUN_ID'], title=META['title'])
    try:
        req = y.videos().insert(part='snippet,status', body=body, media_body=MediaFileUpload(str(movie), mimetype='video/mp4', resumable=True, chunksize=8 * 1024 * 1024))
        res = None
        while res is None: _, res = req.next_chunk(num_retries=5)
    except Exception as e:
        code = getattr(getattr(e, 'resp', None), 'status', 'unknown'); reason = ''
        try: reason = json.loads(e.content)['error']['errors'][0]['reason']
        except Exception: pass
        raise RuntimeError(f'YouTube did not confirm the upload. HTTP {code} {reason}. Check Studio before retrying.') from None
    vid = res['id']
    if not re.fullmatch('[A-Za-z0-9_-]{6,20}', vid): raise RuntimeError('Invalid video ID')
    ok = confirmed(plan, res.get('status', {})); state = 'unconfirmed' if not ok else 'scheduled' if 'publishAt' in plan else 'uploaded'
    log(film, status=state, video_id=vid, publish_at=plan.get('publishAt'), uploaded=datetime.now(timezone.utc).strftime('%Y-%m-%dT%H:%M:%SZ'))
    print('YouTube', vid, state)
    note = 'cover set'
    for pause in (0, 10, 30):
        time.sleep(pause)
        try:
            y.thumbnails().set(videoId=vid, media_body=MediaFileUpload(str(cover), mimetype='image/jpeg')).execute(num_retries=2); break
        except Exception as e: note = 'cover refused, HTTP ' + str(getattr(getattr(e, 'resp', None), 'status', 'unknown'))
    else: print('::warning::' + note)
    with open(os.environ['GITHUB_STEP_SUMMARY'], 'a') as f: print(f"\n### {META['title']}\nhttps://youtu.be/{vid} · {state} · {plan.get('publishAt', 'now')} · {note}", file=f)


if __name__ == '__main__': main()
