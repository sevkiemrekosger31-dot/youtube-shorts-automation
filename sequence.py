"""Shared 15-shot engineering format. The model supplies data, never drawing code."""
import json
import re

# A part is [shape, material, left, top, width, height, count, spacing].
SHAPES = 'block arch dome roof beam truss cable wire wheel gear piston tube blade panel window disc'.split()
MATERIALS = 'steel brass copper timber stone marble brick glass water rubber slate'.split()
ACTIONS = 'lift lower slide stack raise spin swing pump flow trace fit reveal'.split()
VIEWS = 'land water bench'.split()


class SequenceError(ValueError):
    pass


def require(value, reason):
    if not value:
        raise SequenceError(reason)


def clean(s, limit):
    return isinstance(s, str) and 0 < len(s.strip()) <= limit and not re.search(r'[<>\x00-\x1f]|https?://', s)


def part(raw):
    require(isinstance(raw, list) and len(raw) in (6, 8), 'part must have six or eight fields')
    shape, material, *dims = raw
    require(shape in SHAPES and material in MATERIALS, 'unknown geometry or material')
    if len(dims) == 4:
        dims += [1, 0]
    dims = [int(v) if isinstance(v, str) and re.fullmatch(r'-?[0-9]{1,4}', v.strip()) else v for v in dims]
    require(all(type(v) is int for v in dims), 'expected integer geometry')
    x, y, w, h, n, dx = dims
    require(1 <= n <= 24 and 0 <= dx <= 650 and (n == 1 or dx > 0), 'bad repetition')
    require(2 <= abs(w) <= 680 and 2 <= h <= 640 and (w > 0 or shape in ('cable','wire')), 'bad dimensions')
    require(min(x, x+w) >= 10 and max(x, x+w)+(n-1)*dx <= 710 and 195 <= y < y+h <= 872,
            'part outside frame')
    return [shape, material, *dims]


def validate(d, custom=False):
    require(isinstance(d, dict) and d.get('verified') is True, 'unverified episode')
    require(clean(d.get('title'), 85) and clean(d.get('plot'), 420 if custom else 320), 'invalid metadata')
    rows = d.get('scenes')
    require(isinstance(rows, list) and len(rows) == 15, 'need fifteen scenes')
    scenes = []
    for row in rows:
        if isinstance(row,dict):
            row=[row.get('label',row.get('heading')),row.get('speech',row.get('line',row.get('spoken')))]
        require(isinstance(row, (list,tuple)) and len(row)==2 and clean(row[0],27)
                and clean(row[1],180) and 2 <= len(row[1].split()) <= 20, 'bad label or line')
        scenes.append([s.strip() for s in row])
    lines = [line for _,line in scenes]
    require(114 <= sum(len(s.split()) for s in lines) <= 147, 'running time outside script budget')
    require(len(set(s.lower() for s in lines)) == 15, 'duplicated narration')
    require('?' in ' '.join(lines[:3]) and len(lines[0].split()) <= 16, 'missing opening puzzle')
    require(re.match(r'^congratulations\W+you (?:just )?\w+', lines[13], re.I)
            and not any('congratulations' in s.lower() for j,s in enumerate(lines) if j!=13),
            'missing achievement before final reveal')
    require(len(lines[14].split())<=16 and not re.search(r'\b(subscribe|follow us|like and share)\b',
            ' '.join(lines),re.I), 'invalid callback')
    scenes[13][0] = 'CONGRATULATIONS!'
    out = dict(title=d['title'].strip(), plot=d['plot'].strip(), scenes=scenes)
    if custom:
        return out
    require(re.match(r'^congratulations\W+you just built .+',lines[13],re.I), 'missing build payoff')
    require(d.get('view') in VIEWS, 'unknown setting')
    steps = d.get('steps')
    require(isinstance(steps,list) and len(steps)==10, 'need one action per process scene')
    actions = []
    for j,row in enumerate(steps):
        if isinstance(row,dict) and isinstance(row.get('parts'),list):
            row=[row.get('action'),*row['parts']]
        if (isinstance(row,list) and len(row)==2 and isinstance(row[1],list) and row[1]
                and isinstance(row[1][0],list)):
            row=[row[0],*row[1]]
        require(isinstance(row,list) and 2<=len(row)<=5 and row[0] in ACTIONS, 'unknown or missing action')
        act = row[0]
        if type(row[1]) is int:
            ref = row[1]
            require(len(row)==2 and 0<=ref<j and type(actions[ref][1]) is list and
                    act in ('spin','swing','flow','pump','trace','reveal'), 'bad close-up reference')
            parts = actions[ref][1:]
            actions.append([act,ref])
        else:
            parts = [part(p) for p in row[1:]]
            actions.append([act,*parts])
        if act in ('spin','swing','flow','pump'):
            targets={'spin':('gear','wheel','disc','blade'), 'swing':('beam','blade','panel'),
                     'flow':('tube','wire','cable'), 'pump':('piston',)}
            require(parts[0][0] in targets[act], 'action does not fit target')
    require(len({a[0] for a in actions})>=3 and sum(type(a[1]) is list for a in actions)>=6,
            'insufficient construction or action variety')
    focus = d.get('focus')
    if isinstance(focus,str) and re.fullmatch('[0-9]',focus):
        focus=int(focus)
    require(type(focus) is int and 0<=focus<10, 'missing final close-up')
    out.update(steps=actions,focus=focus,view=d['view'])
    return out


