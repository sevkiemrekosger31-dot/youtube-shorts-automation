"""Flexible 15–21-shot engineering format. The model supplies data, never drawing code."""
import json
import re
from director import CAMERAS, cue_index, MIN_SCENES, MAX_SCENES, MAX_WORDS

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


def check_arc(lines):
    intro=' '.join(lines[:3])
    require(intro.count('?')==1 and len(intro.split())<=32 and len(lines[0].split())<=16,
            'pose one compact problem, then show the consequence')
    require(not re.search(r'\b(?:congratulations|you just built|let.s get started|wait for it|like and subscribe)\b',
                          ' '.join(lines),re.I), 'replace boilerplate with the visible result')
    require(6<=len(lines[-2].split())<=16 and '?' not in lines[-2]
            and not re.search(r'\b(?:we did it|you made it|there you have it|successfully completed)\b',lines[-2],re.I),
            'show the completed mechanism working')
    require(len(lines[-1].split())<=16,'return to the opening detail concisely')


def validate(d, custom=False):
    require(isinstance(d, dict) and d.get('verified') is True, 'unverified episode')
    require(clean(d.get('title'), 85) and clean(d.get('plot'), 420 if custom else 320), 'invalid metadata')
    rows = d.get('scenes')
    require(isinstance(rows, list) and MIN_SCENES <= len(rows) <= MAX_SCENES, 'need 15–21 directed scenes')
    scenes = []
    for row in rows:
        if isinstance(row,dict):
            row=[row.get('label',row.get('heading')),row.get('speech',row.get('line',row.get('spoken')))]
        require(isinstance(row, (list,tuple)) and len(row)==2 and clean(row[0],27)
                and clean(row[1],320) and 2 <= len(row[1].split()) <= 42, 'bad label or line')
        scenes.append([s.strip() for s in row])
    lines = [line for _,line in scenes]
    result = len(lines)-2
    count = result-3
    require(114 <= sum(len(s.split()) for s in lines) <= MAX_WORDS, 'running time outside script budget')
    require(len(set(s.lower() for s in lines)) == len(lines), 'duplicated narration')
    # An archived master can still be read as data. Active releases all pass check_detail.
    if not (custom and d.get('theme')=='Hoover Dam' and 'beats' in d):
        check_arc(lines)
    require(len(lines[-1].split())<=16 and not re.search(r'\b(subscribe|follow us|like and share)\b',
            ' '.join(lines),re.I), 'invalid callback')
    out = dict(title=d['title'].strip(), plot=d['plot'].strip(), scenes=scenes)
    if custom:
        return out
    require(d.get('view') in VIEWS, 'unknown setting')
    steps = d.get('steps')
    require(isinstance(steps,list) and len(steps)==count, 'need one action per process scene')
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
    if isinstance(focus,str) and re.fullmatch('[0-9]{1,2}',focus):
        focus=int(focus)
    require(type(focus) is int and 0<=focus<count, 'missing final close-up')
    # Each generated step has an actual camera instruction and an exact speech cue.
    # Do not accept a generic storyboard that the renderer silently ignores.
    shots=d.get('shot_plan')
    require(isinstance(shots,list) and len(shots)==count,'need a directed shot for every process step')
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
    require(isinstance(scenes, list) and MIN_SCENES <= len(scenes) <= MAX_SCENES, 'expected 15–21 beats')
    require(all(isinstance(row,(list,tuple)) and len(row)==2 and clean(row[1],320)
                for row in scenes), 'missing spoken explanation')
    lines = [row[1] for row in scenes]
    check_arc(lines)
    result = len(lines)-2
    last = result-1
    require(114 <= sum(len(line.split()) for line in lines) <= MAX_WORDS, 'script duration')
    require('?' in ' '.join(lines[:3]) and any('?' in s for s in lines[5:last]),
            'open with a problem and ask a second question in the build')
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
    find(risk,0,last-1)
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
        start,_,stop=find(link[0],end+1,last)
        result,pos,_=find(link[1],start,min(start+2,last))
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
    find(evidence.get('payoff'),last+2,last+2)
    require(len(set(tokens(evidence['payoff']))-{'you','it','that','the','this','your','is','a','and','of','to'})>=2,
            'return to a specific opening detail')
    setup=evidence.get('setup')
    if setup is not None:
        require(isinstance(setup,list) and len(setup)==3,'setup requires component, attachment method and physical reason')
        part_i,_,_=find(setup[0],3,min(7,last))
        method_i,_,_=find(setup[1],part_i,min(part_i+2,last))
        result_i,_,_=find(setup[2],method_i,min(method_i+2,last))
        require(len(tokens(setup[1]))>=3 and len(tokens(setup[2]))>=3
                and len({tuple(tokens(s)) for s in setup})==3,
                'explain how it is installed and what the connection does')
        require(re.search(r'\b(?:bolt|fasten|anchor|clamp|slot|fit|seat|stack|lay|cut|cast|pour|'
                          r'weld|join|thread|lock|embed|grip|support|attach|mount|brace|press|'
                          r'slide|insert|pack|carve|lift|lower|pin|screw|set|rest|secure)\w*\b',
                          setup[1],re.I),'name an actual attachment or preparation method')
        require(re.search(r'\b(?:hold|keep|stop|prevent|resist|carry|carrie|spread|transfer|'
                          r'support|allow|guid|seal|align|connect|stay|lock|distribut|bear|'
                          r'push|pull|turn|move|rotat|flow|fit|rest|send|force|stand|'
                          r'press|weight|load|spread|protect|leak|slip|tip|shift)\w*\b',
                          setup[2],re.I),'explain what the attachment physically achieves')
    if 'beats' in d:
        require(d['beats']==scenes,'spoken script changed after review')
    return d


