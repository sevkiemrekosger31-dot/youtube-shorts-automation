"""Score, material Foley and side-chain ducking, synchronized to the narration take."""
import numpy as np
from scipy.signal import butter, sosfilt
from scipy.io import wavfile
from scipy.ndimage import maximum_filter1d, gaussian_filter1d
from director import cue_index, cutaway, rules

# Land a sound on the named action, including cuts outside the process bar.
# The index is the spoken shot index. Each clip uses one acoustic perspective.
CUES = {
    'burj_piles': {
        1: ('sand','brush'), 3: ('grips','stone'), 4: ('five','tick'), 5: ('drill','auger'), 6: ('pump','pump'),
        7: ('tip','tick'), 8: ('grips','brush'), 9: ('three thousand','stone'), 10: ('testing','hoist'),
    },
    'aqueduct': {
        0: ('water','trickle'), 3: ('stack','stone'), 4: ('blocks','stone'),
        6: ('stack','stone'), 8: ('third','stone'), 9: ('slabs','stone'),
        11: ('downhill','trickle'), 12: ('fountains','jet'), 14: ('river','trickle'),
    },
    'suspension': {
        2: ('wire','brush'), 3: ('fasten','metal'), 4: ('secure','ratchet'),
        5: ('wire','brush'), 6: ('spinning','gear'), 8: ('squeeze','pump'),
        9: ('clamp','metal'), 10: ('lift','hoist'), 11: ('install','metal'),
        14: ('wire','wind'),
    },
    'twins': {
        0: ('windstorm','wind'), 3: ('cast','pump'), 4: ('raise','hoist'),
        6: ('steel','metal'), 7: ('hoist','hoist'), 9: ('tubes','metal'),
        11: ('bearing','gear'), 12: ('sway','wind'),
    },
    'crossing': {
        1: ('trains','rail'), 3: ('cutterhead','drill'), 4: ('rush in','leak'),
        5: ('bulkhead','metal'), 7: ('screw','auger'), 8: ('pistons','piston'),
        9: ('lifted','hoist'), 10: ('bolted','ratchet'), 11: ('slide','brush'),
        12: ('brushes','brush'), 13: ('stopped','seal'), 14: ('pumped','pump'),
        15: ('met','stone'), 17: ('opens','door'),
    },
    'buttress': {
        0: ('spit','jet'), 1: ('water','trickle'), 3: ('stack','stone'),
        4: ('ribs','stone'), 6: ('brace','stone'), 7: ('build','stone'),
        9: ('fit stones','stone'), 11: ('rains','rain'), 12: ('gutter','trickle'),
        13: ('stream','jet'), 14: ('rain','trickle'),
    },
    'press': {
        2: ('paper','paper'), 3: ('wooden','wood'), 4: ('metal','tick'),
        5: ('pieces','ratchet'), 6: ('lock','wood'), 7: ('dab','dab'),
        8: ('lower','paper'), 9: ('handle','creak'), 10: ('presses','wood'),
        11: ('lift','paper'),
    },
    'wind': {
        0: ('wind','wind'), 3: ('excavate','stone'), 4: ('bolts','metal'),
        5: ('concrete','pump'), 6: ('tension','ratchet'), 7: ('lift','hoist'),
        8: ('hoist','hoist'), 9: ('attach','metal'), 10: ('flows','wind'),
        12: ('gear','metal'), 13: ('mesh','ratchet'), 14: ('spins','gear'),
        15: ('second','gear'), 16: ('generator','motor'), 17: ('electrical','motor'),
        18: ('blades','wind'),
    },
    'foil': {
        3: ('shaft','tick'), 4: ('foil','paper'), 5: ('handle','ratchet'),
        6: ('disc','tick'), 7: ('point','tick'), 9: ('denting','brush'),
        10: ('switch','tick'), 11: ('crank','gear'), 12: ('diaphragm','brush'),
    },
    'pelton': {
        3: ('pipe','metal'), 4: ('pressure','trickle'), 5: ('shoots','jet'),
        6: ('shaft','metal'), 7: ('jet','jet'), 9: ('splits','jet'),
        10: ('streams','jet'), 11: ('water','jet'), 12: ('shaft','motor'),
    },
}


