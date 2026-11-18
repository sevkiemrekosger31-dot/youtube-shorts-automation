import os
import json
import base64
import math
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
    return float(subprocess.check_output([
        'ffprobe', '-v', 'error', '-show_entries', 'format=duration',
        '-of', 'default=noprint_wrappers=1:nokey=1', str(path)
    ]).decode().strip())


def timecode(t):
    n = max(0, round(t * 100))
    h, n = divmod(n, 360000)
    m, n = divmod(n, 6000)
    s, cs = divmod(n, 100)
    return f'{h}:{m:02}:{s:02}.{cs:02}'


def parse_json(s):
    cleaned = re.sub(r'^```(?:json)?\s*', '', s.strip())
    cleaned = re.sub(r'\s*```$', '', cleaned)
    return json.loads(cleaned)


def ask_claude(prompt):
    res = claude.messages.create(
        model=CLAUDE_MODEL,
        max_tokens=1800,
        messages=[{'role': 'user', 'content': prompt}]
    )
    return ''.join(getattr(block, 'text', '') for block in res.content).strip()


def edit_story(source, part):
    res = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            'Rewrite this as a natural American English mystery narration for a vertical YouTube Short. '
            'Target 245-275 spoken words, including A/B choices. No headings or stage directions. '
            'Strong opening hook, realistic American names and settings, suspenseful but no gore. '
            'Keep the pacing natural and make each sentence easy to narrate. '
            'End with two distinct choices labeled A and B and ask viewers to comment. '
            'Part 1 must end unresolved. Part 2 must continue the same characters and plot '
            'and end with a NEW cliffhanger. Never claim viewers voted. Return only narration.'
        ),
        input=source
    )
    return res.output_text.strip()


def adjust_story(story, audio_len, attempt):
    target = 81.0
    current_words = len(story.split())
    desired_words = max(160, min(390, round(current_words * target / max(audio_len, 1))))
    direction = 'expand' if audio_len < MIN_SECONDS else 'shorten'
    res = client.responses.create(
        model=TEXT_MODEL,
        instructions=(
            f'{direction.capitalize()} the supplied American English mystery narration to approximately '
            f'{desired_words} spoken words so it lasts around 80 seconds. '
            'Keep all established characters, locations, major plot points, and the exact story continuity. '
            'Maintain a strong opening, cinematic suspense, and natural spoken language. '
            'End with two distinct choices labeled A and B and an invitation to comment. '
            'Do not add headings, timestamps, stage directions, or explanations. '
            'Do not say viewers voted. Return only the complete narration.'
        ),
        input=story
    )
    revised = res.output_text.strip()
    if not revised:
        raise RuntimeError(f'Empty narration revision on attempt {attempt}')
    return revised


def synthesize(story, speed=1.0):
    with client.audio.speech.with_streaming_response.create(
        model='tts-1', voice='onyx', input=story, speed=speed
    ) as response:
        response.stream_to_file(OUT / 'voice.mp3')
    return duration(OUT / 'voice.mp3')


def ass_safe(text):
    return text.replace('\\', '').replace('{', '').replace('}', '').replace('\n', ' ')


state = json.loads(STATE.read_text(encoding='utf-8')) if STATE.exists() else {
    'next_part': 1, 'series_id': 0
}
part = int(state.get('next_part', 1))
series_id = int(state.get('series_id', 0)) + (1 if part == 1 else 0)

if part not in (1, 2):
    raise RuntimeError(f'Invalid part number: {part}')
if part == 2 and not state.get('previous_script'):
    raise RuntimeError('Part 2 requires previous_script in story_state.json')

if part == 1:
    prompt = (
        f'Write PART 1 of an original American mystery thriller series #{series_id}. '
        '245-275 spoken words. Hook instantly. American characters, places, dollars. '
        'Create a realistic emotionally compelling mystery with a cliffhanger. '
        'End with plausible options A and B and invite comments. '
