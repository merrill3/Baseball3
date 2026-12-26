# Do tall walls make MLB's high hard flies fall? Gemini's tests 1 and 2 on MLB 2024 to 2026 (state.md 520d): zones with tall walls, plain parks, and plain parks by carry against that zone's own homers.
import pandas as pd,numpy as np,glob
C='events launch_speed launch_angle hc_x hc_y hit_distance_sc inplay bunt stand home_team'.split(); D=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=C,low_memory=False) for p in glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)]); d['y']=y; D.append(d)
d=pd.concat(D); d=d[(d.inplay==1)&(d.bunt!=1)]
for c in ('launch_speed','launch_angle','hc_x','hc_y','hit_distance_sc'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
d['a']=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y)); d=d[(d.launch_speed>=95)&d.launch_angle.between(25,50)&d.a.abs().lt(46)]; d['h']=d.events.isin(['single','double','triple']); d['hr']=d.events=='home_run'; print(sorted(d.home_team.unique()))
z=np.where(d.a<-15,'L',np.where(d.a>15,'R','C')); T={('HOU','L'),('CLE','L'),('CHC','L'),('CHC','R'),('TOR','L'),('TOR','R'),('MIN','R'),('BAL','R'),('DET','R'),('ATH','R'),('AZ','C'),('ARI','C')}
tall=np.array([(t,q) in T for t,q in zip(d.home_team,z)])|((d.home_team=='BAL')&(z=='L')&(d.y==2024)).values; big=d.home_team.isin(['BOS','COL','SF','PIT']).values; plain=d.home_team.isin(['SD','SEA','LAD','NYM','WSH','STL','ATL','PHI','CIN','MIL','TEX']).values
L=[25,30,35,40,50.01]
def row(n,m): s=d[m&~d.hr.values]; print('  %-34s n %6d all %.3f |'%(n,len(s),s.h.mean()),' '.join('%.3f (%d)'%(g.h.mean(),len(g)) for g in (s[s.launch_angle.between(x,y,inclusive='left')] for x,y in zip(L[:-1],L[1:]))))
print('hits when it stays in, launch 25 30 35 40-50'); row('four odd parks',big); row('tall-wall zones of the other 26',tall&~big); row('the other 26, no tall zone',~tall&~big); row('eleven plain parks',plain)
p=d[plain].copy(); p['A']=(p.a//10)*10; f=p[p.hr].groupby(['home_team','A']).hit_distance_sc.quantile(.05).rename('edge'); n=p[p.hr].groupby(['home_team','A']).size().rename('nh'); p=p.join(f,on=['home_team','A']).join(n,on=['home_team','A']); p=p[(p.nh>=15)&~p.hr]; p['short']=p.edge-p.hit_distance_sc
print('plain parks: feet short of the 5th percentile of homers there (same park, 10 degree slice): hits, n'); print(p.assign(R=pd.cut(p.short,[-60,-10,0,10,20,30,50,80,300]),V=pd.cut(p.launch_angle,L)).pivot_table(index='R',columns='V',values='h',aggfunc=['mean','size'],observed=True).round(3).to_string())
