# 7b2g12 (755) part 3: the miss price a mph under 529's holds, 752's, and the ladder between.   python3 -I -B -W ignore part3.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib755 import *
m,o=theirs(),mine(); HT=np.nanpercentile(m.z,[100/3,200/3]); XB=[-1.2,-.83,-.3,.3,.83,1.2]; ZB=[.6,1.2,1.6,2.2,2.9,3.5]; E9=[-40,-30,-20,-10,0,10,20,30]
def prep(q): # d: against the plain own mean (752); d9: against the usual at type, strikes and place, then the own mean (529, hitter by season)
    q=own(q); q=q[q.ad.notna()&(q.t>=0)].reset_index(drop=True); k=((q.t*3+q.st)*6+np.digitize(q.z,[1,1.6,2.2,2.9,3.5]))*4+np.digitize(q.ins.abs(),[.4,.83,1.2]); b=q.bs-q.bs.groupby(k).transform('mean'); q['d9']=b-b.groupby([q.who,q.y]).transform('mean')
    q['p9']=(q.t*3+q.st)*49+np.digitize(q.z,ZB)*7+np.digitize(q.ins,XB); q['b9']=np.digitize(-q.ad,E9); q['g']=grid(q); q['v']=vcl(q); q['h']=np.digitize(q.z,HT); return q
M,U=prep(m),prep(o); miss=lambda q:100.*(q.res==0).values
def s529(q,lim=True,d='d9'): return fe(q,miss(q),q.p9*9+q.b9,x=q[d].values,**(dict(lo=-8,lim=5) if lim else dict(lim=6)))
def s752(q): return fe(q,miss(q),q.g,lim=6)
G=(('fastballs',lambda q:q.kind==0),('slow pitches',lambda q:q.kind>0),('breaking',lambda q:q.kind==1),('off-speed',lambda q:q.kind==2))
for t,f in G:
    print('\n==',t)
    for n,q in (('MLB',M),('ours',U)):
        q=q[f(q)].reset_index(drop=True); y=miss(q); a=dict(lo=-8,lim=5)
        for l,r in (("752's holds",s752(q)),('  + direction',fe(q,y,q.g*9+q.b9,lim=6)),('  + direction, range -8 to 5',fe(q,y,q.g*9+q.b9,**a)),("  + direction, range, 529's places",fe(q,y,q.p9*9+q.b9,**a)),("529's holds (and its own mean)",s529(q)),("  529's less direction",fe(q,y,q.p9,x=q.d9.values,**a)),("  529's, range within 6",s529(q,False)),("  752's holds, range -8 to 5",fe(q,y,q.g,**a)),("  752's holds, 529's own mean",fe(q,y,q.g,lim=6,x=q.d9.values)),("  the swing's own place not held at all",fe(q,y,q.g*0,lim=6))): print('  %-5s %-38s'%(n,l),f3(r))
for t,f in G[:2]:
    print('\n== %s: by part, under each set of holds (MLB | ours)'%t); x={n:q[f(q)].reset_index(drop=True) for n,q in (('MLB',M),('ours',U))}
    cuts=[('bat past 30 to pull',lambda q:q.b9<=1)]+[('bat %s'%l,lambda q,j=j:q.b9==j) for j,l in ((2,'20 to 30 to pull'),(3,'10 to 20 to pull'),(4,'0 to 10 to pull'),(5,'0 to 10 other way'),(6,'10 to 20 other way'),(7,'20 to 30 other way'),(8,'past 30 other way'))]+[('height '+l,lambda q,j=j:q.h==j) for j,l in enumerate(('low','middle','high'))]+[('speed class '+l,lambda q,j=j:q.v%3==j) for j,l in enumerate(('slowest','middle','fastest'))]
    for h,s in (("529's",s529),("752's",s752)):
        for l,c in cuts: z=[x[n][c(x[n])].reset_index(drop=True) for n in ('MLB','ours')]; r=[s(q) for q in z]; print('  %-6s %-24s'%(h,l),' | '.join('%5.1f missed, %s'%(miss(q).mean(),f3(v)) for q,v in zip(z,r)))
