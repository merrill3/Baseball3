# my own loader: MLB swings and ours to compact npz. Counts only.
import glob, numpy as np, pandas as pd
W='/root/w'; OUT='/tmp/claude-0/s/436410762147/scratchpad/v755/spread/'
UC=['game_pk','game_year','at_bat_number','pitch_number','batter','des','description','stand','home_team','launch_speed','launch_angle','intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','release_speed','bat_speed','attack_angle','attack_direction','balls','strikes','pitch_type','swing_length']
K3=['game_pk','at_bat_number','pitch_number']
parts=[]
for res,k in ((2,'bip'),(1,'foul'),(0,'miss')):
    L=[]
    for f in sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k))):
        d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=UC)
        d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); L.append(d.drop(columns='des'))
    d=pd.concat(L,ignore_index=True); n0=len(d); d=d.drop_duplicates(K3); n1=len(d)
    if res==2: d=d[~d.bunt]
    elif res==1: nf=(d.description=='foul').sum(); print('foul files: rows',n1,'plain fouls',nf); d=d[d.description=='foul']
    else: print('miss files: rows',n1,'distinct description codes',d.description.nunique(),'bunt in des',int(d.bunt.sum()))
    print(k,'rows',n0,'after dedupe',n1,'kept',len(d)); parts.append(d.assign(res=res))
d=pd.concat(parts,ignore_index=True); n=len(d); d=d.drop_duplicates(K3); print('all',n,'dedupe across',len(d)); d=d[d.home_team!='COL'].reset_index(drop=True); print('less COL home',len(d))
pt=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST'})
TY='FF SI FC SL ST CU CH FS'.split()
R=(d.stand=='R').values; s=np.where(R,-1.,1.)
kind=np.where(pt.isin(['FF','SI','FC']),0,np.where(pt.isin(['CH','FS','FO','SC']),2,1))
print('pitch type unknown/blank',int((pt=='').sum()),'not in the eight',int((~pt.isin(TY)).sum()))
np.savez(OUT+'mlb.npz',y=d.game_year.values.astype(np.int16),who=pd.factorize(d.batter)[0].astype(np.int32),R=R,t=pt.map({k:i for i,k in enumerate(TY)}).fillna(-1).values.astype(np.int8),kind=kind.astype(np.int8),
 mph=d.release_speed.values.astype('f4'),ins=(d.plate_x*s).values.astype('f4'),z=d.plate_z.values.astype('f4'),bs=d.bat_speed.values.astype('f4'),dep=d.intercept_ball_minus_batter_pos_y_inches.values.astype('f4'),
 aa=d.attack_angle.values.astype('f4'),adraw=d.attack_direction.values.astype('f4'),la=d.launch_angle.values.astype('f4'),ev=d.launch_speed.values.astype('f4'),balls=d.balls.values.astype(np.int8),st=d.strikes.values.astype(np.int8),res=d.res.values.astype(np.int8),sl=d.swing_length.values.astype('f4'))
for r in (0,1,2): q=d[d.res==r]; print('res',r,'n',len(q),'share %.1f'%(100*len(q)/len(d)),'bat speed missing of 100: %.1f'%(100*q.bat_speed.isna().mean()),'attack_direction missing of 100: %.1f'%(100*q.attack_direction.isna().mean()),'both bs and dir present: %.1f'%(100*(q.bat_speed.notna()&q.attack_direction.notna()).mean()),'depth missing: %.1f'%(100*q.intercept_ball_minus_batter_pos_y_inches.isna().mean()))
# ours
SW='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm balls st bytime push row'.split()
L=[]
for sd in (631,632,633,634):
    a=np.fromfile(W+'/s749/joined3-%d.sw.f32'%sd,'f4').reshape(-1,46); print('ours',sd,'rows',len(a),'high',int((a[:,3]==1).sum())); L.append(np.c_[a,np.full(len(a),sd,'f4')])
a=np.concatenate(L); a=a[a[:,3]!=1]; print('ours kept',len(a))
np.save(OUT+'ours.npy',a)
rt=a[:,0]; print('ours missed, foul, fair of 100: %.1f %.1f %.1f'%(100*(rt==0).mean(),100*((rt>0)&(rt<6)).mean(),100*(rt>=6).mean()))
i=SW.index
for c in ('bs','dv','dvT','dep','ad','tm','hz','aa'): print('ours',c,'nan of 100 on misses %.1f, on touched %.1f'%(100*np.isnan(a[rt==0,i(c)]).mean(),100*np.isnan(a[rt>0,i(c)]).mean()))
