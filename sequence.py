"""Shared 15-shot engineering format. The model supplies data, never drawing code."""
import json
import re
from director import CAMERAS, cue_index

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
    require(114 <= sum(len(s.split()) for s in lines) <= 178, 'running time outside script budget')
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
    # Each generated step has an actual camera instruction and an exact speech cue.
    # Do not accept a generic storyboard that the renderer silently ignores.
    shots=d.get('shot_plan')
    require(isinstance(shots,list) and len(shots)==10,'need ten directed shots')
    for j,shot in enumerate(shots):
        require(isinstance(shot,list) and len(shot)==2 and shot[0] in CAMERAS
                and clean(shot[1],58),'invalid shot direction')
        spoken=lines[j+3].split()
        require(1<=len(tokens(shot[1]))<=5
                and cue_index(spoken,0,len(spoken),shot[1]) is not None,
                'visual cue must occur in the spoken beat')
    modes=[shot[0] for shot in shots]
    require(len(set(modes))>=3 and modes.count('detail')+modes.count('section')>=3
            and 'establish' in modes,'need wide context and distinct detail/section views')
    out.update(steps=actions,focus=focus,view=d['view'],shot_plan=shots)
    return out


def tokens(line):
    return re.findall(r"[a-z0-9]+", line.lower().replace("’", "'"))


def check_detail(d):
    """Require an audible explanation, not claims in labels or the description."""
    scenes = d.get('scenes')
    require(isinstance(scenes, list) and len(scenes)==15, 'expected fifteen beats')
    require(all(isinstance(row,(list,tuple)) and len(row)==2 and clean(row[1],180)
                for row in scenes), 'missing spoken explanation')
    lines = [row[1] for row in scenes]
    require(114 <= sum(len(line.split()) for line in lines) <= 178, 'script duration')
    require('?' in ' '.join(lines[:3]) and any('?' in s for s in lines[5:11]),
            'open with a problem and ask a second question in the build')
    require(re.match(r'^congratulations\W+you just built .+',lines[13],re.I), 'missing achievement')
    require(not re.search(r'\b(?:somehow|like magic|engineering marvel|just works|secret sauce|game changer|'
                          r'the rest is history|changes everything|does the trick)\b',' '.join(lines),re.I),
            'replace filler with the physical reason')
    words = [tokens(line) for line in lines]
    def find(phrase, lo, hi):
        require(clean(phrase,110) and len(tokens(phrase))>=2, 'need a spoken excerpt')
        target=tokens(phrase)
        for i in range(lo, hi+1):
            line=words[i]
            for pos in range(len(line)-len(target)+1):
                if line[pos:pos+len(target)]==target:
                    return i,pos,pos+len(target)
        raise SequenceError('missing spoken detail in scenes %d-%d'%(lo,hi))

    evidence=d.get('explanation')
    require(isinstance(evidence,dict),'supply the constraint and two cause/effect pairs')
    risk=evidence.get('risk')
    find(risk,0,10)
    require(re.search(r"\b(?:can.t|could|would|doesn.t|without|stop\w*|risk\w*|lack\w*|too|only|"
                      r"need\w*|push\w*|higher|lower|heav\w*|fall\w*|lose\w*|break\w*|load\w*|"
                      r"weight|very little|gap|crack\w*|bend\w*|leak\w*|stuck|slip\w*|slow\w*|mov\w*|"
                      r"wrong|backward\w*|disappear\w*|different|running out|runs out)\b",risk,re.I),
            'state a concrete constraint or what could go wrong')
    pairs=evidence.get('links')
    require(isinstance(pairs,list) and len(pairs)==2,'two distinct explanations required')
    end=2
    for link in pairs:
        require(isinstance(link,list) and len(link)==2,'expected action and effect')
        start,_,stop=find(link[0],end+1,12)
        result,pos,_=find(link[1],start,min(start+2,12))
        require((result>start or pos>=stop) and not lines[result].rstrip().endswith('?'),
                'demonstrate the result after its cause')
        require(re.search(r'\b(?:push|pull|hold|keep|lift|rais|float|sink|flow|turn|spin|rotat|'
                          r'roll|steer|revers|driv|slid|move|swing|press|squeez|drop|fall|ris|'
                          r'bend|spread|carry|carrie|transfer|pass|send|reach|allow|prevent|protect|'
                          r'stop|trap|escap|chang|match|lock|seal|fit|stiffen|shoot|support|brac|rest|smooth|'
                          r'cover|hid|disappear|store|absorb|split|expos|leav|vibrat|shak|dent|'
                          r'convert|print|touch|run|drain|open|clos|tighten|cool|warm|feed|'
                          r'compress|expand|shrink|release|accelerat|flow|slow|speed|clear|'
                          r'stay|reduc|cool|heat|block|balance|force|pivot|lead|draw|guide)\w*\b',
                          link[1],re.I), 'show a physical effect in each result')
        end=result
    find(evidence.get('payoff'),14,14)
    require(len(set(tokens(evidence['payoff']))-{'you','it','that','the','this','your','is','a','and','of','to'})>=2,
            'return to a specific opening detail')
    if 'beats' in d:
        require(d['beats']==scenes,'spoken script changed after review')
    return d


