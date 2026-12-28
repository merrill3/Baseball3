# 7b2f7 (624): the 66 cells (outs of 100, past 8; 598a's gate 4) with the rows a fit has seen taken out: 2024-25's list less every row joined to an odd game, those joined to an even one twice; 2024 and 2025 also alone; the whole list beside. Controls: CTL (P0 for MLB, another draw; today's against it).   run.py cells7.py ARM-NAME .. [CTL]
import sys; V_=[a for a in sys.argv[1:] if a!='CTL']; CT='CTL' in sys.argv; sys.argv=['x','P0-M','YEARS=2024,2025,2026']
from sec import *; import ruler
A0=pd.read_pickle('/root/w/oaa.pkl'); J=pd.read_pickle('/root/w/j.pkl'); KEY=['y','id','pos','sx','sy','ix','iy','ft','side','ev','hit','out','err']; J=J.rename(columns={'stand':'side'}); J['ev']=J.mph; J['odd']=J.game_pk%2
k=lambda d:pd.util.hash_pandas_object(d[KEY].assign(**{c:pd.to_numeric(d[c]).astype(float) for c in KEY if c!='side'}),index=False).values
g=pd.Series(J.odd.values,k(J)); g=g[~g.index.duplicated(keep=False)]; h=k(A0); o=g.reindex(h).values; dup=pd.Series(h).duplicated(keep=False).values; o=np.where(dup,np.nan,o)   # 1 odd, 0 even, nan: not joined
def lst(y,clean):
    a=A0.assign(o=o); a=a[a.y.isin(y)&(a.way!='Back')&a.ft.notna()]; a=pd.concat([a[a.o!=1],a[a.o==0]]) if clean else a; a=a.copy(); a['R']=a.side=='R'; a['out']=(a.out==1)*1.; return a
def mlb_(a,j): return put(a,[a.sx+7,a.sy-6.5,a.ix+7,a.iy-6.5],a.ft,a.way,j)
YS=(((2024,2025),True),((2024,),True),((2025,),True),((2026,),False),((2024,2025),False))
if __name__=='__main__':
    print('rows of the list 2024-25: %d, joined to an odd game %d, to an even one %d'%tuple(((A0.y<2026).sum(),((A0.y<2026)&(o==1)).sum(),((A0.y<2026)&(o==0)).sum())))
    if CT:
        O={a:toss(a+'-M',(2024,2025,2026)) for a in ('P0','v0')}
        for y,cl in (((2024,2025),True),((2026,),False)):
            n=int((lst(y,cl).ev>=90).sum()*(1/1.5 if cl else 1)); R=[]
            for j in range(1,5):
                w=lambda a,dr,jj:(lambda d:d[(d.way!='Back')&(d.ev>=90)])(ruler.our(oursown(a,near=False,o=O[a][(O[a]['_']==dr)&O[a].y.isin(y)]),jj)); A=w('P0',0,j); A=A.sample(min(n,len(A)),random_state=j); B=w('P0',1,j+20); T=w('v0',1,j+20); c=lambda P,Q,z:sum(int((np.abs(x)>8).sum()) for x in past(cellsof(P,z),cellsof(Q,z))); R.append([c(A,B,'own'),c(A,T,'own'),c(A,B,'true'),c(A,T,'true')])
            print('control',y,'rows 90 up',n,'| zero %.1f, today\'s against P0 %.1f; read exactly: zero %.1f, today\'s %.1f'%tuple(np.mean(R,0)))
    for a in V_:
        G_=toss(a,(2024,2025,2026))
        for y,cl in YS:
            L=lst(y,cl); g_=oursown(a,near=False,o=G_[G_.y.isin(y)]); V=[]
            for j in range(1,9): d=ruler.our(g_,j); d=d[d.way!='Back']; V.append(past(cellsof(mlb_(L,j),'own'),cellsof(d,'own')))
            z=[sum(int((np.abs(x)>8).sum()) for x in v) for v in V]; M=np.nanmean(np.array(V),0); print('%-7s %-10s %-22s cells past 8 of 66: %.1f (%d to %d)'%(a,'-'.join(map(str,y)),'no fitted row' if cl else 'whole list',np.mean(z),min(z),max(z)),flush=True)
            if len(y)==2 and not cl: continue
            if len(y)==1 and cl: continue
            [print('    %s %d up %s'%(PN[p],e[0],s4(M[i],'%+4.0f'))) for i,(p,e) in enumerate((p,e) for p in (5,6,4) for e in MPH)]
