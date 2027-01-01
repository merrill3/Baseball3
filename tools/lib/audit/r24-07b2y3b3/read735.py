# 7b2y3b3 (735): 733's reader (read733.py: its masks, its err1) for one arm with the lever beside joined, on the seasons named; the rule's part 1 and the inputs; the rows read and not gated.
#   SEEDS="691 692 693 694" X=y3 python3 -W ignore read735.py > out/read735.txt      (the spent proof: SEEDS="631 632 633 634" X=y2)      MLB's side as ../r24-07b2y3b/HANDOFF.md 1. Writes one file here: out/nine-X-SEED.json (the verdict's counts for rows735.py)
import sys,os,json; HH=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HH+'/../r24-07b2y3a'); sys.dont_write_bytecode=True
import lib729; from lib729 import *
import builtins; was=builtins.open; lib729.open=lambda f,*a:was(str(f).replace('/root/w/r729/','/root/w/r733/'),*a)
SE=tuple(int(s) for s in os.environ['SEEDS'].split()); lib729.S=SE; Y=os.environ['X']; A=(Y,'joined','joinedn',Y+'n'); O={}; G={}
for a in A:
    f='/root/w/o729-%s.pkl'%a
    if os.path.exists(f): os.remove(f)
    for s in SE: assert os.path.exists('/root/w/r733/%s-%d/ok'%(a,s)),(a,s)
    o=ours(a); ek=[]; g=[]; os.remove(f)
    for s in SE:
        for l in was('/root/w/r733/%s-%d.ev'%(a,s)):
            x=json.loads(l)
            if x.get('k')=='game': g.append((s,*x['hr'],x['runs'],x['er']))
            elif x.get('k') not in('levers','re'): ek.append(x['ek'])
    assert len(ek)==len(o); o['ek']=ek; O[a]=o; G[a]=pd.DataFrame(g,columns='y h1 h2 h3 hr runs er'.split())
M=mlb(); proof(M,O); M=M[~M.bunt].copy(); HB={'single':1,'double':2,'triple':3}; M['hb']=M.events.map(HB); H=M[M.hit&M.hb.notna()&M.pos.notna()].copy(); H['ek']=H.E.map({'F':'misplay','T':'throw','C':'catch'}); D={'MLB':H}
for a in (Y,'joined'): x=O[a]; x=x[x.hit&x.code.ne('HR')&(x.foul==0)].copy(); x['hb']=x.code.map({'1B':1,'2B':2,'3B':3}); D[a]=x
for a,x in D.items(): x['occ']=x.occ.astype(int); x['X']=x.what.eq('hit'); x['of']=x.pos.ge(7); x['own']=x.X&(x.pos<=6)&x.ball.eq('ground')&x.ek.ne('misplay')&x.ek.ne('catch')&x.by.eq(x.pos); x['mis']=x.X&x.of&x.by.ge(7)&x.ek.eq('misplay'); x['thr']=x.X&x.of&x.by.ge(7)&x.ek.eq('throw')
def row(n,pick,ev):
    v=[]; c_=[]
    for a in ('MLB',Y):
        d=D[a]; c=d[pick(d)]; e=ev(c); p=e.mean(); by=[x.mean() for _,x in e.groupby(c.y)]; v.append((1000*p,1000*err1(p,len(c),by),[1000*q for q in by])); c_.append((int(e.sum()),len(c)))
    z=(v[1][0]-v[0][0])/np.hypot(v[0][1],v[1][1]); b=' '.join('%.1f'%q for q in v[1][2]); print('  %-38s MLB %5.1f (%.2f) of %d | %s %5.1f (%.2f) [%s] of %d, %d errors | %+.2f errors'%(n,v[0][0],v[0][1],c_[0][1],Y,v[1][0],v[1][1],b,c_[1][1],c_[1][0],z)); return n,float(z)
on=lambda d:d.occ.gt(0); low=lambda d:d.pos.le(6)&d.ball.eq('ground'); allof=lambda d:d.X&d.by.ge(7); bg=lambda d:np.where(d.occ==0,-1,np.where((d.occ&2)>0,1,np.where((d.occ&4)>0,2,0))); fl=lambda d:d.ball.replace('pop','fly'); B3=('first only','second taken','third, second empty')
print('\n1. THE NINE JUDGED ROWS, of 1,000 hits'); N=[]
for o in (0,1,2): N.append(row('misplay, outs %d'%o,lambda d:d.of&d.o.eq(o),lambda d:d.mis))
for o in (0,1,2): N.append(row('infield hit, outs %d'%o,lambda d:low(d)&d.o.eq(o),lambda d:d.own))
for p in (7,8,9): N.append(row('outfielders, '+POS[p-1],lambda d:d.pos.eq(p),allof))
print('  past two errors: %d of 9; past three: %d'%(sum(abs(z)>2 for _,z in N),sum(abs(z)>3 for _,z in N)))
print('\n2. THE INPUTS READ BACK: 730\'s 17'); I=[]
I.append(row('misplay, nobody on',lambda d:d.of&~on(d),lambda d:d.mis)); I.append(row('misplay, somebody on',lambda d:d.of&on(d),lambda d:d.mis))
for o in (0,1,2): I.append(row('throw, somebody on, outs %d'%o,lambda d:d.of&on(d)&d.o.eq(o),lambda d:d.thr))
I.append(row('outfield, all kinds',lambda d:d.of,allof))
for h in (1,2,3): I.append(row('outfield, hit of %d'%h,lambda d:d.of&d.hb.eq(h),allof))
for p in range(1,7): I.append(row('infield hit, '+POS[p-1],lambda d:low(d)&d.pos.eq(p),lambda d:d.own))
I.append(row('infield hit, nobody on',lambda d:low(d)&~on(d),lambda d:d.own)); I.append(row('infield hit, somebody on',lambda d:low(d)&on(d),lambda d:d.own)); assert len(I)==17
print(' the two new words (tossOn, missBall), every row 733 marks INPUT')
for b,n in enumerate(B3): I.append(row('throw, single, '+n,lambda d:d.of&d.hb.eq(1)&(bg(d)==b),lambda d:d.thr))
for b in ('ground','line','fly'): I.append(row('misplay, '+b,lambda d:d.of&fl(d).eq(b),lambda d:d.mis))
for h in (1,2):
    for b in ('ground','line','fly'): I.append(row('misplay, hit of %d, %s'%(h,b),lambda d:d.of&d.hb.eq(h)&fl(d).eq(b),lambda d:d.mis))
