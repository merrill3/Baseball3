# 7b2r (549), Part 3.11: what each trial mend moves, in whole seasons on the same seeds. MLB beside it.   python3 -W ignore size49.py [arm ..]
import os,glob,sys; from both import *; import dp49
D='/root/w/r9c'; names=sys.argv[1:] or 'none choice clock both lead first flyclock fly full all'.split()
def seeds(a): return [s for s in (104,105,106,107) if os.path.exists('%s/%s-%d/ok'%(R(a),N(a),s))]
R=lambda a:'/root/w/r9' if a=='none' else D
N=lambda a:'t1' if a=='none' else a
def rows(d,mlb=False):
    o={}
    for k in KN:
        x=d[d.kind==k]; o[k]='%.1f (%s) %.1f'%(100*x.took.mean(),' '.join('%.0f'%(100*y.took.mean()) for _,y in x.groupby('outs')),100*x.out.sum()/max(1,x.tried.sum()))
    return o
def whole(ps):
    d=dp49.load(ps); G=2*d.game_pk.nunique(); a=d.groupby(['game_pk','at_bat_number']).tail(1); e=a.events; n=lambda *s:e.isin(s).sum()/G; h=d.groupby(['game_pk','inning_topbot'])
    return G,n('grounded_into_double_play','double_play','sac_fly_double_play','triple_play'),n('sac_fly','sac_fly_double_play')
def runs(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=['game_pk','inning_topbot','post_bat_score'],low_memory=False) for p in ps]); return d.groupby(['game_pk','inning_topbot']).post_bat_score.max().mean()
if __name__=='__main__':
    M=mlb(); m=rows(M); P=sorted(glob.glob('/root/b3-audit/ruled/pitches-*')); print('took the base of 100 (by outs), then out of 100 tries; double plays, sac flies, runs a team-game. Montreal and thin air out of the rows, in for the last three')
    w=whole(P); print('MLB 24-26 | '+' | '.join('%s %s'%(k,v) for k,v in m.items())+' | DP %.3f SF %.3f R %.3f'%(w[1],w[2],4.45))
    base={}
    for a in names:
        S=seeds(a)
        if not S: continue
        r=rows(ours(N(a),S,R(a))); V=[]
        for s in S:
            ps=sorted(glob.glob('%s/%s-%d/pitches-*'%(R(a),N(a),s))); w=whole(ps); V.append((w[1],w[2],runs(ps)))
            if a=='none': base[s]=V[-1]
        V=np.array(V); dl=V-np.array([base[s] for s in S]) if base else V*0
        print('%-9s | '%a+' | '.join('%s %s'%(k,v) for k,v in r.items())+' | DP %.3f SF %.3f R %.3f'%tuple(V.mean(0))+' | against none: %+.3f %+.3f %+.3f (runs +-%.3f; %d seasons)'%(*dl.mean(0),dl[:,2].std(ddof=1)/len(S)**.5 if len(S)>1 else np.nan,len(S)),flush=True)
