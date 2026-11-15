import os, json, base64, math, subprocess, re
from pathlib import Path
from anthropic import Anthropic
from openai import OpenAI

OUT = Path('output'); OUT.mkdir(exist_ok=True)
claude = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
client = OpenAI(api_key=os.environ['OPENAI_API_KEY'])

def run(cmd):
    subprocess.run(cmd, check=True)

def duration(path):
    p = subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)])
    return float(p.decode().strip())

def ass_time(sec):
    n = max(0,round(float(sec)*100)); h,n=divmod(n,360000); m,n=divmod(n,6000); s,c=divmod(n,100)
    return f'{h}:{m:02}:{s:02}.{c:02}'

def field(obj,key):
    return obj[key] if isinstance(obj,dict) else getattr(obj,key)

# Exactly one Claude story, one editing request, eight image requests per run.
source = claude.messages.create(
    model=os.getenv('CLAUDE_MODEL','claude-sonnet-4-6'), max_tokens=1100,
    messages=[{'role':'user','content':(
        'Türkçe, özgün, 170-190 kelimelik, 75-90 saniyelik gizem/gerilim YouTube Shorts hikayesi yaz. '
        'İlk 2 saniyede güçlü bir kanca olsun. Tek olay örgüsü, somut karakter ve mekân, gerçekçi ayrıntılar, '
        'giderek artan gerilim ve sonunda A/B seçimli soru olsun. Şiddet veya kan tasvirleri olmasın. '
        'Sadece anlatılacak metni yaz. Hikâyeyi başka bir hikâyenin devamı gibi sunma.'
    )}]
).content[0].text.strip()

result = client.responses.create(
    model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),
    instructions=('Türkçe Shorts editörüsün. Metni 170-190 Türkçe kelimeye getir, sürükleyici ve doğal tut. '
                  'Son cümlede açık A/B tercihi bulunsun. Yalnızca seslendirilecek metni döndür.'),
    input=source
)
story = result.output_text.strip()
(OUT/'script.txt').write_text(story,encoding='utf-8')

# Scene prompts derived from the actual story; avoid generic repeated images.
scene_result = client.responses.create(
    model=os.getenv('OPENAI_MODEL','gpt-4.1-mini'),
    instructions=('Return ONLY a JSON array of exactly 8 short English cinematic image prompts. '
                  'Depict sequential, distinct events from the Turkish story, maintaining consistent character '
                  'appearance and setting. Each prompt must be self-contained and describe a vertical 9:16 '
                  'photorealistic film still, moody lighting, no text, no logos, no watermarks. No gore.'),
    input=story
)
raw=scene_result.output_text.strip()
raw=re.sub(r'^```(?:json)?\s*|\s*```$','',raw)
prompts=json.loads(raw)
if not isinstance(prompts,list) or len(prompts)!=8 or not all(isinstance(x,str) for x in prompts):
    raise ValueError('8 sahnelik JSON liste alınamadı. Ek ücretli tekrar deneme yapılmadı.')
(OUT/'scenes.json').write_text(json.dumps(prompts,ensure_ascii=False,indent=2),encoding='utf-8')

with client.audio.speech.with_streaming_response.create(
    model='tts-1', voice='onyx', input=story, speed=0.95
) as response:
    response.stream_to_file(OUT/'voice.mp3')
audio_len=duration(OUT/'voice.mp3')
print(f'Ses uzunluğu: {audio_len:.1f} saniye')
if not 60 <= audio_len <= 100:
    raise ValueError('Ses 60-100 saniye aralığında değil; görsel masrafına girmeden durduruldu.')

# Produce subtitles before generating images.
with open(OUT/'voice.mp3','rb') as f:
    tr=client.audio.transcriptions.create(model='whisper-1',file=f,response_format='verbose_json',timestamp_granularities=['segment'])
segments=field(tr,'segments')
if not segments:
    raise ValueError('Altyazı zaman bilgisi bulunamadı')
header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,68,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,95,95,350,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
with open(OUT/'subtitles.ass','w',encoding='utf-8') as f:
    f.write(header)
    for seg in segments:
        start,end=float(field(seg,'start')),float(field(seg,'end'))
        words=str(field(seg,'text')).strip().split()
        chunks=[words[i:i+5] for i in range(0,len(words),5)]
        total=sum(len(c) for c in chunks)
        pos=start
        for chunk in chunks:
            nxt=pos+(end-start)*len(chunk)/total
            txt=' '.join(chunk).replace('\\','').replace('{','').replace('}','').replace(',','，')
            f.write(f'Dialogue: 0,{ass_time(pos)},{ass_time(nxt)},Default,,0,0,0,,{txt}\n')
            pos=nxt

for i,prompt in enumerate(prompts,1):
    print(f'Görsel {i}/8 üretiliyor')
    img=client.images.generate(
        model=os.getenv('IMAGE_MODEL','gpt-image-1-mini'),
        prompt=prompt, size='1024x1536', quality='medium', n=1
    )
    b64=img.data[0].b64_json
    if not b64: raise RuntimeError('Görsel API base64 veri döndürmedi')
    (OUT/f'scene_{i:02d}.png').write_bytes(base64.b64decode(b64))

# Build eight 9:16 clips with a slow cinematic zoom, then concatenate.
scene_len=audio_len/8
clips=[]
for i in range(1,9):
    frames=math.ceil(scene_len*25)+1
    clip=OUT/f'clip_{i:02d}.mp4'; clips.append(clip)
    vf=(f"scale=1200:2134:force_original_aspect_ratio=increase,"
        f"crop=1200:2134,zoompan=z='min(zoom+0.00022,1.16)':"
        f"d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25,"
        f"trim=duration={scene_len:.4f},setpts=PTS-STARTPTS")
    run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate','25',
         '-i',str(OUT/f'scene_{i:02d}.png'),'-vf',vf,'-frames:v',str(frames),
         '-an','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p',str(clip)])
with open(OUT/'clips.txt','w') as f:
    for clip in clips: f.write(f"file '{clip.name}'\n")
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0',
     '-i',str(OUT/'clips.txt'),'-c','copy',str(OUT/'joined.mp4')])
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(OUT/'joined.mp4'),
     '-i',str(OUT/'voice.mp3'),'-vf','ass=output/subtitles.ass',
     '-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast',
     '-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k',
     '-t',str(audio_len),'-movflags','+faststart',str(OUT/'short.mp4')])
print('Video hazır:',OUT/'short.mp4')
