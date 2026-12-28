# 7b2f8 (631), 4: second toward first in the 66 cells, by who is charged with OUR balls through: as now (Savant's shares by direction, hits met past 110 ft only), the shares from every joined hit through (no 110 ft cut), to whoever came nearest; and with the balls MLB's first baseman takes there taken from our second baseman too. Ours less MLB, outs of 100, 2024-25 and 2026, everything tracked.   run.py cell2b8.py ARM ..
import sys; V_=sys.argv[1:]; sys.argv=['x','P0-M','YEARS=2024,2025,2026']
from sec import *; import ruler,own,lib43
q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); h=pd.read_pickle('/root/w/ht.pkl'); S=np.fromfile('/root/w/st-M.f32','f4').reshape(-1,16)
own.charge(); C0=lib43.charge().copy()
k=h.htr.isin([1,2]).values; g=h.t.values[k]; c=lib43.ck(q.R.values[k],g,q.ev.values[k]); t=np.zeros((128,4))+1e-6; np.add.at(t,(c,h.hp.values[k].astype(int)-3),1.); C1=np.cumsum(t/t.sum(1,keepdims=True),1)
d0,d1=np.diff(np.c_[np.zeros(128),C0],axis=1),np.diff(np.c_[np.zeros(128),C1],axis=1)
print('share of hits through charged to the second baseman, 90 up, by direction 9 12 .. 33: v R as now %s, every hit %s | v L as now %s, every hit %s'%tuple(' '.join('%.0f'%(100*D[96+i if R else 32+i,1]) for i in range(19,28)) for R in (1,0) for D in (d0,d1)))
A=pd.read_pickle('/root/w/oaa.pkl'); A=A[(A.way!='Back')&A.ft.notna()].copy(); A['R']=A.side=='R'; A['out']=(A.out==1)*1.
def cut1(o):   # MLB's first baseman's share of the balls infielders had, by place against second's usual spot and side; as many of our second baseman's go to the first baseman
    f=lambda i,x:S[i,5]*np.sin(np.radians(np.clip(x-S[i,4],-80,80))); B=np.arange(0,41,5); n=np.arange(len(q)); m=q.pos.isin([3,4])&(q.ev>=90); b=np.digitize(f(n,h.t.values),B)*2+q.R.values; M=[((q.pos==3)&m&(b==z)).sum()/max(1,(m&(b==z)).sum()) for z in range(20)]
    i=o.i.astype(int).values; bo=np.where(o.ev.values>=90,np.digitize(f(i,h.t.values[i]),B)*2+q.R.values[i],-1); w=o.who.values; r=np.random.default_rng(3); kill=np.zeros(len(o),bool)
    for z in range(2,18): a,b2=((w==3)&(bo==z)).sum(),((w==2)&(bo==z)).sum(); u=max(0,(M[z]-b2/(a+b2+1e-9))/(1-b2/(a+b2+1e-9)+1e-9)); kill|=(w==3)&(bo==z)&(r.random(len(o))<u)
    return o[~kill]
for a in [v for v in V_ if v not in 'AB']:
    G=toss(a+'-T',(2024,2025,2026))
    for y in (((2024,2025),) if 'A' in V_ else ((2026,),) if 'B' in V_ else ((2024,2025),(2026,))):
        g0=G[G.y.isin(y)]; L=A[A.y.isin(y)]
        for n,Cx,near,cu in (('as now',C0,False,False),('every hit\'s shares',C1,False,False),('to the nearest',C0,True,False),('as now, less the first baseman\'s',C0,False,True),('every hit\'s, less the first baseman\'s',C1,False,True)):
            lib43._c=Cx; o=oursown(a,near=near,o=cut1(g0) if cu else g0); V=[]
            for j in range(1,5): d=ruler.our(o,j); d=d[d.way!='Back']; V.append(past(cellsof(put(L,[L.sx+7,L.sy-6.5,L.ix+7,L.iy-6.5],L.ft,L.way,j),'own'),cellsof(d,'own')))
            M=np.nanmean(np.array(V),0); print('  %-3s %-9s %-38s second, 90 up %s | 98 up %s | cells past 8 of 66: %.1f'%(a,'-'.join(map(str,y)),n,s4(M[4],'%+4.0f'),s4(M[5],'%+4.0f'),np.mean([sum(int((np.abs(x)>8).sum()) for x in v) for v in V])),flush=True)
