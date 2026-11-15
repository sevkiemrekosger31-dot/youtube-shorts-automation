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