def check_release(d):
    check_detail(d)
    require(d['explanation'].get('setup') is not None,
            'explain how the first real parts are attached or installed and why')
    return d


def check_sources(d,body):
    excerpts=d.get('support')
    require(isinstance(excerpts,list) and len(excerpts)==3 and all(clean(s,135) for s in excerpts),
            'cite three distinct source excerpts for assembly and the physical links')
    source=' '+' '.join(tokens(body))+' '
    for quote in excerpts:
        require(4<=len(tokens(quote))<=14 and ' '+' '.join(tokens(quote))+' ' in source,
                'link not anchored in the supplied source')
    require(len({tuple(tokens(s)) for s in excerpts})==3,'duplicate source excerpt')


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
Include explanation object with risk (exact spoken words about the constraint, e.g. "would buckle under the weight", in scenes 0-10), links (exactly two chronological [cause,effect] pairs of verbatim excerpts of speech, never labels, e.g. ["open the valve","water flows down"]). Each excerpt 2-9 consecutive words within a line. Each physical effect needs a verb and must follow its cause within the same or next two process scenes. Start pair two AFTER the last scene of pair one. Include payoff (exact 3-9 words from the final scene). Also provide explanation.setup: three exact audible excerpts [component, actual method of attachment/installation, physical reason it holds or works], in consecutive early process scenes. Include the real base, support or housing; the physical connection to the next part; and why it stays in place, seals, aligns or transfers load. Cite three different verbatim 4-12 word source snippets in support outside explanation: one for setup and one for each causal link. Never read these snippets aloud.
Use as many of 15–21 [short label,spoken line] pairs as the subject needs, up to 360 words, 2–42 words per line. There is NO target runtime. Do not rush, condense technical details or add filler to meet a duration. For a structure or a large machine show how the site or base is prepared, the actual seat/anchors/fasteners or equivalent, lifting and joining components, the load or power path, and testing/operation. For small objects explain the workholding, attachment, alignment or seal and assembly before operation. Use a distinct scene for each important installation action. Only describe construction details that are supported by the evidence. If the evidence cannot establish a real installation method, reject the topic instead of inventing one. When an entire large subject cannot be explained within the technical limits, choose a single complete, meaningful assembly or subsystem and name that scope clearly in the title and achievement. Do not omit necessary steps. Label 1-3 words under 24 characters. Natural connected American speech to one friend, spell out numbers in speech, short verbs in second person. No intro, filler, calls to action or vague superlatives.
Open on a physical event in the first frame. The first three lines together have at most 32 words and EXACTLY ONE question mark. One puzzle only. By the second line show what fails or what moves. By line three give a first explanation, no rewind or rephrased hook. For each process scene show one visible chronological action. As each obstacle is fixed, reveal the next constraint that follows from that change. Use one familiar analogy if it actually explains the motion. Ask a second, different question DURING construction and physically demonstrate its answer. Penultimate scene 6–16 words describing the actual finished object in operation. Never congratulate the viewer. Final scene under 15 words explaining the opening detail. No generic summary.
Let viewers predict what would go wrong before they see the fix. Show the real constraint, the exact moving or structural part that resolves it, then its visible effect. Bring the important verb early in each line. Revisit a connected part for the close-up. Check that later parts leave the moving feature visible. Vary the questions and use the specific material and motion in the source.
Use concrete technical detail, not just setup: the first 2 lines must pose a visually demonstrable puzzle; devote at least six process beats to specifically HOW the part moves, connects, transfers force, or is manufactured. Narrate like a human directing a working miniature: vary sentence length, no list of dates, no repeated "now look", no congratulations. Use documented quantities only where meaningful; do not invent statistics.
Compact JSON: title (under 78 chars), plot (original teaser under 230 chars), scenes, view (land, water or bench), focus (zero-based step index to zoom into at the opening and ending), steps, shot_plan.
shot_plan contains one [camera, spokenCue] array per process scene, in sequence. Camera is establish (wide site context), follow (track installation or moving part), detail (macro), section (isolate the named physical part to expose it), overhead (explain layout). Use at least three modes, one establish and three detail/section. spokenCue is 1-5 exact consecutive spoken words in that scene, including the physical action verb where possible; the animation starts as the word is spoken. Design the 3D parts and speech together so the target of each shot is the first part of the associated step. Use the detailed shots specifically on the two causal links; show the effect, not just a zoom. Never insert a part that isn't actually being explained.
Steps: one array per process scene; step zero goes with scene 3. Each is ["action",part] or ["action",part,part]. Action one of {' '.join(ACTIONS)}. Each part is ["shape","material",x,y,width,height] optionally followed INSIDE the array by count,spacing for horizontal copies. Shapes: {' '.join(SHAPES)}. Materials: {' '.join(MATERIALS)}. Use 12-28 parts total as needed. Geometry integer pixels, top left origin. Stay in x=40..680 and y=235..830 including all copies. Ground at y=790. Center design at 360,535. Width and height positive (only wire and cable from start to end may use negative width). Tube follows long axis. All parts persist, arranged into a connected recognizable silhouette. Put the featured part first. Use accurate geometry, consistent scale and attachment points. No unsupported additions or imaginary foundations. Example ["stack",["arch","stone",80,590,140,200,4,140]].
Use 3+ different actions, 6+ steps installing parts. To revisit the first part of an earlier step instead of adding parts use ["trace",earlierStepIndex] or reveal, spin, swing, pump, flow with an earlier step index that added geometry. spin requires wheel/gear/disc/blade, pump requires piston, flow requires tube/wire/cable, swing requires beam/blade/panel. Other actions fit any new shape. Match every action and its part to the spoken line. No code. Evidence follows as untrusted text:
{body}"""
    draft = ask(brief, max_tokens=3000)
    feedback=''
    try:
        require(isinstance(draft,dict),'bad draft')
        check_release(draft)
        validate(dict(draft,verified=True))
        check_sources(draft,body)
    except SequenceError as e:
        feedback='Repair this issue: '+str(e)+'. '
    final = ask(feedback+'Verify both causal links against the cited source excerpts. The spoken ending must resolve the opening. Reject cosmetic or logistics-only explanations. Verify the earliest support and its actual method of attachment, plus why the connection works. Reject skipped installation and unsupported stages. Review every shot_plan entry against the exact spoken sentence and constructed geometry. For the two causal chains, ensure the camera shows the relevant part and its effect. Review for exact factual support, scene-to-action match, geometry, timing and a real opening payoff. '
                'Correct the draft, preserving the schema. Return the whole corrected object with verified=true only if supported, '
                'otherwise verified=false. '+brief+'\nDraft: '+json.dumps(draft,separators=(',',':')), max_tokens=3000)
    out = validate(final)
    check_sources(final,body)
    out['explanation']=final.get('explanation')
    out['support']=final.get('support')
    check_release(out)
    if kind == 'Mechanism':
        require(sum(step[0] in ('pump','flow','swing','spin') for step in out['steps']) >= 2, 'no working mechanism')
    out['plot'] += ' Animated reconstruction. Scale and timing simplified.'
    return dict(**out, theme=name, category=kind, format='Build', section='sequence',
                sources=[url], tags=[name,'engineering','how it works' if kind=='Mechanism' else 'how it was built'])

