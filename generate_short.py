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


def edit_story(source):
    response = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            'Rewrite as compelling natural American English YouTube Shorts mystery narration. '
            'Aim for 270-310 spoken words; no headings, timestamps or stage directions. '
            'Strong first two seconds, believable American characters and locations, no gore. '
            'Keep story continuity and finish on an unresolved cliffhanger. '
            'End with two clear alternatives explicitly labeled A and B and invite comments. '
            'Never claim viewers voted. Return only spoken narration.'
        ),
        input=source
    )
    result = response.output_text.strip()
    if not result:
        raise RuntimeError('OpenAI returned an empty edited story')
    return result


def adjust_story(story, measured_seconds):
    target_words = max(180, min(450, round(len(story.split()) * 82 / max(measured_seconds, 1))))
    response = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            f'Rewrite the complete narration to approximately {target_words} spoken words. '
            f'The previous recording lasted {measured_seconds:.1f} seconds; aim for 82 seconds '
            'at the same speaking speed. Preserve all characters, events, continuity and cliffhanger. '
            'End with two clear options labeled A and B and an invitation to comment. '
            'No headings, stage directions, or claims that viewers voted. Return narration only.'
        ),
        input=story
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
