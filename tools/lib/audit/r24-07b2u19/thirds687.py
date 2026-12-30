# 7b2u19 part 2, after curve.txt was seen: the thirds read like for like, the cover, and what kept the coin wide.   python3 -W ignore thirds687.py > out/thirds.txt
from lib687 import *; from scipy.optimize import brentq
M=lists(); TH=onto(M[(M.is_throw_held==0)&M['pop'].notna()].reset_index(drop=True)); TH['popm']=TH.groupby('g')['pop'].transform('mean'); O=oursT('e4',S12); mm,mo=M.d.mean(),O.d.mean(); rng=np.random.default_rng(6871)
l3=__import__('lib673'); print('THE TENTH (a tenth of a second of the catcher, catcher-seasons; error) and THE FOOT: MLB all tries %.1f (%.1f), %.2f (%.2f); thrown on %.1f (%.1f), %.2f (%.2f)'%(lambda a,b:(a[2],a[3],a[0],a[1],b[2],b[3],b[0],b[1]))(l3.row(M),l3.row(TH)))
w=.072; e=rng.normal(0,w,len(O)); O['own']=O['pop']+e
def P(a,x=0,keep=.251):  # keep: MLB's caught among tries thrown on
    f=lambda v:ndtr(-(O.m-O['pop'].mean()*0+x+v)/a); v=brentq(lambda v:f(v).mean()-keep,-1,1); return f(v)
sets=[('ours as played (coin .2317)',P(.2317,keep=.2152),'pop'),('coin .190',P(.190),'pop'),('coin .157 and a pop that varies by .072 try to try',P(.157,e),'own')]
T=lambda k,c:pd.qcut(k[c].rank(method='first'),3,labels=False)
def say(n,k,o,c,m): t=T(k,c); r=[]; [r.append('%.2f'%width(k.d[t==i],np.asarray(o)[t==i],m)[1]) for i in range(3)]; print('  %-52s %s'%(n,' | '.join(r)))
K=O.copy()
for n,p,_ in [(n,p*(.2152/p.mean()),0) for n,p,_ in sets]: K['x']=p; a=l3.row(K,'x'); print('  ours, %-50s tenth %.1f (%.1f), foot %.2f'%(n,a[2],a[3],a[0]))
print("ALL: MLB thrown on %.2f; "%width(TH.d,TH.out,mm)[1]+'; '.join('%s %.2f'%(n,width(O.d,p,mo)[1]) for n,p,_ in sets))
print("BY THE TRY'S OWN POP"); say('MLB thrown on',TH,TH.out,'pop',mm); [say(n,O,p,c,mo) for n,p,c in sets]
print("BY THE CATCHER'S MEAN POP"); say('MLB thrown on',TH,TH.out,'popm',mm); [say(n,O,p,'pop',mo) for n,p,c in sets]
print('BY TOP SPEED'); say('MLB thrown on',TH,TH.out,'sp',mm); [say(n,O,p,'sp',mo) for n,p,c in sets]
x=(O.d-mo).values
for n,p,_ in sets: print('  curve, %-48s %s'%(n,' '.join('%.1f'%(100*p[(x>=c-1)&(x<c+1)].mean()) for c in BINS)))
for n,k in (('all tries',onto(M[M['pop'].notna()|(M.is_throw_held==1)].reset_index(drop=True))),('thrown on',TH)): k=k.copy(); k['q']=k.groupby('g')['pop'].transform('mean'); k=k[k.q.notna()]; b,s=reg([k.q-1.95,k.d-56,k.sp-28],k.out,'probit'); print("MLB, probit on the catcher's mean pop, %s: luck %.3f (%.3f) s"%(n,-1/b[1],s[1]/b[1]**2))
