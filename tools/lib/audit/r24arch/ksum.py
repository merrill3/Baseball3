# Strikeouts and walks summed count by count, with one part of ours swapped for MLB's; foul tips are misses in both (4b10c's ks.py took MLB's early tips as fouls). state.md 526a.   python3 -I ksum.py HE.pkl DIR..
import pandas as pd,numpy as np,glob,sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def parts(D):
    D=D[D.pitch_type.notna()&D.balls.lt(4)&D.strikes.lt(3)]; c=(D.balls*3+D.strikes).astype(int).values; d=D.description.fillna(''); f=lambda y:np.bincount(c,np.asarray(y,float),12); n=np.bincount(c,minlength=12)
    m=(D.whiff.eq(1)|d.isin(['missed_bunt','bunt_foul_tip'])).values; sw=(D.swing.eq(1)|d.eq('missed_bunt')).values; X=d.str.startswith('hit_into_play').values; F=sw&~m&~X; C=d.isin(['called_strike','automatic_strike']).values; B=d.isin(['hit_by_pitch']).values; s=f(sw); t=n-s
    return dict(swing=s/n,called=f(C)/t,hbp=f(B)/t,miss=f(m)/s,foul=f(F)/(s-f(m))),n/n.sum()
def walk(p):
    v={0:1.}; K=W=L=0
    for i in range(4):
        for j in range(3):
            c=i*3+j; a=v.get(c,0); s=p['swing'][c]; S=s*p['miss'][c]; F=s*(1-p['miss'][c])*p['foul'][c]; C=(1-s)*p['called'][c]; B=(1-s)*(1-p['called'][c]-p['hbp'][c]); x=a/(1-F) if j==2 else a
            if j<2: v[c+1]=v.get(c+1,0)+x*(C+S+F)
            else: K+=x*(C+S); L+=x*C
            if i<3: v[c+3]=v.get(c+3,0)+x*B
            else: W+=x*B
    return 'K %.2f (looking %.2f) BB %.2f'%(100*K,100*L,100*W)
if __name__=='__main__':
    with Pool(4) as P: O=pd.concat(P.map(H.one,[p for x in sys.argv[2:] for p in sorted(glob.glob(x+'/pitches-*'))]))
    M=pd.read_pickle(sys.argv[1]); print('descriptions of ours',sorted(O.description.dropna().unique())); (m,nm),(o,no)=parts(M),parts(O); lab=['%d-%d'%(i,j) for i in range(4) for j in range(3)]
    for D,n in ((M,'MLB'),(O,'ours')): p=D[D.pa]; print(n,'seen K %.2f BB %.2f'%(100*p.k.mean(),100*p.ev.eq('walk').mean()))
    print('MLB summed',walk(m)); print('ours summed',walk(o)); 
    for k in m: print('  ours with MLB\'s',k,walk({**o,k:m[k]}))
    for ks in (('miss','foul'),('swing','called')): print('  with MLB\'s',ks,walk({**o,**{k:m[k] for k in ks}}))
    for j in range(3): e=np.array([c%3==j for c in range(12)]); print('  MLB\'s misses only at %d strikes'%j,walk({**o,'miss':np.where(e,m['miss'],o['miss'])}),"| MLB's called there",walk({**o,'called':np.where(e,m['called'],o['called'])}),"| MLB's fouls there",walk({**o,'foul':np.where(e,m['foul'],o['foul'])}),"| swing",walk({**o,'swing':np.where(e,m['swing'],o['swing'])}))
    print('by count, MLB/ours, %:'); 
    for k in ('swing','called','miss','foul'): print(' ',k.ljust(6),' '.join('%s %.0f/%.0f'%(l,100*a,100*b) for l,a,b in zip(lab,m[k],o[k])))
