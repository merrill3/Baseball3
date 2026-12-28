# 547 says: with the gap to his fastball, height and inside held, what a pitch kind keeps of its own place goes with the pitch's rise (.23 inch an inch). Checked here.
import glob,pandas as pd,numpy as np,os
P='/root/w/rise.pkl'
if not os.path.exists(P):
    c=['game_date','pitch_type','release_speed','pitcher','stand','p_throws','description','intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','bat_speed','pfx_x','pfx_z','attack_direction']
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]); d['yr']=pd.to_datetime(d.game_date).dt.year; d.to_pickle(P)
d=pd.read_pickle(P).rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for c_ in ('y','release_speed','plate_x','plate_z','bat_speed','pfx_x','pfx_z','attack_direction'): d[c_]=pd.to_numeric(d[c_],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; d['k']=d.pitch_type.map(K)
fb=d[d.pitch_type.isin(['FF','SI'])].groupby(['pitcher','yr']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb'); d=d.join(fb,on=['pitcher','yr']); d['slow']=d.fb-d.release_speed
s=d[d.y.notna()&d.k.notna()&d.fb.notna()&d.pfx_z.notna()&d.pfx_x.notna()&d.plate_x.notna()&d.plate_z.notna()&(d.description.isin(['hit_into_play'])|d.description.str.contains('foul'))].copy()
s['rise']=s.pfx_z*12; s['ins']=np.where(s.stand=='R',-s.plate_x,s.plate_x); s['toward']=np.where(s.stand=='R',-s.pfx_x,s.pfx_x)*12
sb=[-9,-1.5,0,1.5,3,4,5,6.5,8,9,10,11.5,13,14,17,21,40]
def X(x,extra):
    i=pd.cut(x.slow,sb,labels=False).fillna(0).astype(int).values; cols=[np.ones(len(x))]+[(i==j)*1. for j in range(1,len(sb)-1)]
    cols+=[x.ins, x.plate_z-2.4, (x.stand==x.p_throws)*1., x.ins*(x.slow>4), (x.plate_z-2.4)*(x.slow>4)]+extra; return np.column_stack(cols)
for nm,sel in (('2024-25',s.yr<2026),('2026',s.yr==2026)):
    x=s[sel]; 
    for col in ('y','attack_direction'):
        z=x[x[col].notna()]; yv=z[col].values
        M0=X(z,[]); b0=np.linalg.lstsq(M0,yv,rcond=None)[0]; r0=yv-M0@b0
        M1=X(z,[z.rise]); b1=np.linalg.lstsq(M1,yv,rcond=None)[0]; r1=yv-M1@b1
        M2=X(z,[z.rise,z.toward]); b2=np.linalg.lstsq(M2,yv,rcond=None)[0]
        ks=['FF','SI','FC','SL','CU','CH']
        print('%s %-16s kinds keep (gap, height, inside, hand held): %s | with the rise too: %s | slope %.3f an inch of rise; with break toward him too: rise %.3f, toward %.3f'%(nm,col,' '.join('%+.1f'%np.median(r0[(z.k==k).values]) for k in ks),' '.join('%+.1f'%np.median(r1[(z.k==k).values]) for k in ks),b1[-1],b2[-2],b2[-1]))
    # inside one kind: does the place follow the rise? four-seamers and sliders in thirds of rise
    for k in ('FF','SI','SL','CH','CU'):
        z=x[x.k==k]; M0=X(z,[]); r=z.y.values-M0@np.linalg.lstsq(M0,z.y.values,rcond=None)[0]; q=pd.qcut(z.rise,5,labels=False); print('   %s %s inside the kind, fifths of rise (middle rise %s): leftover place %s'%(nm,k,' '.join('%5.1f'%z.rise[q==i].median() for i in range(5)),' '.join('%+.2f'%np.median(r[(q==i).values]) for i in range(5))))
