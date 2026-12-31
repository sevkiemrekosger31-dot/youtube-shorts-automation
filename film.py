import json,os,sys,subprocess,re,math,requests,importlib.util
from datetime import date
from pathlib import Path
import numpy as np
from scipy.io import wavfile
from scipy.signal import butter,sosfilt,resample_poly
from difflib import SequenceMatcher
from plan import read,write
from sequence import check_release
from director import rules,cutaway,LEGACY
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
  chosen=env.get('EPISODE','').strip()
  if chosen:
   # Manual start of one hand-directed Short. Scheduled runs never set this.
   from specials import episode as special
   d=special(chosen)
   if env.get('PUBLISH')=='true' and any(v.get('theme')==d['theme'] for v in history):
    raise RuntimeError('This episode is already in the publication record')
  elif '--standby' in sys.argv[2:]:d=standby(history)
  else:
   import hand
   d=hand.episode(history)            # the hand-drawn ones come first, the old template only fills a gap
   if d is None:d=panama() if not any(v.get('theme')=='Panama Canal' for v in history) else episode(history)
  if not d.get('drawn'):check_release(d)
 from director import REVISION
 d['revision']=REVISION
 d['beats']=d['scenes']
 write(d,'episode.json')
 print(d['title'])
 for n,(label,line) in enumerate(d['scenes'],1):print(f'  {n}. [{label}] {line}')
 print('EPISODE '+json.dumps(d,ensure_ascii=False,separators=(',',':')),flush=True)
OPENAI_ENDS=date(2027,1,6)     # OpenAI switches gpt-4o-mini-tts off on this day
VOICE_REQUESTS=2               # hard limit of paid narration requests per run
FISH_USD=15/1e6                # S3 Pro, per UTF-8 byte of text
OPENAI_USD=.015                # per minute of speech
STYLE="""Speak only the supplied English script as one continuous, natural American take. You're telling a curious friend something surprising about a giant structure, not reading bullet points. Conversational, warm and grounded, connected clauses, effortless contractions, clean consonants. State the first line plainly, like a fact you still can't believe. Pause briefly before the answer, then let it land lower. Stress numbers and action verbs. Slow down slightly for the physical reason. Never announce, shout or rush. Small natural breaths, no long gaps, no extra words."""


def fish():
 """The narration client of the long films: one request returns the audio and the time of every word."""
 spec=importlib.util.spec_from_file_location('film_voice',Path(__file__).resolve().parent/'films/common/voice.py')
 client=importlib.util.module_from_spec(spec);spec.loader.exec_module(client)
 model=env.get('FISH_MODEL','').strip()
 client.MODEL='s3-pro' if not model or model.endswith('-free') else model
 return client


def order(today=None):
 """Fish with word times first. OpenAI is the spare voice until it closes, then a plain Fish request is."""
 mine=env.get('FISH_API_KEY','').strip() and env.get('FISH_VOICE_ID','').strip()
 spare=env.get('OPENAI_API_KEY','').strip() and (today or date.today())<OPENAI_ENDS
 line=(['fish-timed'] if mine else [])+(['openai'] if spare else [])+(['fish-plain'] if mine else [])
 # The free local narrator first, since 31 December 2026: one voice for the whole channel. Paid ones only if it fails.
 return ['local']+line[:VOICE_REQUESTS]


def local(text):
 """KarmaVibe's own narrator, sentence by sentence, each one listened to again. Free."""
 import io
 import soundfile
 from kit import voice as narrator
 parts=[];words=[];at=0.
 for sentence in re.findall(r'[^.!?]+[.!?]+["\u201d]?|[^.!?]+$',text):
  sentence=sentence.strip()
  if not sentence:continue
  x=narrator.line(sentence,'voice-local')
  length=len(x)/narrator.RATE
  said=sentence.split();weight=[len(w)+2 for w in said];t=at
  for w,k in zip(said,weight):
   step=length*k/sum(weight);words.append([round(t,3),round(t+step*.95,3),w]);t+=step
  parts+=[x,np.zeros(int(.24*narrator.RATE),np.float32)];at+=length+.24
 out=io.BytesIO();soundfile.write(out,np.concatenate(parts),narrator.RATE,format='WAV')
 return out.getvalue(),words


