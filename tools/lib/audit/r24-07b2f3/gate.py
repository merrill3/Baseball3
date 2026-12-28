# 7b2f3 (559): the 20 cells the brief judges on (launch under 14), ours less MLB with one decimal, MLB's own error, and the gates counted; triples by direction; 548's bands.   python3 -W ignore gate.py ARM[+level] ..   (Y=2026)
import sys,os; A=sys.argv[1:]; sys.argv=['x','r1']; HD=os.path.dirname(os.path.abspath(__file__)); s=open(HD+'/rows.py').read().split("rows(0,'A.")[0].replace("D[n]=(l,u)","D[n]=(l,u); M=l"); 
import io,contextlib; exec(s)
Z4=(('lines',38,99,8),('32-38',32,38,8),('gaps',12,24,5),('center',0,12,5)); c=lambda d,g,e:d[(d.b==0)&(d.p.abs()>=g[1])&(d.p.abs()<g[2])&(d.ev>=e[0])&(d.ev<e[1])]
m=one(D['r1'][0]); m=m[m.b==0]; T=(('left line',lambda d:d[d.p<-38]),('right line',lambda d:d[d.p>=38]),('gaps',lambda d:d[d.p.abs().between(12,24)]),('center',lambda d:d[d.p.abs()<12]),('all',lambda d:d))
mv=[[up(c(m,g,e)) for e in E5] for g in Z4]; n=[[len(c(m,g,e)) for e in E5] for g in Z4]
print('MLB, at 60 75 85 95 105 up: '+' | '.join('%s %s'%(g[0],' '.join('%.1f(%.1f;%d)'%(v,(v*(100-v)/k)**.5,k) for v,k in zip(a,b))) for g,a,b in zip(Z4,mv,n))); base=None
print('  triples '+' '.join('%s %.1f'%(t,tm(q(m))) for t,q in T))
for a in ['r1']+A:
    x,L=(a.split('+')+['0'])[:2]; SP=(30.,120.,float(L),.5+float(L)); globals()['SP']=SP; l=get(x)[0]; l=l[l.y.isin(YS)&(l.b==0)]; d=np.array([[two(c(l,g,e)) for e in E5] for g in Z4])-np.array(mv); base=d if base is None else base
    fail=[[abs(v)>g[3] for v in r_] for g,r_ in zip(Z4,d)]; worse=abs(d)-abs(base)>3; q8=[l[(l.p>=p)&(l.p<q)&(l.R==bool(R))] for R,p,q in LINE]; mb=[up(m[(m.p>=p)&(m.p<q)&(m.R==bool(R))]) for R,p,q in LINE]; b=np.array([two(z) for z in q8])-np.array(mb); w=np.array(n)
    print('%-8s '%a+' | '.join(' '.join('%+.1f%s%s'%(v,'*' if f else '','!' if k else '') for v,f,k in zip(r_,f_,k_)) for r_,f_,k_ in zip(d,fail,worse))+' || outside: %d of 20, worse than r1 by 3+: %d, mean miss %.1f, by balls %.1f | bands %s: %.1f | triples '%(np.sum(fail),worse.sum(),abs(d).mean(),(abs(d)*w).sum()/w.sum(),' '.join('%+.0f'%v for v in b),abs(b).mean())+' '.join('%.1f'%tr(q(l)) for t,q in T))
