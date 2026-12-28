# 546 checked from the other side: is "each pitch kind has its own place in front" one cause, the pitch arriving later than the hitter was set for?
# MLB 2024-25 swings with a bat reading. Place in front: intercept_ball_minus_batter_pos_y_inches. Run with python3 -I.
import glob,pandas as pd,numpy as np,pickle,os
P='/root/w/setfor.pkl'
if not os.path.exists(P):
    c=['game_date','pitch_type','release_speed','pitcher','batter','stand','p_throws','description','attack_direction','attack_angle','intercept_ball_minus_batter_pos_y_inches','plate_x','plate_z','bat_speed','balls','strikes','launch_angle','launch_speed','game_pk','at_bat_number','pitch_number']
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))])
    d['game_year']=pd.to_datetime(d.game_date).dt.year; d.to_pickle(P)
d=pd.read_pickle(P); print(len(d), d.game_year.value_counts().to_dict() if 'game_year' in d else '')
d=d.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
for c_ in ('y','attack_direction','attack_angle','release_speed','plate_x','plate_z','bat_speed'): d[c_]=pd.to_numeric(d[c_],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; d['k']=d.pitch_type.map(K)
# each pitcher-season's fastball speed (four-seam and sinker), all pitches thrown
fb=d[d.pitch_type.isin(['FF','SI'])].groupby(['pitcher','game_year']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb')
d=d.join(fb,on=['pitcher','game_year']); d['slow']=d.fb-d.release_speed
s=d[d.y.notna()&d.attack_direction.notna()&d.k.notna()&d.fb.notna()&(d.bat_speed>=60)].copy()
s['con']=np.where(s.description.isin(['hit_into_play']),'fair',np.where(s.description.str.contains('foul'),'foul',np.where(s.description.str.contains('swinging'),'miss','other'))); s=s[s.con!='other']
print('swings',len(s),s.con.value_counts().to_dict()); print('direction with place, r %.2f; degrees an inch %.2f'%(np.corrcoef(s.y,s.attack_direction)[0,1],np.polyfit(s.y,s.attack_direction,1)[0]))
F=s[s.game_year<2026]; T=s[s.game_year==2026]
def q(x): return ' '.join('%5.1f'%v for v in np.percentile(x,[10,25,50,75,90]))
print('\nPlace in front (inches), 10 25 50 75 90, by kind; all contact (fair and foul)')
C=F[F.con!='miss']
for k in ['FF','SI','FC','SL','CU','CH']: x=C[C.k==k]; print(k,q(x.y),'| n',len(x),'| mph slower than his fastball, middle %.1f'%x.slow.median())
print('\nPlace in front by how much slower than the pitcher\'s fastball (mph), each kind: middle (n). One curve or one per kind?')
bins=[-9,-1.5,1.5,4,6.5,9,11.5,14,17,21,40]; lab=['<-1.5','-1.5-1.5','1.5-4','4-6.5','6.5-9','9-11.5','11.5-14','14-17','17-21','21+']
print('%-4s'%'', ' '.join('%11s'%l for l in lab))
for k in ['FF','SI','FC','SL','CU','CH','all']:
    x=C if k=='all' else C[C.k==k]; g=x.groupby(pd.cut(x.slow,bins),observed=False).y.agg(['median','size'])
    print('%-4s'%k,' '.join(('%5.1f(%5d)'%(m,n) if n>=300 else '     .     ') for m,n in zip(g['median'],g['size'])))
print('\nSame, direction of the bat (degrees, + pull):')
for k in ['FF','SI','FC','SL','CU','CH','all']:
    x=C if k=='all' else C[C.k==k]; g=x.groupby(pd.cut(x.slow,bins),observed=False).attack_direction.agg(['median','size'])
    print('%-4s'%k,' '.join(('%5.1f(%5d)'%(m,n) if n>=300 else '     .     ') for m,n in zip(g['median'],g['size'])))
# how much of the kinds' differences does one curve take? fit place ~ steps of slow (+ height, inside, hand), then read each kind's leftover middle
def design(x,kinds):
    cols=[np.ones(len(x))]; 
    sb=pd.cut(x.slow,bins,labels=False).fillna(0).astype(int)
    for i in range(1,len(lab)): cols.append((sb==i)*1.)
    ins=np.where(x.stand=='R',-x.plate_x,x.plate_x); cols+= [ins, x.plate_z-2.4, (x.stand==x.p_throws)*1.]
    if kinds:
        for k in ['SI','FC','SL','CU','CH']: cols.append((x.k==k)*1.)
    return np.column_stack(cols)
C=C[C.plate_x.notna()&C.plate_z.notna()]
for name,col in (('place in front','y'),('direction','attack_direction'),('climb','attack_angle')):
    yv=C[col].values; r0=yv-yv.mean()
    Xk=np.column_stack([np.ones(len(C))]+[(C.k==k)*1. for k in ['SI','FC','SL','CU','CH']]); bk=np.linalg.lstsq(Xk,yv,rcond=None)[0]
    X1=design(C,False); b1=np.linalg.lstsq(X1,yv,rcond=None)[0]; res=yv-X1@b1
    X0=X1[:,[0]+list(range(len(lab),X1.shape[1]))]; b0=np.linalg.lstsq(X0,yv,rcond=None)[0]; res0=yv-X0@b0
    print('\n%s: each kind less four-seamers, as read: %s'%(name,' '.join('%s %+.1f'%(k,v) for k,v in zip(['SI','FC','SL','CU','CH'],bk[1:]))))
    print('   with height, inside and hand held:        %s'%' '.join('%s %+.1f'%(k,np.median(res0[(C.k==k).values])-np.median(res0[(C.k=='FF').values])) for k in ['SI','FC','SL','CU','CH']))
    print('   and how much slower than his fastball too: %s'%' '.join('%s %+.1f'%(k,np.median(res[(C.k==k).values])-np.median(res[(C.k=='FF').values])) for k in ['SI','FC','SL','CU','CH']))
