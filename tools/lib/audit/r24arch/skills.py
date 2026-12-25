# MLB hitters' skills beside each other and beside results, 2024-26, 350+ PA (state.md 495k). python3 -I skills.py
import pandas as pd,numpy as np,glob,re
C='/root/b3-audit/cache/'
cols='batter game_date pitch_type release_speed plate_x plate_z sz_top sz_bot description events launch_speed launch_angle estimated_woba_using_speedangle woba_value woba_denom bat_speed zone swing whiff contact inplay bunt'.split()
rows=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=cols,low_memory=False) for f in sorted(glob.glob(C+f'pitches-{y}-*.tsv.gz'))])
    for c in cols:
        if c not in('game_date','pitch_type','description','events'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[d.bunt!=1]; ev=d.events.fillna('').astype(str)
    pa=d.woba_denom.eq(1)&ev.ne('')
    w=d.woba_value.fillna(0).where(pa,0); xw=np.where(pa,np.where((d.inplay==1)&d.estimated_woba_using_speedangle.notna(),d.estimated_woba_using_speedangle,w),0)
    sw=d.swing==1; ip=d.inplay==1; ct=d.contact==1; z=(d.plate_x.abs()<=.83)&(d.plate_z>=d.sz_bot-.12)&(d.plate_z<=d.sz_top+.12)
    bs=d.bat_speed.where(sw&(d.bat_speed>=50))
    e=d.launch_speed.where(ct); q=(e/(1.23*bs+.2116*d.release_speed)>=.8).astype(float).where(ct&bs.notna()&e.notna())
    la=d.launch_angle.where(ip); evp=d.launch_speed.where(ip)
    brl=((evp>=98)&(la>=np.maximum(8,26-(evp-98)*1.0-0))&(la<=np.minimum(50,30+(evp-98)*1.5))).astype(float).where(evp.notna()&la.notna())
    fb=d.pitch_type.isin(['FF','SI','FC']); os=d.pitch_type.isin(['SL','ST','CU','KC','SV','CH','FS','FO','CS'])
    ab=pa&~ev.isin(['walk','hit_by_pitch','sac_fly','sac_fly_double_play','catcher_interf'])
    tb=ev.map({'single':1,'double':2,'triple':3,'home_run':4}).fillna(0); h=(tb>0)
    t=pd.DataFrame(dict(id=d.batter,pa=pa,w=w,xw=xw,K=ev.str.startswith('strikeout'),BB=ev.eq('walk'),HR=ev.eq('home_run'),ab=ab,tb=tb,h=h,sw=sw,wh=(d.whiff==1),q=q,bs=bs,la=la,la2=la**2,hh=(evp>=95).astype(float).where(evp.notna()),brl=brl,ev=evp,
      ch=sw&~z,oz=~z,zs=sw&z,zz=z,fs=sw&fb,fw=(d.whiff==1)&fb,os_=sw&os,ow=(d.whiff==1)&os))
    g=t.groupby('id'); a=g.sum(numeric_only=True); m=g[['q','bs','hh','brl','ev','la']].mean(); sd=g.la.std()
    r=pd.DataFrame(dict(y=y,pa=a.pa,misses=100*a.wh/a.sw,squared=100*m.q,batspeed=m.bs,lift=m.la,la_sd=sd,chase=100*a.ch/a.oz,zswing=100*a.zs/a.zz,spinread=100*(a.ow/a.os_-a.fw/a.fs),
      wOBA=a.w/a.pa,xwOBA=a.xw/a.pa,HardHit=100*m.hh,Barrels=100*m.brl,K=100*a.K/a.pa,BB=100*a.BB/a.pa,ISO=(a.tb-a.h)/a.ab,AVG=a.h/a.ab,BABIP=(a.h-a.HR)/(a.ab-a.K-a.HR),HR=100*a.HR/a.pa))
    rows.append(r.reset_index())
T=pd.concat(rows); T=T[T.pa>=350].dropna(); 
sk=['misses','squared','batspeed','la_sd','lift','chase','zswing','spinread']; out=['wOBA','xwOBA','HardHit','Barrels','K','BB','ISO','AVG','BABIP','HR']
for c in sk+out: T[c+'_z']=T[c]-T.groupby('y')[c].transform('mean')
Z=lambda c:(T[c+'_z']/T[c+'_z'].std()).values
X=np.column_stack([Z(c) for c in sk]); pd.set_option('display.width',220)
print(len(T)); print(pd.DataFrame(np.corrcoef(X.T),sk,sk).round(2))
print('R2 of each from the others'); 
for i,c in enumerate(sk):
    o=np.delete(X,i,1); b=np.linalg.lstsq(o,X[:,i],rcond=None)[0]; print(c,round(1-((X[:,i]-o@b)**2).mean()/(X[:,i]**2).mean(),2))
Y=np.column_stack([Z(c) for c in out])
print('raw r'); print(pd.DataFrame(X.T@Y/len(T),sk,out).round(2))
B=np.linalg.lstsq(X,Y,rcond=None)[0]; print('others held, std beta'); print(pd.DataFrame(B,sk,out).round(2))
print('R2',dict(zip(out,(1-((Y-X@B)**2).mean(0)/(Y**2).mean(0)).round(2))))
print('raw r with wOBA by year',{y:[round(np.corrcoef(g[c],g.wOBA)[0,1],2) for c in sk] for y,g in T.groupby('y')})
T.to_pickle('t.pkl'); print('means',T[sk+out].mean().round(3).to_dict()); print('sd wOBA',T.wOBA_z.std())

