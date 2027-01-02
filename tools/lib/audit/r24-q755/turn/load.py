# my own loader: MLB swings and ours -> npz in the scratch dir. Counts only.
import glob, numpy as np, pandas as pd
W='/root/w'; OUT='/tmp/claude-0/s/436410762147/scratchpad/v755/turn/'
UC=['game_pk','game_year','at_bat_number','pitch_number','batter','des','description','stand','home_team','launch_speed','launch_angle',
    'intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','release_speed','bat_speed','attack_angle','attack_direction','balls','strikes','pitch_type','zone','sz_top','sz_bot']
K3=['game_pk','at_bat_number','pitch_number']
parts=[]
for res,k in ((2,'bip'),(1,'foul'),(0,'miss')):
    fs=sorted(glob.glob('%s/%s/%s-*.csv'%(W,k,k))); L=[]
    for f in fs:
        d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=UC)
        d['bunt']=d['des'].fillna('').str.lower().str.contains('bunt'); L.append(d.drop(columns='des'))
    d=pd.concat(L,ignore_index=True); n0=len(d); d=d.drop_duplicates(K3); n1=len(d)
    if res==2: d=d[~d.bunt]
    elif res==1: d=d[d.description=='foul']
    print(k,'files',len(fs),'rows',n0,'after dedupe',n1,'kept',len(d),'distinct description codes',d.description.nunique(),flush=True)
    d['res']=res; parts.append(d)
d=pd.concat(parts,ignore_index=True); n=len(d); d=d.drop_duplicates(K3); print('all',n,'after cross dedupe',len(d))
d=d[d.home_team!='COL'].reset_index(drop=True); print('less COL home',len(d))
R=(d.stand=='R').values; s=np.where(R,-1.,1.)
pt=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST'})
kind=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1))
bat=pd.factorize(d.batter)[0]
np.savez(OUT+'mlb.npz',y=d.game_year.values.astype(int),bat=bat,unit=bat*2+R,R=R,kind=kind,mph=d.release_speed.values.astype(float),ins=(d.plate_x.values*s).astype(float),
  z=d.plate_z.values.astype(float),bs=d.bat_speed.values.astype(float),dep=d.intercept_ball_minus_batter_pos_y_inches.values.astype(float),aa=d.attack_angle.values.astype(float),
  ad=-d.attack_direction.values.astype(float),la=d.launch_angle.values.astype(float),ev=d.launch_speed.values.astype(float),balls=d.balls.values.astype(float),st=d.strikes.values.astype(float),
  res=d.res.values,zone=d.zone.values.astype(float),szt=d.sz_top.values.astype(float),szb=d.sz_bot.values.astype(float))
print('MLB missed, foul, fair of 100: %.1f %.1f %.1f'%tuple(100*np.bincount(d.res.values)/len(d)))
del d,parts
SW='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm balls st bytime push row'.split()
L=[]
for sd in (631,632,633,634):
    a=np.fromfile('%s/s749/joined3-%d.sw.f32'%(W,sd),'f4').reshape(-1,46).astype(float); q=pd.DataFrame(a,columns=SW); q['y']=sd; L.append(q)
q=pd.concat(L,ignore_index=True); n=len(q); q=q[q.high!=1].reset_index(drop=True); print('ours swings',n,'less high parks',len(q))
t=q.type.round().astype(int).values; res=np.where(q.route==0,0,np.where(q.route>=6,2,1)); kind=np.where(t<=2,0,np.where(t>=6,2,1))
unit=pd.factorize(q.y*1e5+q.who.astype(int)*2+(q.R==1))[0]
dep=np.where(res>0,q.dep.values,np.nan)
np.savez(OUT+'ours.npz',y=q.y.values,bat=pd.factorize(q.y*1e5+q.who.astype(int))[0],unit=unit,R=(q.R==1).values,kind=kind,mph=q.mph.values,ins=q.ins.values,z=q.z.values,bs=q.bs.values,dep=dep,aa=q.aa.values,
  ad=q.ad.values,la=np.round(q.la.values),ev=q.ev.values,balls=q.balls.values,st=q.st.values,res=res,route=q.route.values)
print('ours missed, foul, fair of 100: %.1f %.1f %.1f'%tuple(100*np.bincount(res)/len(res)))
for c in ('bs','dep','aa','ad','la'): print(' ours NaN share',c,'touched %.3f'%np.isnan(q[c].values[res>0]).mean(),'missed %.3f'%np.isnan(q[c].values[res==0]).mean())
