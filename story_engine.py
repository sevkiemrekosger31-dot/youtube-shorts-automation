
"""Stateful English mystery-series story planner with Fish Audio emotional narration."""

import json
import os
import re
from pathlib import Path

from anthropic import Anthropic

STATE_FILE = Path('story_state.json')
OUTPUT_DIR = Path('output')

MODEL = os.getenv(
    'CLAUDE_MODEL',
    'claude-sonnet-4-6'
)

MIN_PARTS = 8
MAX_PARTS = 15


def _json_object(raw):
    raw = raw.strip()

    raw = re.sub(
        r'^```(?:json)?\s*',
        '',
        raw
    )

    raw = re.sub(
        r'\s*```$',
        '',
        raw
    )

    try:
        obj = json.loads(raw)

    except json.JSONDecodeError:
        start = raw.find('{')
        end = raw.rfind('}')

        if start < 0 or end <= start:
            raise ValueError(
                'AI did not return a JSON object'
            )

        obj = json.loads(
            raw[start:end + 1]
        )

    if not isinstance(obj, dict):
        raise ValueError(
            'AI response must be a JSON object'
        )

    return obj


def _ask_ai(
    instructions,
    payload,
    max_tokens=3500
):
    api_key = os.getenv('ANTHROPIC_API_KEY')

    if not api_key:
        raise RuntimeError(
            'ANTHROPIC_API_KEY is missing'
        )

    client = Anthropic(
        api_key=api_key
    )

    response = client.messages.create(
        model=MODEL,
        max_tokens=max_tokens,
        system=(
            instructions
            + '\nReturn ONLY valid JSON, no Markdown.'
        ),
        messages=[
            {
                'role': 'user',
                'content': json.dumps(
                    payload,
                    ensure_ascii=False
                )
            }
        ]
    )

    raw = ''.join(
        getattr(part, 'text', '')
        for part in response.content
    )

    return _json_object(raw)


def _require_text(data, key):
    value = data.get(key)

    if not isinstance(value, str) or not value.strip():
        raise ValueError(
            f'AI response missing text field: {key}'
        )

    return value.strip()


def load_state(path=STATE_FILE):
    path = Path(path)

    if not path.exists():
        return {
            'series_id': 0,
            'next_part': 1
        }

    data = json.loads(
        path.read_text(encoding='utf-8')
    )

    if not isinstance(data, dict):
        raise ValueError(
            'story_state.json must contain an object'
        )

    return data


def _new_series(series_id):
    plan = _ask_ai(
        'Create an ORIGINAL, coherent, grounded '
        'American mystery/thriller mini-series. '
        'Avoid gore and copyrighted franchises. '
        'Plan the mystery, its fair clues, twists, '
        'and a conclusive ending BEFORE writing episodes. '
        'Choose the most effective length between '
        '8 and 15 parts. '
        'Keep a small, reusable cast and limited locations. '
        'Every episode must create immediate curiosity. '
        'Use emotionally engaging characters and '
        'unexpected but believable revelations. '
        'Avoid generic mystery plots and repetitive hooks. '
        'Return keys: '
        'title (string), '
        'premise (string), '
        'total_parts (integer), '
        'characters (array of objects with name, age, '
        'appearance, clothing, voice, role), '
        'locations (array of objects with name and '
        'visual_description), '
        'mystery_solution (string), '
        'episode_outline (array of exactly total_parts strings), '
        'decision_parts (array of integers). '
        'Decision parts must be spaced 2-3 parts apart, '
        'must be before the finale, and the first should '
        'be part 1 or 2. '
        'Use a consistent hand-drawn 2D illustrated suspense '
        'visual style.',
        {
            'series_id': series_id,
            'language': 'American English',
            'min_parts': MIN_PARTS,
            'max_parts': MAX_PARTS
        },
        max_tokens=5000
    )

    total = plan.get('total_parts')

    if type(total) is not int or not MIN_PARTS <= total <= MAX_PARTS:
        raise ValueError(
            'AI series length must be 8-15'
        )

    _require_text(plan, 'title')
    _require_text(plan, 'premise')
    _require_text(plan, 'mystery_solution')

    if not isinstance(plan.get('characters'), list) or not plan['characters']:
        raise ValueError(
            'Series needs characters'
        )

    if not isinstance(plan.get('locations'), list) or not plan['locations']:
        raise ValueError(
            'Series needs locations'
        )

    if (
        not isinstance(plan.get('episode_outline'), list)
        or len(plan['episode_outline']) != total
    ):
        raise ValueError(
            'Series needs an outline for every episode'
        )

    decisions = plan.get('decision_parts')

    if (
        not isinstance(decisions, list)
        or not decisions
        or any(type(p) is not int for p in decisions)
    ):
        raise ValueError(
            'Invalid decision parts'
        )

    decisions = sorted(set(decisions))

    if decisions[0] not in (1, 2) or decisions[-1] >= total:
        raise ValueError(
            'Decision points must begin early '
            'and end before finale'
        )

    if any(
        b - a not in (2, 3)
        for a, b in zip(
            decisions,
            decisions[1:]
        )
    ):
        raise ValueError(
            'Decision points must be spaced 2-3 parts apart'
        )

    plan['decision_parts'] = decisions

    return plan