def narrate(name,text):
 """One take. Returns audio bytes and word times, or None instead of the times."""
 if name=='local':return local(text)
 if name=='fish-timed':
  client=fish()
  audio,heard=client.request(text,env['FISH_VOICE_ID'].strip(),env['FISH_API_KEY'].strip())
  match=SequenceMatcher(None,client.tokens(text),client.tokens(' '.join(w[2] for w in heard)),autojunk=False).ratio()
  if match<.82:raise RuntimeError('spoken words do not follow the script')
  return audio,heard
 if name=='openai':
  r=requests.post('https://api.openai.com/v1/audio/speech',headers={'Authorization':'Bearer '+env['OPENAI_API_KEY'].strip()},json=dict(model='gpt-4o-mini-tts',voice='cedar',input=text,response_format='wav',instructions=STYLE),timeout=145)
 else:
  r=requests.post('https://api.fish.audio/v1/tts',headers={'Authorization':'Bearer '+env['FISH_API_KEY'].strip(),'model':fish().MODEL},json=dict(reference_id=env['FISH_VOICE_ID'].strip(),text=text,format='mp3',mp3_bitrate=192,normalize=True,prosody=dict(speed=1.0,volume=0)),timeout=160)
 if not r.ok or len(r.content)<30000:raise RuntimeError('HTTP '+str(r.status_code))
 return r.content,None


# The voice chain of the long films: less boom, more presence, even level.
CHAIN='highpass=f=76,equalizer=f=220:t=q:w=1.1:g=-1.5,equalizer=f=3200:t=q:w=1.2:g=2.5,treble=g=2:f=7000,acompressor=threshold=-20dB:ratio=2.6:attack=8:release=140:makeup=2,loudnorm=I=-16:TP=-2:LRA=7'


def voice(d):
 if d.get('section')!='east_river':check_release(d)
 if d.get('section')=='sequence':
  from sequence import validate
  validate(dict(d,verified=True))
 text=' '.join(b[1] for b in d['scenes'])
 size=len(text.encode())
 Path('voice.json').unlink(missing_ok=True)
 for n,name in enumerate(order(),1):
  try:
   audio,heard=narrate(name,text)
   Path('speech.bin').write_bytes(audio)
   subprocess.run(['ffmpeg','-v','error','-y','-i','speech.bin','-af',CHAIN if cutaway(d) else 'highpass=f=65,loudnorm=I=-16:TP=-2:LRA=9','-ar','48000' if cutaway(d) else '24000','-ac','1','voice.wav'],check=True)
  except (requests.RequestException,subprocess.CalledProcessError,RuntimeError,ValueError,KeyError) as e:
   print(f'Narration {n}/{VOICE_REQUESTS} {name} failed:',type(e).__name__,str(e)[:80] if isinstance(e,RuntimeError) else '',flush=True)
   continue
  rate,y=wavfile.read('voice.wav')
  usd=0. if name=='local' else size*FISH_USD if name!='openai' else len(y)/rate/60*OPENAI_USD
  print(f'Narration {n}/{VOICE_REQUESTS} {name}: {size} bytes, {len(y)/rate:.1f} s, about {usd:.3f} USD, word times '+('included' if heard else 'from local alignment'),flush=True)
  if heard:write(heard,'voice.json')
  break
 else:raise RuntimeError('No high-quality voice available. Check Fish or OpenAI voice credentials.')
 if d.get('shots'):
  from research import illustrate
  illustrate(d)


def script_words(d):
 words=[];idx=[]
 for title,line in d['scenes']:
  idx.append(len(words));words+=line.split()
 return words,idx


def pace(d):
 """Silent stand-in at the speed of the film voice, for drawing work without a paid take."""
 t=.05;starts=[]
 for w in script_words(d)[0]:
  starts.append(t);t+=.13+.040*len(w)
  if w[-1] in '.?!':t+=.32
  elif w[-1] in ',:;':t+=.16
 starts[0]=0.
 return starts+[t],t


def make_clock(d,starts,end):
 """When every scene and every word begins. Both renderers and the sound mix read this."""
 words,idx=script_words(d)
 fps=rules(d).fps
 duration=math.ceil((end+.72)*fps)/fps
 starts=[float(v) for v in starts]
 return dict(times=[starts[i] for i in idx]+[duration],words=words,starts=starts,idx=idx+[len(words)],frames=round(duration*fps),fps=fps)


def recorded(words,cuts):
 """Word starts from the narration service, moved by the silences that were cut out."""
 heard=json.loads(Path('voice.json').read_text())
 client=fish()
 _,begin,_=client.place(' '.join(words),heard)
 pos=np.cumsum([0]+[len(client.tokens(w)) for w in words[:-1]])
 out=[]
 for t in (float(begin[min(p,len(begin)-1)]) for p in pos):
  out.append(t-sum(min(t,b)-a for a,b in cuts if t>a))
 return np.maximum.accumulate(out)


