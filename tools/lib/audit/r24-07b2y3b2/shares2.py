# 7b2y3b2 (733): MLB's side of the two conditions 730 lacked: the outfielder's throw by bases taken, the misplay by the ball; and the infield throw by bases taken. Counts only.
#   python3 -I -W ignore shares2.py > out/shares2.txt      (after ../r24-07b2y3a/HANDOFF.md 1, bip only)      Writes arms/y2.json and y2n.json: y1 plus the new words.
import sys,os,json; H0=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H0+'/../r24-07b2y3a')
from lib729 import *
M=mlb(); M=M[~M.bunt].copy(); HB={'single':1,'double':2,'triple':3}; M['hb']=M.events.map(HB); H=M[M.hit&M.hb.notna()&M.pos.notna()].copy(); H['hb']=H.hb.astype(int); H['occ']=H.occ.astype(int)
x=H.what.eq('hit'); of=H.pos.ge(7)
H['mis']=x&of&H.by.ge(7)&H.E.eq('F'); H['thr']=x&of&H.by.ge(7)&H.E.eq('T'); H['own']=x&H.pos.le(6)&H.ball.eq('ground')&H.E.eq('T')&H.by.eq(H.pos)
BG=['first only','second taken','third, second empty']; H['bg']=np.where(H.occ==0,-1,np.where((H.occ&2)>0,1,np.where((H.occ&4)>0,2,0)))
LG=['under 10','10 to 25','25 up']; H['lg']=H.ball.map({'ground':0,'line':1,'fly':2,'pop':2})
print('balls in play a game MLB %.2f'%(len(M)/M.game_pk.nunique())); q=H[of]; print('the seasons together put in: misplays %d, outfield throws with somebody on %d, infield throws %d; outfield hits with no kind of ball known %d'%(q.mis.sum(),(q.thr&(q.occ>0)).sum(),H.own.sum(),q.lg.isna().sum()))
on=q[q.occ>0]; ST={1:'1__',2:'_2_',3:'12_',4:'__3',5:'1_3',6:'_23',7:'123'}
def line(n,d,c): print('  %-30s %4d errors | %s'%(n,d[c].sum(),rate(d,d[c])))
print('1. outfield throws of 1,000 hits, somebody on [2024 2025 2026]')
for h,n in ((1,'single'),(2,'double'),(3,'triple')):
    for b in range(3): line(n+', '+BG[b],on[on.hb.eq(h)&on.bg.eq(b)],'thr')
for s in ST: line('single, state '+ST[s],on[on.hb.eq(1)&on.occ.eq(s)],'thr')
print('2. outfield misplays of 1,000 hits')
for h,n in ((1,'single'),(2,'double'),(3,'triple')):
    for b in range(3): line(n+', launch '+LG[b],q[q.hb.eq(h)&q.lg.eq(b)],'mis')
for b in range(3):
    for s,n in ((0,'nobody on'),(1,'somebody on')): line(n+', launch '+LG[b],q[q.occ.gt(0).eq(bool(s))&q.lg.eq(b)],'mis')
# 3. the infield throw: what 730's words expect of each group of bases, on MLB's own hits
W=json.load(open(H0+'/../r24-07b2y3b/arms/y1.json')); Y=W['ERR.onHit']; g=H[H.pos.le(6)&H.ball.eq('ground')&H.occ.gt(0)]; ex=g.pos.map(lambda p:Y['inf'][POS[int(p)-1]]*Y['on'])
print('3. the infield throw, somebody on: errors MLB made, errors 730\'s words (fielder x somebody on) expect, apart in errors')
far=0
for b in range(3):
    m=g.bg.eq(b); E=ex[m].sum(); k=g.own[m].sum(); s=np.sqrt((ex[m]*(1-ex[m])).sum()); far=max(far,abs(k-E)/s); print('  %-22s %3d for %5.1f, %+.1f | %s'%(BG[b],k,E,(k-E)/s,rate(g[m],g.own[m])))
