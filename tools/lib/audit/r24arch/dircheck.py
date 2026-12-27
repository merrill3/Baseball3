# An independent read of a direction build: where balls go, low balls, homers and value by the ball (state.md 534a). Its folders are fixed: ec/d7n-104 (today), ec/d7c-104, 105 (the arm).   python3 -I dircheck.py SCRATCH
import pandas as pd,numpy as np,glob,sys
C=['events','stand','launch_speed','launch_angle','hc_x','hc_y','spray','inplay','foul','bunt','swing','whiff','description','game_pk','batter']
def rd(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c in d and c not in('events','stand','description'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d
def get(ps): return pd.concat([rd(p) for p in ps],ignore_index=True)
M=get(sorted(glob.glob('/root/b3-audit/ruled/pitches-2025-*.gz'))+sorted(glob.glob('/root/b3-audit/ruled/pitches-2026-*.gz'))[2:5]); S=sys.argv[1]
A={'MLB':M,'today':get(glob.glob(S+'/ec/d7n-104/*.gz')),'c':get(glob.glob(S+'/ec/d7c-10[45]/*.gz'))}
B=np.arange(-45,46,5.); LB=[-15,-10,-6,-3,0,2,4,6,8,13]; ref={}
for n,d in A.items():
    q=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()].copy(); raw=q.spray if 'spray' in q and q.spray.notna().any() else np.degrees(np.arctan2(q.hc_x-126,205-q.hc_y)); q['p']=np.where(q.stand=='R',-raw,raw); q=q[q.p.notna()]; q['h']=q.events.isin(['single','double','triple','home_run'])*100.
    o=[]
    for g,(a,b) in {'ground':(-90,10),'line':(10,25),'fly':(25,50)}.items():
        x=q[(q.launch_angle>=a)&(q.launch_angle<b)]; h=np.histogram(x.p.clip(-45,45),B)[0]; h=h/h.sum()*100; ref.setdefault(g,h) if n=='MLB' else 0; o.append('%s wrong %.1f%%, L-R %+.1f'%(g,.5*abs(h-ref[g]).sum(),x.p[x.stand=='L'].mean()-x.p[x.stand=='R'].mean()))
    G=d.game_pk.nunique()*2*(2 if n=='c' else 1); sw=d[(d.swing==1)&(d.bunt!=1)&(d.whiff!=1)]; print('%-6s'%n,' | '.join(o),'| fouls a touch %.1f homers %.3f'%(100*(sw.foul==1).mean(),(d.events=='home_run').sum()/G)); q['l']=pd.cut(q.launch_angle,LB,right=False); q['e']=pd.cut(q.launch_speed,[0,70,80,88,95,102,125]); t=q.groupby(['l','e'],observed=False).h.mean()
    if n=='MLB': ref['w']=A['c'][(A['c'].inplay==1)].assign(l=lambda z:pd.cut(z.launch_angle,LB,right=False),e=lambda z:pd.cut(z.launch_speed,[0,70,80,88,95,102,125])).groupby(['l','e'],observed=False).size()
    w=ref['w']; print('       low balls hits from',LB[:-1],((t*w).groupby(level=0,observed=False).sum()/w.groupby(level=0,observed=False).sum()).round(1).tolist())

# homers and value: by direction (pull +), at the same speed and launch
R={}
for n,d in A.items():
    q=d[(d.inplay==1)&(d.bunt!=1)&d.launch_angle.notna()&d.launch_speed.notna()].copy(); raw=q.spray if 'spray' in q and q.spray.notna().any() else np.degrees(np.arctan2(q.hc_x-126,205-q.hc_y)); q['p']=np.where(q.stand=='R',-raw,raw); q=q[q.p.notna()]; q['hr']=(q.events=='home_run')*100.; q['v']=q.events.map({'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}).fillna(0)*1000
    q['D']=pd.cut(q.p,[-90,-15,0,15,30,90],labels=False); q['V']=pd.cut(q.launch_speed,[0,70,80,85,90,95,98,101,104,107,125],labels=False); q['K']=pd.cut(q.launch_angle,[-90,-20,-5,5,10,15,20,25,30,35,40,50,90],labels=False); R[n]=q
for n in ('today','c'):
    q=R[n]; m=R['MLB']; k=['V','K','D']; a=q.groupby(k)[['hr','v']].agg(['mean','size']); b=m.groupby(k)[['hr','v']].mean(); j=a.index.intersection(b.index); w=a.loc[j,('v','size')]; w=w/w.sum(); mk=m.groupby(k).size().reindex(j).fillna(0)/len(m)
    print(n,'value on contact %.0f, MLB %.0f | MLB values on our mix %.0f (so mix %+.0f, field %+.0f) | homers a 100 in play %.2f, MLB %.2f, MLB rates on our mix %.2f'%(q.v.mean(),m.v.mean(),(b.loc[j,'v']*w).sum(),(b.loc[j,'v']*w).sum()-m.v.mean(),q.v.mean()-(b.loc[j,'v']*w).sum(),q.hr.mean(),m.hr.mean(),(b.loc[j,'hr']*w).sum()))
    K2=q.groupby('K').size()/len(q)*100; K3=m.groupby('K').size()/len(m)*100; g=(a.loc[j,('v','mean')]-b.loc[j,'v'])*w; print('   by launch (from -90 -20 -5 5 10 15 20 25 30 35 40 50): share ours less MLB',(K2-K3).round(1).tolist(),'| field value',g.groupby(level=1).sum().round(1).tolist())
    h=(a.loc[j,('hr','mean')]-b.loc[j,'hr'])*w; print('   homers a 100, ours less MLB at the same ball, by direction (opposite to pulled)',h.groupby(level=2).sum().round(2).tolist())
    V2=q.groupby('V').size()/len(q)*100; V3=m.groupby('V').size()/len(m)*100; print('   by speed (0 70 80 85 90 95 98 101 104 107) share less MLB',(V2-V3).round(1).tolist())
