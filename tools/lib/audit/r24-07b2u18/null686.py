# 7b2u18 part A: the pass rule of 684a priced as null671.py did; MLB's years against each other; the arms on the build seeds; writes rule684.json.   python3 -W ignore null686.py > out/null686.txt      (needs c4 e2 e3 e4 on 675 to 682 and Savant's files)
from lib686 import *; from itertools import combinations; NB=int(os.environ.get('NB',160)); N=40000; ARMS=['c4','e2','e3','e4']; LAST='e4'; HALF=[[675,676,677,678],[679,680,681,682]]; S8=HALF[0]+HALF[1]; n=len(J30); KS=range(0,8)
TIE=[DIST+['feet to go, 5th','feet to go, 95th'],GAIN]
def one(i):
    feet(LAST); rng=np.random.default_rng(68600+i); z=[redrawn(pickle.load(open('%s/%s-%d.t671'%(DR,LAST,s),'rb')),rng) for s in HALF[i%2]]; r=ours(z,halves=6,rng=rng); r.update(tens(z)); return [float(r[k][0]) for k in J30]
def draw(rng,Me,how,C=None):
    m=rng.normal(0,1,(N,n)) if how!='own' else rng.multivariate_normal(np.zeros(n),C,N)
    if how=='tied':
        for b in TIE: i=[J30.index(k) for k in b]; m[:,i]=m[:,i[:1]]
    return m*Me
def rate(z): a=np.abs(z); p2,p3=(a>2).sum(1),(a>3).sum(1); return [100*((p2<=K)&(p3==0)).mean() for K in KS],100*(p3>0).mean()
def show(z,name): q,p=rate(z); print('  %-66s any past three %4.1f | K = 0..7: %s'%(name,p,' '.join('%.1f'%v for v in q)),flush=True); return q
def price(Me,title):
    print('\n'+title); rng=np.random.default_rng(686); out=[]; ia=np.array([rng.choice(A.shape[1],4,replace=False) for _ in range(N)]); q=A[:,ia]; mean=q.mean(2).T; e=np.maximum(q.std(2,ddof=1).T/2,np.minimum(own,A.std(1)/2)); E=np.sqrt(e**2+Me**2); g=G[rng.integers(0,len(G),N)]; C=np.corrcoef(A)
    for h in ('tied','each alone'): out.append(show((mean+draw(rng,Me,h))/E,"whole seasons (%s), MLB's distance and gain rows %s"%(' '.join(ARMS),h)))
    for h in ('tied','each alone'): out.append(show((g+draw(rng,Me,h))/np.sqrt(o3**2+Me**2),"games redrawn inside %s's seasons, %s"%(LAST,h)))
    show((mean+draw(rng,Me,'own',C))/E,"(sets nothing) whole seasons, MLB's draw tied as our rows are"); w=[min(o[K] for o in out) for K in KS]; K=next((k for k in KS if w[k]>=90),None); print('  the least of the four, K = 0..7: %s -> K = %s'%(' '.join('%.1f'%v for v in w),K)); return K
