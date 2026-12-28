# 7b2p2 (555), paper before any season: the steps a fair deal should show (a million fresh draws, 7b2p's form: shape52.py) with v3's numbers and with MLB's plain fit, less MLB, beside the gates; and a league's own luck (300 deals of the size of one league).   python3 -W ignore paper55.py
import sys,os,json,numpy as np; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2p'); from shape52 import pct,lean,P,KD,C
W=json.load(open(H+'/../r24-07b2p/out/widths.json')); M={1:(-.81,-.54,-.41,-.28,-.10),2:(-6.71,-5.48,-4.30,-3.43,-2.37),3:(-11.24,-9.85,-8.53,-7.26,-6.11),4:(-13.96,-12.78,-11.46,-10.27,-9.26),5:(-17.62,-15.66,-13.71,-12.13,-10.66),6:(-10.70,-9.15,-7.55,-6.31,-5.39),7:(-11.11,-9.55,-8.16,-6.61,-5.30)}   # 552's table
A={'v3':json.load(open(H+'/arms/d1.json')),'plain':json.load(open(H+'/arms/r1.json'))}; n={1:270,2:190,3:330,4:160,5:210,6:290,7:80}; r=np.random.default_rng(9)   # pitchers with 50 of the kind in one of our leagues, about
def row(L,k): sh=1-7.84/94.4 if k==6 else L['MOVE.share'][C[k]]; sd=2.11 if k==6 else L['MOVE.speedSd'][C[k]]*(.58 if k==1 else 1); return pct(k,(1-sh)*94.4,sd,.2),sd
for a,L in A.items():
    print(a)
    for k in range(1,8):
        if a=='plain' and k not in(2,4,7): continue
        q,sd=row(L,k); w=np.array([W['step %s %d'%(KD[k],p)] for p in P]); d=q-M[k]; B=np.array([np.percentile(sd*lean(np.clip(r.standard_normal(n[k]),-3,3),.2),P) for _ in range(300)]).std(0)
        print('  %-9s'%KD[k],' '.join('%+.2f of %.2f%s'%(x,y,'*' if abs(x)>y else ' ') for x,y in zip(d,w)),'| one league\'s luck',' '.join('%.2f'%x for x in B),'| the mean of eight',' '.join('%.2f'%(x/8**.5) for x in B),'| a miss in one league, %%: %d'%(100*np.mean((np.abs(d+np.array([np.percentile(sd*lean(np.clip(r.standard_normal(n[k]),-3,3),.2),P) for _ in range(300)])-np.percentile(sd*lean(np.clip(r.standard_normal(200000),-3,3),.2),P))>w).any(1))))
