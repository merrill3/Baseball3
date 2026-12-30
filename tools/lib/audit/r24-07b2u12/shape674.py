# 7b2u12 part 1, added after rows were seen: whose tries make MLB's sd (its middle is far narrower than a normal curve of that sd).   python3 -W ignore shape674.py > out/shape674.txt
from rel674 import *
from scipy.stats import kurtosis,skew
M=lists(); O=oursT(); O['left']=O.left.astype(bool); wd=lambda x:np.subtract(*np.percentile(x,[90,10]))/2.563
for nm,k in (('MLB',M),('ours',O)):
    for c,t in (('T2','at release'),('d','at the catch')):
        x=k[c]-k[c].mean(); print('%-5s %-12s sd %.2f, width by 10th and 90th %.2f, by 25th and 75th %.2f; skew %+.2f, tails (0 is a normal curve) %+.1f; tries past 10 ft from the mean: closer to second %.1f of 100, farther %.1f; the middle 96 of 100 alone: sd %.2f'%(nm,t,x.std(),wd(x),np.subtract(*np.percentile(x,[75,25]))/1.349,skew(x),kurtosis(x),*(100*(x*s>10).mean() for s in ((1,-1) if c=='T2' else (-1,1))),x[(x>x.quantile(.02))&(x<x.quantile(.98))].std()))
    for h in (0,1): q=k[k.left==bool(h)]; x=q.T2; print('      %s: %d tries, feet at release mean %.2f sd %.2f width %.2f | 5 to 95 %s; caught %.1f'%(('right','left')[h],len(q),x.mean(),x.std(),wd(x),pcs(x,Q,'%.1f'),100*q.out.mean()))
    w=[k[c]-k.groupby('i')[c].transform('mean') for c in ('T2','d')]; n=len(k)-k.i.nunique(); print('      inside a runner-season: sd at release %.2f, at the catch %.2f'%tuple((v@v/n)**.5 for v in w))
g=part(M),part(O); R,C=g[1]['rel']-g[0]['rel'],g[1]['catch']-g[0]['catch']; a=R*(g[0]['growth']+g[1]['growth'])/2; print("the gap in sd at the catch, %.2f ft: from the release %.2f (%.0f of 100), from the growth %.2f"%(C,a,100*a/C,C-a))
r,c=wd(O.T2)-wd(M.T2),wd(O.d)-wd(M.d); gm,go=wd(M.d)/wd(M.T2),wd(O.d)/wd(O.T2); a=r*(gm+go)/2; print("the gap in width by 10th and 90th, %.2f ft: from the release %.2f (%.0f of 100), from the growth %.2f (growth MLB %.3f, ours %.3f)"%(c,a,100*a/c,c-a,gm,go))
