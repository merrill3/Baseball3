import numpy as np,pandas as pd
S='/tmp/claude-0/s/436410762147/scratchpad/v34/sweep745/'; m=pd.read_pickle(S+'low.pkl'); Y=(2024,2025,2026); N=len(m)
def row(k,scale=1000):
    p=k.mean(); v=[k[m.y==y].mean() for y in Y]; e=max(np.sqrt(p*(1-p)/N),np.std(v,ddof=1)/3**.5); return scale*p,scale*e
toIF=m.defl&m.hit&~m.of&m.to.between(1,6)
print('deflected hits to another infielder: from (deflector) -> to:',{int(a):{int(b):int(n) for b,n in g.to.value_counts().sort_index().items()} for a,g in m[toIF].groupby('dfl')})
used=np.where(m.of&(m.man<7),8,m.man); first=m.man.values; last=np.where(toIF,m.to,used)
T16={1:(9.53,.22),3:(4.23,.20),4:(11.52,.53),5:(18.53,.54),6:(18.56,.46)}
print('B hits of 1,000 low balls by man: as the readers count (word for outfield only) | no word (first touch) | who ended with it everywhere (as our log) | t16f; t16f less MLB in joint errors under 1st and 3rd')
for p,n in ((3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher')):
    a=row(m.hit&(used==p)); b=row(m.hit&(first==p)); c=row(m.hit&(last==p)); u=T16[p]
    print('  %-8s %.2f (%.2f) | %.2f (%.2f) | %.2f (%.2f) | %.2f (%.2f) | %+.1f -> %+.1f ; move in old errors %+.1f'%(n,*a,*b,*c,*u,(u[0]-a[0])/np.hypot(u[1],a[1]),(u[0]-c[0])/np.hypot(u[1],c[1]),(c[0]-a[0])/a[1]))
a=row(m.hit&(used<7)&(used>0)); c=row(m.hit&(last<7)&(last>0)); print('infield hits of 1,000, all: as used %.2f (%.2f), by last man %.2f (no change expected)'%(*a,c[0]))
# share of each man's balls (by hit_location, with the word's outfield move) that another INFIELDER ended with: hits by the word; outs by a chain of three
out3=(m.e=='field_out')&(m.nroles>=3)&(m.firstrole==m.man)
for p,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')):
    a=(used==p); h=a&toIF; o=a&out3; print('  %-8s his balls %d: hits another infielder ended with %d, outs through another man %d: together %.1f of 100 (years %s)'%(n,a.sum(),h.sum(),o.sum(),100*(h|o).sum()/a.sum(),' '.join('%.1f'%(100*((h|o)&(m.y==y)).sum()/(a&(m.y==y)).sum()) for y in Y)))
print('per 1,000 low balls: hits off one infielder to another %.1f (years %s); one-out chains of three %.1f (years %s)'%(1000*toIF.mean(),' '.join('%.1f'%(1000*toIF[m.y==y].mean()) for y in Y),1000*out3.mean(),' '.join('%.1f'%(1000*out3[m.y==y].mean()) for y in Y)))
# force outs / double plays: the chain's first man vs hit_location
fo=m[m.e.isin(['force_out','grounded_into_double_play','fielders_choice_out','double_play'])]; print('force outs and double plays %d: hit_location equals the first role named %d'%(len(fo),(fo.man==fo.firstrole).sum()))
