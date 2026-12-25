# The runs and the batting average missing against MLB, split by cause (the architect, Dec 25, 2026). The parts add up exactly.   python3 -I split.py OURS=DIR,DIR,DIR
# Each plate appearance is worth what MLB's own were (runs that scored on it plus the change in what the inning was still worth, MLB 2024 to 2026). A cause = its change in share x its worth over what it replaces, as a tree:
# strikeout, walk, hit batter, caught foul or fair ball; a fair ball by launch (under 10, 10 to 25, 25 to 50, 50 up); then what became of it. What is left over: the same events, but other runs (running, order, who bats when). Innings 1 to 9, regular launch only.
import sys,os; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','r24arch'))
import numpy as np,pandas as pd; from whole import load,HIT; from multiprocessing import Pool
K=('grounders','liners','flies','pop-ups','no launch')
SC=[]
def plays(a):
    p,ours=a; d=load(p); d=d[d.inning<=9]
    g=d.groupby(['game_pk','at_bat_number'],sort=False); f=g.agg(inn=('inning','first'),tb=('inning_topbot','first'),ev=('ev','last'),ip=('inplay','last'),la=('launch_angle','last'),pull=('pull','last'),bunt=('bunt','max')).reset_index(); q=d.drop_duplicates(['game_pk','at_bat_number']); f=f.merge(q[['game_pk','at_bat_number','outs_when_up','on_1b','on_2b','on_3b']].rename(columns={'outs_when_up':'o','on_1b':'x1','on_2b':'x2','on_3b':'x3'}),on=['game_pk','at_bat_number'])   # the first pitch's own row: pandas' 'first' skips blanks and would count a runner who steals on two bases
    SC.append(d.groupby(['game_pk','tb' if 'tb' in d else 'inning_topbot']).post_bat_score.max().mean() if 'post_bat_score' in d else np.nan)
    f=f[f.ev!='']; f['b']=f.x1.notna()+2*f.x2.notna()+4*f.x3.notna(); f['on']=f[['x1','x2','x3']].notna().sum(axis=1); x=f.shift(-1); same=(x.game_pk==f.game_pk)&(x.inn==f.inn)&(x.tb==f.tb)
    f['r']=np.where(same,(1+f.on-(x.o-f.o)-x.on).clip(0,4),np.where(f.ev=='home_run',1+f.on,0)); f['nx']=np.where(same,x.o*8+x.b,-1); f['st']=f.o*8+f.b; f['h']=(f.game_pk.astype(str)+f.tb+f.inn.astype(int).astype(str)); s=.5 if ours else 0
    e=f.ev; k=e.map(HIT).fillna(0).astype(int); L=np.select([f.la<10-s,f.la<25-s,f.la<50-s,f.la>=50-s],[0,1,2,3],4); f['kind']=L
    c=np.where(e.str.startswith('strikeout'),'K',np.where(e.isin(['walk','intent_walk']),'BB',np.where(e=='hit_by_pitch','HBP',np.where((k==0)&(f.pull.abs()>45+1e-6),'foul','fair')))); f['c']=c
    f['z']=np.where(k>0,k.astype(str),np.where(e.str.contains('double_play'),'DP','out')); f['ab']=~e.isin(['walk','hit_by_pitch','sac_fly','sac_bunt','intent_walk','catcher_interf','sac_fly_double_play']); f['hit']=(k>0).astype(float)
    return f[['h','st','nx','r','c','kind','z','ab','hit','game_pk','tb']].assign(sc=SC[-1])
def tree(m,u,w):   # w: a column of worth, from MLB; shares from m and u -> rows that add to the change in the mean worth
    P=lambda d:d.c.value_counts(normalize=True); pm,pu=P(m),P(u); W=m.groupby('c')[w].mean(); vf=W['fair']; R={n:(pu.get(c,0)-pm[c])*(W[c]-vf) for c,n in(('K','strikeouts'),('BB','walks'),('HBP','hit batters'),('foul','fouls caught')) if c in pm}
    fm,fu=m[m.c=='fair'],u[u.c=='fair']; q=pu['fair']; sm,su=[d.kind.value_counts(normalize=True) for d in(fm,fu)]; mix=0
    for j in range(5):
        a,b=fm[fm.kind==j],fu[fu.kind==j]; v=a[w].mean(); R['mix: '+K[j]]=q*(su.get(j,0)-sm.get(j,0))*(v-vf); o=a[a.z=='out'][w].mean(); za,zb=a.z.value_counts(normalize=True),b.z.value_counts(normalize=True); Wz=a.groupby('z')[w].mean()
        for z,n in(('1','singles'),('2','doubles'),('3','triples'),('4','homers'),('DP','double plays')):
            if z in Wz: t=q*su.get(j,0)*(zb.get(z,0)-za[z])*(Wz[z]-o); R[f'{n}: {K[j]}']=R.get(f'{n}: {K[j]}',0)+t
    return R
