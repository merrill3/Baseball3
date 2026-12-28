# 7b2r2 (550), Part 3: 549's five rows (size49.py) with outs, sprint speed and field, steals (rec50.js), force outs, double plays, sac flies and runs: MLB beside our arms on the same seeds; the first arm is the base.   python3 -W ignore rows50.py DIR "SEEDS" ARM ..
import sys,os,json; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r'); from multiprocessing import Pool
import size49; from size49 import *
H=sys.argv; D=H[1]; S=[int(s) for s in H[2].split()]; A=H[3:]
M=mlb(); vs={k:M[M.kind==k].v.quantile([0,.1,.25,.5,.75,.9,1]).values.copy() for k in KN}
for k in vs: vs[k][0],vs[k][-1]=0,99
def one(a):
    d=M if a=='MLB' else ours(a,S,D); o={}
    for k in KN:
        x=d[d.kind==k]; o[k]=('%.1f (%s) out %.1f, error %.1f'%(100*x.took.mean(),' '.join('%.0f'%(100*y.took.mean()) for _,y in x.groupby('outs')),100*x.out.sum()/x.tried.sum(),50/len(x)**.5),' '.join('%.0f'%(100*x[(x.v>vs[k][i])&(x.v<=vs[k][i+1])].took.mean()) for i in range(6)),' '.join('%.0f'%(100*x[x.pos==p].took.mean()) for p in (7,8,9)))
    return a,o
def dps(j):
    a,s=j; ps=sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%s if a=='MLB' else '%s/%s-%d/pitches-*'%(D,a,s))); d=dp49.load(ps); g=2*d.game_pk.nunique(); e=d.groupby(['game_pk','at_bat_number']).tail(1).events; n=lambda *x:e.isin(x).sum()/g
    return a,s,g,[n('grounded_into_double_play','double_play','sac_fly_double_play','triple_play'),n('force_out','fielders_choice_out','fielders_choice'),n('sac_fly','sac_fly_double_play'),np.nan if a=='MLB' else runs(ps)]
if __name__=='__main__':
    with Pool(4) as P: R=P.map(one,['MLB']+A); W=P.map(dps,[('MLB',y) for y in (2024,2025,2026)]+[(a,s) for a in A for s in S])
    for k in KN:
        print('\n'+KN[k]+': took it (by outs), out of 100 tries | by sprint speed, six steps | left center right')
        for a,o in R: print('  %-6s %s | %s | %s'%(a,*o[k]))
    print('\na team-game: double plays, force outs and choices, sac flies, runs (the last for MLB is 4.45 by 24-26\'s own count)'); b=None
    for a in ['MLB']+A:
        V=np.array([w[3] for w in W if w[0]==a]); 
        if a==A[0]: b=V
        print('  %-6s %s'%(a,' '.join('%.3f'%x for x in V.mean(0)))+('' if a in('MLB',A[0]) else ' | against %s: %s'%(A[0],' '.join('%+.3f (%.3f)'%(x,y) for x,y in zip((V-b).mean(0),(V-b).std(0,ddof=1)/len(S)**.5)))))
    print('\nsteals a team-game off first, off second; safe of 100, the same; each season\'s tries | odds read with the new lead on and off: read, different; starts of runners off with the pitch: read, different'); T={}
    for a in A:
        J=[json.load(open('%s/%s-%d.steal'%(D,a,s))) for s in S]; G=[w[2] for s in S for w in W if w[0]==a and w[1]==s]; t=np.array([[j['tries'][i]/g for i in (1,2)] for j,g in zip(J,G)]); f=np.array([[100*j['safe'][i]/j['tries'][i] for i in (1,2)] for j in J]); T[a]=(t.sum(1),np.array([100*sum(j['safe'])/sum(j['tries']) for j in J]))
        print('  %-6s %.3f %.3f | %.1f %.1f | all %.3f, %.1f safe | %s | %d, %d; %d, %d'%(a,*t.mean(0),*f.mean(0),T[a][0].mean(),T[a][1].mean(),' '.join('%.3f'%x for x in t.sum(1)),sum(j['read']//20 for j in J),sum(j['differ'] for j in J),sum(j['goersRead'] for j in J),sum(j['goersDiffer'] for j in J)))
    z=T[A[0]]; print('  luck: one season\'s spread (sd) in %s: tries %.3f, safe %.1f; so two sets of %d seasons differ by up to %.3f and %.1f (two errors)'%(A[0],z[0].std(ddof=1),z[1].std(ddof=1),len(S),2*z[0].std(ddof=1)*(2/len(S))**.5,2*z[1].std(ddof=1)*(2/len(S))**.5))
