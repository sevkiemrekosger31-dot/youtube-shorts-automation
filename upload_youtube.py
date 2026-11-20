import json
import os
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

out = Path('output')
video = out / 'short.mp4'
if not video.is_file() or video.stat().st_size == 0:
    raise FileNotFoundError(video)
episode = json.loads((out / 'episode.json').read_text(encoding='utf-8'))
series = episode['series_id']
part = episode['part']
name = episode['series_title']
chapter = episode['episode_title']
# Deterministic title; no hallucinated viewer voting claims.
title = f'{name} | Part {part}: {chapter}'
if len(title) > 94:
    title = f'{name[:55].rstrip()} | Part {part}'
title = title[:94] + ' #Shorts'
choice = episode.get('options')
if choice:
    call_to_action = f"What would you do? A: {choice['A']} Or B: {choice['B']} Comment your choice!"
else:
    call_to_action = 'What do you think happens next? Share your theory in the comments!'
desc = (f"{name} — Series {series:03d}, Part {part}.\n\n"
        f"{episode['summary']}\n\n{call_to_action}\n\n"
        'This is an original AI-assisted fictional mystery series. Story paths are chosen by the story engine, not by counted audience votes. '
        'Subscribe to follow the next episode.\n\n#Shorts #Mystery #InteractiveStory')
metadata = {'title': title[:100], 'description': desc[:4900]}
(out / 'youtube_metadata.json').write_text(json.dumps(metadata, ensure_ascii=False, indent=2), encoding='utf-8')
# An upload ID file is useful in reruns within the same workspace; persistent
# idempotency across failed GitHub commits requires an additional durable ledger.
if (out / 'uploaded_id.txt').exists():
    raise RuntimeError('Existing uploaded_id.txt: refusing to upload twice')
credentials = Credentials(token=None, refresh_token=os.environ['YOUTUBE_REFRESH_TOKEN'],
    token_uri='https://oauth2.googleapis.com/token', client_id=os.environ['YOUTUBE_CLIENT_ID'],
    client_secret=os.environ['YOUTUBE_CLIENT_SECRET'],
    scopes=['https://www.googleapis.com/auth/youtube.upload'])
credentials.refresh(Request())
youtube = build('youtube', 'v3', credentials=credentials)
privacy = os.getenv('YOUTUBE_PRIVACY', 'private').lower()
if privacy not in ('private', 'unlisted', 'public'):
    raise ValueError('Invalid YOUTUBE_PRIVACY')
request = youtube.videos().insert(part='snippet,status', body={
    'snippet': {'title': metadata['title'], 'description': metadata['description'],
        'categoryId': '24', 'defaultLanguage': 'en', 'defaultAudioLanguage': 'en-US',
        'tags': ['mystery', 'interactive story', 'suspense', 'thriller', 'short story']},
    'status': {'privacyStatus': privacy, 'selfDeclaredMadeForKids': False}},
    media_body=MediaFileUpload(str(video), mimetype='video/mp4', resumable=True,
                               chunksize=5 * 1024 * 1024))
result = None
while result is None:
    status, result = request.next_chunk()
    if status:
        print(f'Upload: {status.progress() * 100:.0f}%', flush=True)
(out / 'uploaded_id.txt').write_text(result['id'], encoding='utf-8')
print('UPLOADED:', result['id'], 'visibility:', privacy, 'series:', series, 'part:', part, flush=True)
