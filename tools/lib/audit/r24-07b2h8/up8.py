# 7b2h8, part 6: the share kept upward on the first bounce that chops' hits ask for, by the downward speed of the landing, with part 5's men (F) and no push: fitted on 2024, read on 2025 and 2026.   python3 -I -W ignore up8.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
H=((.33,'F'),(.37,'H37'),(.41,'H41'),(.45,'H45'),(.50,'H50')); down=lambda d:np.sqrt((d.ev*22/15*np.sin(np.radians(d.la)))**2+2*32.17*2.28); B=((0,55),(55,70),(70,80),(80,90),(90,100),(100,140)); M=real(); M['dn']=down(M); D={}
for e,n in H: D[e]=toss(n+'-v'); D[e]['dn']=down(D[e])
es=[e for e,_ in H]
def ask(y,a,b,z=0,lo=-30):
    f=lambda d:d.hit[(d.la<lo)&d.y.isin(y)&(d.dn>=a)&(d.dn<b)]; m=f(M); t=m.mean()+z*np.sqrt(m.mean()*(1-m.mean())/len(m)); h=[f(D[e]).mean() for e in es]; x=np.nan
    for i in range(4):
        if (h[i]-t)*(h[i+1]-t)<=0: x=es[i]+(t-h[i])*(es[i+1]-es[i])/(h[i+1]-h[i]); break
    else: x=np.inf if t>max(h) else -np.inf
    return x,m.mean(),len(m),h
for lo in (-30,-45):
    print('launch under %d. Downward speed at landing, ft/s: MLB hits (balls) | ours at up %s | the share asked for (one error each way)'%(lo,' '.join('%.2f'%e for e in es)))
    for y in ((2024,),(2025,),(2026,),YS):
        for a,b in B: x,m,n,h=ask(y,a,b,0,lo); print('  %-5s %3d to %3d: %4.1f (%4d) | %s | %.3f (%.3f to %.3f)'%('all' if len(y)>1 else y[0],a,b,100*m,n,f0([100*v for v in h],'%4.1f'),x,ask(y,a,b,-1,lo)[0],ask(y,a,b,1,lo)[0]))
X=[]; W=[]; Yy=[]
for a,b in B:
    x=ask((2024,),a,b)[0]; w=M[(M.y==2024)&(M.dn>=a)&(M.dn<b)]
    if np.isfinite(x): X.append(w.dn.mean()); Yy.append(x); W.append(1/max(.004,(ask((2024,),a,b,1)[0]-ask((2024,),a,b,-1)[0])/2))
k=np.polyfit(np.array(X)-80,Yy,1,w=W); print('2024\'s line: %.4f %+.5f x (downward speed - 80); at 40 60 80 100 120: %s'%(k[1],k[0],' '.join('%.3f'%(k[1]+k[0]*(v-80)) for v in (40,60,80,100,120))))
