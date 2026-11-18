import base64
import json
import math
import os
import re
import subprocess
from pathlib import Path

from anthropic import Anthropic
from openai import OpenAI

OUT = Path('output')
OUT.mkdir(exist_ok=True)
STATE = Path('story_state.json')
claude = Anthropic(api_key=os.environ['ANTHROPIC_API_KEY'])
client = OpenAI(api_key=os.environ['OPENAI_API_KEY'])
CLAUDE_MODEL = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-6')
TEXT_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4.1-mini')
IMAGE_MODEL = os.getenv('IMAGE_MODEL', 'gpt-image-1-mini')
IMAGE_COUNT = 10
FPS = 25
MIN_SECONDS, MAX_SECONDS = 75, 90


def run(args):
    subprocess.run(args, check=True)


def duration(path):
    result = subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1', str(path)
    ])
    return float(result.decode().strip())


def timecode(seconds):
    centiseconds = max(0, round(seconds * 100))
    hours, centiseconds = divmod(centiseconds, 360000)
    minutes, centiseconds = divmod(centiseconds, 6000)
    secs, cs = divmod(centiseconds, 100)
    return f'{hours}:{minutes:02}:{secs:02}.{cs:02}'


def parse_json(text):
    cleaned = re.sub(r'^```(?:json)?\s*', '', text.strip())
    cleaned = re.sub(r'\s*```$', '', cleaned)
    return json.loads(cleaned)


def ask_claude(prompt):
    response = claude.messages.create(
        model=CLAUDE_MODEL, max_tokens=1800,
        messages=[{'role': 'user', 'content': prompt}]
    )
    result = ''.join(getattr(block, 'text', '') for block in response.content).strip()
    if not result:
        raise RuntimeError('Claude returned an empty story')
    return result


CONTINUITY_RULES = (
    'PART 1 below is already published canon. Keep every character name, age, job, '
    'relationship, physical description, location, date and established fact exactly '
    'as in PART 1. Do not rename, replace, merge or drop characters, and do not add '
    'new main characters. Do not repeat PART 1; only use it for continuity. '
)


def with_previous(text, previous_script):
    if not previous_script:
        return text
    return f'PART 1 (canon, do not rewrite):\n{previous_script}\n\nTEXT TO REWRITE:\n{text}'


def edit_story(source, previous_script=None):
    response = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            'Rewrite as compelling natural American English YouTube Shorts mystery narration. '
            'Aim for 270-310 spoken words; no headings, timestamps or stage directions. '
            'Strong first two seconds, believable American characters and locations, no gore. '
            'Keep story continuity and finish on an unresolved cliffhanger. '
            'End with two clear alternatives explicitly labeled A and B and invite comments. '
            'Never claim viewers voted. Return only spoken narration.'
            + (' ' + CONTINUITY_RULES + 'Return only the rewritten text.' if previous_script else '')
        ),
        input=with_previous(source, previous_script)
    )
    result = response.output_text.strip()
    if not result:
        raise RuntimeError('OpenAI returned an empty edited story')
    return result


def adjust_story(story, measured_seconds, previous_script=None):
    target_words = max(180, min(450, round(len(story.split()) * 82 / max(measured_seconds, 1))))
    response = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            f'Rewrite the complete narration to approximately {target_words} spoken words. '
            f'The previous recording lasted {measured_seconds:.1f} seconds; aim for 82 seconds '
            'at the same speaking speed. Preserve all characters, events, continuity and cliffhanger. '
            'End with two clear options labeled A and B and an invitation to comment. '
            'No headings, stage directions, or claims that viewers voted. Return narration only.'
            + (' ' + CONTINUITY_RULES + 'Return only the rewritten text.' if previous_script else '')
        ),
        input=with_previous(story, previous_script)
    )
    revised = response.output_text.strip()
    if not revised:
        raise RuntimeError('Empty revised narration')
    return revised


def synthesize(story, speed):
    with client.audio.speech.with_streaming_response.create(
        model='tts-1', voice='onyx', input=story, speed=speed
    ) as response:
        response.stream_to_file(OUT / 'voice.mp3')
    return duration(OUT / 'voice.mp3')


def ass_safe(text):
    return text.replace('\\', '').replace('{', '').replace('}', '').replace('\n', ' ')


