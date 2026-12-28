# 7b2f6c (574), 0 and 5: how many reach cells luck alone puts past 8: MLB's plays against MLB's own (season against season, half against half), read as the gate reads them (ten jitters).   python3 -W ignore luck.py
import sys; from lib66 import *; import multiprocessing as mp; W0=np.random.default_rng
def one(j):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); A=sav((2024,2025,2026)); r=W0(j); h=r.random(len(A)); Z=[]
    def n(a,b): return sum(int((x-y).where((k>=50)&(l>=50)).abs().gt(8).sum()) for p in (5,6,4) for e in MPH for (x,k),(y,l) in ((reach(a,p,e),reach(b,p,e)),))
    Y=lambda *y:A[A.y.isin(y)]; o=Y(2024,2025)
    # a field that is MLB's exactly: every play of the year asked again with the chance of its own smoothed cell, twenty times as many plays, so only MLB's luck is in it
    def floor(a,s):
        c=[]
        for p in (5,6,4):
            for e in MPH:
                g,k=reach(a,p,e); g,k=g.values/100,k.values; ok=k>=50; t=np.where(np.isnan(g),0,g); w=np.r_[0,k,0]; v=np.r_[0,t*k,0]; m=(v[:-2]+2*v[1:-1]+v[2:])/np.maximum(w[:-2]+2*w[1:-1]+w[2:],1); c.append(np.mean([(np.abs(100*(r.binomial(k.astype(int),m)/np.maximum(k,1)-m))[ok]>8).sum() for _ in range(200)]))
        return sum(c)
    return [n(Y(2024),Y(2025)),n(Y(2026),o),n(Y(2026),Y(2024)),n(Y(2026),Y(2025)),n(o[h[:len(o)]<.5],o[h[:len(o)]>=.5]),floor(o,0),floor(Y(2026),0)]
if __name__=='__main__':
    with mp.Pool(4) as p: R=np.array(p.map(one,range(1,11)))
    for i,t in enumerate(('2024 against 2025','2026 against 2024-25','2026 against 2024','2026 against 2025','a random half of 2024-25 against the other','a field exactly MLB\'s, 2024-25','a field exactly MLB\'s, 2026')): print('%-46s %.1f of 66 (%s)'%(t,R[:,i].mean(),' '.join('%.0f'%v for v in R[:,i])))
