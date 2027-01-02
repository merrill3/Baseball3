import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
o=ours(); m=mlb()
Wup=np.array([2.4984,3.2088]); RE,NEAR,POW,TWO,TIP,TAIL,BEND,BSD=4.1403,.1728,.6974,1.2487,3.0219,.0917,1.922,3.4824
i=(o.kind.values>0).astype(int); edge=np.maximum.reduce([np.abs(o.ins.values)-.83,1.6-o.z.values,o.z.values-3.5])
reach=-RE*np.maximum(0,edge+NEAR)**POW; two=-TWO*(o.st.values>=2); T=(o.dv-o.dvT).values
core=o.dvT.values-Wup[i]   # = y - tail*max(0,-y-tip)^bend  (hand and steady ignored)
y=core.copy()
for _ in range(40):
    e=np.maximum(0,-y-TIP); f=y-TAIL*e**BEND-core; df=1+TAIL*BEND*e**(BEND-1); y=y-f/df
print('inversion max err %.2g'%np.abs(y-TAIL*np.maximum(0,-y-TIP)**BEND-core).max())
tail=core-y; draw=y-reach-two
print('check bs = hz + dv: max abs diff %.3f ; draw SD %.3f (batSd %.4f), mean %+.3f, 99.9th/batSd %.2f ; share of swings: timing slows >0.5 mph %.1f, reach>0 %.1f, two %.1f, tail>0.1 mph %.1f'%(np.nanmax(np.abs(o.bs-o.hz-o.dv)),draw.std(),BSD,draw.mean(),np.percentile(draw,99.9)/BSD,100*(T<-.5).mean(),100*(reach<0).mean(),100*(two<0).mean(),100*(tail<-.1).mean()))
print('mean mph lost: timing %.2f reach %.2f two %.2f tail %.2f ; SD of each over all swings: timing %.2f reach %.2f two %.2f tail %.2f draw %.2f ; dv SD %.2f'%(T.mean(),reach.mean(),two.mean(),tail.mean(),T.std(),reach.std(),two.std(),tail.std(),draw.std(),o.dv.std()))
o['c_T']=T; o['c_reach']=reach; o['c_two']=two; o['c_tail']=tail; o['c_draw']=draw; o['c_hz']=o.hz+Wup[i]
C=['c_draw','c_T','c_reach','c_two','c_tail','c_hz']; NM=['own draw (+steady, hand)','timing (late/early)','reaching','two strikes','the tail','hitter level+up']
q=o[o.bs.notna()&(o.bs>=50)].copy(); g=q.groupby('unit'); q['nu']=g.bs.transform('size'); q['d']=q.bs-g.bs.transform('mean')
for c in C: q[c]=q[c]-g[c].transform('mean')
q=q[q.nu>=50].reset_index(drop=True); print('sum of parts less d: max abs %.3f'%np.abs(q[C].sum(axis=1)-q.d).max())
M0=own(m)
def shares(q,M,touched,sel=None,label=''):
    if touched: q=q[(q.res>0)&q.dep.notna()].reset_index(drop=True); M=M[(M.res>0)&M.dep.notna()].reset_index(drop=True)
    cf=c_touch if touched else c_all; cu,cm=cf(q),cf(M); w,_,_=mixw(cm,cu,100 if touched else 30)
    s=None if sel is None else sel(q); sm=None if sel is None else sel(M)
    sd,r,wt,ii=spread(q.d.values,cu,w,s,ret_resid=True); V=(wt*r*r).sum()/wt.sum(); out=[]; alone=[]
    for c in C:
        _,rc,_,_=spread(q[c].values,cu,w,s,ret_resid=True); out.append(100*(wt*r*rc).sum()/wt.sum()/V); alone.append(np.sqrt((wt*rc*rc).sum()/wt.sum()))
    _,r2,_,_=spread((q.c_draw+q.c_hz).values,cu,w,s,ret_resid=True); sd_draw=np.sqrt((wt*r2*r2).sum()/wt.sum())
    _,r3,_,_=spread((q.d-q.c_tail).values,cu,w,s,ret_resid=True); _,r4,_,_=spread((q.d-q.c_tail-q.c_T).values,cu,w,s,ret_resid=True); _,r5,_,_=spread((q.d-q.c_tail-q.c_reach).values,cu,w,s,ret_resid=True)
    f=lambda r_:np.sqrt((wt*r_*r_).sum()/wt.sum())
    ml=spread(M.d.values,cm,w,sm)[0]
    print('%-34s MLB SD %.2f ours %.2f | shares of our variance, of 100: %s | each alone SD: %s | ours with draw only %.2f, less tail %.2f, less tail+timing %.2f, less tail+reach %.2f'%(label,ml,np.sqrt(V),'; '.join('%s %.1f'%(n,v) for n,v in zip(NM,out)),' '.join('%.2f'%v for v in alone),sd_draw,f(r3),f(r4),f(r5)))
for touched in (True,False):
    print('\n==','TOUCHED inside kind x depth x strikes' if touched else 'ALL SWINGS inside kind x speed class x place')
    shares(q,M0,touched,None,'all')
    for k,kn in enumerate(('fastballs','breaking','off-speed')): shares(q,M0,touched,lambda x,k=k:(x.kind==k).values,kn)
    if touched:
        shares(q,M0,touched,lambda x:((x.dep>=21)&(x.dep<33)).values,'depth 21 to 33')
        shares(q,M0,touched,lambda x:((x.dep>=21)&(x.dep<33)&(x.kind==0)).values,'fastballs, depth 21 to 33')
        shares(q,M0,touched,lambda x:(x.dep<18).values,'depth under 18')
        shares(q,M0,touched,lambda x:(x.dep>=39).values,'depth 39 up')
        shares(q,M0,touched,lambda x:(np.maximum.reduce([np.abs(x.ins.values)-.83,1.6-x.z.values,x.z.values-3.5])<-.17),'in the zone (no reach term)')
        shares(q,M0,touched,lambda x:(np.maximum.reduce([np.abs(x.ins.values)-.83,1.6-x.z.values,x.z.values-3.5])>=-.17),'edge and off the zone')
