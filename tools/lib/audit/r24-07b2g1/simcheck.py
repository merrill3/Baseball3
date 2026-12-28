from sim46 import *
d=prep(ours('r2','104 105')); d.attrs; x=replay(d,{}); a=d[d.fair]; b=x[x.fair]; print('fair of touched %.4f %.4f; front of bat %.4f %.4f'%(d.fair.mean(),x.fair.mean(),(d.r>0).mean(),x.kept.mean()))
for c in ('ad','aa','la','ev','p','front'): print(c,T(q5(a[c])),'|',T(q5(b[c])))
print('ground share',(a.la<10).mean(),(b.la<10).mean()); m=real(); print('launch by kind: MLB / base'); 
for R in (True,False): print([ '%s %.1f %.1f | low %.3f %.3f'%(KD[k],S(m,R)[S(m,R).k==k].la.mean(),S(a,R)[S(a,R).k==k].la.mean(),(S(m,R)[S(m,R).k==k].la<10).mean(),(S(a,R)[S(a,R).k==k].la<10).mean()) for k in range(6)])
