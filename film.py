import json,os,sys,subprocess,re,math,requests
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
from difflib import SequenceMatcher
from plan import read,write
env=os.environ
pilot=dict(theme='Tower Bridge',title="How London Built a Bridge That Splits in Two",plot="How Victorian engineers kept the Thames open to tall ships while building Tower Bridge in London, from 1886 to 1894.",sources=['https://www.towerbridge.org.uk/stories/how-was-tower-bridge-built','https://www.towerbridge.org.uk/stories/how-did-the-engine-rooms-work'],tags=['Tower Bridge','London','engineering','bridge construction'],scenes=[
['TOWER BRIDGE','How do you build a bridge across London’s busiest stretch of river, and still let tall ships through?'],
['THE DESIGN','Architect Horace Jones and engineer John Wolfe Barry had a daring answer.'],
['TWO HALVES','Split the road right down the middle.'],
['1886','Work began in eighteen eighty-six. Divers dug into the riverbed for the foundations.'],
['STEEL SKELETON','Those medieval-looking towers hide a secret. Underneath the stone, there’s a steel skeleton.'],
['11,000+ TONS','The towers and high walkways alone took over eleven thousand tons of steel.'],
['STEAM POWER','Steam engines pumped water under pressure. That stored energy powered the machinery that tilted the roadway up.'],
['1894','When Tower Bridge opened in eighteen ninety-four, London finally had a road that could step aside for ships.']])
def plan():
 from research import episode, standby
 from locks import panama
 if sys.argv[1]=="brooklyn-preview":
  from brooklyn import episode as special
  d=special()
  # Local preview only. No scheduled workflow uses this episode.
 else:
  history=read()
  if '--standby' in sys.argv[2:]:d=standby(history)
  elif not any(v.get('theme')=='Panama Canal' for v in history):d=panama()
  else:d=episode(history)
 d['beats']=d['scenes']
 write(d,'episode.json')
 print(d['title'])
def voice(d):
 style="""Natural conversational American English. Tell one curious friend a true story in one flowing take. Warm, grounded mid-low register with natural breaths and contractions. No host introduction. Vary the tempo around 155 words a minute. Short, connected physical verbs. Take a small beat to think when a problem comes up. Ask each question genuinely, then answer with a little lift of discovery. No sales pitch, no exaggerated suspense. Read only the supplied text once."""
 if d.get('format')=='Build':
  style+=" Take the listener through the build in connected thoughts, as though explaining it to a friend in the room. As the last piece goes into place, let the pitch rise with genuine surprise. Say Congratulations and the achievement in one breath with a smile. On the final line lean in quietly and land on the detail that answers the opening question. Avoid a formal newsreader cadence."
 if d.get('section')=='gateway':
  style+=" Start with genuine surprise at the fire hoses. Lower your voice on Nothing’s burning. Give the viewer a moment to see the gap. Bring us closer on Watch the cranes. A little tension on the sun. Leave space around Slowly. Land the final word air softly."
 if d.get('section')=='east_river':
  style="""Act this as a lively, intimate, conversational American storyteller in the room with a friend. Speak in connected thoughts. Aim for a brisk, fluid 165 words per minute. Start with a genuinely puzzled rising question, then rush us under the river. Laugh a little in disbelief at 'no floor'. Lower your voice when the men get sick. Leave a beat after 'Would you keep digging?' Stop is a definite, quiet decision. Build excitement through the next two sentences. On 'Congratulations, you just built the Brooklyn Bridge!' let the pitch really soar with a big smile of delighted surprise, all in one breath. Then turn quietly conspiratorial, leaning in, and land on 'sand'. Never sound like you're reading lines or presenting the news. Only speak the exact supplied words."""
 if d.get('section') in ('locks','sequence','empire','obelisk','steam','taj'):
  style='''Tell this in one flowing take, like an excited engineer showing a working model to a friend up close. Contemporary American English, warm resonant voice, quick, clear, playful. About 175 words per minute. Hook us on the first syllable. Carry the ends of sentences into the next thought. Let little words fly by, lean on a few surprising physical details. Drop low and quick when something could go wrong. Hold a tiny breath at the puzzle. Brighten with a grin when it clicks. A spontaneous, delighted Congratulations, then lean in gently for the very last discovery. Avoid announcing, shouting, dramatic pauses and a repeated cadence. Speak only the exact text.'''
  if d['section']=='locks':
   style+=' Sound almost amused by the stairs. Real urgency on straight at you. Be curious about the V. A playful, quick reveal on Right through the wall. Stress a HUNDRED, then soften on Watch the red stripe. Say eighteen foot wide naturally.'
 text=' '.join(b[1] for b in d['scenes'])
 k=env.get('OPENAI_API_KEY','').strip()
 fish=env.get('FISH_API_KEY','').strip()
 vid=env.get('FISH_VOICE_ID','').strip()
 for name in ['OpenAI','Fish']:
  try:
   if name=='OpenAI' and k:
    r=requests.post('https://api.openai.com/v1/audio/speech',headers={'Authorization':'Bearer '+k},json=dict(model='gpt-4o-mini-tts',voice='cedar',input=text,response_format='wav',instructions=style),timeout=145)
   elif name=='Fish' and fish and vid:
    r=requests.post('https://api.fish.audio/v1/tts',headers={'Authorization':'Bearer '+fish,'model':env.get('FISH_MODEL') or 's3-pro-free'},json=dict(reference_id=vid,text=text,format='mp3',mp3_bitrate=192,normalize=True,prosody=dict(speed=.94,volume=0)),timeout=160)
   else:continue
   print('Narration',name,r.status_code,flush=True)
   if not r.ok or len(r.content)<30000:continue
   Path('speech.bin').write_bytes(r.content)
   subprocess.run(['ffmpeg','-v','error','-y','-i','speech.bin','-af','highpass=f=65,loudnorm=I=-16:TP=-2:LRA=9','-ar','24000','-ac','1','voice.wav'],check=True)
   break
  except (requests.RequestException,subprocess.CalledProcessError):print(name,'unavailable')
 else:raise RuntimeError('No high-quality voice available. Check OpenAI or Fish voice credentials.')
 if d.get('shots'):
  from research import illustrate
  illustrate(d)
