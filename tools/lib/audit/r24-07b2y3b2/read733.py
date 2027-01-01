# 7b2y3b2 (733): 730's reader (read730.py) for y2 beside y1, joined and MLB, and the null copies for runs.   python3 -I -W ignore read733.py > out/read733.txt      (writes nothing else in the repository)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2y3a')
import lib729; from lib729 import *
import builtins; was=builtins.open; lib729.open=lambda f,*a:was(str(f).replace('/root/w/r729/','/root/w/r733/'),*a)   # our seasons, not 729's
A=('y2','y1','joined'); N=('joinedn','y2n'); O={}; G={}
for a in A+N:
    f='/root/w/o729-%s.pkl'%a
    if os.path.exists(f): os.remove(f)
    o=ours(a) if a in A else None; ek=[]; en=[]; g=[]
    for s in S:
        for l in was('/root/w/r733/%s-%d.ev'%(a,s)):
            x=json.loads(l)
            if x.get('k')=='game': g.append((s,*x['hr'],x['runs'],x['er']))
            elif x.get('k') not in('levers','re'): ek.append(x['ek']); en.append(x['en'])
    if o is not None: assert len(ek)==len(o); o['ek']=ek; o['en']=en; O[a]=o
    G[a]=pd.DataFrame(g,columns='y h1 h2 h3 hr runs er'.split())
M=mlb(); proof(M,O); M=M[~M.bunt].copy(); HB={'single':1,'double':2,'triple':3}; M['hb']=M.events.map(HB); H=M[M.hit&M.hb.notna()&M.pos.notna()].copy(); H['ek']=H.E.map({'F':'misplay','T':'throw','C':'catch'})
D={'MLB':H}; F={'MLB':M}
for a in A: x=O[a]; x=x[x.hit&x.code.ne('HR')&(x.foul==0)].copy(); x['hb']=x.code.map({'1B':1,'2B':2,'3B':3}); D[a]=x; F[a]=O[a]
for a,x in D.items(): x['occ']=x.occ.astype(int); x['X']=x.what.eq('hit'); x['of']=x.pos.ge(7); x['own']=x.X&(x.pos<=6)&x.ball.eq('ground')&x.ek.ne('misplay')&x.ek.ne('catch')&x.by.eq(x.pos); x['mis']=x.X&x.of&x.by.ge(7)&x.ek.eq('misplay'); x['thr']=x.X&x.of&x.by.ge(7)&x.ek.eq('throw')
def row(n,pick,ev,inp,arms=None):
    arms=('MLB','y2','y1'); r=[]; v=[]
    for a in arms:
        d=D[a]; c=d[pick(d)]; e=ev(c); p=e.mean(); by=[x.mean() for _,x in e.groupby(c.y)]; v.append((1000*p,1000*err1(p,len(c),by))); r.append('%s %5.1f (%.1f) of %d'%(a,*v[-1],len(c)))
    print('  %-34s %s | y2 off %+.1f errors %s'%(n,'  '.join(r),(v[1][0]-v[0][0])/np.hypot(v[0][1],v[1][1]),'INPUT' if inp else ''))
print('\nA. of 1,000 hits')
on=lambda d:d.occ.gt(0)
row('misplay, nobody on',lambda d:d.of&~on(d),lambda d:d.mis,1); row('misplay, somebody on',lambda d:d.of&on(d),lambda d:d.mis,1)
for o in (0,1,2): row('throw, somebody on, outs %d'%o,lambda d:d.of&on(d)&d.o.eq(o),lambda d:d.thr,1)
row('outfield, all kinds',lambda d:d.of,lambda d:d.X&d.by.ge(7),1)
for h in (1,2,3): row('outfield, hit of %d'%h,lambda d:d.of&d.hb.eq(h),lambda d:d.X&d.by.ge(7),1)
low=lambda d:d.pos.le(6)&d.ball.eq('ground')
for p in range(1,7): row('infield hit, '+POS[p-1],lambda d:low(d)&d.pos.eq(p),lambda d:d.own,1)
row('infield hit, nobody on',lambda d:low(d)&~on(d),lambda d:d.own,1); row('infield hit, somebody on',lambda d:low(d)&on(d),lambda d:d.own,1)
for o in (0,1,2): row('NOT INPUT misplay, outs %d'%o,lambda d:d.of&d.o.eq(o),lambda d:d.mis,0); 
for o in (0,1,2): row('NOT INPUT infield hit, outs %d'%o,lambda d:low(d)&d.o.eq(o),lambda d:d.own,0)
for b in ('ground','line','fly'): row('NOT INPUT outfield, ball '+b,lambda d:d.of&d.ball.eq(b),lambda d:d.X&d.by.ge(7),0)
for p in (7,8,9): row('NOT INPUT '+POS[p-1],lambda d:d.pos.eq(p),lambda d:d.X&d.by.ge(7),0)
print('\nA2. the new words read back')
bg=lambda d:np.where(d.occ==0,-1,np.where((d.occ&2)>0,1,np.where((d.occ&4)>0,2,0)))
for h in (1,2):
    for b,n in enumerate(('first only','second taken','third, second empty')): row('throw, hit of %d, %s'%(h,n),lambda d:d.of&d.hb.eq(h)&(bg(d)==b),lambda d:d.thr,h==1)
