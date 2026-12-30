# 7b2u13 part 1: MLB's handed starts per chance, on paper. Counts only; Savant's lists and tables stay outside the repository.   python3 -W ignore mlb676.py > out/mlb676.txt     ; writes out/mlb676.json (the levers' numbers and the fit's aims)
from lib676 import *; Y3=(2024,2025,2026)
M=lists(); mu=M.T2.mean(); M['k']=kind(M.T2,mu); T=mtabs(); p,a=T['p'],T['a']; ch={h:sum(p.n[(p.left==h)]) for h in (0,1)}; O=dict(mean=float(mu))
def rate(num,den,ny,dy):        # per 1,000 chances, error: the larger of Poisson's and the years'
    r=1000*num/den; y=[1000*x/z for x,z in zip(ny,dy)]; return r,max(1000*max(num,1)**.5/den,float(np.std(y,ddof=1))/3**.5),y
print("tries %d (delayed out), mean %.2f ft off the base at release; chances: off right-handers %d, left %d; with a sprint speed %d"%(len(M),mu,ch[0],ch[1],a.n_init.sum()))
print("1. BY THE PITCHER'S HAND, of 1,000 chances (error) | by year | tries, share of the hand's tries")
for i,kn in enumerate(KINDS):
    q={}
    for h in (0,1): z=M[(M.left==h)&(M.k==i)]; q[h]=rate(len(z),ch[h],[(z.y==y).sum() for y in Y3],[p.n[(p.left==h)&(p.y==y)].sum() for y in Y3]); print('  %-12s %s  %6.3f (%.3f) | %s | %4d, %.2f of 100'%(kn,'LR'[1-h] if 0 else ('right','left ')[h],*q[h][:2],' '.join('%.3f'%v for v in q[h][2]),len(z),100*len(z)/(M.left==h).sum()))
    O[kn]=[[float(v) for v in q[h][:2]] for h in (0,1)]; r=q[0][0]/q[1][0]; print('     right over left %.2f (%.2f)'%(r,r*((q[0][1]/q[0][0])**2+(q[1][1]/q[1][0])**2)**.5))
print("2. BY THE RUNNER'S SPEED, of 1,000 chances (error)"); M['lb']=[speed(i,y) or np.nan for i,y in zip(M.r,M.y)]; O['bands']={}; B=np.where(M.lb.notna(),band(M.lb),9); A=band(a.v)      # one ruler for tries and chances: the season leaderboard's speed (the list's own field reads .2 ft/s higher)

for i,kn in enumerate(['all tries']+KINDS):
    r=[]
    for b in range(5): z=M[(B==b)&((M.k==i-1)|(i==0))]; r.append(rate(len(z),a.n_init[A==b].sum(),[(z.y==y).sum() for y in Y3],[a.n_init[(A==b)&(a.y==y)].sum() for y in Y3]))
    print('  %-12s '%kn+' | '.join('%s %6.2f (%.2f)'%(BANDS[b],*r[b][:2]) for b in range(5))); O['bands'][kn]=[[float(v) for v in x[:2]] for x in r]
print('   the band\'s chances: '+' '.join('%.1f'%(100*a.n_init[A==b].sum()/a.n_init.sum()) for b in range(5))+' of 100')
R={h:tab('run','2B','All-'+'RL'[h]) for h in (0,1)}; O['hb']={}
print('   by both, all tries of 1,000 chances (error)')
for h in (0,1):
    d=R[h]; v=np.array([speed(i,y) or np.nan for i,y in zip(d.id,d.y)],float); d=d.assign(v=v); d=d[d.v.notna()]; g=band(d.v); r=[rate(((B==b)&(M.left==h)).sum(),d.n_init[g==b].sum(),[((B==b)&(M.left==h)&(M.y==y)).sum() for y in Y3],[d.n_init[(g==b)&(d.y==y)].sum() for y in Y3]) for b in range(5)]; O['hb'][str(h)]=[[float(q) for q in x[:2]] for x in r]
    w=[rate(((B==b)&(M.left==h)&(M.k>0)).sum(),d.n_init[g==b].sum(),[((B==b)&(M.left==h)&(M.k>0)&(M.y==y)).sum() for y in Y3],[d.n_init[(g==b)&(d.y==y)].sum() for y in Y3]) for b in range(5)]
    print('   %s '%('right','left ')[h]+' | '.join('%s %.2f (%.2f)'%(BANDS[b],*r[b][:2]) for b in range(5))+'\n      handed '+' | '.join('%.2f (%.2f)'%w[b][:2] for b in range(5)))
