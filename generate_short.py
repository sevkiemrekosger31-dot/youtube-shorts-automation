"""Mystery serial video renderer. Requires story_engine.py and FFmpeg."""
import base64
import json
import math
import os
import re
import subprocess
from pathlib import Path
from openai import OpenAI
from PIL import Image, ImageDraw, ImageFont
from story_engine import generate_next, write_draft

OUT = Path('output')
OUT.mkdir(exist_ok=True)
client = OpenAI(api_key=os.environ['OPENAI_API_KEY'])
IMAGE_MODEL = os.getenv('IMAGE_MODEL', 'gpt-image-1-mini')
FPS = 25
W, H = 1080, 1920
FONT = '/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'

def run(*args):
    subprocess.run(list(map(str,args)), check=True)

def duration(path):
    return float(subprocess.check_output(['ffprobe','-v','error','-show_entries','format=duration','-of','default=noprint_wrappers=1:nokey=1',str(path)]).decode().strip())

def tc(t):
    cs=max(0,round(t*100)); h,cs=divmod(cs,360000); m,cs=divmod(cs,6000); s,cs=divmod(cs,100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'

def safe(t):
    return str(t).replace('\\','').replace('{','').replace('}','').replace('\n',' ')

def wrap(text,font,max_width):
    dummy=Image.new('RGB',(1,1)); draw=ImageDraw.Draw(dummy); rows=[]; row=''
    for word in text.split():
        candidate=(row+' '+word).strip()
        if row and draw.textbbox((0,0),candidate,font=font)[2]>max_width:
            rows.append(row); row=word
        else: row=candidate
    if row: rows.append(row)
    return rows

def make_overlay(episode):
    im=Image.new('RGBA',(W,H),(0,0,0,0)); d=ImageDraw.Draw(im)
    title=episode['series_title'].upper(); part=f"PART {episode['part']:02d}"
    d.rounded_rectangle((65,105,1015,270),radius=30,fill=(9,16,32,205))
    f1=ImageFont.truetype(FONT,43); f2=ImageFont.truetype(FONT,58)
    rows=wrap(title,f1,880)[:2]
    for i,line in enumerate(rows):
        bbox=d.textbbox((0,0),line,font=f1); d.text(((W-(bbox[2]-bbox[0]))/2,117+i*48),line,font=f1,fill='white')
    d.text((80,205),part,font=f2,fill=(255,91,91))
    im.save(OUT/'overlay.png')

def make_choice_card(episode):
    if not episode.get('options'): return None
    im=Image.new('RGB',(W,H),(12,20,37)); d=ImageDraw.Draw(im)
    fbig=ImageFont.truetype(FONT,68); f=ImageFont.truetype(FONT,45)
    for j,line in enumerate(wrap('WHAT HAPPENS NEXT?',fbig,910)):
        d.text((85,270+j*82),line,font=fbig,fill='white',stroke_width=1)
    for y,key,color in [(570,'A',(155,38,49)),(980,'B',(36,62,94))]:
        d.rounded_rectangle((70,y,1010,y+330),radius=35,fill=color)
        d.text((110,y+35),f'OPTION {key}',font=fbig,fill='white')
        for i,line in enumerate(wrap(episode['options'][key],f,820)[:3]):
            d.text((110,y+130+i*57),line,font=f,fill='white')
    d.text((130,1480),'COMMENT A OR B',font=fbig,fill=(255,100,100))
    im.save(OUT/'choice.png')
    return OUT/'choice.png'

def synthesize(text):
    with client.audio.speech.with_streaming_response.create(model='tts-1',voice='onyx',input=text,speed=0.98) as response:
        response.stream_to_file(OUT/'voice.mp3')
    return duration(OUT/'voice.mp3')

def make_subtitles():
    with (OUT/'voice.mp3').open('rb') as audio:
        transcript=client.audio.transcriptions.create(model='whisper-1',file=audio,response_format='verbose_json',timestamp_granularities=['segment'])
    header='''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,56,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,135,135,395,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    with (OUT/'subtitles.ass').open('w',encoding='utf-8') as f:
        f.write(header)
        for seg in transcript.segments:
            start,end=float(seg.start),float(seg.end); words=seg.text.strip().split()
            if end<=start or not words: continue
            chunks=[]; chunk=[]
            for word in words:
                if chunk and (len(chunk)>=4 or len(' '.join(chunk+[word]))>23):
                    chunks.append(chunk); chunk=[]
                chunk.append(word)
            if chunk: chunks.append(chunk)
            cursor=start
            for words_chunk in chunks:
                nxt=cursor+(end-start)*len(words_chunk)/len(words)
                f.write(f'Dialogue: 0,{tc(cursor)},{tc(nxt)},Default,,0,0,0,,{safe(" ".join(words_chunk))}\n')
                cursor=nxt

def make_images(episode,plan):
    bible=json.dumps({'characters':plan['characters'],'locations':plan['locations']},ensure_ascii=False)
    for i,beat in enumerate(episode['visual_beats'],1):
        prompt=(
            'A single frame of a consistent premium 2D flat vector animated mystery series. '
            'Clean bold outlines, simple expressive cartoon figures, layered dark navy backgrounds, '
            'limited muted palette, dramatic shadows, subtle eerie red accent, atmospheric suspense. '
            'NOT photorealistic, NOT 3D, NOT photography, no lettering, no captions, no watermark. '
            'Vertical 9:16 composition with readable silhouettes. Recurring characters MUST keep '
            'their exact fixed hairstyle, facial design, outfit colors and proportions. '
            f'Character and location bible: {bible}. Scene {i}: {beat}'
        )
        print(f'Illustration {i}/8',flush=True)
        res=client.images.generate(model=IMAGE_MODEL,prompt=prompt,size='1024x1536',quality='medium',n=1)
        if not res.data[0].b64_json: raise RuntimeError(f'Missing scene {i}')
        (OUT/f'scene_{i:02}.png').write_bytes(base64.b64decode(res.data[0].b64_json))

def render(episode,voice_seconds):
    scene_count=8; each=voice_seconds/scene_count; clips=[]
    for i in range(1,scene_count+1):
        src=OUT/f'scene_{i:02}.png'; dst=OUT/f'clip_{i:02}.mp4'; clips.append(dst)
        frames=math.ceil(each*FPS)
        vf=("scale=1200:2134:force_original_aspect_ratio=increase,crop=1200:2134,"
            "zoompan=z='min(zoom+0.0004,1.12)':d=1:"
            "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f's=1080x1920:fps={FPS},trim=duration={each:.4f},setpts=PTS-STARTPTS')
        run('ffmpeg','-hide_banner','-loglevel','error','-y','-loop','1','-framerate',FPS,'-i',src,
            '-vf',vf,'-frames:v',frames,'-an','-c:v','libx264','-preset','veryfast','-crf','24','-pix_fmt','yuv420p',dst)
    with (OUT/'clips.txt').open('w') as f:
        for p in clips: f.write(f"file '{p.name}'\n")
    run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','concat','-safe','0','-i',OUT/'clips.txt','-c','copy',OUT/'joined.mp4')
    make_overlay(episode)
    choice = make_choice_card(episode)
    # Original synthesized dark ambient soundtrack, no external copyrighted audio.
    # Optional user-provided royalty-free music overrides this soundtrack.
    ambient = OUT/'ambient.wav'
    run('ffmpeg','-hide_banner','-loglevel','error','-y',
        '-f','lavfi','-i','sine=frequency=82:sample_rate=44100',
        '-f','lavfi','-i','sine=frequency=123:sample_rate=44100',
        '-filter_complex','[0:a]volume=0.045[a0];[1:a]volume=0.018[a1];[a0][a1]amix=inputs=2:duration=first,lowpass=f=240,afade=t=in:st=0:d=2[a]',
        '-map','[a]','-t',str(voice_seconds),str(ambient))
    # Short, original low impact sound for the final decision reveal.
    impact = OUT/'impact.wav'
    run('ffmpeg','-hide_banner','-loglevel','error','-y','-f','lavfi','-i',
        'sine=frequency=55:sample_rate=44100','-af','volume=0.06,afade=t=out:st=0.4:d=0.6',
        '-t','1',str(impact))
    # Use royalty-free / original music only. Optional user-provided file at assets/mystery_music.mp3.
    music=Path('assets/mystery_music.mp3')
    soundtrack = music if music.is_file() else ambient
    inputs=['-i',OUT/'joined.mp4','-i',OUT/'voice.mp3','-loop','1','-i',OUT/'overlay.png',
            '-stream_loop','-1','-i',soundtrack]
    filters=['[0:v][2:v]overlay=0:0[base]']
    if choice:
        inputs += ['-loop','1','-i',choice]
        reveal_at=max(0,voice_seconds-11)
        filters += [f"[base][4:v]overlay=0:0:enable='between(t,{reveal_at:.2f},{voice_seconds:.2f})'[art]"]
    else:
        filters += ['[base]null[art]']
    filters += ['[art]ass=output/subtitles.ass[v]',
                '[3:a]volume=0.15[m]',
                '[1:a][m]amix=inputs=2:duration=first:dropout_transition=0[a]']
    run('ffmpeg','-hide_banner','-loglevel','error','-y',*inputs,
        '-filter_complex',';'.join(filters),'-map','[v]','-map','[a]',
        '-c:v','libx264','-preset','veryfast','-crf','24',
        '-pix_fmt','yuv420p','-c:a','aac','-b:a','160k','-t',str(voice_seconds),
        '-movflags','+faststart',OUT/'short.mp4')
    if not (OUT/'short.mp4').is_file() or (OUT/'short.mp4').stat().st_size==0:
        raise RuntimeError('Video not created')

def main():
    episode,next_state=generate_next()
    script=write_draft(episode,next_state)
    print(f"Series {episode['series_id']} / Part {episode['part']}: {episode['series_title']}",flush=True)
    seconds=synthesize(script)
    print(f'Voice duration {seconds:.1f}s',flush=True)
    if not 45<=seconds<=175: raise RuntimeError('Narration duration outside 45-175 seconds; review script')
    make_subtitles()
    make_images(episode,next_state['series_plan'])
    render(episode,seconds)
    print('READY: output/short.mp4',flush=True)

if __name__=='__main__': main()
