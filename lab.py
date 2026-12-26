import os,json,base64,subprocess,time,requests
K=os.environ.get('OPENAI_API_KEY','').strip(); F=os.environ.get('FISH_API_KEY','').strip(); V=os.environ.get('FISH_VOICE_ID','').strip()
TEXT=("There's a tower in Dubai that rises two thousand, seven hundred and seventeen feet, straight up out of the desert. More than half a mile. "
"And underneath it, there is no solid bedrock to stand on. Just sand, and weak, crumbly rock, soaked in groundwater saltier than the sea. "
"So why doesn't it sink? Why doesn't it fall over? And how do you get wet concrete two thousand feet into the air? "
"Each pile carries roughly three thousand metric tons. In testing, they doubled that. The pile held more than six thousand.")
STYLE=("Voice: a warm, grounded American male documentary narrator, late thirties. Delivery: calm curiosity, like showing a friend something astonishing you've just worked out. "
"Natural, connected phrasing with real conversational rhythm; vary the pace: quicker through setup, slower on the key fact. Let questions rise with real curiosity. Land surprising numbers lower and slower, with a tiny pause before them. "
"Clear consonants, relaxed jaw, close microphone. Never sound like an advert, a movie trailer or a news anchor. No exaggerated emphasis.")
READ="You are a voice actor in a recording booth. Read the user's script aloud exactly as written, word for word, and nothing else: no greeting, no comments, no extra or changed words, no sound effects. "+STYLE
os.makedirs('out',exist_ok=True); log=[]
def save(name,data,ext='wav',raw=False):
    p=f'/tmp/{name}.{ext}'; open(p,'wb').write(data)
    subprocess.run(['ffmpeg','-v','error','-y']+(['-f','s16le','-ar','24000','-ac','1'] if raw else [])+['-i',p,'-ac','1','-b:a','192k',f'out/{name}.mp3'],check=True)
def rec(name,fn):
    t=time.time()
    try: info=fn(); log.append(dict(name=name,ok=True,sec=round(time.time()-t,1),info=info))
    except Exception as e: log.append(dict(name=name,ok=False,sec=round(time.time()-t,1),err=str(e)[:400]))
    print(log[-1],flush=True)
def err(r): 
    if not r.ok:
        try: m=r.json().get('error',r.json())
        except Exception: m=r.text[:200]
        raise RuntimeError(f'HTTP {r.status_code} {json.dumps(m)[:300]}')
def speech(model,voice):
    def f():
        r=requests.post('https://api.openai.com/v1/audio/speech',headers={'Authorization':'Bearer '+K},json=dict(model=model,voice=voice,input=TEXT,instructions=STYLE,response_format='wav'),timeout=120); err(r); save(f'speech_{model}_{voice}',r.content); return len(r.content)
    return f
def chat(model,voice):
    def f():
        r=requests.post('https://api.openai.com/v1/chat/completions',headers={'Authorization':'Bearer '+K},json=dict(model=model,modalities=['text','audio'],audio=dict(voice=voice,format='wav'),messages=[dict(role='system',content=READ),dict(role='user',content='Script:\n"""\n'+TEXT+'\n"""')]),timeout=170); err(r); j=r.json(); a=j['choices'][0]['message']['audio']; save(f'chat_{model}_{voice}',base64.b64decode(a['data'])); return dict(transcript_same=a.get('transcript','').split()==TEXT.split(),usage=j.get('usage'))
    return f
def realtime(model,voice):
    def f():
        import websocket
        w=websocket.create_connection('wss://api.openai.com/v1/realtime?model='+model,header=['Authorization: Bearer '+K],timeout=90)
        w.send(json.dumps(dict(type='session.update',session=dict(type='realtime',output_modalities=['audio'],instructions=READ,audio=dict(output=dict(voice=voice,format=dict(type='audio/pcm',rate=24000)))))))
        w.send(json.dumps(dict(type='conversation.item.create',item=dict(type='message',role='user',content=[dict(type='input_text',text='Script:\n"""\n'+TEXT+'\n"""')]))))
        w.send(json.dumps(dict(type='response.create'))); pcm=b''; tr=''; t0=time.time()
        while time.time()-t0<120:
            e=json.loads(w.recv())
            if e['type'] in('response.output_audio.delta','response.audio.delta'): pcm+=base64.b64decode(e['delta'])
            elif e['type'] in('response.output_audio_transcript.done','response.audio_transcript.done'): tr=e['transcript']
            elif e['type']=='error': raise RuntimeError(json.dumps(e['error'])[:300])
            elif e['type']=='response.done':
                if not pcm: raise RuntimeError(json.dumps(e['response'].get('status_details'))[:300])
                u=e['response'].get('usage'); break
        save(f'rt_{model}_{voice}',pcm,'pcm',True); return dict(transcript_same=tr.split()==TEXT.split(),usage=u)
    return f
def fish(model):
    def f():
        r=requests.post('https://api.fish.audio/v1/tts',headers={'Authorization':'Bearer '+F,'model':model},json=dict(reference_id=V,text=TEXT,format='mp3',mp3_bitrate=192,normalize=True,prosody=dict(speed=1.0,volume=0)),timeout=160); err(r); save(f'fish_{model}',r.content,'mp3'); return len(r.content)
    return f
print('keys',bool(K),bool(F),bool(V))
rec('speech cedar',speech('gpt-4o-mini-tts','cedar'))
for v in('cedar','ash'): rec('chat '+v,chat('gpt-audio-1.5',v))
for m in('gpt-realtime-2.1','gpt-realtime-2.1-mini'): rec('rt '+m,realtime(m,'cedar'))
for m in('s3-pro','s3-pro-free'): rec('fish '+m,fish(m))
json.dump(log,open('out/log.json','w'),indent=1)
