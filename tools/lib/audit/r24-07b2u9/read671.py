# 7b2u9: ours beside MLB's (part 1's values and errors), any arm and seeds.   python3 -W ignore read671.py DIR ARM[,ARM] SEED ..  ; saves DIR/ARM.671.json (pooled and by season: null671.py, judge671.py)
from rows671 import *; from concurrent.futures import ProcessPoolExecutor as Pool
def _v(z): return {k:float(v[0]) for k,v in ours([z]).items()}
def ourrows(D,arm,S):       # {row: (pooled, error: the larger of its own and the seasons' sd over the root of their number, by season)}
    f='%s/%s-%s.671.json'%(D,arm,'_'.join(map(str,S)))
    if os.path.exists(f): return json.load(open(f))
    with Pool(4) as p: Z=list(p.map(season,[(D,arm,s) for s in S])); b=p.map(_v,Z); a=p.submit(ours,Z); b=list(b); a=a.result()
    print('%s: games by file %s; tries without a game %s of %d'%(arm,[z['games'] for z in Z],[z['miss'] for z in Z],sum(len(z['t']) for z in Z)),file=sys.stderr)
    r={}
    for k in a:
        q=[x[k] for x in b]; r[k]=[float(a[k][0]),max(float(a[k][1]),float(np.std(q,ddof=1)/len(S)**.5)),q]
    json.dump(r,open(f,'w')); return r
def mrows():                # {row: (value, error judged)}
    m=json.load(open(H+'/out/mlb671.json')); r={}
    for k,q in m.items(): y=[q[i][0] for i in ('2024','2025','2026') if q[i][0]==q[i][0]]; r[k]=(q['all'][0],max(q['all'][1],float(np.std(y,ddof=1))),q)
    return r
def off(m,o): return (o[0]-m[0])/np.hypot(m[1],o[1])
def table(M,X,rows):        # X: {arm: rows}
    for k in rows:
        if k in M and all(k in x for x in X.values()): print('  %-42s MLB %6.2f (%.2f) | '%(k.strip(),*M[k][:2])+' | '.join('%s %6.2f (%.2f) %+4.1f %-3s'%(a,*x[k][:2],z:=off(M[k],x[k]),'***' if abs(z)>3 else '**' if abs(z)>2 else '') for a,x in X.items()))
def counts(M,x): z={k:off(M[k],x[k]) for k in JUDGED}; return [k.strip() for k in z if abs(z[k])>2],[k.strip() for k in z if abs(z[k])>3]
if __name__=='__main__':
    D=sys.argv[1]; S=[int(x) for x in sys.argv[3:]]; M=mrows(); X={a:ourrows(D,a,S) for a in sys.argv[2].split(',')}; print('seeds '+' '.join(map(str,S))); table(M,X,JUDGED); print(' -- fitted, or read (no verdict in them)'); M['lasting gain, sd']=(.95,.09); table(M,X,FIT)
    for a in X: p2,p3=counts(M,X[a]); print(' %s, judged rows: past two %d (%s); past three %d (%s)'%(a,len(p2),', '.join(p2),len(p3),', '.join(p3)))
