"""Exercise the production renderer without cloud calls or publication."""
import json,sys
import numpy as np
from theatre import Movie,lerp
from locks import panama
import featured
from reviewed import story,BUILDERS
from test_recovery import fixture
from sequence import validate
from pacing import edit


def timeline(d):
    words=[];idx=[]
    for _,line in d['scenes']:
        idx.append(len(words));words+=line.split()
    idx.append(len(words))
    return dict(times=list(range(0,3*len(idx),3)),words=words,idx=idx,
                starts=np.interp(np.arange(len(words)+1),idx,np.arange(0,3*len(idx),3)).tolist())


def check(d,save=False):
    clock=timeline(d)
    movie=Movie(d,clock,144)
    for j in range(len(d['scenes'])):
        a,b=[movie.frame(j*3+p*3,False) for p in (.14,.76)]
        if save:b.save('/tmp/'+d['section']+str(j)+'.png')
        data=np.array(a).astype(float)[:,:,:3]
        diff=np.abs(data-np.array(b)[:,:,:3])
        assert data.std()>8,(d['section'],j,'blank',data.std())
        assert (diff>3).mean()>.001,(d['section'],j,'static')
    # Actual on-frame treatment, at the production portrait aspect ratio.
    overlay=movie.frame(19.4,True)
    plain=movie.frame(19.4,False)
    assert (np.abs(np.array(overlay).astype(float)-np.array(plain))>10).mean()>.01
    print('Passed',len(d['scenes']),'shots',d['section'],flush=True)


if __name__=='__main__':
    y=np.r_[np.ones(24000),np.zeros(24000),np.ones(24000)]
    assert len(edit(y,24000)[0])==56160
    for d in [panama(),dict(validate(fixture()),section='sequence',theme='Test')]+[story(k) for k in BUILDERS]:
        check(d,'--samples' in sys.argv)
    for k in featured.FILMS:
        check(featured.build(k))

