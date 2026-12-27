# 4c part 1: the walks. Zone share, balls expected by place alone (MLB's umpire and hitters), and misses across and up and down, by hands of hitter and pitcher, type and count held. MLB and ours.   python3 -I zone.py MLB=DIR@years now=DIRS
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *
R={}; ref=None
for a in sys.argv[1:]:
    n,x=a.split('='); x,_,y=x.partition('@'); D=load(x,[int(k) for k in y.split(',')] if y else None); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()&~D.bunt]
    fx=np.digitize(D.in_,np.arange(-2,2.01,.25)); fz=np.digitize(D.z,np.arange(0,5.01,.25)); k=(D.s.values*20+fx)*25+fz; D['c12']=D.b*3+D.s
    if ref is None: b=(~D.sw&~D.cs).values.astype(float); n0=np.bincount(k,minlength=1500); ref=np.bincount(k,b,1500)/np.maximum(n0,1); mix=D.groupby(['t','c12']).size(); mix=mix/mix.sum()
    D['ball']=100*ref[k]; D['zn']=100.*((D.in_.abs()<=.83)&D.z.between(1.6,3.4)); D['wst']=100.*((D.in_.abs()>1.83)|(D.z<.6)|(D.z>4.4)); D['ab']=D.in_.abs()
    print(n,'(types and counts at MLB\'s mix)')
    for L in (True,False):
        for P in (True,False):
            q=D[(D.L==L)&(D.PL==P)]; g=q.groupby(['t','c12'])[['zn','ball','wst','in_','z']].mean(); s2=q.groupby(['t','c12'])[['in_','z']].std(); w=mix.reindex(g.index).fillna(0).values; w=w/w.sum(); f=q.groupby('t').ball.mean(); h=q.groupby(['t','c12']).ball.mean(); m2=mix
            bt=[(h[t]*(mix[t]/mix[t].sum()).reindex(h[t].index)).sum() for t in range(8)]; o=(g.values*w[:,None]).sum(0); print('  %s hitter %s pitcher: zone %.1f balls by place %.2f a foot off %.1f | inside %+.2f high %.2f, spread %.2f %.2f | balls by type %s'%('RL'[L],'RL'[P],*o[:3],o[3],o[4],*(s2.values*w[:,None]).sum(0),' '.join('%s %.1f'%(T[t],bt[t]) for t in range(8))))