if __name__=='__main__':
    n,_,v=sys.argv[1].partition('='); A=[(f'/root/b3-audit/ruled/pitches-{y}-*.tsv.gz',0) for y in(2024,2025,2026)]+[(x+'/pitches-*.tsv.gz',1) for x in v.split(',')]
    with Pool(3) as p: Z=p.map(plays,A,chunksize=1)
    m,u=pd.concat([z.assign(h=str(i)+z.h) for i,z in enumerate(Z[:3])]),pd.concat([z.assign(h=str(i)+z.h) for i,z in enumerate(Z[3:])])
    x=m.iloc[::-1]; m['rest']=x.groupby('h',sort=False).r.cumsum().iloc[::-1].values; RE=m.groupby('st').rest.mean().to_dict(); RE[-1]=0.
    for d in(m,u): d['w']=d.r+d.nx.map(RE)-d.st.map(RE)
    hi=[d.h.nunique() for d in(m,u)]; G=[sum(z.game_pk.nunique()*2 for z in q) for q in(Z[:3],Z[3:])]; I=hi[0]/G[0]; rg=[d.r.sum()/h*I for d,h in zip((m,u),hi)]; pa=len(u)/hi[1]*I
    R={k:t*pa for k,t in tree(m,u,'w').items()}; left=(rg[1]-rg[0])-sum(R.values()); ma,ua=m[m.ab],u[u.ab]; H={k:1000*t for k,t in tree(ma,ua,'hit').items()}
    print(f'runs a team and game, innings 1 to 9 (last plays of a walk-off left out): MLB {rg[0]:.3f} {n} {rg[1]:.3f} | average: MLB {ma.hit.mean():.4f} {n} {ua.hit.mean():.4f}')
    print('  check, runs from the scoreboard, innings 1 to 9: MLB %.3f ours %.3f'%tuple(np.mean([z.sc.iloc[0] for z in q]) for q in(Z[:3],Z[3:])))
    print('for 100 plate appearances, MLB / ours: '+' | '.join('%s %.2f %.2f'%(c,100*(m.c==c).mean(),100*(u.c==c).mean()) for c in('K','BB','HBP','foul','fair'))); fm,fu=m[m.c=='fair'],u[u.c=='fair']
    print('fair balls by launch, %: '+' | '.join('%s %.1f %.1f'%(K[j],100*(fm.kind==j).mean(),100*(fu.kind==j).mean()) for j in range(5))); print('singles for 100 of them: '+' | '.join('%s %.1f %.1f'%(K[j],*[100*(d[d.kind==j].z=='1').mean() for d in(fm,fu)]) for j in range(5)))
    print('a team and game, MLB / ours: '+' | '.join('%s %.3f %.3f'%(n_,*[(d.z==c).sum()/h*I for d,h in zip((m,u),hi)]) for c,n_ in(('1','singles'),('2','doubles'),('3','triples'),('4','homers'),('DP','double plays'))))
    print('%-30s %7s %8s'%('cause','runs','points'))
    def row(a,ks): print('%-30s %+7.3f %+8.1f'%(a,sum(R.get(k,0) for k in ks),sum(H.get(k,0) for k in ks)))
    for a in('strikeouts','walks','hit batters','fouls caught'): row(a,[a])
    row('launch mix, all',[k for k in R if k.startswith('mix')])
    for b in('singles','doubles','triples','homers','double plays'):
        row(b+' on like launch, all',[k for k in R if k.startswith(b+':')])
        if b=='singles': [row('   '+j,[b+': '+j]) for j in K]
    print('%-30s %+7.3f %8s'%('same events, other runs',left,'')); print('%-30s %+7.3f %+8.1f (sum of the points %+.1f)'%('all',rg[1]-rg[0],1000*(ua.hit.mean()-ma.hit.mean()),sum(H.values())))
