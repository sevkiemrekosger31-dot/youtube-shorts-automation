"""Narration of the older films. Without a saved recording the free narrator of kit/ speaks on this machine (from January 2027).

Paid way, only with FILM_VOICE=paid: one request per chapter, cached by content, never billed twice.

Fish Audio S3 Pro returns the audio together with the time of every spoken word, so
captions and drawings follow the voice without a separate alignment service.
"""
import base64, hashlib, json, os, re, subprocess, time
from difflib import SequenceMatcher
from pathlib import Path

URL = 'https://api.fish.audio/v1/tts/stream/with-timestamp'
MODEL = os.environ.get('FISH_FILM_MODEL') or 's3-pro'
SPEED = 1.0
MAX_BYTES = 16000      # hard ceiling per film: 16 kB of text is about 0.24 USD
MAX_REQUESTS = 24      # hard ceiling per film


def spoken(line):
    return line[1] or line[0]


def chapter_text(lines):
    return ' '.join(spoken(l).strip() for l in lines)


def key(text):
    return hashlib.sha256(json.dumps([MODEL, SPEED, text]).encode()).hexdigest()[:20]


def tokens(text):
    return re.findall(r"[a-z0-9]+", text.lower().replace('’', "'").replace("'", ''))


def request(text, voice, api_key):
    import requests
    body = dict(text=text, reference_id=voice, format='mp3', mp3_bitrate=192, normalize=True,
                prosody=dict(speed=SPEED, volume=0))
    r = requests.post(URL, headers={'Authorization': 'Bearer ' + api_key, 'model': MODEL},
                      json=body, timeout=(20, 300), stream=True)
    if not r.ok:
        # The service says why in a short message, for example that the balance is used up. Never print more than that.
        try: why = re.sub(r'[^\w .,:-]', ' ', str(r.json().get('message') or ''))[:400]
        except Exception: why = ''
        raise RuntimeError(f'Narration HTTP {r.status_code} {why}'.strip())
    audio, chunks = b'', {}
    for raw in r.iter_lines():
        row = raw.decode('utf-8', 'replace').strip()
        if row.startswith('data:'):
            row = row[5:].strip()
        if not row.startswith('{'):
            continue
        e = json.loads(row)
        if e.get('audio_base64'):
            audio += base64.b64decode(e['audio_base64'])
        if e.get('alignment'):
            chunks[e.get('chunk_seq', 0)] = (e.get('chunk_audio_offset_sec') or 0, e['alignment'].get('segments') or [])
    words = [[round(off + s['start'], 3), round(off + s['end'], 3), s['text']]
             for _, (off, segs) in sorted(chunks.items()) for s in segs]
    if len(audio) < 8000 or not words:
        raise RuntimeError('Narration came back without audio or word times')
    return audio, words


def record(script, folder):
    """Only chapters whose text changed are sent. Returns the number of paid requests."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True)
    todo = []
    for sid, _, lines in script:
        text = chapter_text(lines); meta = folder / f'{sid}.json'
        if meta.exists() and json.loads(meta.read_text()).get('key') == key(text) and (folder / f'{sid}.mp3').exists():
            continue
        todo.append((sid, text))
    size = sum(len(t.encode()) for _, t in todo)
    if not todo:
        print('Narration already recorded. No paid request.'); return 0
    if os.environ.get('FILM_VOICE') != 'paid':
        return local({s: l for s, _, l in script}, [s for s, _ in todo], folder)
    if size > MAX_BYTES or len(todo) > MAX_REQUESTS:
        raise RuntimeError(f'Cost guard: {len(todo)} requests, {size} bytes')
    api_key, voice = os.environ['FISH_API_KEY'].strip(), os.environ['FISH_VOICE_ID'].strip()
    print(f'Recording {len(todo)} chapters, {size} bytes, about {size * 15 / 1e6:.3f} USD', flush=True)
    for sid, text in todo:
        for attempt in (0, 1):
            try:
                audio, words = request(text, voice, api_key); break
            except Exception as exc:
                print('::warning::' + sid, 'attempt', attempt + 1, type(exc).__name__, str(exc)[:460], flush=True)
                if attempt:
                    raise RuntimeError('Narration service unavailable') from None
                time.sleep(12)
        want, got = tokens(text), tokens(' '.join(w[2] for w in words))
        ratio = SequenceMatcher(None, want, got, autojunk=False).ratio()
        (folder / f'{sid}.mp3').write_bytes(audio)
        (folder / f'{sid}.json').write_text(json.dumps(dict(key=key(text), model=MODEL, match=round(ratio, 3), words=words)))
        print(sid, len(text), 'chars', len(words), 'words', 'match', round(ratio, 3), flush=True)
        if ratio < .82:
            raise RuntimeError(f'{sid}: spoken words do not follow the script')
    return len(todo)


def local(lines, todo, folder):
    """Free: every line is spoken here and heard back, then written like a recording with word times."""
    import sys
    import numpy as np, soundfile as sf
    sys.path.insert(0, str(Path(__file__).resolve().parents[2]))
    from kit import voice as kit
    for sid in todo:
        t, parts, words = .1, [np.zeros(int(.1 * kit.RATE), 'f4')], []
        for l in lines[sid]:
            x = kit.line(spoken(l), folder / 'lines', speed=1.04)
            said = spoken(l).split(); size = [len(w) + 2 for w in said]; edge = np.cumsum([0] + size) / sum(size) * (len(x) / kit.RATE - .06)
            words += [[round(t + a, 3), round(t + b, 3), w] for a, b, w in zip(edge, edge[1:], said)]
            gap = np.zeros(int(.34 * kit.RATE), 'f4'); parts += [x, gap]; t += (len(x) + len(gap)) / kit.RATE
        sf.write(folder / f'{sid}.wav', np.concatenate(parts), kit.RATE)
        subprocess.run(['ffmpeg', '-v', 'error', '-y', '-i', str(folder / f'{sid}.wav'), '-b:a', '192k', str(folder / f'{sid}.mp3')], check=True); (folder / f'{sid}.wav').unlink()
        (folder / f'{sid}.json').write_text(json.dumps(dict(key=key(chapter_text(lines[sid])), model='kit', match=1, words=words)))
        print(sid, 'spoken here,', len(words), 'words', round(t, 1), 's', flush=True)
    return 0


def load(folder, sid, rate=48000):
    import numpy as np
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(Path(folder) / f'{sid}.mp3'), '-ac', '1', '-ar', str(rate), '-f', 'f32le', '-'],
                         capture_output=True, check=True).stdout
    return np.frombuffer(raw, 'f4').copy(), json.loads((Path(folder) / f'{sid}.json').read_text())['words']


def place(target, words):
    """Start and end time of every target token, interpolated between matched words."""
    import numpy as np
    want = tokens(target); have = []
    for a, b, w in words:
        ts = tokens(w)
        for i, t in enumerate(ts):
            have.append((a + (b - a) * i / len(ts), a + (b - a) * (i + 1) / len(ts), t))
    m = SequenceMatcher(None, want, [h[2] for h in have], autojunk=False)
    pos, s, e = [], [], []
    for a, b, n in m.get_matching_blocks():
        for i in range(n):
            pos.append(a + i); s.append(have[b + i][0]); e.append(have[b + i][1])
    if not pos:
        raise RuntimeError('No matching words')
    idx = np.arange(len(want))
    return want, np.interp(idx, pos, s), np.interp(idx, pos, e)
