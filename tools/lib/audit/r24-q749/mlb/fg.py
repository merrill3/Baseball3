# (f) MLB fouls with a depth but no speed: bounds. (g) the contrast inside launch groups, fouls in.
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); AT=(26.5,33.5,39.5); Gm=int(m.g.max())+1; Nm,Ym=stats(m); tm=Nm.sum(0)
a=mlb(); x=a[~a.fair&a.ev.isna()&a[['dep','bs','mph','ins']].notna().all(axis=1)].copy(); ids=pd.Index(pd.unique(m.who)); x['g']=ids.get_indexer(x.who); new=x.g<0; x.loc[new,'g']=Gm+pd.factorize(x.who[new])[0]; x['ev']=0.; x=prep(x); G2=int(max(x.g.max(),Gm-1))+1
print('(f) fouls with depth and speeds of bat and pitch but no exit speed: %d (of them from batters not otherwise in: %d)'%(len(x),new.sum()))
f=m[~m.fair]
for s in (2,1,0):
    sh=[]; 
    for cen in (AT[s]-12,AT[s]-6,AT[s],AT[s]+6,AT[s]+12):
        nx=((x.side==s)&(np.abs(x.dep-cen)<1.5)).sum(); nf=((f.side==s)&(np.abs(f.dep-cen)<1.5)).sum(); nt=((m.side==s)&(np.abs(m.dep-cen)<1.5)).sum(); sh.append('%.1f/%.1f'%(100*nx/(nx+nf),100*nx/(nx+nt)))
    print('  %-8s lacking a speed, of 100 fouls / of 100 touched, at 12 deeper, 6 deeper, ref, 6 farther, 12 farther: %s'%(SN[s],'  '.join(sh)))
def go(tag,hv):
    u=pd.concat([m,x.assign(h=hv)],ignore_index=True); N,Y=stats(u,G=G2)
    for s in (2,1,0):
        ref=tm[s].sum(0); f1=lambda N,Y:form(curve(N[s],Y[s],ref),at=AT[s]); f2=lambda N,Y:form(curve(N[s],Y[s])); print('  %-34s %-8s held, fixed: %s | raw own best: %s'%(tag,SN[s],fmt(f1(N.sum(0),Y.sum(0)),boot(N,Y,f1,100)),fmt(f2(N.sum(0),Y.sum(0)),boot(N,Y,f2,100))))
print('columns: centre, hard there, loss 12 deeper, 6 deeper, 6 farther, 12 farther')
go('without them (as the report)',0.) if False else None
go('all soft',0.)
# as hard as the tracked fouls of the same side and 3-inch step
k3=lambda q:(q.k1//3).clip(-1,12); rate=f.h.groupby([f.side,k3(f)]).mean(); hv=np.array([rate.get((s_,k_),0.) for s_,k_ in zip(x.side,k3(x))]); go('as hard as tracked fouls of the step',hv)
go('all hard (impossible, the far bound)',100.)
print('\n(g) inside launch groups, fouls in: hard share at the reference step and loss 12 deeper, 6 deeper, 6 farther, 12 farther; held to MLB side cells of the group')
for lo,hi,nm in ((-99,10,'under 10'),(10,25,'10 to 25'),(25,99,'25 up')):
    sm,so=(m.la>=lo)&(m.la<hi),(o.la>=lo)&(o.la<hi); N1,Y1=stats(m,sel=sm,G=Gm); N2,Y2=stats(o,sel=so,G=4)
    for s in (2,1,0):
        ref=N1.sum(0)[s].sum(0); f1=lambda N,Y:form(curve(N[s],Y[s],ref),at=AT[s]); f0=lambda N,Y:form(curve(N[s],Y[s]),at=AT[s])
        sh=lambda q,sel,cen:100*(sel&(q.side==s)&(np.abs(q.dep-cen)<1.5)).sum()/((q.side==s)&(np.abs(q.dep-cen)<1.5)).sum(); fo=lambda q,sel,cen:100*(~q.fair[sel&(q.side==s)&(np.abs(q.dep-cen)<1.5)]).mean()
        print('%-9s %-8s MLB  held %s | raw %s | of 100 touched in the group at 12 deeper, ref, 6 farther: %.0f %.0f %.0f; foul of 100 in group: %.0f %.0f %.0f'%(nm,SN[s],fmt(f1(N1.sum(0),Y1.sum(0))[1:],boot(N1,Y1,f1,100)[1:]),fmt(f0(N1.sum(0),Y1.sum(0))[2:],boot(N1,Y1,f0,100)[2:]),*[sh(m,sm,AT[s]+d) for d in (-12,0,6)],*[fo(m,sm,AT[s]+d) for d in (-12,0,6)]))
        print('%-9s %-8s ours held %s | raw %s | of 100 touched in the group at 12 deeper, ref, 6 farther: %.0f %.0f %.0f; foul of 100 in group: %.0f %.0f %.0f'%('','',fmt(f1(N2.sum(0),Y2.sum(0))[1:],seas(N2,Y2,f1)[1:]),fmt(f0(N2.sum(0),Y2.sum(0))[2:],seas(N2,Y2,f0)[2:]),*[sh(o,so,AT[s]+d) for d in (-12,0,6)],*[fo(o,so,AT[s]+d) for d in (-12,0,6)]))
