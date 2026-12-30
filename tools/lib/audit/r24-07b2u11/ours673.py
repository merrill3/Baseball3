# 7b2u11 part 1, played seasons: the row, its arithmetic, its error.   python3 -W ignore ours673.py > out/ours673.txt
from lib673 import *
def boot(k,f,n,seed=1):         # seasons drawn whole
    rng=np.random.default_rng(seed); by={y:q for y,q in k.groupby('y')}; o=[]
    for _ in range(n):
        z=[]; at=0
        for y in rng.choice(list(by),len(by)): q=by[y].copy(); q['g']=pd.factorize(q.g)[0]+at; at=q.g.max()+1; z.append(q)
        o.append(f(pd.concat(z)))
    return np.std(o,axis=0,ddof=1)
def arith(k):       # seconds a foot between catchers (pop and speed held), the slope, their product
    z=row(k,'m',x=1.); S=np.mean(k.S); q=row(k,'pout'); return -z[0],-z[2]*10,S,-S*z[0],q[0],q[2]
if __name__=='__main__':
    k=ourtries(); print('tries of second thrown on, eight seasons: %d; caught %.2f of 100'%(len(k),100*k.out.mean()))
    print('seeds            row (its own error)   tenth (own)   catcher-seasons  tries')
    Q=[]
    for y in ALL+[BUILD,JUDGE,ALL]:
        q=k[k.y.isin(y if isinstance(y,list) else [y])]; q=q.assign(g=pd.factorize(q.g)[0]); r=row(q,full=True); print('%-15s %5.2f (%.2f)  %6.2f (%.2f)   %d  %d'%(y if not isinstance(y,list) else '%d to %d'%(y[0],y[-1]),*r[:4],r[4],r[5]['n'].sum()))
        if not isinstance(y,list): Q.append(r[:4])
    Q=np.array(Q); print('sd of single seasons: row %.2f, tenth %.2f; over root 8: %.2f %.2f; seasons drawn whole (400): %s'%(Q[:,0].std(ddof=1),Q[:,2].std(ddof=1),Q[:,0].std(ddof=1)/8**.5,Q[:,2].std(ddof=1)/8**.5,' '.join('%.2f'%v for v in boot(k,lambda q:row(q)[:3:2],400))))
    c=R.catch(k.groupby(['y','c']).agg(n=('out','size'),cs=('out','sum'),pop=('pop','mean'),dist=('d','mean'),sp=('v','mean')).reset_index()); print("668's own code on the same tries: foot %.4f, tenth %.4f"%(c['a foot farther at the catch'][0],c["catcher's tenth, distance and speed held"][0]))
    print('speed at the catch, 10 25 50 75 90: %s (mean %.2f; top speed %.2f); at the end %.2f; seconds run by the catch %.3f; a foot in time at the catch %.4f s (mean of 1/v), at the end %.4f'%(pcs(k.vc,f='%.1f'),k.vc.mean(),k.v.mean(),k.ve.mean(),k.t0.mean(),(1/k.vc).mean(),(1/k.ve).mean()))
    for nm,S in (('eight',ALL),('build',BUILD),('judged',JUDGE)):
        q=k[k.y.isin(S)]; q=q.assign(g=pd.factorize(q.g)[0]); a=arith(q); e=boot(q,arith,100); r=row(q); print('%-7s seconds to spare a foot %.4f (%.4f); a tenth of pop is worth %.3f of a tenth; slope %.1f men a second (%.1f); ARITHMETIC %.2f (%.2f) | row on each try\'s chance %.2f (%.2f), tenth on it %.2f | row played %.2f, tenth played %.2f | row less arithmetic %+.2f'%(nm,a[0],e[0],a[1],a[2],e[2],a[3],e[3],a[4],e[4],a[5],r[0],r[2],r[0]-a[3]))
    # what the distance is made of: time and lead
    a=means(k,['d','pop','sp','lead','early'] if 'early' in k else ['d','pop','sp','lead'])
    X=np.column_stack([np.ones(len(a['n'])),a['pop'],a['sp']]); w=a['n']**.5; res=lambda z:z-X@np.linalg.lstsq(X*w[:,None],z*w,rcond=None)[0]; d,L=res(a['d']),-res(a['lead']); n=a['n']; print("catchers' mean distance, pop and speed held: sd %.2f ft; of its spread the lead makes %.0f of 100, time the rest"%(np.average(d*d,weights=n)**.5,100*np.average(d*L,weights=n)/np.average(d*d,weights=n)))
    i=within(k); j=within(k,'pout'); print('between tries of one catcher-season: a foot %.2f (%.2f); on the chance %.2f (%.2f); seconds to spare a foot %.4f'%(*i,*j,-within(k,'m')[0]/100))
    n=np.bincount(k.g); print('tries a catcher-season, 10 25 50 75 90: %s; past 15: %s by season; spread of mean distance by season (sd, 15 or more): %s'%(pcs(n,f='%.0f'),' '.join(str(sum(np.bincount(k[k.y==y].g)>=15)) for y in ALL),' '.join('%.2f'%np.std(means(k[k.y==y].assign(g=lambda q:pd.factorize(q.g)[0]),['d'])['d']) for y in ALL)))