s=g.bg.eq(1); E1,E0=ex[s].sum(),ex[~s].sum(); k1,k0=g.own[s].sum(),g.own[~s].sum(); z=(k1-(k1+k0)*E1/(E1+E0))/np.sqrt((k1+k0)*E1*E0/(E1+E0)**2)
print('  second taken against the rest (the third group has under 30 errors, so it is joined to first only; the two share one total, so this is the test): %d for %.1f and %d for %.1f, %+.2f errors apart; the largest group by itself %.2f'%(k1,E1,k0,E0,z,far)); BUILD=abs(z)>2
print('  ->','PAST TWO: built' if BUILD else 'not past two: not built')
# 4. the multipliers: old cell x a[cell] x f[group], raked inside each hit (triples with doubles); a group under 30 errors joined to its neighbour
def groups(d,c,g,order):
    G=[[i] for i in order]; n=lambda z:int(d[c][d[g].isin(z)].sum())
    while len(G)>1 and min(map(n,G))<30:
        i=min(range(len(G)),key=lambda j:n(G[j])); js=[j for j in (i-1,i+1) if 0<=j<len(G)]; j=min(js,key=lambda j:n(G[j])); a,b=min(i,j),max(i,j); G[a:b+1]=[G[a]+G[b]]
    return G,[n(z) for z in G]
def rake(d,c,cell,g,order,old,name,want=None):   # want: errors a cell should give, where the old word isn't the cell's own count (the infield's product)
    """{(cell, group): multiplier}"""
    G,n=groups(d,c,g,order); print('  %s: groups %s with %s errors'%(name,G,n)); cs=sorted(d[cell].unique()); K=np.array([[((d[cell]==k)&d[g].isin(z)).sum() for z in G] for k in cs],float); ec=np.array([d[c][d[cell]==k].sum() if want is None else want[k] for k in cs],float); eg=np.array([d[c][d[g].isin(z)].sum() for z in G],float); eg*=ec.sum()/eg.sum()
    p=ec/K.sum(1); assert np.allclose(p,[old(k) for k in cs],atol=6e-6),(p,[old(k) for k in cs]); a=np.ones(len(cs)); f=np.ones(len(G))
    for _ in range(500):
        f=eg/(K*(p*a)[:,None]).sum(0); w=(K*f).sum(1); a=K.sum(1)/w
    fit=K*(p*a)[:,None]*f; print('     f by group, the first 1: %s; made by cell %s for %s; by group %s for %s'%((f/f[0]).round(3),fit.sum(1).round(1),ec,fit.sum(0).round(1),eg))
    return {(k,i):float(a[u]*f[v]) for u,k in enumerate(cs) for v,z in enumerate(G) for i in z}
print('4. the multipliers')
tossOn=[[[1,1,1] for o in range(3)] for h in range(3)]; missBall=[[[1,1,1] for s in range(2)] for h in range(3)]
for hs,n in (((1,),'single'),((2,3),'double and triple')):
    d=on[on.hb.isin(hs)].copy(); d['cell']=d.hb*10+d.o
    for (k,i),v in rake(d,'thr','cell','bg',[1,0,2],lambda k:Y['toss'][k//10-1][k%10],'throw, '+n).items(): tossOn[k//10-1][k%10][i]=round(v,4)
    d=q[q.hb.isin(hs)&q.lg.notna()].copy(); d['cell']=d.hb*10+d.occ.gt(0)
    for (k,i),v in rake(d,'mis','cell','lg',[0,1,2],lambda k:Y['miss'][k//10-1][k%10],'misplay, '+n).items(): missBall[k//10-1][k%10][i]=round(v,4)
if BUILD:
    d=g.copy(); d['cell']=d.pos.astype(int); m=rake(d,'own','cell','bg',[1,0,2],lambda k:Y['inf'][POS[k-1]]*Y['on'],'infield throw',ex.groupby(d.cell).sum()); Y['infOn']={POS[p-1]:[round(m[p,i],4) for i in range(3)] for p in range(1,7)}
Y['tossOn']=tossOn; Y['missBall']=missBall; json.dump(W,open(H0+'/arms/y2.json','w')); W['BALL.nil']=True; json.dump(W,open(H0+'/arms/y2n.json','w'))
print('5. tossOn =',json.dumps(tossOn)); print('   missBall =',json.dumps(missBall)); print('   infOn =',json.dumps(Y.get('infOn')))
