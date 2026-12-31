import os,json,re,sys,datetime,hashlib,random,time,subprocess
from pathlib import Path
from zoneinfo import ZoneInfo
from difflib import SequenceMatcher
import requests
env=os.environ
ledger=Path('ledger/.karmavibe/history.json')
def read():
 return json.loads(ledger.read_text()) if ledger.exists() else []
def write(obj,path):
 Path(path).write_text(json.dumps(obj,indent=2,ensure_ascii=False)+'\n')
def require(ok,msg):
 if not ok:raise ValueError(msg)
def slot():
 if env.get('GITHUB_EVENT_NAME') not in ('workflow_dispatch','schedule'):raise ValueError('Expected a scheduled or manual run')
 run=env['GITHUB_RUN_ID']
 if env.get('GITHUB_EVENT_NAME')!='schedule':return 'manual-'+run
 hour=int(env['CRON'].split()[1])
 dt=datetime.datetime.fromisoformat(env['START'].replace('Z','+00:00')).astimezone(ZoneInfo('America/New_York'))
 if dt.hour<hour:dt-=datetime.timedelta(days=1)
 return f'{dt.date()}-{hour:02d}'
def begin(s=None):
 if s is None:s=slot()
 if any(v['slot']==s for v in read()):
  print('Already reserved or published. Check YouTube Studio before any retry.')
  with open(env['GITHUB_OUTPUT'],'a') as f: print('skip=true',file=f)
  return
 Path('slot').write_text(s)
 print('KarmaVibe slot',s)
def remember(stage):
 h=read();s=Path('slot').read_text()
 if stage=='reserved':
  require(not any(v['slot']==s for v in h),'Already reserved')
  d=json.loads(Path('episode.json').read_text())
  h.append(dict(series='kv-doc',slot=s,run=env['GITHUB_RUN_ID'],theme=d.get('theme'),title=d['title'],plot=d['plot'],last=d['beats'][-1][-1],opening=d['beats'][0][-1],status=stage,
   **{k:d[k] for k in ('drawn','world','telling','kind','country','opening_shape','ending_kind') if k in d}))
 else:
  require(h[-1]['slot']==s and h[-1]['status']=='reserved','Missing reservation')
  h[-1].update(json.loads(Path('receipt.json').read_text()),status=stage)
 ledger.parent.mkdir(exist_ok=True)
 write(h[-1000:],ledger)
 def git(*args):subprocess.run(['git','-C','ledger',*args],check=True)
 git('config','user.name','github-actions[bot]')
 git('config','user.email','41898282+github-actions[bot]@users.noreply.github.com')
 git('add','--','.karmavibe/history.json')
 git('commit','-m',f'KarmaVibe {s} {stage}')
 git('push','origin','HEAD:main')
if __name__=='__main__':begin()