def _make_episode(state, part):
    plan = state['series_plan']
    total = plan['total_parts']

    is_choice = part in plan['decision_parts']
    is_finale = part == total

    prior = state.get('episodes', [])

    previous_choice = (
        prior[-1].get('selected_option')
        if prior else None
    )

    previous_options = (
        prior[-1].get('options')
        if prior else None
    )

    continuation = (
        f'The previous part ended with A/B. '
        f'The predetermined AI story path is '
        f'{previous_choice}. '
        'Acknowledge that path without claiming '
        'that real viewers voted.'
        if previous_choice
        else 'Continue the established plot.'
    )

    episode = _ask_ai(
        'You are the showrunner of a serialized '
        'American YouTube Shorts mystery. '

        'Write in natural American English with '
        'believable dialogue and escalating tension. '

        'Respect the provided series bible, names, '
        'visual identities, clues, past events and '
        'the preplanned mystery solution. '
        'Do not contradict canon. '

        'NARRATION STYLE: '

        'Write for a young, expressive, emotionally '
        'engaging American male storyteller. '

        'The first sentence must immediately create '
        'curiosity, shock, danger or suspense. '

        'Never start with a generic introduction. '
        'Avoid slow documentary narration. '
        'Avoid robotic or overly formal sentences. '

        'Use short, punchy sentences, natural '
        'conversational rhythm and believable dialogue. '

        'Build suspense through unexpected discoveries, '
        'emotional reactions and escalating stakes. '

        'Make the audience want to hear the next sentence. '

        'FISH AUDIO S3 PRO VOICE DIRECTIONS: '

        'Add short inline emotional direction tags '
        'inside narration and recap. '

        'Use square brackets for emotional directions. '

        'Examples include: '
        '[intrigued], '
        '[emphasis], '
        '[whispering], '
        '[shocked], '
        '[fearful], '
        '[angry], '
        '[urgent], '
        '[excited], '
        '[soft], '
        '[dramatic emphasis], '
        '[relieved], '
        '[quietly]. '

        'Use approximately 4 to 8 emotional direction '
        'changes per episode, only where appropriate. '

        'Start with a strong emotional hook. '
        'Use quieter delivery for mysterious discoveries. '
        'Use urgency when danger increases. '
        'Use shock or dramatic emphasis for revelations. '
        'Use natural dialogue when characters speak. '

        'Avoid shouting throughout the entire story. '
        'Avoid excessive whispering. '
        'Avoid repetitive emotional directions. '
        'Avoid exaggerated pauses between every sentence. '

        'Do not include emotional tags in titles, '
        'summaries, visual beats or A/B option text. '

        'Emotional direction tags are not spoken words. '

        'Return keys: '
        'episode_title (string), '
        'recap (string, 0 words for part 1, otherwise '
        'a short recap of at most 10 words), '
        'narration (string, approximately 100-120 '
        'spoken words excluding recap, emotional '
        'direction tags and options), '
        'summary (string, 1-3 sentences of new canon), '
        'visual_beats (array of exactly 8 short '
        'scene descriptions), '
        'options (object with A and B strings if this '
        'is a decision part, otherwise null). '

        'When a previous A/B was offered, briefly '
        'acknowledge the AI-selected branch as the '
        'path this story follows. '

        'NEVER claim viewers voted, that votes were '
        'counted, or that a majority chose it. '

        'Only include an A/B question when '
        'is_choice_part=true. '

        'Each option should be narratively plausible '
        'and distinct. '

        'Do not repeat the A/B options inside narration; '
        'they will be appended separately. '

        'For non-finale episodes, end with a strong '
        'unresolved discovery or cliffhanger. '

        'Finale must resolve the central mystery and '
        'must NOT contain a cliffhanger or A/B options. '

        'Total spoken words including recap and choices must be 100-140. '
        'Keep each choice under 7 words. Use deliberate pauses at revelations. '
        'Use only [soft], [whispering], [emphasis], [angry], [sad], [breathy], [excited] tags. '
        'Return also scene_weights (8 positive numbers proportional to spoken duration), '
        'camera_moves (8 values chosen from push, pull, left, right, up, down, hold), '
        'and sound_cues (8 values chosen from none, wind, heartbeat, tick, knock). '
        'Visual beats must follow narration chronologically, with close-ups and reaction shots. '
        'Do not mention AI, voice directions or '
        'instructions in spoken narration.',

        {
            'series_plan': plan,
            'part': part,
            'is_choice_part': is_choice,
            'is_finale': is_finale,
            'continuation_instruction': continuation,
            'previous_options': previous_options,
            'previous_selected_option': previous_choice,
            'previous_episodes': prior,
            'episode_outline': plan['episode_outline'][part - 1]
        },
        max_tokens=3500
    )

    for key in (
        'episode_title',
        'narration',
        'summary'
    ):
        _require_text(
            episode,
            key
        )

    if part > 1:
        _require_text(
            episode,
            'recap'
        )

    else:
        episode['recap'] = ''

    if (
        not isinstance(
            episode.get('visual_beats'),
            list
        )
        or len(episode['visual_beats']) != 8
    ):
        raise ValueError(
            'Expected 8 visual beats'
        )

    def spoken_count(candidate):
        options = candidate.get('options') or {}
        text = ' '.join([candidate.get('recap', '') if part > 1 else '',
                         candidate['narration']])
        if is_choice:
            text += (' What should happen next? A: ' + str(options.get('A', ''))
                     + ' Or B: ' + str(options.get('B', '')) + ' Comment A or B.')
        return len(re.sub(r'\[[^\]]+\]', '', text).split())

    def valid_candidate(candidate):
        try:
            for key in ('episode_title', 'narration', 'summary'):
                _require_text(candidate, key)
            if part > 1:
                _require_text(candidate, 'recap')
            if not isinstance(candidate.get('visual_beats'), list) or len(candidate['visual_beats']) != 8:
                return False
            if is_choice:
                options = candidate.get('options')
                if not isinstance(options, dict) or any(not isinstance(options.get(k), str) or not options[k].strip() for k in ('A', 'B')):
                    return False
            return True
        except (ValueError, TypeError, KeyError):
            return False

    if not valid_candidate(episode):
        raise ValueError('Invalid initial episode structure')
    if part == 1:
        episode['recap'] = ''
    if not is_choice:
        episode['options'] = None
    best = episode
    for attempt in range(4):
        count = spoken_count(best)
        if 100 <= count <= 140:
            break
        overhead = count - len(re.sub(r'\[[^\]]+\]', '', best['narration']).split())
        target = max(35, 120 - overhead)
        print(f'Spoken words: {count}; revision {attempt + 1}/4; narration target: {target}', flush=True)
        revised = _ask_ai(
            'Rewrite ONLY the narration as a concise spoken script. Return a JSON object '
            'with exactly one key: narration. Match target_narration_words closely. '
            'Preserve every essential clue, event, chronological order and ending. '
            'Do not repeat recap or choices. Use only [soft], [whispering], [emphasis], '
            '[angry], [sad], [breathy], [excited] as optional emotion tags. '
            'Tags do not count as words.',
            {'narration': best['narration'], 'summary': best['summary'],
             'target_narration_words': target, 'is_finale': is_finale},
            max_tokens=1000)
        narration = revised.get('narration')
        if not isinstance(narration, str) or not narration.strip():
            print('Revision missing narration; retrying', flush=True)
            continue
        candidate = dict(best, narration=narration.strip())
        revised_count = spoken_count(candidate)
        print(f'Revised spoken words: {revised_count}', flush=True)
        if abs(revised_count - 120) < abs(count - 120):
            best = candidate
    if not 90 <= spoken_count(best) <= 150:
        raise ValueError(f'Episode outside safe spoken word budget: {spoken_count(best)}; no upload')
    episode = best
    print(f'Accepted spoken words: {spoken_count(episode)}', flush=True)
    if part == 1:
        episode['recap'] = ''

    if is_choice:
        options = episode.get('options')

        if (
            not isinstance(options, dict)
            or any(
                not isinstance(options.get(k), str)
                or not options[k].strip()
                for k in ('A', 'B')
            )
        ):
            raise ValueError(
                'Choice episode needs A and B'
            )

        decision = _ask_ai(
            'Choose the option that produces the '
            'strongest coherent suspense, mystery '
            'and payoff while remaining consistent '
            'with the fixed series ending. '

            'Return keys selected_option '
            '(exactly A or B), rationale (short string). '

            'Do NOT pretend to count audience votes.',

            {
                'series_plan': plan,
                'part': part,
                'episode_summary': episode['summary'],
                'options': options,
                'recent_episodes': prior[-3:]
            },

            max_tokens=400
        )

        selected = decision.get(
            'selected_option'
        )

        if selected not in ('A', 'B'):
            raise ValueError(
                'AI decision must be A or B'
            )

        episode['selected_option'] = selected

        episode['decision_rationale'] = _require_text(
            decision,
            'rationale'
        )

    else:
        episode['options'] = None
        episode['selected_option'] = None

    episode['part'] = part
    episode['series_id'] = state['series_id']
    episode['series_title'] = plan['title']
    episode['is_finale'] = is_finale

    return episode


