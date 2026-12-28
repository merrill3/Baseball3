# 7b2f6 (567), 5d: the leftover again, in finer cells: is it only that the first cells were wide?   python3 -W ignore fine.py ARM-3 SEASON "SEEDS"
import sys; NM,SN,SE=sys.argv[1:4]; import io,contextlib
src=open('left12.py').read().split("E_=[-1")[0].replace("print(","(lambda *a,**k:0)("); exec(src)
s['pd2'],o['pd2']=s.pdir,o.pdir
def gap(cols,t):
    for d in (s,o): d['c']=0; 
    for c,e in cols.items():
        for d in (s,o): d['c']=d.c*200+(np.digitize(d[c],e) if e is not None else d[c].astype(int))
    x=s.groupby('c').thru.agg(['mean','size']); y=o.groupby('c').thru.agg(['mean','size']); k=x.join(y,rsuffix='2',how='inner'); k=k[k.size2>=5]; w=k['size']; se=np.sqrt((w**2*(k['mean2']*(1-k['mean2'])/k.size2)).sum())/w.sum()
    print('%-52s season %.1f, same balls tossed %.1f: %+.1f of 1,000 (+- %.1f; %d of %d balls)'%(t,1e3*np.average(k['mean'],weights=w),1e3*np.average(k['mean2'],weights=w),1e3*np.average(k['mean']-k['mean2'],weights=w),1e3*se,w.sum(),len(s)))
R={'R':None}; ev=lambda w:{'ev':np.arange(40,122,w)}; la=lambda w:{'la':np.arange(-60,11,w)}; di=lambda w:{'pd2':np.arange(-48,48.1,w)}
gap({**R},'nothing but the hand'); gap({**R,**ev(5)},'speed 5'); gap({**R,**ev(2)},'speed 2'); gap({**R,**di(6)},'direction 6'); gap({**R,**di(3)},'direction 3'); gap({**R,**di(2)},'direction 2'); gap({**R,**la(5)},'launch 5'); gap({**R,**la(2)},'launch 2')
gap({**R,**ev(5),**di(3)},'speed 5, direction 3'); gap({**R,**ev(5),**la(5)},'speed 5, launch 5'); gap({**R,**ev(5),**la(5),**di(6)},'speed 5, launch 5, direction 6'); gap({**R,**ev(5),**la(5),**di(3)},'speed 5, launch 5, direction 3'); gap({**R,**ev(5),**la(3),**di(3)},'speed 5, launch 3, direction 3'); gap({**ev(5),**la(5),**di(3)},'the same without the hand')
gap({**R,**ev(5),**la(5),**di(6),'aa':np.array([5,11])},'speed 5, launch 5, direction 6, the climb')
