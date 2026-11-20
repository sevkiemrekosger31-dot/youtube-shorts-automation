"""Stateful English mystery-series story planner for the YouTube Shorts pipeline.

This module is intentionally NOT invoked by the existing workflow until
`generate_short.py` is updated. It does not upload videos or commit state.
"""
import json
import os
import re
from pathlib import Path

from anthropic import Anthropic

STATE_FILE = Path('story_state.json')
OUTPUT_DIR = Path('output')
MODEL = os.getenv('CLAUDE_MODEL', 'claude-sonnet-4-6')
MIN_PARTS = 8
MAX_PARTS = 15


def _json_object(raw):
    raw = raw.strip()
    raw = re.sub(r'^```(?:json)?\s*', '', raw)
    raw = re.sub(r'\s*```$', '', raw)
    try:
        obj = json.loads(raw)
    except json.JSONDecodeError:
        start, end = raw.find('{'), raw.rfind('}')
        if start < 0 or end <= start:
            raise ValueError('AI did not return a JSON object')
        obj = json.loads(raw[start:end + 1])
    if not isinstance(obj, dict):
        raise ValueError('AI response must be a JSON object')
    return obj


def _ask_ai(instructions, payload, max_tokens=3500):
    api_key = os.getenv('ANTHROPIC_API_KEY')
    if not api_key:
        raise RuntimeError('ANTHROPIC_API_KEY is missing')
    client = Anthropic(api_key=api_key)
    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=instructions + '\nReturn ONLY valid JSON, no Markdown.',
        messages=[{'role': 'user', 'content': json.dumps(payload, ensure_ascii=False)}],
    )
    raw = ''.join(getattr(part, 'text', '') for part in response.content)
    return _json_object(raw)


def _require_text(data, key):
    value = data.get(key)
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f'AI response missing text field: {key}')
    return value.strip()


def load_state(path=STATE_FILE):
    path = Path(path)
    if not path.exists():
        return {'series_id': 0, 'next_part': 1}
    data = json.loads(path.read_text(encoding='utf-8'))
    if not isinstance(data, dict):
        raise ValueError('story_state.json must contain an object')
    return data


def _new_series(series_id):
    plan = _ask_ai(
        'Create an ORIGINAL, coherent, grounded American mystery/thriller mini-series. '
        'Avoid gore and copyrighted franchises. Plan the mystery, its fair clues, twists, '
        'and a conclusive ending BEFORE writing episodes. Choose the most effective length '
        'between 8 and 15 parts. Keep a small, reusable cast and limited locations. '
        'Return keys: title (string), premise (string), total_parts (integer), '
        'characters (array of objects with name, age, appearance, clothing, voice, role), '
        'locations (array of objects with name and visual_description), '
        'mystery_solution (string), episode_outline (array of exactly total_parts strings), '
        'decision_parts (array of integers). Decision parts must be spaced 2-3 parts '
        'apart, must be before the finale, and the first should be part 1 or 2. '
        'Use a consistent flat 2D illustrated suspense visual style.',
        {'series_id': series_id, 'language': 'American English',
         'min_parts': MIN_PARTS, 'max_parts': MAX_PARTS},
        max_tokens=5000,
    )
    total = plan.get('total_parts')
    if type(total) is not int or not MIN_PARTS <= total <= MAX_PARTS:
        raise ValueError('AI series length must be 8-15')
    _require_text(plan, 'title')
    _require_text(plan, 'premise')
    _require_text(plan, 'mystery_solution')
    if not isinstance(plan.get('characters'), list) or not plan['characters']:
        raise ValueError('Series needs characters')
    if not isinstance(plan.get('locations'), list) or not plan['locations']:
        raise ValueError('Series needs locations')
    if not isinstance(plan.get('episode_outline'), list) or len(plan['episode_outline']) != total:
        raise ValueError('Series needs an outline for every episode')
