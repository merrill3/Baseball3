# 7b2g1 part 1.6: what each part of the mend does to fouls: of 100 touched, by the same replay; ours past a line and glanced, MLB's fouls 51.8 (with the bat read).   python3 -W ignore foul46.py Q.json
from sim46 import *
d=prep(ours('r2','104 105')); q=json.load(open(sys.argv[1])); Z=[0.]*8
def say(n,z): x=replay(d,z); f=x[x.fair]; k=lambda e:T([100*(~e.fair[e.k==i]).mean() for i in range(6)],'%5.1f'); print('%-26s fouls %.2f, past a line %.2f | by kind R %s L %s | front sd %.1f'%(n,100*(~x.fair).mean(),100*x.fo.mean(),k(S(x,True)),k(S(x,False)),f.front.std()))
say('base',{}); say('all',q)
for c in ('mph','high','inch'): say('without '+c,{**q,c:Z})
for s in (3.8,4.6): say('scatter %.1f'%s,{**q,'sd':s})
say('ms 1.1',{**q,'G':1.1}); say('no lean',{**q,'own':0}); say('per 1.5',{**q,'per':1.5}); say('sd 4.6, ms 1.1, per 1.5',{**q,'sd':4.6,'G':1.1,'per':1.5})
m=pd.read_pickle('/root/w/m46.pkl') if 0 else None