print('  past two errors: %d of %d; past three: %d'%(sum(abs(z)>2 for _,z in I),len(I),sum(abs(z)>3 for _,z in I)))
json.dump(dict(nine=N,inputs=I),was(HH+'/out/nine-%s-%d.json'%(Y,SE[0]),'w'))
print('\n3. READ, NOT GATED')
for b,n in enumerate(B3): row('throw, double, '+n,lambda d:d.of&d.hb.eq(2)&(bg(d)==b),lambda d:d.thr)
for b in ('ground','line','fly'): row('outfield, all kinds, ball '+b,lambda d:d.of&d.ball.eq(b),allof)
for b,n in enumerate(B3): row('infield throw, '+n,lambda d:low(d)&(bg(d)==b),lambda d:d.own)
def adv(d):
    t=d.bt.astype(float).copy()
    for i in (1,2,3): t+=np.where(d.occ&(1<<(i-1)),d['r%d'%i].astype(float).fillna(i)-i,0)
    return t
FG={'MLB':M.game_pk.nunique(),Y:O[Y].game_pk.nunique(),'joined':O['joined'].game_pk.nunique()}
def over(a,n,m):
    d=D[a]; d=d[d.w.notna()].copy(); d['ad']=adv(d); key=['hb','of','occ','o']; b0=d[~d.X].groupby(key)[['ad','w']].mean(); q=d[m(d)&d.X]; v=q[['ad','w']].values.astype(float)-b0.reindex(pd.MultiIndex.from_frame(q[key])).values; k=len(q)*2430/FG[a]; s=np.nanstd(v,axis=0)/np.sqrt(len(q)); u=np.nanmean(v,axis=0)
    l=pd.Series([x for x in (int(r3) if o&4 and r3==r3 else int(r2) if o&2 and not o&4 and r2==r2 else int(r1) if o==1 and r1==r1 else None for o,r1,r2,r3 in zip(q.occ,q.r1,q.r2,q.r3)) if x is not None and x==x])
    print('  %-22s %-6s %3.0f a league-season x %.2f (%.2f) bases beyond the same hit, %3.0f runs; batter past the hit %.0f of 100; lead runner home %.0f of 100'%(n,a,k,u[0],s[0],k*u[1],100*(q.bt>q.hb).mean(),100*(l==4).mean()))
for n,m,ar in (('misplay',lambda d:d.mis,('MLB',Y)),('outfield throw',lambda d:d.thr,('MLB',Y)),('infield throw, ground',lambda d:d.own,('MLB',Y)),('outfielders',allof,('MLB',Y,'joined')),('everyone',lambda d:d.X,('MLB',Y,'joined'))):
    for a in ar: over(a,n,m)
print('\n4. A TEAM-GAME (errors: on balls in play, plays with one)'); T={}
for a in A:
    t=G[a].groupby('y').mean()/2; t['hits']=t[['h1','h2','h3','hr']].sum(axis=1); t['earned share']=t.er/t.runs; o=O[a]; g=G[a].groupby('y').size(); t['errors']=o[o.what.notna()].groupby('y').size()/g/2; t['reached on error']=o[o.roe].groupby('y').size()/g/2; T[a]=t
g=M.groupby('y').game_pk.nunique(); print('  MLB: errors %.3f, reached on error %.3f'%(M[M.what.notna()].groupby('y').size().div(g).mean()/2,M[M.roe.astype(bool)].groupby('y').size().div(g).mean()/2))
f=lambda v:' '.join('%+.3f'%x for x in v)
for c in ('runs','hits','h2','earned share','errors','reached on error'):
    L={a:T[a][c].values for a in A}; p=(L[Y]+L[Y+'n']-L['joined']-L['joinedn'])/2; w=np.concatenate([L['joined']-L['joinedn'],L[Y]-L[Y+'n']]); nl=(w*w).mean()**.5/2
    print('  %-16s '%c+'; '.join('%s %.3f [%s]'%(a,L[a].mean(),' '.join('%.3f'%x for x in L[a])) for a in A)); print('       with the lever less without: %+.3f (%.3f) [%s]; %s less joined %+.3f [%s]; null pairs %+.3f, %+.3f'%(p.mean(),nl/2**.5,f(p),Y,(L[Y]-L['joined']).mean(),f(L[Y]-L['joined']),(L['joined']-L['joinedn']).mean(),(L[Y]-L[Y+'n']).mean()))