def far(M,x): return np.array([(x[k][0]-M[k][0])/np.hypot(M[k][1],x[k][1]) for k in J30])
def names(z): return ', '.join('%s %+.1f'%(k.strip(),v) for k,v in zip(J30,z) if abs(v)>2) or 'none'
if __name__=='__main__':
    R=json.load(open(HB+'/../r24-07b2u9/rule670.json')); R={**R['rows'],**R['guard']}; m0=mrows(); MT=lists(); ys=[2024,2025,2026]; Y={'all':new(MT)}; Y.update({str(y):new(rg(MT[MT.y==y])) for y in ys}); Y.update({'-%d'%y:new(rg(MT[MT.y!=y])) for y in ys})
    sd={k:float(np.std([Y[str(y)][k][0] for y in ys],ddof=1)) for k in Y['all']}; M={k:R[k] for k in OLD20}; M.update({k:(float(Y['all'][k][0]),max(float(Y['all'][k][1]),sd[k]/3**.5)) for k in TEN}); W={**M,**{k:(M[k][0],max(float(Y['all'][k][1]),sd[k])) for k in TEN}}
    X={a:rows30(a,S8) for a in ARMS}; H={(a,i):rows30(a,HALF[i]) for a in ARMS for i in (0,1)}
    A=np.hstack([np.array([np.array(X[a][k][2])-np.mean(X[a][k][2]) for k in J30])*(8/7)**.5 for a in ARMS]); own=np.array([np.mean([H[q][k][1] for q in H]) for k in J30]); o3=np.array([np.mean([H[LAST,i][k][1] for i in (0,1)]) for k in J30]); Me=np.array([M[k][1] for k in J30]); We=np.array([W[k][1] for k in J30])
    with Pool(4) as p: G=np.array(list(p.map(one,range(NB))))
    for i in (0,1): G[i::2]-=G[i::2].mean(0)
    print("MLB'S TEN NEW ROWS (error: the larger of sampling and the years' spread over the root of three, as 684's tables; the years' whole spread beside it, as rule670.json has its rows)")
    for k in TEN: print('  %-42s %6.2f (%.2f), whole spread (%.2f) | by year %s'%(k,*M[k],W[k][1],' '.join('%.2f'%Y[str(y)][k][0] for y in ys)))
    print('\nA RIGHT MODEL, %d draws, %d rows, of 100; four seasons a draw. Our luck by redrawn games over the printed error, median row %.2f'%(N,n,np.median(G.std(0)/o3))); K=price(Me,"BY THE LETTER (684's errors)"); K2=price(We,"THE OTHER READING (the years' whole spread for the ten too): sets nothing")
    print("\nMLB'S YEARS: a year against the other two together (its own sampling error; the others': the larger of theirs and the sd between them)"); q={k:m0[k][2] for k in OLD20}; q.update({k:{w:(float(Y[w][k][0]),float(Y[w][k][1])) for w in Y} for k in TEN})
    for y in map(str,ys):
        z={}; zs={}
        for k in J30:
            v=q[k]; o=[v[w][0] for w in map(str,ys) if w!=y and v[w][0]==v[w][0]]
            if v[y][0]!=v[y][0] or not o: continue
            a,s=v['-'+y][:2] if len(o)==2 and v['-'+y][0]==v['-'+y][0] else (o[0],v[[w for w in map(str,ys) if w!=y and v[w][0]==v[w][0]][0]][1]); d=np.std(o,ddof=1) if len(o)==2 else 0; z[k]=(v[y][0]-a)/np.hypot(v[y][1],max(s,d)); zs[k]=(v[y][0]-a)/np.hypot(v[y][1],s)
        for t,w in (('',z),(' (sampling errors only)',zs)): p2=[k for k in w if abs(w[k])>2]; p3=[k for k in w if abs(w[k])>3]; print('  %s%s: %d rows, past two %d, past three %d: %s | %s'%(y,t,len(w),len(p2),len(p3),'passes' if not p3 and K is not None and len(p2)<=K else 'FAILS',', '.join('%s %+.1f'%(k.strip(),w[k]) for k in p2) or 'none'))
    print("\nTHE ARMS ON THE BUILD SEEDS (no verdict; guards and 614's rows not in it). Foursomes: every four of the eight seasons, a row read as their mean")
    for a in ARMS:
        for t,x in (('675 to 678',H[a,0]),('679 to 682',H[a,1]),('all eight',X[a])): z=far(M,x); p2,p3=(abs(z)>2).sum(),(abs(z)>3).sum(); print('  %s %-10s past two %d, past three %d: %s | %s'%(a,t,p2,p3,'meets it' if K is not None and p2<=K and not p3 else 'FAILS',names(z)))
        B=np.array([X[a][k][2] for k in J30]); C=[list(c) for c in combinations(range(8),4)]; oa=np.array([(H[a,0][k][1]+H[a,1][k][1])/2 for k in J30]); m=np.array([M[k][0] for k in J30]); base=np.array([X[a][k][0] for k in J30])-B.mean(1); z=np.array([(B[:,c].mean(1)+base-m)/np.hypot(Me,np.maximum(B[:,c].std(1,ddof=1)/2,np.minimum(oa,B.std(1,ddof=1)/2))) for c in C]); r,p=rate(z); print('     foursomes that pass, of 100, K = 0..7: %s; any past three %.0f'%(' '.join('%.0f'%v for v in r),p))
    b=OM['bands']['all tries']; guard={'caught':R['caught'],**{k:json.load(open(HB+'/../r24-07b2u9/rule670.json'))['rows'][k] for k in FITTED},**{'tries, '+BANDS[i]:b[i] for i in range(5)}}
    read={**{'tries of 100 by runner, '+c:OM['curve'][i] for i,c in enumerate(CUR) if c in ('25','75','never')},'caught, left':R['caught, left'],**{k:v[:2] for k,v in byhand(MT).items()}}
    f=lambda d:{k:[round(float(v[0]),4),round(float(v[1]),4)] for k,v in d.items()}; json.dump(dict(K=K,past3=0,rows=f({k:M[k] for k in J30}),guard=f(guard),read=f(read)),open(HB+'/rule684.json','w'),indent=0)
