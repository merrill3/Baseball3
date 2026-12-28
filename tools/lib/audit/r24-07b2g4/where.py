# 7b2g4 part 2: whose is it? The rule on our own balls (does it say what was played), then on MLB's swings as tracked and with the camera's error drawn off.   python3 -W ignore where.py
from lawd import *; m=swung((2024,2025)); x=ours('g8a'); x['ad']=x.adt; x['aa']=x.aat; x['la']=x.la0; print('MLB with a bat',len(m),'ours',len(x))
def show(n,p,w=None):
    global REF; 
    for R in (True,False):
        i=LOWS(n[1])&(n[1].R==R).values&(abs(p)<=47); mm=sel(m,'low','85 up',R); print('  %-44s %s wrong place %3.0f | less MLB %s | 10 50 90 %s sd %.1f'%(n[0],'right' if R else 'left ',off(p[i],mm.land),T(H(p[i])-H(mm.land),'%+4.0f'),T(np.quantile(p[i],[.1,.5,.9])-np.quantile(mm.land,[.1,.5,.9]),'%+.1f'),p[i].std()))
LOWS=lambda d:((rnd(d.la)<=9)&(d.ev>=85)).values
show(('ours as played',x),x.land.values); show(('the rule on ours, no path',x),law(ST0,inp(x),draws(len(x))))
show(('the rule on MLB\'s, as tracked',m),law(ST0,inp(m),draws(len(m))))
for e,f in ((2.5,2.5),(3.8,3.6)): d=m.copy(); d['ad']=true(m,'ad',e,3); d['aa']=true(m,'aa',f,4); show(('the rule on MLB\'s, error %.1f off'%e,m),law(ST0,inp(d),draws(len(d))))
print('\nscatter of what the bat leaves, low 85 up: land on ad (as each has it), u, inside');
def res(d,l): X=np.c_[np.ones(len(d)),d.ad,np.minimum(d.la-d.aa,0),np.maximum(d.la-d.aa,0),d.ins]; b=np.linalg.lstsq(X,l,rcond=None)[0]; r=l-X@b; return 'slope on the bat %.2f, sd left %.1f, middle half %.1f'%(b[1],r.std(),np.subtract(*np.quantile(r,[.75,.25]))/1.349)
q=lambda d,l:(LOWS(d)&(abs(l)<=45)); i=q(m,m.land.values); print('  MLB',res(m[i],m.land.values[i])); l=x.land.values; i=q(x,l); print('  ours, true',res(x[i],l[i])); y=x.copy(); y['ad']=y.ad+np.random.default_rng(1).normal(0,3.8,len(y)); y['aa']=y.aa+np.random.default_rng(2).normal(0,3.6,len(y)); print('  ours, tracked',res(y[i],l[i])); l=law(ST0,inp(m),draws(len(m))); i=q(m,l); print('  the rule on MLB\'s',res(m[i],l[i]))
for n,d in (('MLB',m),('ours tracked',y)): i=LOWS(d); print('  bat points, 10 25 50 75 90, sd: %-12s'%n,' | '.join(T(d[i&(d.R==R).values].ad.quantile([.1,.25,.5,.75,.9]),'%.1f')+' %.1f'%d[i&(d.R==R).values].ad.std() for R in (True,False)))
