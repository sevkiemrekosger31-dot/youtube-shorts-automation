import os
import json
import subprocess
import textwrap
from pathlib import Path
from anthropic import Anthropic
from openai import OpenAI
from PIL import Image, ImageDraw, ImageFont

OUT = Path('output')
OUT.mkdir(exist_ok=True)
claude = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
openai = OpenAI(api_key=os.environ['OPENAI_API_KEY'])

# Model IDs can be changed via GitHub repository variables.
claude_model = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-6')
openai_model = os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')

story = claude.messages.create(
    model=claude_model,
    max_tokens=550,
    messages=[{'role': 'user', 'content': (
        'Türkçe, özgün, 100-120 kelimelik gizemli bir YouTube Shorts hikayesi yaz. '
        'İlk cümle güçlü bir merak unsuru içersin. Sonunda A ve B seçenekli bir soru olsun. '
        'Sadece seslendirilecek metni yaz; sahne yönergesi ekleme.'
    )}]
).content[0].text.strip()

edited = openai.responses.create(
    model=openai_model,
    instructions=('Türkçe YouTube Shorts editörüsün. Verilen hikayeyi 100-120 kelime civarında, '
                  'doğal konuşma dilinde ve gizemli erkek anlatıcıya uygun yeniden yaz. '
                  'A/B seçimli finali koru. Yalnızca seslendirilecek metni döndür.'),
    input=story,
).output_text.strip()
(OUT / 'script.txt').write_text(edited, encoding='utf-8')

with open(OUT / 'voice.mp3', 'wb') as f:
    audio = openai.audio.speech.create(model='tts-1', voice='onyx', input=edited)
    f.write(audio.content)

# Generate subtitles with timestamped speech transcription.
with open(OUT / 'voice.mp3', 'rb') as f:
    transcription = openai.audio.transcriptions.create(
        model='whisper-1', file=f, response_format='verbose_json', timestamp_granularities=['segment']
    )
segments = getattr(transcription, 'segments', None) or []
if not segments:
    raise RuntimeError('Altyazi zaman damgalari alinamadi.')

def ass_time(seconds):
    cs = round(float(seconds) * 100)
    h, rem = divmod(cs, 360000)
    m, rem = divmod(rem, 6000)
    s, cs = divmod(rem, 100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'

def get(seg, key):
    return seg[key] if isinstance(seg, dict) else getattr(seg, key)

header = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2

[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,65,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,4,2,2,70,70,330,1

[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
with open(OUT / 'subtitles.ass', 'w', encoding='utf-8') as f:
    f.write(header)
    for seg in segments:
        start, end = get(seg, 'start'), get(seg, 'end')
        words = str(get(seg, 'text')).strip().split()
        if not words:
            continue
        # Split long segments into roughly 5-word lines, distributing time proportionally.
        chunks = [words[i:i+5] for i in range(0, len(words), 5)]
        total = sum(len(c) for c in chunks)
        cursor = float(start)
        for c in chunks:
            stop = cursor + (float(end)-float(start))*len(c)/total
            txt = ' '.join(c).replace('\\', '').replace('{', '').replace('}', '')
            f.write(f'Dialogue: 0,{ass_time(cursor)},{ass_time(stop)},Default,,0,0,0,,{txt}\n')
            cursor = stop

# Simple original gradient background (no third-party imagery or music licensing needed).
w, h = 1080, 1920
img = Image.new('RGB', (w, h))
pix = img.load()
for y in range(h):
    for x in range(w):
        glow = max(0, 1 - ((x-w*.52)**2/(w*.75)**2 + (y-h*.40)**2/(h*.65)**2))
        pix[x, y] = (int(9+17*glow), int(13+16*glow), int(26+34*glow))
d = ImageDraw.Draw(img)
fontpath = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
font = ImageFont.truetype(fontpath, 68)
small = ImageFont.truetype(fontpath, 39)
d.text((90, 200), 'GIZEMLI HIKAYELER', font=font, fill=(240, 220, 180))
d.text((90, 300), 'Karari sen ver: A mi B mi?', font=small, fill=(200, 208, 220))
img.save(OUT / 'background.png')

# Audio determines duration. 1080x1920, H.264/AAC, soft zoom background.
filtergraph = (
    "[0:v]scale=1200:2134,zoompan=z='min(zoom+0.00012,1.12)':"
    "d=1:x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':s=1080x1920:fps=25,"
    "subtitles=output/subtitles.ass[v]"
)
subprocess.run([
    'ffmpeg','-y','-loop','1','-framerate','25','-i',str(OUT/'background.png'),
    '-i',str(OUT/'voice.mp3'),'-filter_complex',filtergraph,
    '-map','[v]','-map','1:a','-c:v','libx264','-preset','ultrafast',
    '-crf','26','-pix_fmt','yuv420p','-c:a','aac','-b:a','128k',
    '-shortest','-movflags','+faststart',str(OUT/'short.mp4')
], check=True)
print('Video hazir:', OUT / 'short.mp4')
