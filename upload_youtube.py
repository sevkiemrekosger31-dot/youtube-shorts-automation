import os, json, re
from pathlib import Path
from openai import OpenAI
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload

out=Path('output')
video=out/'short.mp4'
if not video.is_file(): raise FileNotFoundError(video)
story=(out/'script.txt').read_text(encoding='utf-8')
episode=json.loads((out/'episode.json').read_text(encoding='utf-8'))
part=episode['part']; series=episode['series_id']
client=OpenAI(api_key=os.environ['OPENAI_API_KEY'])
fallback={'title':f'The Secret Nobody Was Supposed to Find | Part {part} #Shorts',
          'description':f'An original American mystery, Part {part}. What would you choose: A or B? Comment your choice! Subscribe for more.\n\n#Shorts #Mystery #InteractiveStory'}
try:
    response=client.responses.create(model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),
        instructions=('Return ONLY JSON with keys title and description. Write in natural American English. '
            'Make a specific, honest, suspenseful YouTube Shorts title based on the script, without spoilers. '
            'Title max 65 characters BEFORE part suffix. Do not add part number to the title yourself. '
            'Description: 2 intriguing sentences, ask viewers to comment A or B, invite subscription, '
            'add #Shorts #Mystery #InteractiveStory. Do not claim votes have been counted.'),input=story)
    raw=re.sub(r'\s*```$','',re.sub(r'^```(?:json)?\s*','',response.output_text.strip()))
    data=json.loads(raw)
    title=str(data['title']).strip(); desc=str(data['description']).strip()
    if not title or not desc: raise ValueError('Empty metadata')
    title=re.sub(r'\s*[|\-:]?\s*Part\s*[12]\b','',title,flags=re.I)
    title=f'{title[:65].rstrip()} | Part {part} #Shorts'
    metadata={'title':title[:100],'description':desc[:4900]}
except Exception as exc:
    print(f'Metadata fallback: {exc}',flush=True)
    metadata=fallback
(out/'youtube_metadata.json').write_text(json.dumps(metadata,ensure_ascii=False,indent=2),encoding='utf-8')
credentials=Credentials(token=None,refresh_token=os.environ['YOUTUBE_REFRESH_TOKEN'],
    token_uri='https://oauth2.googleapis.com/token',client_id=os.environ['YOUTUBE_CLIENT_ID'],
    client_secret=os.environ['YOUTUBE_CLIENT_SECRET'],
    scopes=['https://www.googleapis.com/auth/youtube.upload'])
credentials.refresh(Request())
youtube=build('youtube','v3',credentials=credentials)
privacy=os.getenv('YOUTUBE_PRIVACY','private').lower()
if privacy not in ('private','unlisted','public'): raise ValueError('Invalid YOUTUBE_PRIVACY')
request=youtube.videos().insert(part='snippet,status',body={
    'snippet':{'title':metadata['title'],'description':metadata['description'],'categoryId':'24',
        'defaultLanguage':'en','defaultAudioLanguage':'en-US',
        'tags':['mystery','interactive story','suspense','thriller','short story','YouTube Shorts']},
    'status':{'privacyStatus':privacy,'selfDeclaredMadeForKids':False}},
    media_body=MediaFileUpload(str(video),mimetype='video/mp4',resumable=True,chunksize=5*1024*1024))
result=None
while result is None:
    status,result=request.next_chunk()
    if status: print(f'Upload: {status.progress()*100:.0f}%',flush=True)
print('UPLOADED:',result['id'],'visibility:',privacy,'series:',series,'part:',part,flush=True)
(out/'uploaded_id.txt').write_text(result['id'],encoding='utf-8')