def _master(voice,bed,fx,rate):
    """Record the voice unmodified. Move music and effects around its syllables."""
    if not np.isfinite(voice).all() or not np.any(voice):
        raise ValueError('No usable narration')
    # Follow speech at 10 ms resolution. Look ahead across consonants, hold
    # through breaths, then release gradually without amplifying the gaps.
    step=rate//100
    frames=np.pad(voice,(0,(-len(voice))%step)).reshape(-1,step)
    rms=np.sqrt((frames**2).mean(axis=1))
    active=rms[rms>.008]
    reference=max(.018,float(np.median(active)) if active.size else .018)
    speech=np.clip(rms/(.63*reference),0.,1.)
    held=maximum_filter1d(speech,size=28,origin=6)
    envelope=gaussian_filter1d(held,4.2)
    # Never bring a quiet narration up to the level of the music. Scale
    # the additive tracks to the measured narration instead.
    gain=min(1.,reference/.081)
    points=np.arange(len(envelope))
    for i in range(0,len(voice),rate):
        sl=slice(i,min(i+rate,len(voice)))
        control=np.interp(np.arange(sl.start,sl.stop)/step,points,envelope)
        bed[sl]*=gain*(.71-.49*control)
        fx[sl]*=gain*(.82-.44*control)
    bed+=fx
    n=min(len(bed),int(.58*rate))
    bed[-n:]*=.5+.5*np.cos(np.linspace(0,np.pi,n))
    # One gain across the take preserves dynamics and avoids flattening peaks.
    bed+=voice
    peak=float(np.max(np.abs(bed)))
    if not np.isfinite(peak):
        raise ValueError('Non-finite mix')
    return bed*min(1.,.89/max(.001,peak))


