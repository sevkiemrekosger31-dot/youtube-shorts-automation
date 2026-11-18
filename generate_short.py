import os, json, base64, math, re, subprocess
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
TARGET_SECONDS = 82

def run(args): subprocess.run(args, check=True)
def duration(p):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(p)]).decode().strip())
def timecode(t):
    n=max(0,round(t*100)); h,n=divmod(n,360000); m,n=divmod(n,6000); s,cs=divmod(n,100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'
def parse_json(s):
    s=s.strip()
    s=re.sub(r'^```(?:json)?\s*','',s)
    s=re.sub(r'\s*```$','',s)
    return json.loads(s)
def ask_claude(prompt):
    res=claude.messages.create(model=CLAUDE_MODEL,max_tokens=2200,messages=[{'role':'user','content':prompt}])
    return ''.join(getattr(b,'text','') for b in res.content).strip()
def edit_story(source, part, instruction=''):
    res=client.responses.create(model=TEXT_MODEL,instructions=(
        'Write natural American English narration for an immersive, realistic YouTube Shorts mystery. '
        'Aim for 270-300 spoken words, including the A/B choices. No headings, markdown, or stage directions. '
        'Hook immediately, use US names and locations, build suspense, avoid gore. '
        'End with two distinct choices explicitly labeled A and B, and invite viewers to comment. '
        'Part 1 must remain unresolved. Part 2 must continue the same characters and plot, ending on a NEW cliffhanger. '
        'Never claim that viewers voted for an option. Return ONLY spoken narration. '+instruction),input=source)
    return res.output_text.strip()
def speak(story, speed=1.0):
    with client.audio.speech.with_streaming_response.create(model='tts-1',voice='onyx',input=story,speed=speed) as resp:
        resp.stream_to_file(OUT/'voice.mp3')
    length=duration(OUT/'voice.mp3')
    print(f'Voice: {length:.1f}s at speed {speed}, {len(story.split())} words',flush=True)
    return length

state=json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {'next_part':1,'series_id':0}
part=int(state.get('next_part',1))
series_id=int(state.get('series_id',0))+(1 if part==1 else 0)
if part==2 and not state.get('previous_script'):
    raise RuntimeError('Part 2 requires a saved Part 1 script in story_state.json')
if part==1:
    prompt=(f'Write PART 1 of original American mystery thriller series #{series_id}. '
            '270-300 spoken words. Hook immediately, American characters, locations, dollars. '
            'Realistic, emotionally compelling suspense and an unresolved cliffhanger. '
            'Finish with plausible viewer options A and B; invite comments. Return narration only.')
else:
    prompt=(f'Write PART 2 continuing the exact story below. 270-300 spoken words. '
            'Use option A as the scripted branch, but NEVER claim viewers voted. '
            'Continue the exact characters, setting and plot, reveal something new, end on a fresh cliffhanger '
            'with two NEW A/B choices and invite comments. Keep recap to one sentence. '
            'Return narration only.\n\nPART 1:\n'+state['previous_script'])
print(f'Generating series {series_id}, Part {part}',flush=True)
story=edit_story(ask_claude(prompt),part)

# Adjust narration length BEFORE purchasing any images. Do not silently publish a too-short video.
for attempt in range(4):
    audio_len=speak(story,1.0)
    if MIN_SECONDS<=audio_len<=MAX_SECONDS:
        break
    ratio=TARGET_SECONDS/max(audio_len,1)
    target_words=max(160,min(450,round(len(story.split())*ratio)))
    direction='Expand' if audio_len<MIN_SECONDS else 'Condense'
    print(f'{direction} narration: attempt {attempt+1}, target {target_words} words',flush=True)
    story=edit_story(story,part,(
        f'This is a duration correction. {direction} the supplied narration to approximately '
        f'{target_words} spoken words. Preserve all established facts, names, chronology, the cliffhanger '
        'and both A/B options. No filler, headings or stage directions. '
        'Make the narration flow naturally at normal speech speed.'))
else:
    # Small final speed adjustment is allowed, but never outside the specified narration duration.
    audio_len=speak(story,0.9 if audio_len<MIN_SECONDS else 1.1)
    if not MIN_SECONDS<=audio_len<=MAX_SECONDS:
        raise RuntimeError(f'Narration {audio_len:.1f}s outside {MIN_SECONDS}-{MAX_SECONDS}s after revisions. No images charged.')

(OUT/'script.txt').write_text(story,encoding='utf-8')
(OUT/'episode.json').write_text(json.dumps({'series_id':series_id,'part':part},indent=2),encoding='utf-8')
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
Style: Default,DejaVu Sans,60,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,125,125,380,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
with (OUT/'subtitles.ass').open('w',encoding='utf-8') as f:
    f.write(header)
    for seg in segments:
        start=float(seg.start); end=float(seg.end); words=seg.text.strip().split()
        if end<=start or not words: continue
        pos=start
        # At most 3 short words per caption; wrap longer lines into two safe rows.
        for i in range(0,len(words),3):
            chunk=words[i:i+3]; nxt=pos+(end-start)*len(chunk)/len(words)
            cleaned=[w.replace('\\','').replace('{','').replace('}','') for w in chunk]
            line=' '.join(cleaned)
            if len(line)>19 and len(cleaned)>1:
                line=' '.join(cleaned[:-1])+'\\N'+cleaned[-1]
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