def make_subtitles(audio_path):
    with audio_path.open('rb') as audio:
        transcript = client.audio.transcriptions.create(
            model='whisper-1', file=audio, response_format='verbose_json',
            timestamp_granularities=['segment']
        )
    segments = transcript.segments
    if not segments:
        raise RuntimeError('Whisper returned no subtitle timestamps')
    header = '''[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
[V4+ Styles]
Format: Name, Fontname, Fontsize, PrimaryColour, SecondaryColour, OutlineColour, BackColour, Bold, Italic, Underline, StrikeOut, ScaleX, ScaleY, Spacing, Angle, BorderStyle, Outline, Shadow, Alignment, MarginL, MarginR, MarginV, Encoding
Style: Default,DejaVu Sans,58,&H00FFFFFF,&H000000FF,&H00000000,&H90000000,-1,0,0,0,100,100,0,0,1,5,2,2,120,120,370,1
[Events]
Format: Layer, Start, End, Style, Name, MarginL, MarginR, MarginV, Effect, Text
'''
    with (OUT / 'subtitles.ass').open('w', encoding='utf-8') as file:
        file.write(header)
        for segment in segments:
            start, end = float(segment.start), float(segment.end)
            words = segment.text.strip().split()
            if end <= start or not words:
                continue
            cursor = start
            # Short, width-limited captions for a vertical Shorts safe area.
            chunks = []
            chunk = []
            for word in words:
                if chunk and (len(chunk) >= 4 or len(' '.join(chunk + [word])) > 24):
                    chunks.append(chunk)
                    chunk = []
                chunk.append(word)
            if chunk:
                chunks.append(chunk)
            for words_chunk in chunks:
                next_cursor = cursor + (end - start) * len(words_chunk) / len(words)
                caption = ass_safe(' '.join(words_chunk))
                file.write(
                    f'Dialogue: 0,{timecode(cursor)},{timecode(next_cursor)},'
                    f'Default,,0,0,0,,{caption}\n'
                )
                cursor = next_cursor


def make_images(story, previous_scenes=None):
    visual_rules = ''
    story_input = story
    if previous_scenes:
        visual_rules = (
            ' PART 1 IMAGE PROMPTS below define how recurring characters and locations look. '
            'Reuse those exact physical descriptions (age, face, hair, build, clothing) '
            'and location details for every returning character and place.'
        )
        story_input = (
            'PART 1 IMAGE PROMPTS:\n' + json.dumps(previous_scenes, ensure_ascii=False, indent=2)
            + '\n\nSTORY:\n' + story
        )
    response = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            'Return ONLY a JSON array containing exactly 10 strings. '
            'Each string is a sequential photorealistic cinematic image prompt for this story. '
            'Repeat detailed consistent descriptions of characters, clothing and locations. '
            'Vertical 9:16 framing, suspenseful realism, no text, no logos, no gore.'
            + visual_rules
        ),
        input=story_input
    )
    prompts = parse_json(response.output_text)
    if not isinstance(prompts, list) or len(prompts) != IMAGE_COUNT or not all(
        isinstance(prompt, str) and prompt.strip() for prompt in prompts
    ):
        raise RuntimeError('Expected exactly 10 nonempty image prompts')
    (OUT / 'scenes.json').write_text(
        json.dumps(prompts, ensure_ascii=False, indent=2), encoding='utf-8'
    )
    for index, prompt in enumerate(prompts, 1):
        print(f'Generating image {index}/{IMAGE_COUNT}', flush=True)
        result = client.images.generate(
            model=IMAGE_MODEL, prompt=prompt, size='1024x1536', quality='medium', n=1
        )
        image_data = result.data[0].b64_json
        if not image_data:
            raise RuntimeError(f'No image data for scene {index}')
        (OUT / f'scene_{index:02}.png').write_bytes(base64.b64decode(image_data))
    return prompts


