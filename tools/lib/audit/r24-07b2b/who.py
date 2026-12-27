# 7b2b: does the rule hold for hitters who hardly played?   python3 who.py LADDER.json
from paper import *
p=list(json.load(open(sys.argv[1])).values())[-1]; q,_=load([2024,2025,2026],10); c=q.groupby(['batter','y']).la.transform('size'); 
for t,i in (('under 100 touched',c<100),('100 to 400',(c>=100)&(c<400)),('400 up',c>=400)): g=q[i]; s=g.sample(min(9000,len(g)),random_state=1); a,b=map(np.asarray,slices(p,prep(s))); print(len(g),'balls',end=' '); show(a,b,ref(g),t)
