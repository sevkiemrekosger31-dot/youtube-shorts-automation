import os, json, base64, math, re, subprocess, random
from pathlib import Path
from anthropic import Anthropic
from openai import OpenAI

OUT = Path('output'); OUT.mkdir(exist_ok=True)
STATE = Path('story_state.json')
claude = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
client = OpenAI(api_key=os.environ['OPENAI_API_KEY'])
CLAUDE_MODEL = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-6')
TEXT_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')
IMAGE_MODEL = os.getenv('IMAGE_MODEL', 'gpt-image-1-mini')
IMAGE_COUNT = 10
FPS = 25
MIN_SECONDS, MAX_SECONDS = 75, 90

def run(args): subprocess.run(args, check=True)
def duration(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(p)]).decode().strip())
def timecode(t):
    n=max(0,round(t*100)); h,n=divmod(n,360000); m,n=divmod(n,6000); s,cs=divmod(n,100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'
def parse_json(s):
    return json.loads(re.sub(r'\s*```$', '', re.sub(r'^```(?:json)?\s*', '', s.strip())))
def ask_claude(prompt):
    res=claude.messages.create(model=CLAUDE_MODEL,max_tokens=1400,messages=[{'role':'user','content':prompt}])
    return ''.join(getattr(b,'text','') for b in res.content).strip()
def edit_story(source, part):
    res=client.responses.create(model=TEXT_MODEL,instructions=(
        'Edit this into a compelling, natural American English YouTube Shorts mystery narration. '
        'Target 175-195 spoken words, no headings or stage directions. Strong first 2 seconds, realistic US names/settings, '
        'tight pacing, no gore. Finish with two distinct options labeled A and B and invite comments. '
        'Part 1 must end unresolved. Part 2 must continue the exact same characters and plot, and end with a NEW cliffhanger. '
        'Do not claim a choice won a viewer vote. Return only the spoken script.'),input=source)
    return res.output_text.strip()

state = json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {'next_part':1,'series_id':0}
part = int(state.get('next_part',1))
series_id = int(state.get('series_id',0)) + (1 if part==1 else 0)
if part==2 and not state.get('previous_script'):
    raise RuntimeError('Part 2 requires a saved Part 1 script in story_state.json')
if part==1:
    prompt=(f'Write PART 1 of an original American mystery thriller series #{series_id}. '
            '175-195 spoken words. Hook instantly. American characters, locations, dollars. '
            'Create an emotionally compelling mystery with a shocking cliffhanger. '
            'End with two plausible viewer options A and B; ask for comments. '
            'Do not solve the mystery. Return only narration.')
else:
    prompt=(f'Write PART 2 continuing the exact story below. 175-195 spoken words. '
            'For continuity, take option A as the scripted branch, but NEVER say viewers voted for it. '
            'Continue the same characters and setting, reveal something new, end at a fresh cliffhanger '
            'with two NEW A/B choices and invite comments. No recap longer than one sentence. '
            'Return only narration.\n\nPART 1:\n'+state['previous_script'])
print(f'Generating series {series_id}, Part {part}',flush=True)
story=edit_story(ask_claude(prompt),part)
(OUT/'script.txt').write_text(story,encoding='utf-8')
(OUT/'episode.json').write_text(json.dumps({'series_id':series_id,'part':part},indent=2),encoding='utf-8')

# Try different TTS speeds without paying for images until duration is acceptable.
for speed in (1.0,0.94,1.07,0.88,1.13):
    with client.audio.speech.with_streaming_response.create(model='tts-1',voice='onyx',input=story,speed=speed) as resp:
        resp.stream_to_file(OUT/'voice.mp3')
    audio_len=duration(OUT/'voice.mp3')
    print(f'Voice: {audio_len:.1f}s at speed {speed}',flush=True)
    if MIN_SECONDS<=audio_len<=MAX_SECONDS: break
else:
    raise RuntimeError(f'Narration {audio_len:.1f}s outside {MIN_SECONDS}-{MAX_SECONDS}s. No images charged.')

with (OUT/'voice.mp3').open('rb') as f:
    transcription=client.audio.transcriptions.create(model='whisper-1',file=f,response_format='verbose_json',timestamp_granularities=['segment'])
segments=transcription.segments
if not segments: raise RuntimeError('No subtitle timestamps')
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
with (OUT/'subtitles.ass').open('w',encoding='utf-8') as f:
    f.write(header)
    for seg in segments:
        start=float(seg.start); end=float(seg.end); words=seg.text.strip().split()
        if end<=start or not words: continue
        pos=start
        for i in range(0,len(words),5):
            chunk=words[i:i+5]; nxt=pos+(end-start)*len(chunk)/len(words)
            line=' '.join(chunk).replace('\\','').replace('{','').replace('}','')
            f.write(f'Dialogue: 0,{timecode(pos)},{timecode(nxt)},Default,,0,0,0,,{line}\n')
            pos=nxt

res=client.responses.create(model=TEXT_MODEL,instructions=(
    'Return ONLY a valid JSON array of exactly 10 strings. Each is a self-contained, sequential '
    'photorealistic cinematic image prompt from the supplied American mystery story. '
    'Keep character appearance, wardrobe and locations consistent by repeating their detailed descriptions. '
    'Vertical 9:16 composition, realistic suspense lighting, no words, no logos, no gore.'),input=story)
prompts=parse_json(res.output_text)
if not isinstance(prompts,list) or len(prompts)!=IMAGE_COUNT or not all(isinstance(p,str) for p in prompts):
    raise RuntimeError('Expected 10 image prompts')
(OUT/'scenes.json').write_text(json.dumps(prompts,ensure_ascii=False,indent=2),encoding='utf-8')
for i,prompt in enumerate(prompts,1):
    print(f'Image {i}/{IMAGE_COUNT}',flush=True)
    result=client.images.generate(model=IMAGE_MODEL,prompt=prompt,size='1024x1536',quality='medium',n=1)
    data=result.data[0].b64_json
    if not data: raise RuntimeError(f'No image data for scene {i}')
    (OUT/f'scene_{i:02}.png').write_bytes(base64.b64decode(data))

scene_len=audio_len/IMAGE_COUNT
clips=[]
for i in range(1,IMAGE_COUNT+1):
    src=OUT/f'scene_{i:02}.png'; dst=OUT/f'clip_{i:02}.mp4'; clips.append(dst)
    frames=math.ceil(scene_len*FPS)
    vf=('scale=1200:2134:force_original_aspect_ratio=increase,crop=1200:2134,'
        "zoompan=z='min(zoom+0.0003,1.15)':d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
        f's=1080x1920:fps={FPS},trim=duration={scene_len:.4f},setpts=PTS-STARTPTS')
    run(['ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate',str(FPS),'-i',str(src),'-vf',vf,
         '-frames:v',str(frames),'-an','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p',str(dst)])
with (OUT/'clips.txt').open('w') as f:
    for clip in clips: f.write(f"file '{clip.name}'\n")
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',str(OUT/'clips.txt'),'-c','copy',str(OUT/'joined.mp4')])
run(['ffmpeg','-hide_banner','-loglevel','error','-y','-i',str(OUT/'joined.mp4'),'-i',str(OUT/'voice.mp3'),
     '-vf','ass=output/subtitles.ass','-map','0:v:0','-map','1:a:0','-c:v','libx264','-preset','veryfast',
     '-crf','24','-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(audio_len),'-movflags','+faststart',str(OUT/'short.mp4')])
# Pending state is committed only AFTER successful YouTube upload.
new_state={'next_part':2 if part==1 else 1,'series_id':series_id,
           'previous_script':story if part==1 else '', 'last_completed_part':part}
(OUT/'next_state.json').write_text(json.dumps(new_state,ensure_ascii=False,indent=2),encoding='utf-8')
print(f'READY: output/short.mp4 | {audio_len:.1f}s | series {series_id} part {part}',flush=True)
