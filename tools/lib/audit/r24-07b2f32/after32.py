# 7b2f32 (701), chosen AFTER rows were seen: who the words name on MLB's balls with no fielder in the list; outs on a bounce by speed; t7b and hbfw2 less none.   python3 -I -W ignore after32.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from read32 import *
m,S=load(['none','hbfw2','t7b'],10,25); z=m[m.man==0]; print('MLB no fielder listed: of 100 balls %.2f, hits of 100 such %.0f, words name an infielder %.0f, an outfielder %.0f, nobody %.0f'%(100*len(z)/len(m),100*hit(z).mean(),100*z['first'].between(1,6).mean(),100*(z['first']>=7).mean(),100*(z['first']==0).mean()))
row('infield hits, listed or by words',m,{a:o.assign(first=0) for a,o in S.items()},al,lambda d:hit(d)&(d.man.between(1,6)|((d.man==0)&d['first'].between(1,6))))
bo=lambda d:out(d)&~d.air&d.man.between(1,6); ca=lambda d:d.air&d.man.between(1,6)
for n,a,b in [('all',0,200),('under 70',0,70),('70 to 80',70,80)]+SP[1:]: q=lambda d:(d.ev>=a)&(d.ev<b); print(n,'(MLB %.1f of 100)'%(100*q(m).mean())); row('  infielder, out on a bounce',m,S,q,bo); row('  infielder, caught',m,S,q,ca); row('  outs, all',m,S,q,out)
for lo,hi in ((10,25),(25,40)):
    _,T=load(['none','hbfw2','t7b'],lo,hi); R={a:O(o,al,out) for a,o in T.items()}; print(lo,hi,'outs less none',{a:'%+.2f (%.2f)'%(R[a][0]-R['none'][0],np.hypot(R[a][1],R['none'][1])) for a in ('hbfw2','t7b')})