def mixdown(d,y,c,R=24000):
    lead,tail=rules(d).lead,rules(d).tail
    times=c['times'];total=times[-1];final=len(times)-tail-1
    rng=np.random.default_rng(803)
    bed=np.zeros(round(total*R));fx=bed.copy()
    if len(y)>len(bed) or np.ndim(y)!=1:
        raise ValueError('Voice must fit the complete mono frame clock')
    voice=bed.copy();voice[:len(y)]=y
    def put(track,t,v):
        i=int(t*R)
        if i<0:v=v[-i:];i=0
        n=min(len(track)-i,len(v))
        if n>0:track[i:i+n]+=v[:n]
    def tone(track,t,hz,dur,vol,decay=4,attack=.01,sweep=0):
        if dur<=0:return
        x=np.arange(max(4,int(dur*R)))/R
        a=np.minimum(1,x/max(.001,attack))*np.minimum(1,(dur-x)*24)*np.exp(-x*decay/dur)
        put(track,t,vol*a*np.sin(2*np.pi*(hz*x+.5*sweep*x*x/dur)))
    def air(t,dur,lo,hi,vol,attack=.3):
        if dur<=0:return
        n=max(32,int(dur*R));x=np.arange(n)/n
        v=sosfilt(butter(2,[lo,hi],btype='band',fs=R,output='sos'),rng.normal(size=n))
        a=np.minimum(1,x/attack)*np.minimum(1,(1-x)/(1-attack))
        put(fx,t,vol*v/(v.std()+1e-6)*np.sqrt(a))
    def crash(t,weight=1):
        air(t,.24,670,6400,.024*weight,.025)
        for f,v,length in [(85,.115,.51),(159,.055,.3),(567,.024,.32),(1210,.018,.16)]:
            tone(fx,t,f,length,v*weight,6,.002,-f*.22)
        tone(fx,t+.071,218,.25,.044*weight)
    def water(t,dur,v=1):
        if dur<=.08:return
        air(t,dur,53,1290,.026*v,.35)
        air(t+.02,dur*.92,770,6400,.018*v,.28)
        for _ in range(int(14*dur)):
            f=rng.uniform(399,1280)
            tone(fx,t+rng.uniform(.08,dur),f,.079,.013*v,4,.003,f*.56)
    def servo(t,dur):
        air(t,dur,71,320,.027)
        tone(fx,t,94,dur,.06,1,.07,64)
        for i in np.arange(.02,dur,.16):tone(fx,t+i,660,.088,.008,6,.001,-86)
    def tick(t):
        air(t,.068,740,5300,.013,.05)
        tone(fx,t,370,.17,.022,5,.001,-81)
    def material(kind,t,dur):
        # Leave a little air before the next edit. Sustained textures decay
        # naturally rather than starting a fresh transient on each word.
        dur=max(.09,dur)
        if kind=='tick':
            tick(t)
        elif kind=='stone':
            for i,v in enumerate((1,.58,.32)):
                a=t+i*min(.17,dur/4)
                tone(fx,a,128,.23,.044*v,5,.004,-31)
                air(a,.137,220,2900,.019*v,.067)
            air(t,.39,92,760,.012)
        elif kind=='metal':
            for freq,decay in [(183,6),(506,4),(901,5)]:
                tone(fx,t,freq,.35,.025,decay,.002,-9)
            air(t,.088,570,4700,.021,.08)
        elif kind in ('wood','dab'):
            mul=.53 if kind=='dab' else 1
            for i in range(2 if kind=='dab' else 1):
                a=t+i*min(.25,dur/2)
                tone(fx,a,157*mul,.18,.045,5,.003,-35)
                air(a,.12,178,1150,.029,.063)
        elif kind=='creak':
            for i in range(3):
                tone(fx,t+.063*i,92+20*i,.32,.017,2,.025,83)
            air(t,min(.55,dur),220,1200,.012)
        elif kind in ('brush','paper','seal'):
            air(t,min(.56,dur),650,3950,.012 if kind=='paper' else .009,.25)
            if kind=='paper':air(t+.16,.25,255,1580,.016,.29)
            if kind=='seal':air(t,.36,89,1050,.019,.02)
        elif kind=='rain':
            air(t,dur,315,3400,.013)
            for _ in range(round(dur*10)):
                tone(fx,t+rng.uniform(0,dur),rng.uniform(810,1490),.043,.014,4,.003,-267)
        elif kind in ('jet','trickle','leak'):
            water(t,min(2.65,dur),{'jet':.49,'trickle':.26,'leak':.61}[kind])
        elif kind in ('rail','wind'):
            air(t,min(2.8,dur),72,805,.018)
            if kind=='rail':
                for dt in np.arange(.05,min(1.69,dur),.23):
                    tone(fx,t+dt,107,.115,.026,4,.002,-41)
        elif kind in ('gear','auger','motor','drill'):
            span=min(2.6,dur)
            floor={'gear':135,'auger':93,'motor':78,'drill':67}[kind]
            for h in (1,2,3):
                tone(fx,t,floor*h,span,.021/h,1,.16,24*h)
            air(t,span,104,570,.016 if kind!='drill' else .027)
            if kind!='motor':
                for dt in np.arange(0,span,.082 if kind=='gear' else .144):
                    air(t+dt,.06,297,1270,.011,.14)
        elif kind in ('pump','piston'):
            for i in range(4):
                a=t+min(dur/4,.33)*i
                tone(fx,a,112+i%2*17,.27,.033,3,.014,-42)
                air(a+.024,.18,132,1250,.018,.12)
            if kind=='pump':air(t,min(1.2,dur),88,385,.017)
        elif kind in ('door','hoist'):
            span=min(.79 if kind=='door' else 1.32,dur*.87)
            air(t,span,125,960,.023,.26)
            tone(fx,t,91,span,.023,1,.05,42)
            if kind=='door':material('metal',t+span,.2)
        elif kind=='ratchet':
            for dt in np.arange(0,min(.54,dur),.103):tick(t+dt)
    def onset(j,phrase):
        if 'idx' in c and 'words' in c and 'starts' in c:
            pos=cue_index(c['words'],*c['idx'][j:j+2],phrase)
            if pos is not None:
                return max(times[j],min(c['starts'][pos]-.04,times[j+1]-.11))
        return times[j]+.16*(times[j+1]-times[j])
    def key(m):return 440*2**((m-69)/12)
    # Four-bar ostinato. Thin out the middle for the reveal, then resolve in major.
    model=d.get('model',d['section'])
    beat={'crossing':.54,'buttress':.615,'aqueduct':.55,'press':.48,'foil':.51}.get(model,.458)
    for i,t in enumerate(np.arange(0,total,beat)):
        chord=[(38,57,62,65,69),(34,53,58,62,69),(41,57,60,65,69),(36,55,60,62,67)][(i//8)%4]
        # Let the puzzle start dry and leave the final sentence room to land.
        if t<.62 or times[5]<t<times[6]+.33 or t>=times[final+1]:continue
        if t>times[final]:chord=(41,53,60,65,69)
        if i%4==0:
            tone(bed,t,key(chord[0]),1.95,.047,2.7,.047)
            for k in (2,3,4):
                tone(bed,t,key(chord[k]),2.25,.009,1.55,.38)
                tone(bed,t,key(chord[k])+.62,2.18,.006,1.45,.4)
        if i%8 in [0,1,3,4,6]:
            f=key(chord[[1,2,3,4,2,3,4,3][i%8]])
            tone(bed,t,f,.59,.022,4,.005)
            tone(bed,t,f*2.01,.44,.007,5,.005)
            tone(bed,t+.247,f,.48,.006)
        if i%2==0 and t>times[2]:tone(bed,t,90,.172,.031,4,.007,-54)
    if d['section']=='locks':
        air(0,total,110,2100,.0035)
        for f in (108,144,216):tone(fx,.08,f,1.5,.032,1.8,.18)
        water(.03,2.43,.46)
        def at(j,p):return times[j]+(times[j+1]-times[j])*p
        def when(j,word,fraction):
            return next((c['starts'][i] for i in range(*c['idx'][j:j+2]) if c['words'][i].lower().strip('.,?!')==word),at(j,fraction))
        for j,f in enumerate((.168,.28,.394,.51)):crash(at(3,f),.67+j*.08)
        water(at(2,.32),times[3]-at(2,.32),1.26)
        close=when(4,'shut',.4)+.08
        servo(times[4],close-times[4]);crash(close)
        air(times[6]-.14,.91,91,1650,.026)
        air(times[7]+.36,2.3,78,690,.026,.64)
        servo(at(8,.09),at(8,.52)-at(8,.09));crash(at(8,.1),.72)
        water(times[8]+.86,times[9]-times[8]-.6)
        water(times[9]+.47,1.65,1.37)
        for i in range(10):tick(times[10]+.042+i*.11)
        water(times[10]+.61,times[12]-times[10]-.48,.79)
        servo(when(12,'swing',.42),at(12,.92)-at(12,.42));crash(at(12,.92),.68)
        for f in (108,144,216):tone(fx,times[final]+1.23,f,1.89,.021,1.2,.26)
        water(times[final]+.2,3.31,.5)
    else:
        if cutaway(d):
            # A low hit under the title, and air for the cutting line that opens and closes the drawing.
            crash(.02,.6)
            air(.42,1.7,300,3900,.017,.62)
            air(times[-2]+.3,max(.6,times[-1]-times[-2]-.9),280,3000,.012,.5)
        explicit=CUES.get(model)
        for j,(t,b) in enumerate(zip(times,times[1:])):
            if explicit:
                if j in explicit:
                    phrase,kind=explicit[j]
                    at=onset(j,phrase)
                    material(kind,at,b-at)
                continue
            if not lead<=j<final:continue
            action=d['cues'][j-lead] if d.get('cues') else d['steps'][j-lead][0] if d.get('steps') else ''
            words=c['words'][slice(*c['idx'][j:j+2])] if 'words' in c and 'idx' in c else []
            line=' '.join(words).lower()
            cue=d['shot_plan'][j-lead][1] if d.get('shot_plan') else action
            at=onset(j,cue) if cue else t+.2*(b-t)
            kind=None
            if model in ('taj','obelisk'):
                if action=='flow':kind='trickle'
                elif action!='trace' and ('stone' in line or 'block' in line or 'marble' in line or 'brick' in line or action=='stack'):
                    kind='stone'
            elif model=='steam':
                if 'steam' in line:kind='seal'
                elif 'piston' in line:kind='piston'
                elif 'flywheel' in line:kind='motor'
            elif cutaway(d) and action in ('raise','stack','slide','fit','lower','lift'):
                mat=next((p[1] for p in d['steps'][j-lead][1:] if type(p) is list),'')
                kind=('trickle' if mat=='water' else 'hoist' if action in ('lift','lower','raise') else
                      'stone' if mat in ('stone','brick','marble','concrete','slate') else 'wood' if mat=='timber' else 'metal')
            elif cutaway(d) and action in ('trace','reveal'):kind='brush'
            elif action=='flow':
                kind='trickle' if any(word in line for word in ('water','river','stream')) else 'wind'
            elif action in ('lift','lower','raise'):kind='hoist'
            elif action in ('fit','stack','slide'):
                kind='stone' if 'stone' in line else 'wood' if 'wood' in line else 'metal'
            elif action in ('spin','pump','swing'):kind='pump' if action=='pump' else 'gear'
            if kind:material(kind,at,b-at)
    audio=_master(voice,bed,fx,R)
    wavfile.write('mix.wav',R,np.rint(32767*audio).astype('<i2'))
