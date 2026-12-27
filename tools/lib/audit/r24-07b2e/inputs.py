# Part 1.7: what our hard balls bring to the rule (fair and foul past the lines, 98 up at 20 to 40): bat direction, place, angle between ball and bat, speed lost. Each put on MLB's own marginal in turn, and the correlations.   python3 inputs.py
from lib7e import *
m=have(big()); m6=have(big((2026,))); o=our(*G4); o=o[o.meant>-900]; q=lambda v:T(np.quantile(v,[.05,.2,.5,.8,.95]),6)
for d in (m,m6,o): d['u']=d.la-d.aa; d['kept']=100*d.ev/(1.2242*d.bat_speed+.2018*d.release_speed)
A,A6,B=[d[HF(d)].copy() for d in (m,m6,o)]
for k in ('ad','ins','u','aa','la','ev','bat_speed','release_speed','kept'):
    for n,d in (('MLB',A),('26',A6),('ours',B)): print('%-14s %-5s mean %6.2f sd %5.2f | %s'%(k,n,d[k].mean(),d[k].std(),q(d[k])))
print('correlations: ad-ins ad-u ins-u ad-ev u-ev ad-kept u-kept'); 
for n,d in (('MLB',A),('26',A6),('ours',B)): c=d[['ad','ins','u','ev','kept']].corr(); print('%-5s'%n,T([c.loc[x] for x in (('ad','ins'),('ad','u'),('ins','u'),('ad','ev'),('u','ev'),('ad','kept'),('u','kept'))],6,2))
past=lambda d,**k:six(d,**k)
print('rule on MLB\'s     ',T(past(A))); print('rule on ours      ',T(past(B,lean=False,wild=False)),'| with lean and scatter',T(past(B)))
qm=lambda x,y:np.interp((np.argsort(np.argsort(x))+.5)/len(x),(np.arange(len(y))+.5)/len(y),np.sort(y))
def put(ks,base=B):
    z=base.copy()
    for k in ks:
        if k=='u': z['aa']=z.la-qm(z.u.values+1e-9*np.arange(len(z)),A.u.values)
        else: z[k]=qm(z[k].values+1e-9*np.arange(len(z)),A[k].values)
    return z
for ks in (['ad'],['ins'],['u'],['ad','ins'],['ad','u'],['ad','ins','u']): print('MLB\'s own spread of %-12s'%'+'.join(ks),T(past(put(ks),lean=False,wild=False)))
# all touched and all fair flies: is it the hardness that brings it?
print('\nthe angle between ball and bat and the climb, mean, by exit speed at launch 20 to 40; and direction\'s'); 
for lo,hi in ((70,80),(80,86),(86,92),(92,98),(98,104),(104,125)):
    f=lambda d:d[d.la.between(20,40)&(d.ev>=lo)&(d.ev<hi)]; print(lo,hi,' '.join('%s: n %.2f u %.1f (sd %.1f) ad %.1f (sd %.1f) |'%(n,1000*len(f(d))/len(d),f(d).u.mean(),f(d).u.std(),f(d).ad.mean(),f(d).ad.std()) for n,d in (('MLB',m),('26',m6),('ours',o))))
