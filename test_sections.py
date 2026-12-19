"""No paid calls. Exercise all camera paths on a tiny synthetic elevation."""
import json, tempfile, os, sys
from pathlib import Path
import numpy as np
import plan
rows=[['FOUNDATION','Where does this opening go?'] for _ in range(10)]
rows[8][0]='CONGRATULATIONS!'
example=dict(theme='Test',section='plan',ground='water',format='Build',focus_scene=3,scenes=rows,
    parts=[[0,206,735,308,72,'rect','stone',1,0],[1,226,585,68,151,'rect','brick',2,202],
    [2,224,582,272,29,'rect','timber',1,0],[3,223,450,274,140,'arch','stone',1,0],
    [4,224,382,271,75,'rect','stone',1,0],[5,235,385,32,56,'window','glass',5,53],
    [6,223,320,273,66,'dome','gold',1,0],[7,360,290,-191,270,'cable','iron',1,0],
    [7,360,290,189,270,'cable','iron',1,0],[8,349,299,22,27,'circle','gold',1,0]])
def check():
    previous=os.getcwd()
    sys.path.insert(0,str(Path(__file__).resolve().parent))
    with tempfile.TemporaryDirectory() as temp:
        os.chdir(temp)
        try:
            plan.write(example,'episode.json')
            words=' '.join(r[1] for r in rows).split()
            plan.write(dict(times=list(range(0,41,4)),starts=[i*.8 for i in range(51)],words=words,idx=list(range(0,51,5))),'clock.json')
            import art
            for i in range(10):
                frames=[np.frombuffer(art.draw(4*i+t).get_data(),np.uint8).reshape(1280,720,4)[:,:,:3].copy() for t in (.06,1.28,2.7,3.94)]
                assert all(a.mean()>75 and a.std()>30 for a in frames)
                assert np.count_nonzero(frames[0]!=frames[-1])>5400
        finally:os.chdir(previous)
if __name__=='__main__':
    check()
    print('40 animation frames passed')
