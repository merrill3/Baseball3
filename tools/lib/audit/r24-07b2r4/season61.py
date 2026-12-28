# 7b2r4 (561): our seasons beside MLB, by kind and by the gates' cuts, and a team-game's totals, one arm less the other.   python3 -W ignore season61.py DIR ARM ARM ..   (seeds SEEDS, 104 to 107)
import sys,os,glob; A=sys.argv[1:]; D=A[0]; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2r')); from both import *
S=[int(s) for s in os.environ.get('SEEDS','104,105,106,107').split(',')]
def r(x): n=len(x); t=x.tried.sum(); return '%3.0f %4.1f'%(100*x.tried.mean(),100*x.out.sum()/max(1,t)) if n>=25 else '  .    .'
M=mlb(); X=[('MLB',M),('2026',M[M.y==2026])]+[(a,ours(a,S,D)) for a in A[1:]]
CUT=[('all',lambda d:d.outs<9)]+[('%d out'%o,lambda d,o=o:d.outs==o) for o in range(3)]+[(n,lambda d,p=p:d.pos==p) for n,p in (('left',7),('center',8),('right',9))]+[('ground u2',lambda d:(d.la<10)&(d.outs<2)),('air u2',lambda d:(d.la>=10)&(d.outs<2)),('slow',lambda d:d.v<26.5),('fast',lambda d:d.v>28)]
for k in KN:
    print('\n%s (tries of 100, outs of 100 tries)'%KN[k])
    for n,d in X: d=d[d.kind==k]; print('  %-5s %6d '%(n,len(d))+' | '.join('%s %s'%(c,r(d[f(d)])) for c,f in CUT if not(k[0]=='f' and 'u2' in c) and not(k[0]=='f' and c=='2 out')))
T={}
for a in A[1:]:
    for s in S:
        d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','bat_score','post_bat_score'],low_memory=False) for f in glob.glob('%s/%s-%d/*.tsv.gz'%(D,a,s))]); g=2*d.game_pk.nunique(); e=d.events; T[(a,s)]=dict(runs=(d.post_bat_score-d.bat_score).sum()/g,**{k:e.isin(v).sum()/g for k,v in dict(singles=['single'],doubles=['double'],triples=['triple'],homers=['home_run'],dps=['grounded_into_double_play','double_play'],sacfly=['sac_fly']).items()},n=g)
t=pd.DataFrame(T).T; print('\na team-game:'); print(t.groupby(level=0).mean().round(3).to_string())
if len(A)>2: d=t.loc[A[1]]-t.loc[A[2]]; print('%s less %s: '%(A[1],A[2])+', '.join('%s %+.3f (%.3f)'%(c,d[c].mean(),d[c].std()/len(S)**.5) for c in t if c!='n'))
