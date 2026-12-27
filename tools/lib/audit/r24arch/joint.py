# Hole check (new architect, Dec 27): do 7b2's steps bring our fair balls nearer MLB's as a whole (launch x speed x direction together), or only one curve at a time?
import sys,glob,pandas as pd,numpy as np
from multiprocessing import Pool
S='/tmp/claude-0/s/436410762147/scratchpad'; C=['events','stand','launch_speed','launch_angle','hc_x','hc_y','spray','inplay','bunt','game_pk']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in ('launch_speed','launch_angle','hc_x','hc_y','spray','inplay','bunt'):
        if c in d: d[c]=pd.to_numeric(d[c],errors='coerce')
    g=d.game_pk.nunique(); d=d[(d.inplay==1)&(d.bunt!=1)]; d['g']=g; return d
def rd(ps,mlb=0):
    with Pool(4) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    G=2*d.drop_duplicates('game_pk').shape[0]; q=d[d.launch_angle.notna()&d.launch_speed.notna()].copy()
    raw=q.spray if not mlb else np.degrees(np.arctan2(q.hc_x-126,205-q.hc_y)); q['p']=np.where(q.stand=='R',-raw,raw); q=q[q.p.notna()&(q.p.abs()<=47)]
    q['la']=q.launch_angle+(np.random.default_rng(1).uniform(-.5,.5,len(q)) if mlb else 0); q['ev']=q.launch_speed; q['hr']=(q.events=='home_run')*1.
    q['v']=q.events.map({'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}).fillna(0); q.attrs['G']=G; return q
L=np.r_[-91,-40,-25,-10,0,8,16,22,28,34,42,55,91]; V=np.r_[0,60,75,85,92,97,101,105,109,130]; D=np.r_[-48,-30,-15,0,15,30,48]
def H(q):
    n=np.zeros((len(L)-1,len(V)-1,len(D)-1)); i=np.digitize(q.la,L)-1; j=np.digitize(q.ev,V)-1; k=np.digitize(q.p,D)-1; np.add.at(n,(i,j,k),1.); return n/n.sum()
tv=lambda a,b:50*np.abs(a-b).sum()
M={y:rd(sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*.gz'%y)),1) for y in (2024,2025)}
O={}
for n in ('d7n','d7c','d7e','d7f','d7g','d7h'):
    for s in (104,105):
        ps=sorted(glob.glob('%s/ec/%s-%d/pitches-*.gz'%(S,n,s)))
        if ps: O[(n,s)]=rd(ps)
m=H(M[2025]); m4=H(M[2024]); mm=(m+m4)/2
print('fair balls with a reading: MLB 2025 %d, 2024 %d'%(len(M[2025]),len(M[2024])))
print('Share of fair balls in the wrong cell (of 100), against MLB 2024+25. Floor: MLB 2024 against 2025 = %.1f all three; launch %.1f, speed %.1f, direction %.1f, launch x speed %.1f'%(tv(m,m4),tv(m.sum((1,2)),m4.sum((1,2))),tv(m.sum((0,2)),m4.sum((0,2))),tv(m.sum((0,1)),m4.sum((0,1))),tv(m.sum(2),m4.sum(2))))
Rv=None
def cellrate(q,col):
    n=np.zeros((len(L)-1,len(V)-1,len(D)-1)); h=n.copy(); i=np.digitize(q.la,L)-1; j=np.digitize(q.ev,V)-1; k=np.digitize(q.p,D)-1; np.add.at(n,(i,j,k),1.); np.add.at(h,(i,j,k),q[col].values); return h/np.maximum(n,1)
MM=pd.concat([M[2024],M[2025]]); Rh=cellrate(MM,'hr'); Rw=cellrate(MM,'v')
print('MLB: homers of 100 fair %.2f, value on contact %.0f'%(100*MM.hr.mean(),1000*MM.v.mean()))
for n in ('d7n','d7c','d7e','d7f','d7g','d7h'):
    for s in (104,105):
        if (n,s) not in O: continue
        q=O[(n,s)]; o=H(q)
        print('%s-%d | all three %.1f | launch %.1f speed %.1f direction %.1f | launch x speed %.1f | MLB hitters on these balls: homers %.2f, value %.0f | played: homers %.2f (%.3f a team-game), value %.0f'%(n,s,tv(o,mm),tv(o.sum((1,2)),mm.sum((1,2))),tv(o.sum((0,2)),mm.sum((0,2))),tv(o.sum((0,1)),mm.sum((0,1))),tv(o.sum(2),mm.sum(2)),100*(o*Rh).sum(),1000*(o*Rw).sum(),100*q.hr.mean(),q.hr.sum()/q.attrs['G'],1000*q.v.mean()))
if ('d7n',104) in O and ('d7n',105) in O: print('our own seasons apart (today 104 against 105): %.1f'%tv(H(O[('d7n',104)]),H(O[('d7n',105)])))
# where homers live: 95 mph up, 15 to 40 degrees. Share of fair balls by launch (3 deg) x speed, and by direction
import pickle; pickle.dump((M,O),open('joint.pkl','wb'))