def loudness(path,target=-14.):
 """Even level across Shorts and films."""
 log=subprocess.run(['ffmpeg','-hide_banner','-i',path,'-af','ebur128','-f','null','-'],capture_output=True,text=True).stderr
 found=re.findall(r'I:\s+(-?[\d.]+) LUFS',log)
 if not found or float(found[-1])<-50:return
 gain=max(-12.,min(14.,target-float(found[-1])))
 subprocess.run(['ffmpeg','-v','error','-y','-i',path,'-af',f'volume={gain:.2f}dB,alimiter=limit=0.84:attack=4:release=60:level=0','-c:a','pcm_s16le','level.wav'],check=True)
 os.replace('level.wav',path)


def sound(d,test=False):
 R=24000
 form=rules(d)
 words,idx=script_words(d)
 cuts=[];known=None
 if test and cutaway(d):
  R=48000;known,end=pace(d)
  y=np.full(int(end*R),1e-5)       # silent stand-in, the mix refuses a really empty take
 elif test:
  y=np.zeros(R*44);y[::8]=.12
 else:
  R,y=wavfile.read('voice.wav');assert R in (24000,48000)
  y=y.astype(float)/32768
  from pacing import edit
  y,cuts=edit(y,R)
 end=len(y)/R
 if form is not LEGACY and form.seconds<end<=form.seconds*1.1:
  # A slightly long take is played a little faster at the same pitch instead of being paid for twice.
  k=end/form.seconds
  wavfile.write('long.wav',R,np.rint(32767*y).astype('<i2'))
  subprocess.run(['ffmpeg','-v','error','-y','-i','long.wav','-af',f'atempo={k:.4f}','fast.wav'],check=True)
  y=wavfile.read('fast.wav')[1].astype(float)/32768
  end=len(y)/R
 else:k=1.
 if not (24 < end <= form.seconds+.1 and (test or np.std(y)>.015)):
  raise ValueError(f"Narration of {end:.1f} s is outside the limit of {form.seconds} s; do not cut it")
 starts=np.r_[0,np.cumsum([len(w)**.52+int(w[-1] in '?.!,')*1.6 for w in words])]
 starts=starts*end/starts[-1]
 if known is not None:starts=np.array(known)
 elif not test and Path('voice.json').exists():
  starts=np.r_[recorded(words,cuts)/k,end]
  starts[0]=0
  print('Word times from the narration service. No local alignment.',flush=True)
 elif not test:
  from faster_whisper import WhisperModel
  model=WhisperModel('base.en',device='cpu',compute_type='int8',cpu_threads=3)
  segments,_=model.transcribe(resample_poly(y,2,3*R//24000).astype('float32'),language='en',word_timestamps=True,beam_size=3,initial_prompt=" ".join(d['tags']))
  heard=[w for seg in segments for w in seg.words]
  norm=lambda s:re.sub('[^a-z0-9]','',s.lower())
  match=SequenceMatcher(None,list(map(norm,words)),[norm(w.word) for w in heard],autojunk=False)
  print('Narration alignment',round(match.ratio(),3))
  if match.ratio()<.76:raise ValueError('Speech differs from script')
  anchors={a+i:heard[b+i].start for a,b,n in match.get_matching_blocks() for i in range(n)}
  anchors[0]=0;anchors[len(words)]=end
  anchors=dict(sorted(anchors.items()))
  starts=np.interp(starts,starts[list(anchors)],list(anchors.values()))
 clock=make_clock(d,starts,end)
 duration=clock['times'][-1]
 write(clock,'clock.json')
 if d.get('section') in ('locks','sequence','cutaway','study','empire','obelisk','steam','taj'):
  from soundtrack import mixdown
  mixdown(d,y,clock,R)
  if cutaway(d):loudness('mix.wav')
  return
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
 if sys.argv[1] in ('plan','brooklyn-preview'):
  plan()
  from vault import ready
  left=len(ready(read()+[json.load(open('episode.json'))]))
  print(f'{"::warning::" if left<7 else ""}{left} old template Shorts left after this one',flush=True)
  hands=json.load(open('episode.json')).get('waiting',0)
  print(f'{"::warning::" if hands<8 else ""}{hands} hand-drawn Shorts left after this one',flush=True)
 elif sys.argv[1]=='test':sound(pilot,True)
 else:
  data=json.load(open('episode.json'))
  if data.get('drawn'):
   if sys.argv[1]=='voice':print('Hand-drawn: the free local narrator speaks it in the next step.')
   else:
    import hand
    hand.make(data)
  elif sys.argv[1]=='voice':voice(data)
  else:sound(data,sys.argv[1]=='draft')

