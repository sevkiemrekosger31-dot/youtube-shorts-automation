import sys, os, json, re
from pathlib import Path
from google.auth.transport.requests import Request
from google.oauth2.credentials import Credentials
from googleapiclient.discovery import build
from googleapiclient.http import MediaFileUpload
def oauth():
 names=['YOUTUBE_CLIENT_ID','YOUTUBE_CLIENT_SECRET','YOUTUBE_REFRESH_TOKEN']
 for k in names:
  if not os.getenv(k,'').strip():raise RuntimeError('Missing '+k)
 a,b,c=[os.environ[k].strip() for k in names]
 cred=Credentials(token=None,client_id=a,client_secret=b,refresh_token=c,token_uri='https://oauth2.googleapis.com/token',scopes=['https://www.googleapis.com/auth/youtube.upload'])
 try:cred.refresh(Request())
 except Exception:raise RuntimeError('YouTube OAuth refresh failed. Check the KarmaVibe OAuth credentials.') from None
 return cred
def description(d):
 from sequence import episode_intro
 film=d.get('film') or ''
 # Only a YouTube link of our own long films, never free text from a draft.
 film=['','Full film: '+film] if re.fullmatch(r'https://youtu\.be/[A-Za-z0-9_-]{11}',film) else []
 parts=[d['plot'] if d.get('drawn') else episode_intro(d)]+film+['','Sources:']+d['sources']+d.get('credits',[])+['Original educational short by KarmaVibe. AI-generated narration. Includes illustrative reconstructions.','#KarmaVibe #Engineering #Shorts']
 text='\n'.join(parts)
 if len(text.encode('utf-8'))>5000:raise ValueError('Description exceeds upload limit')
 return text
def prepare(d,privacy):
 assert privacy in ['public','private','unlisted']
 return dict(snippet=dict(title=d['title'].strip()+' #Shorts',description=description(d),categoryId='27',defaultLanguage='en',defaultAudioLanguage='en-US',tags=d['tags']+['KarmaVibe']),status=dict(privacyStatus=privacy,selfDeclaredMadeForKids=False,containsSyntheticMedia=True))
def main():
 if sys.argv[1]=='preview':
  d=json.loads(Path('episode.json').read_text())
  Path('description.txt').write_text(description(d),encoding='utf-8')
  return
 creds=oauth()
 if sys.argv[1]=='check':
  from pulse import snapshot
  from plan import read
  snapshot(build('youtube','v3',credentials=creds,cache_discovery=False),read())
  print('YouTube OAuth refresh succeeded. No upload in this step.');return
 if sys.argv[1]!='publish' or os.environ.get('PUBLISH')!='true' or os.environ.get('GITHUB_REF')!='refs/heads/main':raise RuntimeError('Upload not authorized for this run')
 d=json.loads(Path('episode.json').read_text())
 from sequence import check_release
 if not d.get('drawn'):check_release(d)
 meta=prepare(d,os.environ['YOUTUBE_PRIVACY'].strip().lower())
 expected=meta['snippet']['description']
 if Path('description.txt').read_text(encoding='utf-8')!=expected:raise RuntimeError('Description changed after preview')
 y=build('youtube','v3',credentials=creds,cache_discovery=False)
 import plan
 from release_clock import delivery,verified
 if os.environ.get('PLANNED_RELEASE') and Path('slot').read_text().strip()!=os.environ['PLANNED_RELEASE']:
  raise RuntimeError('Incorrect upload slot')
 intent=delivery(meta['status']['privacyStatus'])
 meta['status'].update(intent)
 plan.remember('reserved')
 try:
  req=y.videos().insert(part='snippet,status',body=meta,media_body=MediaFileUpload('short.mp4',mimetype='video/mp4',resumable=True,chunksize=5*1024*1024))
  response=None
  while response is None:_,response=req.next_chunk(num_retries=3)
 except Exception as error:
  code=getattr(getattr(error,'resp',None),'status','unknown')
  raise RuntimeError('YouTube upload did not confirm. HTTP '+str(code)+'. Check Studio before retrying this slot.') from None
 vid=response['id']
 if not re.fullmatch('[A-Za-z0-9_-]{6,20}',vid):raise RuntimeError('Invalid video ID')
 actual=response.get('status',{}).get('privacyStatus','unknown')
 saved=(response.get('snippet') or {}).get('description','')
 confirmed=' '.join((saved or '').split())==' '.join(expected.split())
 status=response.get('status',{})
 ok=verified(intent,status)
 when=status.get('publishAt')
 plan.write(dict(video_id=vid,privacy=actual,publish_at=when,confirmed=ok,description_confirmed=confirmed),'receipt.json')
 print('YouTube:',vid,'visibility:',actual)
 plan.remember(('scheduled' if when and actual=='private' else 'uploaded') if ok else 'unconfirmed')
 if not confirmed:print('::warning::YouTube did not confirm the expected description. Check Studio. Do not re-upload.')
 else:print('YouTube description confirmed.')
 with open(os.environ['GITHUB_STEP_SUMMARY'],'a') as f:print('Uploaded https://youtu.be/'+vid+' ('+actual+' '+(when or '')+')',file=f)
 if not ok:raise RuntimeError('Video exists, visibility differs. Review YouTube Studio, do not re-upload.')
 if os.environ['YOUTUBE_PRIVACY'].strip().lower() == 'public':
  from short_cover import attach
  attach(y, 'k', vid, 'short.mp4', d['title'], upload_credentials=creds)
if __name__=='__main__':main()
