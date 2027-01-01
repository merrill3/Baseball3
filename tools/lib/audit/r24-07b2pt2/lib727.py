# 7b2pt2 (727): shared. Runs the older readers from the mirror (/root/w/m). Counts only.
import os,sys,glob,json; import numpy as np,pandas as pd
H7=os.path.dirname(os.path.abspath(__file__)); M7='/root/w/m/tools/lib/audit/'; S4=(631,632,633,634); ARMS=['t16f','t16fn','e4','e4n','joined','joinedn']; PAIRS=dict(gb=[('joined','t16f'),('joined','joinedn'),('t16f','t16fn'),('joined','e4')],st=[('joined','e4'),('joined','joinedn'),('e4','e4n')])
def mlbbip():   # proof46's count of MLB's balls in play a game
    p='/root/w/proof727.json'
    if not os.path.exists(p):
        d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events'.split(),low_memory=False) for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number']); json.dump(len(d)/d.game_pk.nunique(),open(p,'w'))
    return json.load(open(p))
def pit(folder,a,s,cols): return pd.concat([pd.read_csv(f,sep='\t',usecols=cols) for f in sorted(glob.glob('%s/%s-%d/pitches-*.tsv.gz'%(folder,a,s)))],ignore_index=True)
def proof(folder,arms):
    r=[]
    for a in arms:
        n=b=0
        for s in S4: q=pit(folder,a,s,['game_pk','inplay','foul']); n+=q.game_pk.nunique(); b+=(q.inplay.astype(bool)&~q.foul.astype(bool)).sum()
        r.append('%s %.2f (%d games)'%(a,b/n,n))
    print('PROOF, balls in play a game, no fouls (%s): MLB %.2f | '%(folder,mlbbip())+' | '.join(r),flush=True)
def compare(names,X,mlb,emlb,pairs,f,mark=None):   # X[arm]=(level, error)
    for a,b in pairs:   # the rows that move are printed (joined beside e4 on the ground ball: only the count, it holds all of the ground ball)
        (x,ex),(y,ey)=X[a],X[b]; z=(x-y)/np.hypot(ex,ey); w=np.where(abs(z)>2)[0]; near=abs(x-mlb)<abs(y-mlb); t='%s beside %s: %d of %d rows move past two errors (%d toward MLB, %d away); past three %d; root mean square of the moves %.2f; all rows: nearer MLB %d'%(a,b,len(w),len(z),near[w].sum(),(~near[w]).sum(),(abs(z)>3).sum(),(z*z).mean()**.5,near.sum())
        print(t); print(t,file=f)
        for i in (w if len(w)<20 else []): print('   %-44s MLB %.2f | %s %.2f | %s %.2f | move %+.1f errors, %s'%(names[i]+('' if mark is None or mark[i] else ' (read only)'),mlb[i],b,y[i],a,x[i],z[i],'toward' if near[i] else 'away'))
    print('row | MLB (error) | '+' | '.join(X),file=f)
    for i,n in enumerate(names): print('%-44s | %.2f (%.2f) | '%(n,mlb[i],emlb[i])+' | '.join('%.2f (%.2f) %+.1f'%(v[i],e[i],(v[i]-mlb[i])/np.hypot(e[i],emlb[i])) for v,e in X.values()),file=f)
