# 7b2f6 (567), A: how far to each side, and how much later a man who was ruled short of it has it past the infield: a grid of arms scored on who had the ball, by fielder (third, short, second), seconds to his line and feet to his side (543's cells; the pitcher's balls left out). It never sees reach's gate, balls through, hits by speed or launch, or the place met.   python3 -W ignore fit66.py ARM .. [YEARS=2026]
from lib66 import *; import multiprocessing as mp
TB=np.array([.9,1.05,1.2,1.35,1.5,1.75,2.1]); FB=np.array([-32.5,-22.5,-17.5,-12.5,-7.5,-2.5,2.5,7.5,12.5,17.5,22.5,32.5]); M=None
def cells(d):
    d=d[(d.ev>=70)&(d.pos>=4)]; i=np.digitize(d.tline,TB)-1; j=np.digitize(d.feet,FB)-1; ok=(i>=0)&(i<6)&(j>=0)&(j<11); k=((d.pos.values.astype(int)-4)*66+i*11+j)[ok]; W=d.w.values[ok]; n=np.bincount(k,W,198); c=np.bincount(k,minlength=198); f=lambda v:np.bincount(k,W*np.asarray(v,float)[ok],198)/np.maximum(n,1e-9); return f(d.thru),f((d.hit>0)&~d.thru),c
def sc(a):
    o=cells(ourplays(a)); r=[]
    for q in (0,1):
        m,x=M[q],o[q]; ok=(M[2]>=40)&(o[2]>=30); p=(m+x)/2; z=np.where(ok,(x-m)/np.sqrt(np.clip(p*(1-p),.02,1)*(1/np.maximum(M[2],1)+1/np.maximum(o[2],1))+.02**2),0); w=M[2]*ok; r+=[(z**2).sum(),100*((x-m)*w).sum()/w.sum()]; s=np.arange(198)%11; g=(np.arange(198)//66)
        r.append([100*((x-m)*w)[(g==u)&v].sum()/w[(g==u)&v].sum() for u in (1,2,0) for v in ((s>0)&(s<4),(s>6)&(s<10))])
    return a,r,int(ok.sum())
M=cells(mlbplays())
if __name__=='__main__':
    print(YR,'misfit: gets by; hits he has; both | mean gap of 100, gets by; hits he has | gets by, 7 to 22 ft toward third, toward first: 3B SS 2B | hits he has, the same')
    with mp.Pool(4) as p:
        for a,r,n in p.imap(sc,ARM): print('%-6s %6.0f %6.0f %6.0f (%d cells) | %+.1f %+.1f | %s | %s'%(a,r[0],r[3],r[0]+r[3],n,r[1],r[4],f5(r[2],'%+5.1f'),f5(r[5],'%+5.1f')))