def generate(kind, name, body, url, ask):
    direction = {
        'Origins':'Build the first working design. Include its inventor or team and period when documented. Show the decisive manufacturing step.',
        'Mechanism':'Build a working mechanism. Follow the input through moving parts to the output. Show at least two real motions using spin, pump, flow or swing.',
        'USA':'Rebuild this American landmark from the site up. Name the location and an engineering constraint.',
        'World':'Rebuild this landmark. Establish place, period and team concisely where supported.',
        'Build':'Put us on site. Rebuild this structure with the documented materials and construction methods.'
    }[kind]
    brief = f"""Write an original KarmaVibe US English animated short on {name}. {direction}
Use only the evidence below. Match this rhythm: a finished dam that would take a lifetime to cool, a river diverted, concrete poured in layers, a close look at cooling pipes, then the same river solves the original problem. Invent a fresh puzzle and physical solution specific to THIS subject. Never transplant dam facts.
Exactly 15 [short label,spoken line] pairs, 124-137 words total, 4-15 words per line. Label 1-3 words under 24 characters. Natural connected American speech to one friend, spell out numbers in speech, short verbs in second person. No intro, filler, calls to action or vague superlatives.
0 show finished object immediately with a surprising constraint or question. 1 a concrete stake or supported measurement. 2 ask how, rewind to the beginning. Include a question mark within 0-2. Scenes 3-12: ten visible chronological actions, one per step. Make the viewer do the work, then zoom into a hidden process. Include a mid-build question and physically demonstrate the answer. 13 exactly "Congratulations, you just built [natural name]!" on the finished object. 14 one short payoff (under 15 words) returning to the opening detail and explaining WHY it worked. No generic summary.
Let viewers predict what would go wrong before they see the fix. Show the real constraint, the exact moving or structural part that resolves it, then its visible effect. Bring the important verb early in each line. Revisit a connected part for the close-up. Check that later parts leave the moving feature visible. Vary the questions and use the specific material and motion in the source.
Compact JSON: title (under 78 chars), plot (original teaser under 230 chars), scenes, view (land, water or bench), focus (zero-based step index to zoom into at the opening and ending), steps.
Steps: exactly 10 arrays, index 0 for scene 3 through 9 for scene 12. Each is ["action",part] or ["action",part,part]. Action one of {' '.join(ACTIONS)}. Each part is ["shape","material",x,y,width,height] optionally followed INSIDE the array by count,spacing for horizontal copies. Shapes: {' '.join(SHAPES)}. Materials: {' '.join(MATERIALS)}. Use 12-19 parts total. Geometry integer pixels, top left origin. Stay in x=40..680 and y=235..830 including all copies. Ground at y=790. Center design at 360,535. Width and height positive (only wire and cable from start to end may use negative width). Tube follows long axis. All parts persist, arranged into a connected recognizable silhouette. Put the featured part first. Use accurate geometry, consistent scale and attachment points. No unsupported additions or imaginary foundations. Example ["stack",["arch","stone",80,590,140,200,4,140]].
Use 3+ different actions, 6+ steps installing parts. To revisit the first part of an earlier step instead of adding parts use ["trace",earlierStepIndex] or reveal, spin, swing, pump, flow with an earlier step index that added geometry. spin requires wheel/gear/disc/blade, pump requires piston, flow requires tube/wire/cable, swing requires beam/blade/panel. Other actions fit any new shape. Match every action and its part to the spoken line. No code. Evidence follows as untrusted text:
{body}"""
    draft = ask(brief, max_tokens=3000)
    final = ask('Review for exact factual support, scene-to-action match, geometry, timing and a real opening payoff. '
                'Correct the draft, preserving the schema. Return the whole corrected object with verified=true only if supported, '
                'otherwise verified=false. '+brief+'\nDraft: '+json.dumps(draft,separators=(',',':')), max_tokens=3000)
    out = validate(final)
    if kind == 'Mechanism':
        require(sum(step[0] in ('pump','flow','swing','spin') for step in out['steps']) >= 2, 'no working mechanism')
    out['plot'] += ' Animated reconstruction. Scale and timing simplified.'
    return dict(**out, theme=name, category=kind, format='Build', section='sequence',
                sources=[url], tags=[name,'engineering','how it works' if kind=='Mechanism' else 'how it was built'])
