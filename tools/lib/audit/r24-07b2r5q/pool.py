# 7b2r5q: the thin rows over every season held (none of these arms' words touch A5; B2 on the ground: hb10, hb15).   python3 -W ignore pool.py > out/pool.txt
import sys; sys.path[:0]=['../r24-07b2r']; import both,numpy as np
from statistics import NormalDist; _n=NormalDist()
class norm: cdf=staticmethod(lambda x:_n.cdf(float(x))); sf=staticmethod(lambda x:1-_n.cdf(float(x)))
A=[104,105,106,107,112,113,114,115]; Z=list(range(120,128)); Q=list(range(591,599)); L=[('h8','/root/w/r88',[104,105,106,107]),('h8','/root/w/r613',[112,113,114,115]),('h8','/root/w/r620',Z),('h8','/root/w/r622',Q),('hb10','/root/w/r88',A),('hb10','/root/w/r620',Z),('hb10','/root/w/r622',Q),('hb12','/root/w/r88',A),('hb13','/root/w/r620',Z),('hb15','/root/w/r622',Q)]
M=both.mlb(); T=dict(a5=lambda d:d[(d.kind=='f2t')&(d.outs==0)&(d.pos==8)],b2=lambda d:d[(d.kind=='s13')&(d.outs<2)&(d.la<10)],air=lambda d:d[(d.kind=='s13')&(d.outs<2)&(d.la>=10)&(d.tried==1)]); V={k:[] for k in T}
for a,D,S in L:
    d=both.ours(a,S,D)
    for s in S:
        e=d[d.seed==s]
        for k,f in T.items(): x=f(e); V[k].append((a,s,100*(x.out if k=='air' else x.tried).mean(),len(x)))
def say(n,v,m,w): v=np.array(v); e=v.std(ddof=1); mu=v.mean(); s6=e/6**.5; se=e/len(v)**.5; print('%-50s MLB %.1f within %d | %d seasons: %.2f (%.2f), a season scatters %.1f | room at six seasons %.1f errors; chance six seasons miss %.0f of 100'%(n,m,w,len(v),mu,se,e,(w-abs(mu-m))/s6,100*(norm.sf((m+w-mu)/np.hypot(s6,se))+norm.cdf((m-w-mu)/np.hypot(s6,se)))))
for g in (('h8',),('hb10',),('hb12','hb13','hb15'),('h8','hb10','hb12','hb13','hb15')): say('A5 center, '+' '.join(g),[x[2] for x in V['a5'] if x[0] in g],45.9,6)
say('B2 on the ground, hb10 hb15',[x[2] for x in V['b2'] if x[0] in ('hb10','hb15')],32.5,5)
v=np.array([x[2] for x in V['air'] if x[0] in('hb13','hb15')]); o=[(x[2]*x[3]/100,x[3]) for x in V['air'] if x[0] in('hb13','hb15')]; p=100*sum(a for a,_ in o)/sum(b for _,b in o); s6=v.std(ddof=1)/6**.5; m=3.0; em=.46
print('outs in the air under two out, hb13 hb15: %.2f of 100 over %d seasons, a season scatters %.2f; at six seasons the gap is %.1f errors of the two together (MLB 3.0, .46); chance it reads past two: %.0f of 100'%(p,len(v),v.std(ddof=1),(m-p)/np.hypot(s6,em),100*norm.cdf((m-2*np.hypot(s6,em)-p)/s6)))
