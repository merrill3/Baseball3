# 636b: is the lead's move the mix of flies, his draws, or the rule?   python3 -W ignore mix.py > out/mix.txt
import numpy as np,pandas as pd; D='/root/w/r636b'; S=(623,624,625,626); OUT=eval(open('/root/w/outparks').read()); C='play frm occ outs pos far v p sees ask sd clean go other how park inn diff'.split()
R=lambda a:pd.concat([pd.DataFrame(np.fromfile('%s/%s-%d.ldr'%(D,a,s),'f4').reshape(-1,18).astype('f8'),columns=C).assign(y=s) for s in S],ignore_index=True)
A={a:R(a) for a in ('hbf','hbr')}
for a,d in A.items(): print('%s: %d askings, every base and park; the choice differs with the rule the other way on %d'%(a,len(d),(d.go!=d.other).sum()))
A={a:d[(d.pos>=7)&(d.frm==3)&~d.park.isin(OUT)] for a,d in A.items()}; f,h=A['hbf'],A['hbr']
G=[('none out, alone',lambda d:(d.outs==0)&(d.occ==4)),('right, alone',lambda d:(d.pos==9)&(d.occ==4)),('all, alone',lambda d:d.occ==4),('none out, men behind',lambda d:(d.outs==0)&(d.occ>4)),('right, men behind',lambda d:(d.pos==9)&(d.occ>4)),('A1 none out, all',lambda d:d.outs==0),('A2 right, all',lambda d:d.pos==9)]
print('hbr less hbf, points of 100: goes = the mix (mean exact chance) + his own error\'s draws | errors: over flies; over seasons | the draws in each arm, goes less chance (error)')
for n,c in G:
    x,z=f[c(f)],h[c(h)]; v=lambda d:d.go.var(ddof=1)/len(d); dr=lambda d:(100*(d.go-d.p).mean(),100*np.sqrt((d.p*(1-d.p)).sum())/len(d)); q=[100*(z[z.y==s].go.mean()-x[x.y==s].go.mean()) for s in S]; m=100*(z.p.mean()-x.p.mean()); a,b=dr(x),dr(z)
    print('  %-22s %+.1f = %+.1f (%.1f) mix %+.1f (%.1f) draws | %.1f; %.1f | hbf %+.1f (%.1f), hbr %+.1f (%.1f) | seasons %s'%(n,100*(z.go.mean()-x.go.mean()),m,100*np.sqrt(x.p.var()/len(x)+z.p.var()/len(z)),b[0]-a[0],np.hypot(a[1],b[1]),100*np.sqrt(v(x)+v(z)),np.std(q,ddof=1)/2,*a,*b,' '.join('%+.1f'%k for k in q)))
print('HOW THE LONE LEAD CAME TO THIRD: share of flies, his mean chance, goes | hbf | hbr')
HN=('new to our eyes there','went up behind a lead','tagged up as the lead','another way')
for n,c in G[:3]:
    x,z=f[c(f)],h[c(h)]; print(' '+n)
    for k,w in enumerate(HN): print('  %-24s '%w+' | '.join('%5.1f [%d], %5.1f, %5.1f'%(100*(d.how==k).mean(),(d.how==k).sum(),100*d[d.how==k].p.mean(),100*d[d.how==k].go.mean()) for d in (x,z)))
    w=z[z.how!=1]; print('  without the men who went up behind a lead: hbr %.1f, less hbf %+.1f'%(100*w.go.mean(),100*(w.go.mean()-x.go.mean())))
B={'outs':lambda d:d.outs,'speed fifth':lambda d:pd.cut(d.v,[0,26.2,27.1,27.8,28.6,99],labels=False),'depth':lambda d:pd.cut(d.far,[0,260,290,320,350,999],labels=False),'field':lambda d:d.pos,'the catch, clean or not (thirds)':lambda d:pd.cut(d.clean,[-9,-.14,.14,9],labels=False)}
print('THE MIX ONE THING AT A TIME: shares of 100, hbf then hbr; points it gives at the chance both arms have in that cell')
for n,c in G[:3]:
    x,z=f[c(f)],h[c(h)]; w=pd.concat([x,z]); print(' '+n)
    for k,b in B.items(): t=w.groupby(b(w)).p.mean(); i,j=[b(d).value_counts(normalize=True).reindex(t.index).fillna(0) for d in (x,z)]; print('  %-34s %s | %s | %+.1f'%(k,' '.join('%.0f'%(100*u) for u in i),' '.join('%.0f'%(100*u) for u in j),100*((j-i)*t).sum()))
