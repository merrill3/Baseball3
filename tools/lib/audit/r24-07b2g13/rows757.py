# 757 part 1: every row for MLB, and the resampled draws (games whole, inside each year) into /root/w/b757-*.npy.   python3 -I -B -W ignore rows757.py [draws]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib757 import *; import time
M=own(theirs()); CUT=cuts(M); M=setup(M,CUT); HO=build(M); S=Side(M,HO).groups(); pd.to_pickle((CUT,HO),W+'/hold757.pkl')
gy,go=S.gy,S.go; IN=(gy<2026)&(go==0); SETS={'all':gy>0,'2024':gy==2024,'2025':gy==2025,'2026':gy==2026,'even':go==0,'odd':go==1,'input':IN,'judged':~IN}
def draw(a):   # one resample of the games of a set, each year by itself
    k,i=a; r=np.random.default_rng([757,list(SETS).index(k),i]); m=np.zeros(S.ng)
    for y in YS: g=np.flatnonzero(SETS[k]&(gy==y)); m+=np.bincount(r.choice(g,len(g)),minlength=S.ng) if len(g) else 0
    return S.rows(m)
if __name__=='__main__':
    n=int(sys.argv[1]) if len(sys.argv)>1 else 400; t=S.t
    print('balls in the steps',len(t['gm']),'; for F',len(S.a['gm']),'; side thirds cut at %.2f %.2f ft toward the hitter, height at'%tuple(CUT[1]),*('%.2f'%v for v in CUT[0])); mix=HO['all'].mix
    for j in range(9): print(' step %+d: of the mix at each width'%ST[j],' '.join('%s %.1f'%(LN[l],100*mix[HO['all'].lev[j]==l].sum()) for l in range(7)))
    w=HO['all'].w(t['cell'],t['s'],np.ones(len(t['s']))); i=touched(M,9)
    for c in ('z','ins','dep'): print(' held mean of',c,'by step',' '.join('%.2f'%v for v in np.bincount(t['s'],w*M[c].values[i],9)),'| as played',' '.join('%.2f'%v for v in M[c][i].groupby(M.s[i]).mean()))
    t0=time.time(); P={(k,wy):S.rows(v.astype(float),wy) for k,v in SETS.items() for wy in (1,2)}; np.save(W+'/p757.npy',np.stack([[P[k,wy] for k in SETS] for wy in (1,2)])); print('games',*('%s %d'%(k,v.sum()) for k,v in SETS.items()),'| a full pass %.1f s'%((time.time()-t0)/16),flush=True)
    with Pool(4) as Q:
        for k,nn in (('judged',n),('2024',n),('2025',n),('2026',n),('input',n//2)): np.save(W+'/b757-%s.npy'%k,np.stack(Q.map(draw,[(k,i) for i in range(nn)],chunksize=5))); print(k,'drawn %.0f s'%(time.time()-t0),flush=True)
