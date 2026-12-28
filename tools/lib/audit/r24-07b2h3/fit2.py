# 7b2h3 (563): how flat the clocks are: for each shape of rule, the best loss by both clocks, by the stopwatch alone and by the race alone, and the range within 4 of the best.   python3 -W ignore fit2.py
from lib63 import *
c=np.r_[np.arange(.05,.32,.025)]
SH=[('constant, rim as built',lambda x:dict(loss=x)),('constant, rim held',lambda x:dict(rim=1,loss=x))]+[('speed^%.1f, rim held'%p,(lambda p:lambda x:dict(rim=1,loss=x,by=[95,9,p]))(p)) for p in (.5,1,1.5,2,3)]+[('speed^2, cap %.2f'%m,(lambda m:lambda x:dict(rim=1,loss=x,by=[95,m]))(m)) for m in (.15,.2,.3)]+[('constant + circle %.2f'%z,(lambda z:lambda x:dict(rim=1,loss=x,circle=[13,z]))(z)) for z in (.05,.1)]
L=[f(x) for _,f in SH for x in c]; R=secs(L,'b').reshape(len(SH),len(c),10); np.save('/root/w/t/fit2.npy',R)
print('shape: loss at 95 ft/s that fits best, [within 4 of it], misfit: both clocks | the stopwatch alone | the race alone || at the best by both: 100 up, -30 to -20 (left out; g3 %.2f)'%secs([{}],'z')[0][5])
for (n,_),r in zip(SH,R):
    S=np.array([score(v) for v in r]); o='%-24s'%n
    for s in (S[:,0]+S[:,1],S[:,0],S[:,1]): i=s.argmin(); g=c[s<s[i]+4]; o+=' %.3f [%.3f to %.3f] %5.1f |'%(c[i],g.min(),g.max(),s[i])
    i=(S[:,0]+S[:,1]).argmin(); k=S[:,0].argmin(); print(o,'%.2f; at the stopwatch\'s own best %.2f, hands there %s'%(r[i][5],r[k][5],' '.join('%.2f'%v for v in RM-r[k][6:])))
