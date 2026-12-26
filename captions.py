"""Caption timing: short clauses, and digits on screen for numbers that are spelled out in the voice."""
from functools import lru_cache
import re

SMALL = {w: i for i, w in enumerate(
    'zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen '
    'sixteen seventeen eighteen nineteen'.split())}
TENS = {w: 10*i for i, w in enumerate('twenty thirty forty fifty sixty seventy eighty ninety'.split(), 2)}
SCALE = {'thousand': 10**3, 'million': 10**6, 'billion': 10**9}
WEAK = {'a','an','of','the','to','and','for','in','with','your','this','do','does','can','it','he','she','they','you',
        'but','through','from'}
DATED = {'in','by','since','until','before','after','early','late','spring','summer','fall','winter','to','year'}


@lru_cache(256)
def phrases(words):
    """Partition a shot into short clauses. Prefer punctuation over arbitrary cuts."""
    n=len(words)
    costs=[0.]*(n+1)
    ends=[0]*n
    for start in range(n-1,-1,-1):
        best=float('inf')
        for end in range(start+1,min(n,start+6)+1):
            chars=len(' '.join(words[start:end]))
            if chars>34 and end>start+1:break
            pause=words[end-1].rstrip('”"’')[-1:]
            hard=pause in '.?!'
            score=(end-start-4)**2+costs[end]
            if end==start+1:score+=12
            if end!=n and not hard and pause not in ',:;—':
                score+=3
                if words[end-1].lower() in WEAK:score+=7
            if end-start<3 and not hard and end!=n:score+=4
            if score<best:
                best=score
                ends[start]=end
            if hard:break
        costs[start]=best
    groups=[]
    i=0
    while i<n:
        groups.append((i,ends[i]))
        i=ends[i]
    return tuple(groups)


def _value(units):
    """Value and kind of a list of plain number words, or None when they do not form one number."""
    total=part=0
    last=None
    year=False
    for u in units:
        if u in SMALL:
            v=SMALL[u]
            if last=='tens' and part==20 and v>=10:
                part=2000+v;year=True;last='teen';continue
            if last=='small' or (last=='tens' and not 1<=v<=9):
                return None
            part+=v;last='small'
            if v>=10 and part==v and len(units)>1:last='teen'
        elif u in TENS:
            if last=='tens' and part==20:last='teen'
            if last in ('small','tens'):return None
            if last=='teen':part*=100;year=True
            part+=TENS[u];last='tens'
        elif u=='hundred':
            if not 1<=part<=99:return None
            part*=100;last='hundred'
        else:
            if not part:return None
            total+=part*SCALE[u];part=0;last='scale'
    return total+part,year


@lru_cache(256)
def digits(words):
    """(text, first, end) per caption word. A spelled-out number becomes one word in digits."""
    out=[]
    i=0
    n=len(words)
    def split(w):
        core=w.lower().strip('“”"’\'')
        body=core.rstrip('.,?!:;')
        return body.split('-'),core[len(body):]
    while i<n:
        best=None
        units=[]
        k=i
        while k<n:
            parts,mark=split(words[k])
            if parts==['a'] and k==i and k+1<n and split(words[k+1])[0][0] in ('hundred','thousand','million'):
                parts=['one']
            elif parts==['and'] and units and units[-1] in ('hundred','thousand') and k+1<n and not mark:
                follow=split(words[k+1])[0]
                if all(p in SMALL or p in TENS for p in follow):
                    k+=1
                    continue
                break
            if not all(p in SMALL or p in TENS or p=='hundred' or p in SCALE for p in parts):
                break
            units+=parts
            got=_value(tuple(units))
            if got is None:
                break
            best=(got,k+1,mark,list(units))
            k+=1
            if mark and not (mark==',' and parts[-1] in SCALE):
                break
        half=best and [split(w)[0][0] for w in words[best[1]:best[1]+3]][:2]==['and','a'] and not best[2]
        if best and best[0][0]>=13 and not half:
            (value,year),end,mark,units=best
            prior=split(words[i-1])[0][-1] if i else ''
            if units[-1] in ('million','billion') and value%SCALE[units[-1]]==0:
                text=f'{value//SCALE[units[-1]]:,} {units[-1]}'
            elif year or (1000<=value<=2100 and prior in DATED and units[-1]!='hundred'):
                text=str(value)
            else:
                text=f'{value:,}'
            out.append((text+mark,i,end))
            i=end
        else:
            out.append((words[i],i,i+1))
            i+=1
    return tuple(out)
