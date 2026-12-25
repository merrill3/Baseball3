# Hits that fall or roll in front of or between the outfielders: who takes two bases, by launch and direction, and where the ball is picked up; MLB beside a toss.   SCR=.. python3 low.py BALLS NAME=TOSS.f32 ..
import sys,os; sys.path.insert(0,'tools/lib/audit/r24-04jb3'); from front import *
B=sys.argv[1]; b=pd.read_pickle(B+'.pkl').reset_index(drop=True); b['k']=b.events.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0); b['pm']=2.375*np.hypot(b.hc_x-126,205-b.hc_y)
L=[8,11,14,17,20,25,30,40]; P=[-45,-33,-22,-8,8,22,33,45]
def row(n,g,f): print('  %-26s'%n,' '.join('%6.1f'%x for x in g.apply(f)))
for a in sys.argv[2:]:
    n,f=a.split('='); t=toss(f).drop_duplicates('i').set_index('i').reindex(range(len(b))); b['kt']=np.where(t.code>=8,t.code-7,0); b['po']=np.hypot(t.x,t.y); b['tc']=t.tc
    h=b[b.k.between(1,3)&b.kt.between(1,3)]
    for c,E in(('launch_angle',L),('pull',P)):
        s=h if c!='pull' else h[h.launch_angle<17]; g=s.groupby(pd.cut(s[c],E),observed=False); print(n,'hits in both by',c,E[:-1],g.size().tolist()); row('two or more, MLB',g,lambda q:100*(q.k>1).mean()); row('two or more, ours',g,lambda q:100*(q.kt>1).mean()); row('picked up ft, MLB',g,lambda q:q.pm.mean()); row('picked up ft, ours',g,lambda q:q.po.mean()); row('three, MLB',g,lambda q:100*(q.k==3).mean()); row('three, ours',g,lambda q:100*(q.kt==3).mean())