def generate_next(state=None):
    """
    Return episode and next_state.

    Persist continuity only after successful upload.
    This function never overwrites story_state.json.
    """

    original = (
        load_state()
        if state is None
        else state
    )

    state = json.loads(
        json.dumps(original)
    )

    part = int(
        state.get('next_part', 1)
    )

    if part == 1:
        state['series_id'] = int(
            state.get('series_id', 0)
        ) + 1

        state['series_plan'] = _new_series(
            state['series_id']
        )

        state['episodes'] = []

    elif not isinstance(
        state.get('series_plan'),
        dict
    ):
        raise ValueError(
            'Missing series_plan for continuation'
        )

    total = state['series_plan']['total_parts']

    if not 1 <= part <= total:
        raise ValueError(
            f'Invalid part {part} for '
            f'{total}-part series'
        )

    episode = _make_episode(
        state,
        part
    )

    state['episodes'].append({
        'part': part,
        'episode_title': episode['episode_title'],
        'summary': episode['summary'],
        'options': episode['options'],
        'selected_option': episode['selected_option']
    })

    state['last_completed_part'] = part

    state['next_part'] = (
        1 if part == total
        else part + 1
    )

    return episode, state


def write_draft(
    episode,
    next_state,
    directory=OUTPUT_DIR
):
    """
    Write candidate episode files and emotional script.

    Do not overwrite story_state.json.
    """

    directory = Path(directory)

    directory.mkdir(
        parents=True,
        exist_ok=True
    )

    (directory / 'episode.json').write_text(
        json.dumps(
            episode,
            indent=2,
            ensure_ascii=False
        ),
        encoding='utf-8'
    )

    (directory / 'next_state.json').write_text(
        json.dumps(
            next_state,
            indent=2,
            ensure_ascii=False
        ),
        encoding='utf-8'
    )

    recap = episode.get(
        'recap',
        ''
    ).strip()

    narration = episode['narration'].strip()

    if recap and not re.search(
        r'\[[^\]]+\]',
        recap
    ):
        recap = '[soft] ' + recap

    if not re.search(
        r'\[[^\]]+\]',
        narration
    ):
        narration = (
            '[soft] '
            + narration
        )

    spoken = '\n\n'.join(
        filter(
            None,
            [recap, narration]
        )
    )

    if episode['options']:
        spoken += (
            '\n\n[emphasis] What should happen next? '
            '\n[soft] A: '
            + episode['options']['A']
            + '\nOr B: '
            + episode['options']['B']
            + '\n[excited] Comment A or B.'
        )

    (directory / 'script.txt').write_text(
        spoken,
        encoding='utf-8'
    )

    clean_script = re.sub(
        r'\[[^\]]+\]',
        '',
        spoken
    )

    clean_script = re.sub(
        r'[ \t]+',
        ' ',
        clean_script
    ).strip()

    (directory / 'script_clean.txt').write_text(
        clean_script,
        encoding='utf-8'
    )

    word_count = len(
        clean_script.split()
    )

    emotion_count = len(
        re.findall(
            r'\[[^\]]+\]',
            spoken
        )
    )

    print(
        f'Spoken words: {word_count}',
        flush=True
    )

    print(
        f'Emotional directions: {emotion_count}',
        flush=True
    )

    return spoken


if __name__ == '__main__':
    episode, state = generate_next()

    write_draft(
        episode,
        state
    )

    print(
        f"DRAFT READY: "
        f"Series {episode['series_id']} | "
        f"{episode['series_title']} | "
        f"Part {episode['part']}"
    )

    print(
        'Not uploaded; story_state.json unchanged.'
    )