def make_video(audio_seconds):
    scene_seconds = audio_seconds / IMAGE_COUNT
    clips = []
    for index in range(1, IMAGE_COUNT + 1):
        source = OUT / f'scene_{index:02}.png'
        clip = OUT / f'clip_{index:02}.mp4'
        clips.append(clip)
        frames = math.ceil(scene_seconds * FPS)
        video_filter = (
            'scale=1200:2134:force_original_aspect_ratio=increase,'
            'crop=1200:2134,'
            "zoompan=z='min(zoom+0.0003,1.15)':d=1:"
            "x='iw/2-(iw/zoom/2)':y='ih/2-(ih/zoom/2)':"
            f's=1080x1920:fps={FPS},'
            f'trim=duration={scene_seconds:.4f},setpts=PTS-STARTPTS'
        )
        run([
            'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
            '-loop', '1', '-framerate', str(FPS), '-i', str(source),
            '-vf', video_filter, '-frames:v', str(frames), '-an',
            '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
            '-pix_fmt', 'yuv420p', str(clip)
        ])
    with (OUT / 'clips.txt').open('w', encoding='utf-8') as file:
        for clip in clips:
            file.write(f"file '{clip.name}'\n")
    run([
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-f', 'concat', '-safe', '0', '-i', str(OUT / 'clips.txt'),
        '-c', 'copy', str(OUT / 'joined.mp4')
    ])
    run([
        'ffmpeg', '-hide_banner', '-loglevel', 'error', '-y',
        '-i', str(OUT / 'joined.mp4'), '-i', str(OUT / 'voice.mp3'),
        '-vf', 'ass=output/subtitles.ass', '-map', '0:v:0', '-map', '1:a:0',
        '-c:v', 'libx264', '-preset', 'veryfast', '-crf', '24',
        '-pix_fmt', 'yuv420p', '-c:a', 'aac', '-b:a', '160k',
        '-t', str(audio_seconds), '-movflags', '+faststart', str(OUT / 'short.mp4')
    ])
    if not (OUT / 'short.mp4').is_file() or (OUT / 'short.mp4').stat().st_size == 0:
        raise RuntimeError('Video was not created')


def main():
    state = json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {
        'next_part': 1, 'series_id': 0
    }
    part = int(state.get('next_part', 1))
    series_id = int(state.get('series_id', 0)) + (1 if part == 1 else 0)
    if part not in (1, 2):
        raise RuntimeError(f'Invalid part: {part}')
    if part == 2 and not state.get('previous_script'):
        raise RuntimeError('Part 2 needs previous_script in story_state.json')

    if part == 1:
        prompt = (
            f'Write Part 1 of an original American mystery thriller series #{series_id}. '
            'Aim for 270-310 spoken words. Hook instantly with believable American '
            'characters and locations. Build realistic suspense, do not solve the mystery. '
            'Finish with distinct A and B options and invite comments. Narration only.'
        )
    else:
        prompt = (
            'Write Part 2 continuing exactly the story below, same characters and setting. '
            'Aim for 270-310 spoken words. Take option A as the scripted continuation, '
            'but never say viewers voted for it. Reveal something new, finish on a NEW '
            'cliffhanger with NEW A and B choices. Narration only.\n\nPART 1:\n'
            + state['previous_script']
        )

    previous_script = state.get('previous_script') if part == 2 else None
    previous_scenes = state.get('previous_scenes') if part == 2 else None

    print(f'Generating series {series_id}, part {part}', flush=True)
    story = edit_story(ask_claude(prompt), previous_script)
    audio_seconds = 0.0
    for attempt in range(1, 6):
        audio_seconds = synthesize(story, 1.0)
        print(f'Voice attempt {attempt}: {audio_seconds:.1f}s, {len(story.split())} words', flush=True)
        if MIN_SECONDS <= audio_seconds <= MAX_SECONDS:
            break
        if attempt < 5:
            story = adjust_story(story, audio_seconds, previous_script)
    else:
        # Avoid dropping a whole scheduled upload solely due to narration length.
        # The final attempt is allowed if it is reasonably close to the target.
        if not 60 <= audio_seconds <= 105:
            raise RuntimeError(f'Narration duration {audio_seconds:.1f}s is outside 60-105s')
        print(f'WARNING: narration {audio_seconds:.1f}s outside preferred 75-90s', flush=True)

    (OUT / 'script.txt').write_text(story, encoding='utf-8')
    (OUT / 'episode.json').write_text(
        json.dumps({'series_id': series_id, 'part': part}, indent=2), encoding='utf-8'
    )
    make_subtitles(OUT / 'voice.mp3')
    scenes = make_images(story, previous_scenes)
    make_video(audio_seconds)

    next_state = {
        'next_part': 2 if part == 1 else 1,
        'series_id': series_id,
        'previous_script': story if part == 1 else '',
        'previous_scenes': scenes if part == 1 else [],
        'last_completed_part': part
    }
    (OUT / 'next_state.json').write_text(
        json.dumps(next_state, ensure_ascii=False, indent=2), encoding='utf-8'
    )
    print(f'READY: output/short.mp4 | {audio_seconds:.1f}s | series {series_id} part {part}', flush=True)


if __name__ == '__main__':
    main()