q=a[a.n_init>=162]; c=curve(q.t,q.n_init); rng=np.random.default_rng(676); ix=[np.flatnonzero(q.id==i) for i in q.id.unique()]; bt=np.array([curve(*q[['t','n_init']].values[np.concatenate([ix[j] for j in rng.integers(0,len(ix),len(ix))])].T) for _ in range(300)]).std(0); yy=np.array([curve(q.t[q.y==y],q.n_init[q.y==y]) for y in Y3]); e=np.maximum(bt,yy.std(0,ddof=1)/3**.5)
print('   tries of 100 chances by runner (%d seasons of 162 chances or more; delayed in): '%len(q)+' | '.join('%s %.2f (%.2f)'%z for z in zip(CUR,c,e))); O['curve']=[[float(x),float(y)] for x,y in zip(c,e)]
print('3. THE FEET, off the base at release (from the mean)')
for i,nm in ((1,'big'),(2,'early')):
    z=M[M.k==i]; Q=np.percentile(z.T2,np.arange(0,101,10)); O[nm+' feet']=[round(float(x),2) for x in Q]; print('  %-12s %d tries: least to most by tens %s | mean %.2f sd %.2f | by year, median %s'%(KINDS[i],len(z),' '.join('%.1f'%(x-mu) for x in Q),z.T2.mean()-mu,z.T2.std(),' '.join('%.1f'%(z.T2[z.y==y].median()-mu) for y in Y3)))
    print('       off right %.1f (%.1f), left %.1f (%.1f) mean; by speed under 27 / 27 to 28 / 28 and up: %s; caught %d; held %.0f of 100; feet covered to the catch 10 50 90 %s; feet to go 10 50 90 %s'%(*[x for h in (0,1) for x in (z.T2[z.left==h].mean()-mu,z.T2[z.left==h].std()/(z.left==h).sum()**.5)],' '.join('%.1f'%(z.T2[(z.lb>=l)&(z.lb<u)].mean()-mu) for l,u in ((0,27),(27,28),(28,40))),z.out.sum(),100*z.is_throw_held.mean(),pcs(z['cov'],(10,50,90),'%.1f'),pcs(z.d,(10,50,90),'%.1f')))
print('4. THE CATCHER HOLDS THE BALL, of 100 tries, by feet past the mean at release (tries)\n  '+' | '.join('%+d to %+d %.0f (%d)'%(l,u,100*z.is_throw_held.mean(),len(z)) for l,u in ((-9,-4),(-4,-2),(-2,0),(0,2),(2,4),(4,6),(6,8),(8,10),(10,12),(12,14),(14,30)) for z in [M[(M.T2-mu>=l)&(M.T2-mu<u)]]))
x=M.d-M.d.mean(); w=[np.subtract(*np.percentile(d,[90,10])) for d in [M.d]+[M.d[M.y==y] for y in Y3]]; O.update(width=[float(w[0]),float(np.std(w[1:],ddof=1)/3**.5)],far6=float(100*(x>=6).mean())); o=M[M.k==0].T2; print('feet to go at the catch: 90th less 10th %.2f (by year %s); six feet or more behind %.2f of 100'%(w[0],' '.join('%.2f'%v for v in w[1:]),O['far6'])); print('ordinary tries at release: sd %.2f; 5 10 25 50 75 90 95 from their mean %s'%(o.std(),pcs(o-o.mean(),Q=None) if 0 else ' '.join('%+.1f'%v for v in np.percentile(o-o.mean(),[5,10,25,50,75,90,95]))))
O['w']=[float(a.n_init[A==b].sum()) for b in range(5)]; json.dump(O,open(H5+'/out/mlb676.json','w'))
