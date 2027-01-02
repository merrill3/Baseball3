# (a) no smoothing, no parabola: raw 3-inch windows; reweighting instead of regression
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from core import *
m,o=get(); Nm,Ym=stats(m); No,Yo=stats(o); print('MLB batters',Nm.shape[0],'balls 12-48:',int(Nm.sum()),'ours',int(No.sum()))
R={}
for fair in (0,1):
    if fair: Nm,Ym=stats(m,sel=m.fair,G=Nm.shape[0]); No,Yo=stats(o,sel=o.fair,G=4)
    print('\n######## %s'%('FAIR ONLY' if fair else 'ALL TOUCHED'))
    for s in (2,1,0):
        tm,to=Nm.sum(0)[s],No.sum(0)[s]; ref=win(tm).sum(0)*0+tm.sum(0)  # MLB's cell shares on this side, all depths
        refw=win(tm) # MLB's cells in each window
        print('\n== %s: columns: best window centre, hard share there, loss 12 deeper, 6 deeper, 6 farther, 12 farther (error)'%SN[s])
        for nm,fnm,fno in (('raw, nothing held      ',lambda N,Y:form(curve(N[s],Y[s])),lambda N,Y:form(curve(N[s],Y[s]))),
                           ('both to MLB side cells ',lambda N,Y:form(curve(N[s],Y[s],ref)),lambda N,Y:form(curve(N[s],Y[s],ref))),
                           ('ours to MLB joint/step ',lambda N,Y:form(curve(N[s],Y[s])),lambda N,Y:form(curve(N[s],Y[s],refw))),
                           ('held, at fixed 39.5/33.5/26.5',lambda N,Y:form(curve(N[s],Y[s],ref),at=(26.5,33.5,39.5)[s]),lambda N,Y:form(curve(N[s],Y[s],ref),at=(26.5,33.5,39.5)[s]))):
            vm=fnm(Nm.sum(0),Ym.sum(0)); em=boot(Nm,Ym,fnm); vo=fno(No.sum(0),Yo.sum(0)); eo=seas(No,Yo,fno)
            print(' %s MLB  %s\n %s ours %s'%(nm,fmt(vm,em),' '*len(nm),fmt(vo,eo))); R[fair,s,nm.strip()]=(vm,em,vo,eo)
        # the plain table: non-overlapping 3-inch bins from 12, held to MLB side cells
        cm,co=curve(tm,Ym.sum(0)[s],ref)[::3],curve(to,Yo.sum(0)[s],ref)[::3]; rm,ro=curve(tm,Ym.sum(0)[s])[::3],curve(to,Yo.sum(0)[s])[::3]
        print(' bins 12-15 ... 45-48, held: MLB ',' '.join('%5.1f'%x for x in cm)); print('                              ours ',' '.join('%5.1f'%x for x in co))
        print(' raw:                        MLB ',' '.join('%5.1f'%x for x in rm)); print('                              ours ',' '.join('%5.1f'%x for x in ro))
        print(' n per bin MLB',' '.join('%d'%x for x in win(tm).sum(1)[::3]),'| ours',' '.join('%d'%x for x in win(to).sum(1)[::3]))
    # C4 shift of best depth inside less outside
    for nm,rf in (('raw',0),('held',1)):
        def sh(N,Y):
            b=[]
            for s in (2,0):
                ref=Nm.sum(0)[s].sum(0) if rf else None; b.append(X[np.nanargmax(curve(N[s],Y[s],ref))])
            return np.array([b[0]-b[1],b[0],b[1]])
        print('shift of best window (inside less outside; inside; outside) %s: MLB %s | ours %s'%(nm,fmt(sh(Nm.sum(0),Ym.sum(0)),boot(Nm,Ym,sh)),fmt(sh(No.sum(0),Yo.sum(0)),seas(No,Yo,sh))))
pd.to_pickle(R,S+'/a.pkl')
