# What a swing harder than the hitter's usual gives, whole curves: exit speed, launch, fouls and misses by the swing's bat speed beside the hitter's own mean on that kind of pitch.   python3 -I hard24.py mlb NAME=DIR,DIR
import sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
U='batter pitch_type release_speed plate_x plate_z stand strikes launch_speed launch_angle bat_speed bunt swing whiff foul inplay miss_distance intercept_ball_minus_batter_pos_y_inches attack_angle timing'.split(); Y=U[-3]; E=[-30,-10,-6,-3,-1,1,3,5,20]
def one(ps):
    d=pd.concat([pd.read_csv(p,sep='\t',usecols=lambda c:c in U,low_memory=False) for p in ps])
    for c in U:
        if c not in d: d[c]=np.nan
        if c not in('pitch_type','stand'): d[c]=pd.to_numeric(d[c],errors='coerce').astype('float32')
    d=d[(d.swing==1)&(d.bunt!=1)&(d.bat_speed>=45)]; ip=d.inplay==1; d['dv']=d.bat_speed-d.batter.map(d[ip].groupby('batter').bat_speed.mean()); d=d.dropna(subset=['dv']); q=d[(d.inplay==1)&d.launch_speed.notna()&d.launch_angle.notna()].copy()
    W=lambda x:x-x.groupby(q.batter).transform('mean'); r=W(q.launch_speed); b=W(q.bat_speed); r=r+q.launch_speed.mean(); s=[np.polyfit(b,r,1)[0]]
    for p in (.1,.25,.5,.75,.9,.95,.99): v=np.quantile(r,p); k=(np.abs(r-v)<1.5).mean()/3; s.append(np.polyfit(b,(r>v)/k,1)[0])
    s+=[np.polyfit(b[h],r[h],1)[0] for h in (b<-3,(b>=-3)&(b<=3),b>3)]+[np.polyfit(b,W(q.launch_angle),1)[0]]
    T=[]
    for u,v in zip(E,E[1:]):
        a=d[(d.dv>=u)&(d.dv<v)]; x=q[(q.dv>=u)&(q.dv<v)]; T.append([100*len(a)/len(d),100*a.whiff.mean(),100*a.foul.mean(),100*a.inplay.mean()]+list(np.percentile(x.launch_speed,[10,25,50,75,90,97]))+[x.launch_angle.median(),x.launch_angle.std(),100*((x.launch_speed>=95)).mean(),x.launch_speed[x.launch_angle.between(8,32)].median()])
    return np.array(s),np.array(T)
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        if a=='mlb': J+=[('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))) for y in (2024,2025,2026)]
        else: n,_,v=a.partition('='); J+=[(n,glob.glob(x+'/pitches-*')) for x in v.split(',')]
    with Pool(4) as p: R=p.map(one,[j[1] for j in J],chunksize=1)
    for n in dict.fromkeys(j[0] for j in J):
        s=np.mean([r[0] for j,r in zip(J,R) if j[0]==n],0); T=np.mean([r[1] for j,r in zip(J,R) if j[0]==n],0); print('\n%s: exit speed a mph of own bat speed: mean %.2f | 10th 25 50 75 90 95 99: %s | under -3, -3 to 3, over 3: %s | launch %+.2f'%(n,s[0],' '.join('%.2f'%x for x in s[1:8]),' '.join('%.2f'%x for x in s[8:11]),s[11])); print('  mph over own | share misses fouls inplay | EV 10 25 50 75 90 97 | launch median, sd | 95+ | EV at 8-32')
        for u,v,t in zip(E,E[1:],T): print('  %4d..%3d | %4.1f %4.1f %4.1f %4.1f | %s | %5.1f %4.1f | %4.1f | %5.1f'%(u,v,*t[:4],' '.join('%5.1f'%x for x in t[4:10]),*t[10:]))
