# 7b2u9 part 3: how often a right model passes "none past three errors, at most K past two" on the judged rows; then MLB's own years under it; then the arms.   python3 -W ignore null671.py DIR SEED .. > out/null671.txt      (needs DIR/ARM-..671.json of who, b2, c2, c3 and season()'s pickles of the last arm)
from read671 import *; NB=int(os.environ.get('NB',160)); N=40000; HOLD=JUDGED[:4]; WITH=('c2','c3','c4'); LAST='c4'; ALL=['who','b2','c2','c3','c4']; nJ=len(JUDGED)
def one(a):
    f,s=a; rng=np.random.default_rng(67100+s); r=ours([redrawn(pickle.load(open(q,'rb')),rng) for q in f],halves=6,rng=rng); return [float(r[k][0]) for k in JUDGED]
def mlbdraw(rng,Me,tied):
    m=rng.normal(0,1,(N,nJ))
    if tied:
        for b in (DIST,GAIN): i=[JUDGED.index(k) for k in b]; m[:,i]=m[:,i[:1]]
    return m*Me
def show(z,name):
    a=np.abs(z); p2,p3=(a>2).sum(1),(a>3).sum(1); q=[100*((p2<=K)&(p3==0)).mean() for K in range(7)]; print('  %-64s any past three %4.1f | K = 0..6 passes: %s'%(name,100*(p3>0).mean(),' '.join('%.1f'%v for v in q)),flush=True); return q
if __name__=='__main__':
    D=sys.argv[1]; S=[int(x) for x in sys.argv[2:]]; M=mrows(); X={a:ourrows(D,a,S) for a in ALL}; Me=np.array([M[k][1] for k in JUDGED]); rng=np.random.default_rng(671); H4=np.array([k in HOLD for k in JUDGED])
    print('A MODEL THAT IS RIGHT, %d draws, %d judged rows, of 100'%(N,nJ)); Rs={a:np.array([np.array(X[a][k][2])-np.mean(X[a][k][2]) for k in JUDGED])*(4/3)**.5 for a in ALL}
    A=np.hstack([Rs[a] for a in ALL]); B=np.hstack([Rs[a] for a in WITH]); own=np.array([np.mean([X[a][k][1] for a in WITH]) for k in JUDGED])      # Hold's four rows: only from arms with Hold
    ia=np.array([rng.choice(20,4,replace=False) for _ in range(N)]); ib=np.where(ia>=8,ia-8,rng.integers(0,12,(N,4))); q=np.where(H4[:,None,None],B[:,ib],A[:,ia]); mean=q.mean(2).T; e=np.maximum(q.std(2,ddof=1).T/2,np.minimum(own,np.array([(B if h else A)[i].std()/2 for i,h in enumerate(H4)])*1.0))
    out={}
    for tied in (1,0): out[tied]=show((mean+mlbdraw(rng,Me,tied))/np.sqrt(e**2+Me**2),'whole seasons (who b2 c2 c3 c4), MLB\'s distance and gain rows %s'%('tied' if tied else 'each alone'))
    ib2=np.array([rng.choice(12,4,replace=False) for _ in range(N)]); q=B[:,ib2]; show((q.mean(2).T+mlbdraw(rng,Me,1))/np.sqrt(np.maximum(q.std(2,ddof=1).T/2,e.mean(0)*0)**2+Me**2),'whole seasons (c2 c3 c4 only), tied')
    with Pool(4) as p: G=np.array(list(p.map(one,[(['%s/%s-%d.t671'%(D,LAST,s) for s in S],i) for i in range(NB)])))
    G=G-G.mean(0); o3=np.array([X[LAST][k][1] for k in JUDGED]); print('   our luck by redrawn games over the error printed for c4, row by row: '+' '.join('%.1f'%v for v in G.std(0)/o3)); g=G[rng.integers(0,NB,N)]
    for tied in (1,0): q=show((g+mlbdraw(rng,Me,tied))/np.sqrt(o3**2+Me**2),'games redrawn inside c4\'s seasons, %s'%('tied' if tied else 'each alone')); out['g%d'%tied]=q
    worst=[min(out[i][K] for i in out) for K in range(7)]; K=next((k for k in range(1,7) if worst[k]>=90),None); print('  the least of the four, K = 0..6: %s -> K = %s'%(' '.join('%.1f'%v for v in worst),K))
    print("\nMLB'S OWN YEARS: a year against the others together (its own sampling error; the others': the larger of their sampling error and the sd between them)")
    ys=('2024','2025','2026'); rows=[]
    for y in ys:
        z={}; zs={}
        for k in JUDGED:
            q=M[k][2]; o=[q[w][0] for w in ys if w!=y and q[w][0]==q[w][0]]
            if q[y][0]!=q[y][0] or not o: continue
            v,s=(q['-'+y][0],q['-'+y][1]) if len(o)==2 and q['-'+y][0]==q['-'+y][0] else (o[0],q[[w for w in ys if w!=y and q[w][0]==q[w][0]][0]][1]); sd=np.std(o,ddof=1) if len(o)==2 else 0; z[k]=(q[y][0]-v)/np.hypot(q[y][1],max(s,sd)); zs[k]=(q[y][0]-v)/np.hypot(q[y][1],s)
        for n,w in (('',z),(' (sampling errors only)',zs)): p2=[k.strip() for k in w if abs(w[k])>2]; p3=[k for k in w if abs(w[k])>3]; print('  %s%s: %d rows, past two %d, past three %d: %s | %s'%(y,n,len(w),len(p2),len(p3),'passes' if not p3 and len(p2)<=(K or 6) else 'FAILS',', '.join('%s %+.1f'%(k.strip(),w[k]) for k in w if abs(w[k])>2)))
    print('\nTHE ARMS ON THE BUILD SEEDS (no verdict)')
    for a in ALL: p2,p3=counts(M,X[a]); print('  %s: past two %d, past three %d: %s | %s'%(a,len(p2),len(p3),'meets it' if K and len(p2)<=K and not p3 else 'does not',', '.join('%s %+.1f'%(k.strip(),off(M[k],X[a][k])) for k in JUDGED if abs(off(M[k],X[a][k]))>2)))
    json.dump(dict(K=K,past3=0,rows={k:[round(M[k][0],4),round(M[k][1],4)] for k in JUDGED},guard={k:[round(M[k][0],4),round(M[k][1],4)] for k in FIT if k in M}),open(H+'/rule670.json','w'),indent=0)