def sound(d,test=False):
 R=24000
 words=[];idx=[]
 for title,line in d['scenes']:
  idx.append(len(words));words+=line.split()
 if test:
  y=np.zeros(R*44);y[::8]=.12
 else:
  rate,y=wavfile.read('voice.wav');assert rate==R
  y=y.astype(float)/32768
  # Preserve breaths and shorten only the quiet middle of long pauses.
  frame=R//100
  quiet=np.max(abs(y[:len(y)//frame*frame].reshape(-1,frame)),axis=1)<.009
  edges=np.flatnonzero(np.diff(np.r_[0,quiet.astype(int),0])).reshape(-1,2)
  for a,b in edges[::-1]:
   if b-a<80:continue
   lo=(a+29)*frame;hi=(b-26)*frame
   y[lo-100:lo]*=np.linspace(1,0,100);y[hi:hi+100]*=np.linspace(0,1,100)
   y=np.r_[y[:lo],y[hi:]]

 end=len(y)/R
 assert 24<end<78 and np.std(y)>.015
 starts=np.r_[0,np.cumsum([len(w)**.52+int(w[-1] in '?.!,')*1.6 for w in words])]
 starts=starts*end/starts[-1]
 if not test:
  from faster_whisper import WhisperModel
  model=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
  segments,_=model.transcribe(resample_poly(y,2,3).astype('float32'),language='en',word_timestamps=True,beam_size=3,initial_prompt=" ".join(d['tags']))
  heard=[w for seg in segments for w in seg.words]
  norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
  match=SequenceMatcher(None,list(map(norm,words)),[norm(w.word) for w in heard],autojunk=False)
  print('Narration alignment',round(match.ratio(),3))
  if match.ratio()<.76:raise ValueError('Speech differs from script')
  anchors={a+i:heard[b+i].start for a,b,n in match.get_matching_blocks() for i in range(n)}
  anchors[0]=0;anchors[len(words)]=end
  anchors=dict(sorted(anchors.items()))
  starts=np.interp(starts,starts[list(anchors)],list(anchors.values()))
 duration=math.ceil((end+.72)*24)/24
 write(dict(times=starts[idx].tolist()+[duration],words=words,starts=starts.tolist(),idx=idx+[len(words)],frames=round(duration*24)),'clock.json')
 rng=np.random.default_rng(42);mix=np.zeros(round(R*duration));mix[:len(y)]=y
 def add(t,v):
  i=max(0,int(t*R));m=min(len(v),len(mix)-i)
  if m>0:mix[i:i+m]+=v[:m]
 def note(t,f,d,vol):
  x=np.arange(int(d*R))/R;add(t,vol*np.sin(x*6.283*f)*np.exp(-4*x/d)*np.minimum(1,x*60))
 def noise(t,f,d,vol):
  x=rng.normal(size=int(R*d));add(t,sosfilt(butter(3,f,fs=R,output='sos'),x)*np.hanning(len(x))*vol)
 for j,t in enumerate(np.arange(0,end,2.4)):
  if d.get('section')=='east_river' and starts[idx[8]]-.7<t<starts[idx[10]]:continue
  for k,m in enumerate([(38,57,65,69),(34,53,62,65),(41,57,60,67),(36,55,62,64)][j%4]):
   note(t+.3*k,440*2**((m-69)/12),2.7,.026 if not k else .013)
 for j,t in enumerate(starts[idx]):
  if d.get('section')=='east_river':
   length=(starts[idx[j+1]] if j+1<len(idx) else end)-t
   if j==1:noise(t,1300,1.12,.063)
   if j==2:noise(t+length*.33,770,.64,.065)
   if j==4:noise(t,4150,1.03,.029)
   if j in (5,6,11):
    for f in (.15,.41,.67):
     noise(t+length*f,1700,.18,.072);note(t+length*f,121 if j==6 else 180,.32,.051)
   if j==13:
    for a,hz in enumerate((440,554.4,659.25,880)):note(t+.094*a,hz,.97,.031)
   if j==14:noise(t,830,.8,.057)
   continue
  if d.get('section')=='gateway':
   if j in (0,8):noise(t,3600,1.55,.048)
   if j==9:note(t+.26,126,.58,.052)
   if j==10:
    for n,hz in enumerate((392,494,587,784)):note(t+.115*n,hz,.83,.03)
  noise(t-.13,910,.42,.034);note(t,77,.46,.03)
  if d.get('format')=='Build':
   if d.get('section') in ('sequence','taj','steam','empire','obelisk'):
    # Use this take's timing, never the fixed offsets of the Hoover recording.
    length=(starts[idx[j+1]] if j+1<len(idx) else end)-t
    if j in (1,13):
     for k,hz in enumerate((392,494,587,784,988)):
      note(t+k*min(.138,length/6),hz,1.22,.026 if j==13 else .013)
    if 3<=j<=12:
     action=d['steps'][j-3][0] if d.get('steps') else None
     if action=='flow' or d['section']=='steam' and j in (4,5,6,7):
      noise(t,3200,min(2.4,length),.026)
     elif action in ('spin','pump') or d['section']=='steam':
      for frac in (.25,.75):
       note(t+length*frac,116,.24,.043)
       noise(t+length*frac,2800,.12,.043)
     else:
      for frac in (.28,.64):
       noise(t+length*frac,3400,.085,.045)
       note(t+length*frac,149,.22,.048)
    continue
   if 2<=j<len(idx)-1:
    for frac in (.28,.64):
     beat=t+frac*(starts[idx[j+1]]-t)
     noise(beat,3400,.085,.045);note(beat,149,.22,.048)
   continue
  if d['theme']=='Statue of Liberty' and j in (1,5,7):
   note(t+.09,145,.28,.086);noise(t,1800,.16,.13)
  if j in ((4,10) if d['theme']=='Statue of Liberty' else (3,5)):
   for h in range(3):noise(t+h*.36,4400,.085,.032);note(t+h*.36,925,.15,.016)
 note(end,587,.62,.035)
 mix[-10000:]*=np.linspace(1,0,10000)
 wavfile.write('mix.wav',R,np.int16(31000*np.tanh(mix*1.2)))
if __name__=='__main__':
 if sys.argv[1] in ('plan','brooklyn-preview'):plan()
 elif sys.argv[1]=='test':sound(pilot,True)
 else:
  data=json.load(open('episode.json'))
  if sys.argv[1]=='voice':voice(data)
  else:sound(data)
