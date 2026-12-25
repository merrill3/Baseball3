# How much what the swing says (`mean`: height, timing, the hitter) moves the place on the bat, inches an inch: 4b15d's e3 beside fits here; inside a type.   SCR=../fo RULE=.. python3 size15e.py FIT.json[:c1] ..
from sim15e import *
R=json.load(open(os.environ['RULE'])); v=prep(C.rows()); q=json.load(open(H+'/../r24-04b15d/out/fits/r0.json')); q=D15.d0p(dict(D15.P0))|q; o=D15.play(v,q,R)
def sl(y,w): t=v['t']; W=np.bincount(t,w,8); x=v['mean']-(np.bincount(t,w*v['mean'],8)/W)[t]; return (w*x*y).sum()/(w*x*x).sum()
def ht(o): return np.round(C.slope(o)-C.mlb()['slope'],1)
one=np.ones(len(v['t'])); print('e3     all hit %.3f, fair %.3f | launch a foot of height less MLB\'s, by type'%(-sl(o['x']*2.7,one),-sl(o['x']*2.7,o['fair'])),ht(o))
for a in sys.argv[1:]:
    f,_,c=a.partition(':'); p=dict(E0); p.update(json.load(open(f)))
    if c: p['c1']=float(c); solve(v,p,R)
    o=play(v,p,R); print('%-7s c1 %.2f sb %.2f: all hit %.3f, fair %.3f |'%(os.path.basename(f)[:-5],p['c1'],p['sb'],-sl(o['b'],one),-sl(o['b'],o['fair'])),ht(o),'homers %.2f, doubles %.2f, 20 to 40 %.1f'%tellhr(o))
