# Without the choppers: true direction of soft and firm topped balls by launch (state.md 507a).   python3 -I trunc2.py
# Do soft grounders truly drift to the middle, or do the foul lines cut the tail off? MLB 2024-26 (Gemini's challenge, state.md 506k).   python3 -I trunc.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
from math import erf
W='stand launch_speed launch_angle hc_x hc_y inplay foul bunt bat_speed attack_direction description events intercept_ball_minus_batter_pos_y_inches'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('stand','description','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    return d[((d.inplay==1)|(d.description=='foul'))&(d.bunt!=1)]
with Pool(3) as p: d=pd.concat(p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]),ignore_index=True)
print('fouls',(d.inplay!=1).sum(),'with exit speed and launch: %.0f%%; balls in play %.0f%%'%(100*d[d.inplay!=1][['launch_speed','launch_angle']].notna().all(axis=1).mean(),100*d[d.inplay==1][['launch_speed','launch_angle']].notna().all(axis=1).mean()))
d['dep']=d.intercept_ball_minus_batter_pos_y_inches; d=d[(d.bat_speed>=50)&(d.launch_angle<10)&(d.attack_direction.abs()<60)].dropna(subset=['dep','launch_speed']).reset_index(drop=True)
d['pull']=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*np.where(d.stand=='R',-1,1); fair=d.inplay==1; e=d[fair].dep.quantile([0,.2,.4,.6,.8,1]).values.copy(); e[0],e[-1]=-99,199; d['q']=pd.cut(d.dep,e,labels=False)
P=lambda z:.5*(1+erf(z/2**.5)); PV=np.vectorize(P)
def fit(x,ff):  # a normal cut at +-45: mean and spread that match the fair balls' histogram AND, second line, the foul share as well
    b=np.arange(-45,46,5); n=np.histogram(x,b)[0]; o=[]
    for w in(0,1):
        best=(1e99,)
        for m in np.arange(-40,81,1.):
            for s in np.arange(10,61,1.):
                c=PV((b-m)/s); k=np.diff(c); t=k.sum()
                if t<.02: continue
                L=-(n*np.log(np.maximum(k/t,1e-9))).sum()
                if w: N=n.sum(); L-=N*np.log(t)+N*ff/(1-ff)*np.log(max(1-t,1e-9))
                if L<best[0]: best=(L,m,s,1-t)
        o.append('%+3.0f, spread %2.0f, foul %2.0f%%'%(best[1],best[2],100*best[3]))
    return ' | '.join(o)

print('Do straight-down choppers and balls off the plate make the soft fouls? By launch, balls met in the farthest-out-front and middle fifths: balls, foul share, fair mean and spread | true mean, spread (shape and foul share)')
for k in(4,2):
    for n,a,b in(('soft 60-75',60,75),('firm 90+',90,130)):
        for la,lb in((-90,-40),(-40,-20),(-20,-5),(-5,10),(-20,10)):
            x=d[(d.q==k)&d.launch_speed.between(a,b,inclusive='left')&d.launch_angle.between(la,lb,inclusive='left')]; f=x[(x.inplay==1)&(x.pull.abs()<=45)]; ff=(x.inplay!=1).mean()
            print(k,n,'launch %d to %d'%(la,lb),'%6d %3.0f%% %+5.1f %4.1f'%(len(x),100*ff,f.pull.mean(),f.pull.std()),'|',fit(f.pull.values,ff).split('|')[1])
