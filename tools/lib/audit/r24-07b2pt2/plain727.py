# 7b2pt2 (727), (c): three plain counts a game, each arm, with the seasons' scatter; and that the two plays of each season are one season.   python3 -W ignore plain727.py > out/plain.txt
import sys,gzip,hashlib; from lib727 import *; sys.path.insert(0,M7+'r24-07b2u4'); import lib662; from multiprocessing import Pool
def sha(d): return hashlib.sha256(b''.join(gzip.open(f).read() for f in sorted(glob.glob(d+'/pitches-*.tsv.gz')))).hexdigest()
def one(k):
    a,s=k; q=pit('/root/w/r727',a,s,'game_pk on_1b on_2b outs_when_up events launch_angle inplay foul bunt'.split()); n=q.game_pk.nunique(); b=q[q.inplay.astype(bool)&~q.foul.astype(bool)]; T=lib662.season(('/root/w/r727',a,s))['Tall']
    g=b[(b.launch_angle<10)&~b.bunt.astype(bool)]; f=g.on_1b.notna(); e=f&g.on_2b.isna(); dp=lambda z:z.events.fillna('').str.contains('double_play'); r=dict(same=sha('/root/w/s31/%s-%d'%k)==sha('/root/w/r727/%s-%d'%k))
    for i,m in ((1,'second'),(2,'third'),(3,'home')): t=T[T.base==i]; r['tries of %s a game'%m]=len(t)/n; r['safe of 100 tries, %s'%m]=100*(1-t.out.mean()) if len(t) else np.nan
    r['double plays a game, a ball in play']=dp(b).sum()/n; r['double plays a game, low balls']=dp(g).sum()/n; r['man on first, second empty, a low ball, a game']=e.sum()/n; r['the same with under two out']=(e&(g.outs_when_up<2)).sum()/n
    u=e&(g.outs_when_up<2); r['double plays of 100 such balls']=100*dp(g[u]).mean(); r['men on first and second, a low ball, a game']=(f&g.on_2b.notna()).sum()/n; r['low balls a game']=len(g)/n; return k,r
if __name__=='__main__':
    proof('/root/w/r727',ARMS); proof('/root/w/s31',ARMS)
    with Pool(4) as p: R=dict(p.map(one,[(a,s) for a in ARMS for s in S4]))
    print('the two plays of a season are the same, pitch file for pitch file: %d of %d'%(sum(r.pop('same') for r in R.values()),len(R))); K=list(R['e4',631])
    V={a:np.array([[R[a,s][k] for s in S4] for k in K]) for a in ARMS}; se=lambda v:v.std(ddof=1)/2
    print('count | '+' | '.join(ARMS)+' (error: four seasons\' scatter) || joined less t16f, joined less e4, joined less joinedn: in 100, (errors)')
    for i,k in enumerate(K): d=lambda b:'%+.1f (%+.1f)'%(100*(V['joined'][i].mean()/V[b][i].mean()-1),(V['joined'][i].mean()-V[b][i].mean())/np.hypot(se(V['joined'][i]),se(V[b][i]))); print('%-46s | '%k+' | '.join('%.3f (%.3f)'%(V[a][i].mean(),se(V[a][i])) for a in ARMS)+' || '+', '.join(d(b) for b in ('t16f','e4','joinedn')))
