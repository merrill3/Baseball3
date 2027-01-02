# errors by kind and chances by kind for each arm, from out/ARM-SEED.json. Counts only.
import json,glob,os,sys,math
H=os.path.dirname(os.path.abspath(__file__)); K=['fumble','wild','catch','feed','dropOut','dropIn']; A=['joined3','joined3n','y6','y6n','y6f']; S=[631,632,633,634]
D={(a,s):json.load(open(f)) for a in A for s in S for f in [H+'/out/%s-%d.json'%(a,s)] if os.path.exists(f)}
def tot(a,seeds,f): return sum(f(D[a,s]) for s in seeds)
def C(k,i): return lambda d: d['C'].get(k,[0,0,0])[i]
def KD(k): return lambda d: d['kind'].get(k,0)
only=sys.argv[1:] and [int(x) for x in sys.argv[1].split(',')]
for a in A:
    ss=[s for s in S if (a,s) in D and (not only or s in only)]
    if not ss: continue
    n=len(ss); print('\n%s: seasons %s, games %d'%(a,ss,tot(a,ss,lambda d:d['g']['games'])))
    print('  errors that lost an out by season: %s ; a season %.1f ; other E %s ; site hits not lost %s'%([sum(D[a,s]['kind'].get(k,0) for k in K) for s in ss], sum(tot(a,ss,KD(k)) for k in K)/n, tot(a,ss,KD('otherE')), {k:sum(D[a,s]['kind'].get(k,0) for s in ss) for k in set(sum([list(D[a,s]['kind']) for s in ss],[])) if k.startswith('site')}))
    print('  balls in play (fair) a season %.0f, ground balls %.0f, with a runner on first under two out %.0f ; PA %.0f ; runs a team-game %.3f ; steals %.0f, steal errors %.0f'%(tot(a,ss,lambda d:sum(d['st'].values()))/n, tot(a,ss,C('gb',0))/n, tot(a,ss,C('gb.on1u2',0))/n, tot(a,ss,lambda d:d['g']['pa'])/n, tot(a,ss,lambda d:d['g']['runs'])/tot(a,ss,lambda d:d['g']['games'])/2, tot(a,ss,lambda d:d['g']['sb'])/n, tot(a,ss,lambda d:d['g']['sbe'])/n))
    E=0;G=0
    for k in K:
        got=tot(a,ss,KD(k)); ch=tot(a,ss,C(k,0)); ex=tot(a,ss,C('feedChain' if k=='feed' else k,1)); ch=tot(a,ss,C('feedInTime',0)) if k=='feed' else ch; E+=ex; G+=got
        print('  %-8s got %6.1f a season | chances %8.0f a season | expected from the chances %7.1f | got less expected %+6.1f a season (%+.1f errors of luck) | by season got %s, expected %s'%(k,got/n,ch/n,ex/n,(got-ex)/n,(got-ex)/math.sqrt(ex),[D[a,s]['kind'].get(k,0) for s in ss],[round(D[a,s]['C'].get('feedChain' if k=='feed' else k,[0,0,0])[1]) for s in ss]))
    print('  ALL      got %6.1f a season | expected %7.1f | got less expected %+6.1f a season (%+.1f errors of luck)'%(G/n,E/n,(G-E)/n,(G-E)/math.sqrt(E)))
    print('  fumble chain a season: ground balls %.0f, misplay draws expected %.1f got %.1f, lost %.0f, lost and clean %.0f, lost and all safe %.0f, last draw %.0f'%tuple(x/n for x in (tot(a,ss,C('gb',0)),tot(a,ss,C('misplay',1)),tot(a,ss,C('misplay',2)),tot(a,ss,C('lost',0)),tot(a,ss,C('lostClean',0)),tot(a,ss,C('fumble.lostSafe',0)),tot(a,ss,C('fumble',0)))))
    print('  feed chain a season: feeds that could fail %.0f, in time %.0f, nothing at the bag got %.1f (expected %.1f), errors got %.1f'%tuple(x/n for x in (tot(a,ss,C('feedElig',0)),tot(a,ss,C('feedInTime',0)),tot(a,ss,C('noOut',2)),tot(a,ss,C('noOut',1)),tot(a,ss,C('feed',2)))))
    print('  throws by base a season (wild chances): %s ; catch chances %s'%({b:round(tot(a,ss,C('wild@%d'%b,0))/n) for b in (1,2,3,4)},{b:round(tot(a,ss,C('catch@%d'%b,0))/n) for b in (1,2,3,4)}))
    st=[tot(a,ss,lambda d,i=i:d['st'].get(str(i),0))/n for i in range(24)]; on1=sum(st[i] for i in range(24) if (i//3)&1); print('  fair balls with a runner on first %.0f a season (under two out %.0f); bases empty %.0f; a runner on third %.0f'%(on1,sum(st[i] for i in range(24) if (i//3)&1 and i%3<2),sum(st[:3]),sum(st[i] for i in range(24) if (i//3)&4)))
