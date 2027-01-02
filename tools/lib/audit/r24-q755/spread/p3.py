import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v755/spread'); from common import *
m,o=mlb(),ours()
# ---- our made direction on misses: the engine's own line (pitch.js 539) + the unit's lean (from touched) + a draw
J=dict(per=1.513,fast=.21,foot=3.03,up=-.99,mean=-1.0812,sd=3.1,x=[-14.8,-5.8,9.4,18.6],y=[-1.96,-1.41,.03,1.45],side=[.1705,.1243,.0859],high=[.1289,.1262,.1031],at=28.8)
def line(o):
    t=o.t.values; mm=np.where(t==2,1,np.where(t<2,0,2)); ins=o.ins.values; h=o.z.values-2.4
    turn=1+np.array(J['side'])[mm]*np.clip(ins,-1.5,1.5)+np.array(J['high'])[mm]*np.clip(h,-1.5,1.5)
    return J['per']*turn*(o.mph.values/88)**J['fast']*(o.dep.values-J['at'])+J['foot']*ins+J['up']*h+J['mean']+np.interp(o.vz.values,J['x'],J['y'])
L=line(o); hit=(o.res>0).values; r=o.ad.values-L; lean=pd.Series(r[hit]).groupby(o.unit.values[hit]).mean(); e=r-o.unit.map(lean).values
print('ours touched: direction less line less lean: SD %.2f ; its corr with dv %+.3f, with tm %+.3f, with depth %+.3f ; lean SD %.2f ; units with no touched ball %d'%(np.nanstd(e[hit]),np.corrcoef(e[hit],o.dv.values[hit])[0,1],np.corrcoef(e[hit],o.tm.values[hit])[0,1],np.corrcoef(e[hit],o.dep.values[hit])[0,1],lean.std(),o.unit.map(lean).isna().sum()))
base=L+o.unit.map(lean).fillna(0).values
def made(sd,seed,allrows=False):
    a=o.ad.values.copy(); dr=np.random.default_rng(seed).normal(0,sd,len(o)) if sd else 0
    if allrows: return base+dr
    a[~hit]=(base+dr)[~hit]; return a
ZB=[.6,1.2,1.6,2.2,2.9,3.5]; XB=[-1.2,-.83,-.3,.3,.83,1.2]; E9=[-40,-30,-20,-10,0,10,20,30]
def prep(q,raw):  # raw: direction in Savant's sign (negative = pull)
    q=own(q.assign(raw=raw)); n0=len(q); q=q[q.raw.notna()&(q.t>=0)].reset_index(drop=True)
    k=((q.t.values.astype(int)*3+q.st.values)*6+np.digitize(q.z.values,[1,1.6,2.2,2.9,3.5]))*4+np.digitize(np.abs(q.ins.values),[.4,.83,1.2])
    b=q.bs-q.bs.groupby(k).transform('mean'); q['d9']=b-b.groupby([q.who.values,q.y.values]).transform('mean')
    q['p9']=(q.t.values.astype(int)*3+q.st.values)*49+np.digitize(q.z.values,ZB)*7+np.digitize(q.ins.values,XB); q['b9']=np.digitize(q.raw.values,E9)
    q['g']=vcl(q).astype(np.int64)*10**7+((np.clip(np.floor(q.ins.values/.25),-8,8)+8)*100+np.clip(np.floor(q.z.values/.25),0,20)).astype(np.int64)*100+q.balls.values.astype(np.int64)*10+q.st.values
    q['ds']=np.digitize(q.dep.values,DEPE); q['miss']=100.*(q.res==0); return q
def slope(q,cell,x='d',lim=6,lo=None,y='miss'):
    xv=q[x].values; i=(np.abs(xv)<=lim) if lo is None else (xv>lo)&(xv<lim); i&=np.isfinite(q[y].values); xv=xv[i]; yv=q[y].values[i]; f=pd.factorize(cell[i])[0]; n=np.bincount(f)
    a=xv-(np.bincount(f,xv)/n)[f]; b=yv-(np.bincount(f,yv)/n)[f]; return (a*b).sum()/(a*a).sum()
R5=dict(lo=-8,lim=5)
def table(q,nm):
    g=q.g.values; b9=q.b9.values; p9=q.p9.values
    yrs=sorted(q.y.unique())
    def both(cell,**k): return '%+.2f [%s]'%(slope(q,cell,**k),' '.join('%+.2f'%slope(q[q.y==y],cell[(q.y==y).values],**k) for y in yrs))
    print('  %-5s n %d missed %.1f | 752 holds %s | +direction %s | 529 holds %s | 529 less direction %s'%(nm,len(q),q.miss.mean(),both(g),both(g*9+b9),both(p9*9+b9,x='d9',**R5),both(p9,x='d9',**R5)))
def bands(q,nm):
    out=[]
    for lab,s in [('pull30+',q.b9<=1)]+[(str(j),q.b9==j) for j in range(2,9)]:
        z=q[s.values]; out.append('%.2f(%d,%.0f)'%(slope(z,(z.p9*9+z.b9).values,x='d9',**R5),len(z),z.miss.mean()))
    print('  %-5s bands, 529 holds, pull to other way: slope(n,missed of 100):'%nm,' '.join(out))
M=prep(m,m.adraw.values)
print('MLB: corr of raw attack_direction with depth on touched %+.2f (negative: negative raw = pull)'%np.corrcoef(M.raw[(M.res>0)&M.dep.notna()],M.dep[(M.res>0)&M.dep.notna()])[0,1])
U=prep(o,-made(3.1,7))
KS=(('fastballs',lambda q:q.kind==0),('slow pitches',lambda q:q.kind>0),('breaking',lambda q:q.kind==1),('off-speed',lambda q:q.kind==2))
for kn,f in KS:
    print('==',kn)
    for nm,q in (('MLB',M),('ours',U)): table(q[f(q).values].reset_index(drop=True),nm)
print('== fastballs by band')
for nm,q in (('MLB',M),('ours',U)): bands(q[(q.kind==0).values].reset_index(drop=True),nm)
# ---- sensitivity of ours-with-direction to how the direction on misses is made
print('== ours, fastballs: how the made direction moves the price (752+direction | 529 holds | bands)')
for lab,raw in (('sd 3.1 seed 7',-made(3.1,7)),('sd 3.1 seed 8',-made(3.1,8)),('sd 0 (line only)',-made(0,0)),('sd 1.5',-made(1.5,7)),('sd 6',-made(6,7)),('sd 10',-made(10,7)),('touched ALSO remade, sd 3.1',-made(3.1,7,True)),('touched ALSO remade, sd 0',-made(0,0,True))):
    q=prep(o,raw); q=q[(q.kind==0).values].reset_index(drop=True); g=q.g.values
    bl=[]
    for s in [q.b9<=1]+[q.b9==j for j in range(2,9)]: z=q[s.values]; bl.append('%.2f'%slope(z,(z.p9*9+z.b9).values,x='d9',**R5))
    print('  %-28s %+.2f | %+.2f | %s'%(lab,slope(q,g*9+q.b9.values),slope(q,(q.p9*9+q.b9).values,x='d9',**R5),' '.join(bl)))
M.to_pickle(D+'M3.pkl'); U.to_pickle(D+'U3.pkl')
