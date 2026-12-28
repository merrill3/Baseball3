# 7b2f9 (633), 3: the 66 cells, everything tracked, under three ways of charging OUR balls through: the shares as now (hits met past 110 ft), the shares from every joined hit, whoever came nearest. 2024-25 without a row joined to an odd game (cells7.py's list), and 2026.   run.py cells9.py ONE ARM | SUM ARM ..
import sys; M_,V_=sys.argv[1],sys.argv[2:]; sys.argv=['x','P0-M','YEARS=2024,2025,2026']; import pickle
from sec import *; import ruler,own,lib43
A0=pd.read_pickle('/root/w/oaa.pkl'); o_=pd.read_pickle('/root/w/oddrow.pkl').values; YS=(((2024,2025),True),((2026,),False)); RU=('as now','every hit','nearest'); N=[(PN[p],e[0],c) for p in (5,6,4) for e in MPH for c in range(-25,26,5)]
def lst(y,clean): a=A0.assign(o=o_); a=a[a.y.isin(y)&(a.way!='Back')&a.ft.notna()]; a=pd.concat([a[a.o!=1],a[a.o==0]]) if clean else a; a=a.copy(); a['R']=a.side=='R'; a['out']=(a.out==1)*1.; return a
if M_=='ONE':
    a=V_[0]; q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); h=pd.read_pickle('/root/w/ht.pkl'); own.charge(); C0=lib43.charge().copy(); k=h.htr.isin([1,2]).values; c=lib43.ck(q.R.values[k],h.t.values[k],q.ev.values[k]); t=np.zeros((128,4))+1e-6; np.add.at(t,(c,h.hp.values[k].astype(int)-3),1.); C1=np.cumsum(t/t.sum(1,keepdims=True),1); G=toss(a+'-T',(2024,2025,2026)); R={}
    for y,cl in YS:
        L=lst(y,cl); g0=G[G.y.isin(y)]; ml=[cellsof(put(L,[L.sx+7,L.sy-6.5,L.ix+7,L.iy-6.5],L.ft,L.way,j),'own') for j in range(1,6)]
        for n,C,near in ((RU[0],C0,False),(RU[1],C1,False),(RU[2],C0,True)): lib43._c=C; g=oursown(a,near=near,o=g0); R[y,n]=np.array([np.concatenate(past(m,cellsof((lambda d:d[d.way!='Back'])(ruler.our(g,j)),'own'))) for j,m in zip(range(1,6),ml)])
    pickle.dump(R,open('/root/w/cells9-%s.pkl'%a,'wb')); print('done',a); sys.exit()
D={a:pickle.load(open('/root/w/cells9-%s.pkl'%a,'rb')) for a in V_}
for y,_ in YS:
    M={a:{n:np.nanmean(D[a][y,n],0) for n in RU} for a in V_}; w={a:np.nanmax([M[a][n] for n in RU],0)-np.nanmin([M[a][n] for n in RU],0) for a in V_}; W=np.nanmean([w[a] for a in V_],0); soft=W>=5
    print('==','-'.join(map(str,y)),'| cells that can be read: %d of 66; that move 5 outs of 100 or more between the rules (mean of the arms): %d'%((~np.isnan(W)).sum(),soft.sum())); print('   which:',', '.join('%s %d up %+d ft (%.0f)'%(*N[i],W[i]) for i in np.flatnonzero(soft)))
    for a in V_:
        f=lambda k:' | '.join('%4.1f'%np.mean([((np.abs(v)>8)&k).sum() for v in D[a][y,n]]) for n in RU); al=np.ones(66,bool); print('  %-3s past 8, all cells (now | every hit | nearest) %s ; the firm cells only %s ; the soft ones %s ; its own cells moving 5 or more %d'%(a,f(al),f(~soft),f(soft),(w[a]>=5).sum()))
        print('        firm cells past 8 whatever the rule: '+', '.join('%s %d %+d (%+.0f)'%(*N[i],M[a][RU[0]][i]) for i in range(66) if not soft[i] and all(abs(M[a][n][i])>8 for n in RU)))
