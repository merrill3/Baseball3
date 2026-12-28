# 7b2r5i, 597a: the A7 rows and right field on eight pairs, seeds 104 to 111, a8 less g8.   python3 -W ignore eight.py > out/eight.txt
import sys,glob,numpy as np,pandas as pd; sys.path.insert(0,'../r24-07b2r'); import both
S=list(range(104,112)); D='/root/w/r81'; R={}
for A in ('a8','g8'):
    for s in S:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','on_3b'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,A,s))]); n=2*d.game_pk.nunique(); c=lambda *v:d.events.isin(v); R[(A,s)]=dict(singles=c('single').sum()/n,doubles=c('double').sum()/n,triples=c('triple').sum()/n,dp=c('double_play','grounded_into_double_play').sum()/n,third=(c('single')&d.on_3b.notna()).sum()/n,n=n)
r=pd.DataFrame(R).T; z=r.loc['a8']-r.loc['g8']; N=r.loc['a8'].n.sum()
for k,w in dict(singles=.06,doubles=.03,triples=.012,dp=.03).items():
    m=z[k].mean(); e=z[k].std()/8**.5; c=np.sqrt(2*r.loc['g8'][k].mean()/N*(1-r.loc['g8'][k].mean()/38)); u=max(e,c); print('A7 %-8s %+.4f | error by seasons %.4f, by counting %.4f | gate %.3f, room %.1f errors | by season %s | last four alone %+.4f'%(k,m,e,c,w,(w-abs(m))/u,' '.join('%+.3f'%x for x in z[k]),z[k].values[4:].mean()))
print('beside the gate: singles with a runner on third %+.4f (%.4f)'%(z.third.mean(),z.third.std()/8**.5))
M=both.mlb(); f=lambda d:d[(d.kind=='f3h')&(d.pos==9)]; h=f(both.ours('a8',S,D)); m=100*f(M).tried.mean(); v=np.array([100*h[h.seed==s].tried.mean() for s in S]); p=100*h.tried.mean(); e=max(v.std(ddof=1)/8**.5,np.sqrt(p*(100-p)/len(h))); print('A2 right: MLB %.1f, ours %.1f (%.2f) on %d flies | %+.1f of 6, room %.1f errors | by season %s'%(m,p,e,len(h),p-m,(6-abs(p-m))/e,' '.join('%.1f'%x for x in v)))