fl=lambda d:d.ball.replace('pop','fly')
for b in ('ground','line','fly'): row('misplay, '+b,lambda d:d.of&fl(d).eq(b),lambda d:d.mis,1)
for h in (1,2):
    for b in ('ground','line','fly'): row('misplay, hit of %d, %s'%(h,b),lambda d:d.of&d.hb.eq(h)&fl(d).eq(b),lambda d:d.mis,1)
for b,n in enumerate(('first only','second taken','third, second empty')): row('infield throw, '+n,lambda d:low(d)&(bg(d)==b),lambda d:d.own,0)
print('\nB. a league-season: count, bases and runs beyond the same hit, batter moved, where men end (of 100)')
def adv(d):
    t=d.bt.astype(float).copy()
    for i in (1,2,3): t+=np.where(d.occ&(1<<(i-1)),d['r%d'%i].astype(float).fillna(i)-i,0)
    return t
def over(a,n,m,inf=None):
    d=D[a]; d=d[d.w.notna()].copy(); d['ad']=adv(d); key=['hb','of','occ','o']; b0=d[~d.X].groupby(key)[['ad','w']].mean(); q=d[m(d)&d.X]; v=q[['ad','w']].values.astype(float)-b0.reindex(pd.MultiIndex.from_frame(q[key])).values; k=len(q)*2430/F[a].game_pk.nunique(); s=np.nanstd(v,axis=0)/np.sqrt(len(q)); u=np.nanmean(v,axis=0)
    lead=[int(r3) if o&4 and r3==r3 else int(r2) if o&2 and not o&4 and r2==r2 else int(r1) if o==1 and r1==r1 else None for o,r1,r2,r3 in zip(q.occ,q.r1,q.r2,q.r3)]; l=pd.Series([x for x in lead if x is not None]); bt=q.bt.astype(int)
    print('  %-34s %-6s %3.0f x %.2f (%.2f) bases, %.2f (%.2f) runs = %3.0f bases, %3.0f runs; batter past the hit %.0f (%.0f); batter at 1 2 3 home %s; lead runner at 2 3 home %s'%(n,a,k,u[0],s[0],u[1],s[1],k*u[0],k*u[1],100*(q.bt>q.hb).mean(),100*np.sqrt((q.bt>q.hb).mean()*(1-(q.bt>q.hb).mean())/len(q)),[round(100*(bt==i).mean()) for i in (1,2,3,4)],[round(100*(l==i).mean()) for i in (2,3,4)]))
for n,m,ar in (('misplay',lambda d:d.mis,('MLB','y2','y1')),('outfield throw',lambda d:d.thr,('MLB','y2','y1')),('infield throw, ground',lambda d:d.own,('MLB','y2','y1')),('outfielders',lambda d:d.X&d.by.ge(7),('MLB','y2','y1','joined')),('everyone',lambda d:d.X,('MLB','y2','y1','joined'))):
    for a in ar: over(a,n,m)
print('\nC. a team-game: each arm, season by season; then the gaps')
t={a:G[a].groupby('y').mean()/2 for a in G}
for a in t: t[a]['hits']=t[a][['h1','h2','h3','hr']].sum(axis=1); t[a]['earned share']=t[a].er/t[a].runs
for c in ('runs','hits','h2','h3','earned share'):
    for a in ('joined','joinedn','y1','y2','y2n'): print('  %-13s %-8s %.3f  %s'%(c,a,t[a][c].mean(),[round(float(v),3) for v in t[a][c]]))
    for a,b in (('joined','joinedn'),('y2','y2n'),('y1','joined'),('y2','joined'),('y2','y1')): d=t[a][c]-t[b][c]; print('      %s less %s %+.3f %s'%(a,b,d.mean(),[round(float(v),3) for v in d]))
    w=np.concatenate([t[a][c].values-t[b][c].values for a,b in (('joined','joinedn'),('y2','y2n'))]); p=((t.get('y2')[c]+t['y2n'][c])/2-(t['joined'][c]+t['joinedn'][c])/2); print('      a null season\'s gap, root mean square %.3f, so four seasons\' %.3f; both copies with the lever less both without %+.3f (%.3f)'%((w*w).mean()**.5,(w*w).mean()**.5/2,p.mean(),(w*w).mean()**.5/2/2**.5))
print('\nD. why the lead runner ends short of home: on the same hits, bases and outs as the error plays, with NO error, the lead runner home of 100')
def home(d): return pd.Series([float((r3 if o&4 else r2 if o&2 else r1)==4) if o else np.nan for o,r1,r2,r3 in zip(d.occ,d.r1,d.r2,d.r3)],index=d.index)
for a in ('MLB','y2','y1'): D[a]['home']=home(D[a])
for n,c in (('outfield throw','thr'),('infield throw','own'),('misplay','mis')):
    key=['hb','of','occ','o']; B={a:D[a][~D[a].X&(D[a].occ>0)].groupby(key).home.mean() for a in ('MLB','y2','y1')}; r=[]
    for mix in ('MLB','y2','y1'):
        q=pd.MultiIndex.from_frame(D[mix][D[mix][c]&(D[mix].occ>0)][key]); r.append('on %s\'s mix MLB %.0f, y2 %.0f, y1 %.0f'%(mix,*[100*B[a].reindex(q).mean() for a in B]))
    print('  %-15s'%n,'; '.join(r),'; with the error MLB %.0f, y2 %.0f, y1 %.0f'%tuple(100*D[a][D[a][c]].home.mean() for a in ('MLB','y2','y1')))
