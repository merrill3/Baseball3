# How much flies of one speed, launch and direction must differ for homers to come at each exit speed as in MLB: MLB's own balls (2025-26) through the contact's spin and our fences, a random w feet on each.   SCR=.. python3 fly18.py
from spin18 import *
q=json.load(open(__file__.rsplit('/',1)[0]+'/out/spin.json'))['published ratios, catch at 5 ft, no bat direction']; e=load((2025,2026),60000); e=e[(e.ev>=92)&(e.la>=20)&(e.la<40)]; hr=(e.events=='home_run').values; B0=[92,95,98,101,104,107,130]; i=np.digitize(e.ev,B0)-1; f=lambda h:' '.join('%5.1f'%(100*h[i==k].mean()) for k in range(6))+'   all %.1f'%(100*h.mean())
print(len(e),'balls of 20 to 40 degrees; homers %% at 92-95 95-98 98-101 101-104 104-107 107+ mph'); print('%-12s'%'MLB',f(hr))
with Pool(4) as P:
    W=(0,8,12,16,20,25,30)
    for w,h in zip(W,P.starmap(rate,[(e,q,3.,float(w)) for w in W])): print('%-12s'%('%d ft'%w),f(h),'  misses by %.1f'%np.sqrt(np.mean([(100*(h[i==k].mean()-hr[i==k].mean()))**2 for k in range(6)])))