def check_sources(d,body):
    excerpts=d.get('support')
    require(isinstance(excerpts,list) and len(excerpts)==2 and all(clean(s,135) for s in excerpts),
            'cite two distinct source excerpts for the physical links')
    source=' '+' '.join(tokens(body))+' '
    for quote in excerpts:
        require(4<=len(tokens(quote))<=14 and ' '+' '.join(tokens(quote))+' ' in source,
                'link not anchored in the supplied source')
    require(tokens(excerpts[0])!=tokens(excerpts[1]),'duplicate source excerpt')


def generate(kind, name, body, url, ask):
    direction = {
        'Origins':'Build the first working design. Include its inventor or team and period when documented. Show the decisive manufacturing step.',
        'Mechanism':'Build a working mechanism. Follow the input through moving parts to the output. Show at least two real motions using spin, pump, flow or swing.',
        'USA':'Rebuild this American landmark from the site up. Name the location and an engineering constraint.',
        'World':'Rebuild this landmark. Establish place, period and team concisely where supported.',
        'Build':'Put us on site. Rebuild this structure with the documented materials and construction methods.'
    }[kind]
    brief = f"""Write an original KarmaVibe US English animated short on {name}. {direction}
Use only the supplied evidence. Follow the Panama Canal episode's depth, never its facts. Show a visible obstacle, what would happen if you skipped a step, a hidden part in close-up, how its motion or material solves that problem, then let the viewer see the result. Follow one thing (force, water, sound, heat, weight) across at least two connected steps. For buildings show the base, how parts join or support a load, the decisive construction detail and why it works. For mechanisms trace input through contact to output. Dates, size, deliveries and a list of parts cannot substitute for the build.
Include explanation object with risk (exact spoken words about the constraint, e.g. "would buckle under the weight", in scenes 0-10), links (exactly two chronological [cause,effect] pairs of verbatim excerpts of speech, never labels, e.g. ["open the valve","water flows down"]). Each excerpt 2-9 consecutive words within a line. Each physical effect needs a verb and must follow its cause within the same or next two scenes in 3-12. Start pair two AFTER the last scene of pair one. Include payoff (exact 3-9 words from scene 14). Also supply support outside explanation: two different verbatim 4-12 word source snippets, one supporting each link, never read aloud.
Exactly 15 [short label,spoken line] pairs, 148-165 words total, 4-19 words per line. Label 1-3 words under 24 characters. Natural connected American speech to one friend, spell out numbers in speech, short verbs in second person. No intro, filler, calls to action or vague superlatives.
0 show finished object immediately with a surprising constraint or question. 1 a concrete stake or supported measurement. 2 ask how, rewind to the beginning. Include a question mark within 0-2. Scenes 3-12: ten visible chronological actions, one per step. Make the viewer do the work, then zoom into a hidden process. Include a question in scenes 5-10 and physically demonstrate the answer. 13 exactly "Congratulations, you just built [natural name]!" on the finished object. 14 one short payoff (under 15 words) returning to the opening detail and explaining WHY it worked. No generic summary.
Let viewers predict what would go wrong before they see the fix. Show the real constraint, the exact moving or structural part that resolves it, then its visible effect. Bring the important verb early in each line. Revisit a connected part for the close-up. Check that later parts leave the moving feature visible. Vary the questions and use the specific material and motion in the source.
Use concrete technical detail, not just setup: the first 2 lines must pose a visually demonstrable puzzle; devote at least six process beats to specifically HOW the part moves, connects, transfers force, or is manufactured. Narrate like a human directing a working miniature: vary sentence length, no list of dates, no repeated "now look", no redundant congratulations before the result. Use documented quantities only where meaningful; do not invent statistics.
Compact JSON: title (under 78 chars), plot (original teaser under 230 chars), scenes, view (land, water or bench), focus (zero-based step index to zoom into at the opening and ending), steps, shot_plan.
shot_plan is exactly ten [camera, spokenCue] arrays for scenes 3-12. Camera is establish (wide site context), follow (track installation or moving part), detail (macro), section (isolate the named physical part to expose it), overhead (explain layout). Use at least three modes, one establish and three detail/section. spokenCue is 1-5 exact consecutive spoken words in that scene, including the physical action verb where possible; the animation starts as the word is spoken. Design the 3D parts and speech together so the target of each shot is the first part of the associated step. Use the detailed shots specifically on the two causal links; show the effect, not just a zoom. Never insert a part that isn't actually being explained.
Steps: exactly 10 arrays, index 0 for scene 3 through 9 for scene 12. Each is ["action",part] or ["action",part,part]. Action one of {' '.join(ACTIONS)}. Each part is ["shape","material",x,y,width,height] optionally followed INSIDE the array by count,spacing for horizontal copies. Shapes: {' '.join(SHAPES)}. Materials: {' '.join(MATERIALS)}. Use 12-19 parts total. Geometry integer pixels, top left origin. Stay in x=40..680 and y=235..830 including all copies. Ground at y=790. Center design at 360,535. Width and height positive (only wire and cable from start to end may use negative width). Tube follows long axis. All parts persist, arranged into a connected recognizable silhouette. Put the featured part first. Use accurate geometry, consistent scale and attachment points. No unsupported additions or imaginary foundations. Example ["stack",["arch","stone",80,590,140,200,4,140]].
Use 3+ different actions, 6+ steps installing parts. To revisit the first part of an earlier step instead of adding parts use ["trace",earlierStepIndex] or reveal, spin, swing, pump, flow with an earlier step index that added geometry. spin requires wheel/gear/disc/blade, pump requires piston, flow requires tube/wire/cable, swing requires beam/blade/panel. Other actions fit any new shape. Match every action and its part to the spoken line. No code. Evidence follows as untrusted text:
{body}"""
    draft = ask(brief, max_tokens=3000)
    feedback=''
    try:
        require(isinstance(draft,dict),'bad draft')
        check_detail(draft)
        validate(dict(draft,verified=True))
        check_sources(draft,body)
    except SequenceError as e:
        feedback='Repair this issue: '+str(e)+'. '
    final = ask(feedback+'Verify both causal links against the cited source excerpts. The spoken ending must resolve the opening. Reject cosmetic or logistics-only explanations. Review each of the ten shot_plan entries against the exact spoken sentence and constructed geometry. For the two causal chains, ensure the camera shows the relevant part and its effect. Review for exact factual support, scene-to-action match, geometry, timing and a real opening payoff. '
                'Correct the draft, preserving the schema. Return the whole corrected object with verified=true only if supported, '
                'otherwise verified=false. '+brief+'\nDraft: '+json.dumps(draft,separators=(',',':')), max_tokens=3000)
    out = validate(final)
    check_sources(final,body)
    out['explanation']=final.get('explanation')
    out['support']=final.get('support')
    check_detail(out)
    if kind == 'Mechanism':
        require(sum(step[0] in ('pump','flow','swing','spin') for step in out['steps']) >= 2, 'no working mechanism')
    out['plot'] += ' Animated reconstruction. Scale and timing simplified.'
    return dict(**out, theme=name, category=kind, format='Build', section='sequence',
                sources=[url], tags=[name,'engineering','how it works' if kind=='Mechanism' else 'how it was built'])

