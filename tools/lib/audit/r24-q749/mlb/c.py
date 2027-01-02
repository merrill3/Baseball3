# (c) noise on OUR depth; plus: ours with the glanced balls' speed as recorded (evw); plus ours' errors by batter instead of season
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); Nm,Ym=stats(m); tm=Nm.sum(0); AT=(26.5,33.5,39.5)
def rows(o,tag):
    No,Yo=stats(o,G=4)
    for s in (2,1,0):
        ref=tm[s].sum(0); f1=lambda N,Y:form(curve(N[s],Y[s],ref),at=AT[s]); f2=lambda N,Y:form(curve(N[s],Y[s],ref)); f3=lambda N,Y:form(curve(N[s],Y[s]))
        print('%-14s %-8s held, fixed %.1f: %s | held, own best: %s | raw own best: %s'%(tag,SN[s],AT[s],fmt(f1(No.sum(0),Yo.sum(0)),seas(No,Yo,f1)),fmt(f2(No.sum(0),Yo.sum(0)),seas(No,Yo,f2)),fmt(f3(No.sum(0),Yo.sum(0)),seas(No,Yo,f3))))
print('columns: centre, hard there, loss 12 deeper, 6 deeper, 6 farther, 12 farther')
rows(o,'ours exact')
r=np.random.default_rng(5)
for sd in (1,2,3,5):
    rows(prep(o,o.dep.values+r.normal(0,sd,len(o))),'ours +noise %d'%sd)
# the reverse: noise on MLB too (it can only flatten further): how fast MLB's loss falls per inch of extra noise
for sd in (2,3):
    q=prep(m,m.dep.values+r.normal(0,sd,len(m))); N2,Y2=stats(q,G=Nm.shape[0])
    for s in (2,1): ref=tm[s].sum(0); print('MLB +noise %d  %-8s held fixed: %s'%(sd,SN[s],fmt(form(curve(N2.sum(0)[s],Y2.sum(0)[s],ref),at=AT[s]),np.zeros(6))))
o2=o.copy(); o2['h']=100.*(o2.evw>=95); rows(o2,'ours evw')
print('ours hard share of fouls: used ev %.1f, as recorded %.1f; MLB %.1f | of glanced (route 1): used %.1f recorded %.1f'%(o.h[~o.fair].mean(),o2.h[~o2.fair].mean(),m.h[~m.fair].mean(),o.h[o.route==1].mean(),o2.h[o2.route==1].mean()))
# ours, errors by batter (cluster bootstrap) instead of by season
o3=o.copy(); o3['g']=pd.factorize(o3.who)[0]; N3,Y3=stats(o3)
for s in (2,1,0):
    ref=tm[s].sum(0); f1=lambda N,Y:form(curve(N[s],Y[s],ref),at=AT[s]); print('ours errors by %d batter ids %-8s held fixed: %s'%(N3.shape[0],SN[s],fmt(f1(N3.sum(0),Y3.sum(0)),boot(N3,Y3,f1,100))))
