# 7b2f6 (567): a check of the reading itself. lib43's asked() hands a ball the pitcher or the catcher had to the infielder nearest it, as if it were his play. Does Savant? And what does the reach gate read without them?   python3 -W ignore whose.py ARM-3 [YEARS=2026]
import sys; from lib66 import *; import lib43
A=sav(YR); m=real(YR); b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y.isin(YR)&b.ev.notna()&(b.la<16)]
print(YR,'Savant\'s infield plays, outs by fielder %s | outs the search file gives him, launch under 16 (Savant also lists liners and pops) %s; pitcher\'s outs, launch under 10: %d'%(s4([(A.out&(A.pos==p)).sum() for p in (3,4,5,6)],'%6d'),s4([(b.out&(b.pos==p)).sum() for p in (3,4,5,6)],'%6d'),(m.out&(m.pos==1)).sum()))
o=toss(ARM[0],YR); a=asked(o); pc=a.who<=1; print('of ours, asked: %d; had by the pitcher or catcher %d (%.1f of 100); at 90 up %d of %d'%(len(a),pc.sum(),100*pc.mean(),(pc&(a.ev>=90)).sum(),(a.ev>=90).sum()))
W0=np.random.default_rng; r=[]
for j in range(1,11):
    np.random.default_rng=lambda s=None:W0((s or 0)+1000*j); lib43._c=None; A=sav(YR); a=asked(toss(ARM[0],YR)); z=[]; v=[]
    for t,d in (('as read',a),('without',a[(a.who>=2)])):
        n=0
        for p in (5,6,4):
            for e in MPH: g,k=reach(A,p,e); c,l=reach(d,p,e); x=(c-g).where((k>=50)&(l>=50)); n+=int((x.abs()>8).sum()); v.append(x.values)
        z.append(n)
    r.append((z,v))
np.random.default_rng=W0; R=np.array([x[0] for x in r]); V=np.nanmean(np.array([x[1] for x in r]),0); print('cells past 8 of 66, ten jitters: as read %.1f (%s); without the pitcher\'s and catcher\'s balls %.1f (%s)'%(R[:,0].mean(),' '.join(map(str,R[:,0])),R[:,1].mean(),' '.join(map(str,R[:,1]))))
print('ours less MLB, mean of ten jitters; feet from the spot',s4(F[:-1]+2.5))
i=0
for t in ('as read','without'):
    for p in (5,6,4):
        for e in MPH: print('  %-8s %s %d up %s | mean %+.1f'%(t,PN[p],e[0],s4(V[i],'%+4.0f'),np.nanmean(V[i]))); i+=1
