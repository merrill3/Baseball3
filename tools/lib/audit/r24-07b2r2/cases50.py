# 7b2r2 (550), Part 1.2 and the two rules' rows: MLB's plays (mlb.py's m.pkl, the counts from the search files) beside ours (rec49.js, rec50.js). G: flies an outfielder catches over 50 degrees, under two out: scores from third, goes from second. H: two out and a full count, forced runners.   python3 -W ignore cases50.py [DIR "SEEDS" ARM ..]
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r'); from both import *
er=lambda x:'%.0f (%.0f) %d'%(100*x.mean(),100*(max(x.mean()*(1-x.mean()),.0)/max(1,len(x)))**.5,len(x)) if len(x) else '- 0'
def show(n,d,G):
    f=d[d.kind.isin(['f3h','f2t'])]; h=f.la>50; T=f[f.kind=='f3h']; print('%-6s G: from third, over 50 degrees: scores %s, out of 100 tries %.1f; 50 and under %s | flies with a man on third %.3f a team-game, over 50: %.1f of 100 | from second, over 50: goes %s; 50 and under %s'%(n,er(T[T.la>50].took),100*T[(T.la>50)&(T.tried==1)].out.mean(),er(T[T.la<=50].took),len(T)/G,100*(T.la>50).mean(),er(f[(f.kind=='f2t')&h].took),er(f[(f.kind=='f2t')&~h].took)))
    o=[]
    for k,t in (('s13','a single, first to third'),('d1h','a double, first to home'),('s2h','a single, second to home, first on too')):
        q=d[(d.kind==k)&(d.outs==2)]; q=q[(q.occ.astype(int)&1)==1]; F=(q.balls==3)&(q.strikes==2); o.append('%s: full %s, other counts %s, %.1f of 100 are full, out of 100 tries %.1f and %.1f'%(t,er(q[F].took),er(q[~F].took),100*F.mean(),100*q[F&(q.tried==1)].out.mean(),100*q[~F&(q.tried==1)].out.mean()))
    print('       H, two out: '+' | '.join(o))
def mlb50():
    M=mlb(); c=pd.concat([pd.read_csv(f,low_memory=False,usecols=['game_pk','at_bat_number','balls','strikes']) for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); c['ab']=c.game_pk*1000+c.at_bat_number; return M.merge(c[['ab','balls','strikes']],on='ab',how='left')
def lead(a,S,D): return pd.concat([pd.DataFrame(np.fromfile('%s/%s-%d.lead'%(D,a,s),'f4').reshape(-1,12).astype('f8'),columns='play frm rel con going forced balls strikes outs2 speed extra _'.split()).assign(seed=s) for s in S],ignore_index=True)
if __name__=='__main__':
    m=mlb50()
    for y in (2024,2025,2026): show(str(y),m[m.y==y],1.)
    g=2*pd.read_csv('/root/w/x',nrows=0).shape[0] if 0 else 2*2430*3*29/30; show('MLB',m,g)
    if len(sys.argv)>1:
        D=sys.argv[1]; S=[int(s) for s in sys.argv[2].split()]
        for a in sys.argv[3:]: d=ours(a,S,D).merge(lead(a,S,D)[['seed','play','frm','balls','strikes']],on=['seed','play','frm'],how='left'); show(a,d,len(S)*2430*2*28/30)
