# 7b2r (549): one frame for MLB's plays (mlb.py) and ours (rec49.js), a row a runner: kind s13 first to third on a single (second empty), s2h second to home on a single, d1h first to home on a double, f3h f2t tag-ups on an outfielder's catch, g2t g3h a grounder an infielder has, under two out.   from both import *
#   took: he made the base (or one past it); out; end; pos 7 8 9 left center right; far feet from home where it was had; p direction (+ right); v his sprint speed.   Balls an outfielder had only, no bunts, no errors, no ground-rule doubles.
from run import *
OUT=eval(open('/root/w/outparks').read())   # Montreal and thin air (r24-07b2f2-turn/parks.js COPY > /root/w/outparks); MLB's Denver stays out too
KN={'s13':'first to third, a single','s2h':'second to home, a single','d1h':'first to home, a double','f3h':'third to home, a caught fly','f2t':'second to third, a caught fly'}
def mlb(ys=(2024,2025,2026)):
    R=pd.read_pickle('/root/w9/m.pkl'); R=R[R.y.isin(ys)&(R.home_team!='COL')&(R.end>=0)&~R.bunt&~R.err&~R.dgr&R.la.notna()&R.ev.notna()].copy(); R['kind']=''; of=R.pos>=7; f=of&(R.outs<2)&R.events.isin(['field_out','sac_fly','sac_fly_double_play','double_play'])
    for k,m in (('s13',of&(R.events=='single')&(R.frm==1)&(R.occ&2==0)),('s2h',of&(R.events=='single')&(R.frm==2)),('d1h',of&(R.events=='double')&(R.frm==1)),('f3h',f&(R.frm==3)),('f2t',f&(R.frm==2)&(R.occ&4==0))): R.loc[m,'kind']=k
    R=R[R.kind!=''].copy(); R['inn']=R.inning; return fin(R)
# on a hit: his decision on the base in question (or the last before it)
def ours(arm='t1',S=(104,105,106,107),D='/root/w/r9'):
    d=runs(arm,S,D); d=d[(d.err==0)&~d.park.isin(OUT)]; L=d[d['last']==1]; d['goal']=np.where((d.kind==0)&(d.frm==1)&(d.code==1),3,4); g=d[(d.kind==0)&(d.nb<=d.goal)].sort_values('nb').groupby(['seed','play','frm'],as_index=False).tail(1); d=pd.concat([g,L[L.kind!=0]]).copy();  d['occ']=d.occ.astype(int); q=d.kind.values; d['kind']=''
    for k,m in (('s13',(q==0)&(d.code==1)&(d.frm==1)&(d.occ&2==0)),('s2h',(q==0)&(d.code==1)&(d.frm==2)),('d1h',(q==0)&(d.code==2)&(d.frm==1)),('f3h',(q==1)&(d.frm==3)&(d.pos>=7)),('f2t',(q==1)&(d.frm==2)&(d.occ&4==0)&(d.pos>=7))): d.loc[m,'kind']=k
    d=d[d.kind!=''].copy(); d['v']=d.speed; d['p']=d.sp; d['far']=d.dist; return fin(d)
def fin(d):
    T={'s13':3,'s2h':4,'d1h':4,'f3h':4,'f2t':3}; d['to']=d.kind.map(T); home=(d.kind=='s13')&(d.end==0)&(d['ob' if 'ob' in d else 'thr']==4); d['took']=((d.end>=d.to)|home)*1.; d['out']=((d.end==0)&~home)*1.;   # out at home on a single: he had made third
    d['tried']=((d.took==1)|(d.out==1))*1.; return d.reset_index(drop=True)
