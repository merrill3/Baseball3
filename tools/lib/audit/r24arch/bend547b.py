# 547b's puzzle (curves met late: the bat points 2 to 3 degrees farther the other way than its place says). Is it one cause across kinds: the leftover at deep places follows the gap (mph under his fastball), speed or rise INSIDE each kind? Run with python3 -I.
import glob,pandas as pd,numpy as np
c=['game_date','pitch_type','release_speed','pitcher','batter','stand','p_throws','description','intercept_ball_minus_batter_pos_y_inches','attack_direction','bat_speed','pfx_z','plate_x','plate_z']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]); m=m.reset_index(drop=True); m['yr']=pd.to_datetime(m.game_date).dt.year
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y','attack_direction':'dir'})
for c_ in ('y','dir','bat_speed','pfx_z','plate_x','plate_z','release_speed'): m[c_]=pd.to_numeric(m[c_],errors='coerce').astype(float)
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)
fb=m[m.pitch_type.isin(['FF','SI'])].groupby(['pitcher','yr']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb')
m=m.join(fb,on=['pitcher','yr']); m['gap']=m.fb-m.release_speed
s=m[m.y.notna()&m.dir.notna()&m.k.notna()&m.fb.notna()&(m.bat_speed>=60)&m.description.astype(str).str.contains('foul|hit_into_play')].copy()
s['ins']=np.where(s.stand=='R',-s.plate_x,s.plate_x); s['rise']=s.pfx_z*12; s['deep']=np.clip(30-s.y,0,24)/12.  # feet deeper than 30 in
yb=pd.cut(s.y,[-99,6,12,18,24,30,36,42,48,99],labels=False)
def run(x,extra,tag):
    X=pd.DataFrame({'ins':x.ins,'z':x.plate_z-2.4,'bs':x.bat_speed-70},index=x.index)
    b_=yb.loc[x.index]
    for i in range(1,9): X['y%d'%i]=(b_==i)*1.
    for e in extra: X[e]=x[e] if e in x else None
    X['dir']=x.dir; X['b']=x.batter.astype(str)+x.stand; X=X.dropna(); n=X.groupby('b').dir.transform('size'); X=X[n>=40]
    Z=X.drop(columns='b'); Z=Z-Z.groupby(X.b).transform('mean'); Z=Z.loc[:,Z.std()>1e-9]
    A=Z.drop(columns='dir').values; co,_,_,_=np.linalg.lstsq(A,Z.dir.values,rcond=None); r=Z.dir.values-A@co
    se=np.sqrt(np.diag(np.linalg.pinv(A.T@A))*r.var()); return dict(zip(Z.drop(columns='dir').columns,zip(co,se))),pd.Series(r,index=X.index)
for c_ in ('gap','rise','release_speed'): s[c_+'D']=s[c_]*s.deep
s['spd']=s.release_speed-90; s['spdD']=s.spd*s.deep
def table(r,x,title):
    print(title); print('%-10s'%'place from',' '.join('%5s'%v for v in ('<6',6,12,18,24,30,36,42,'48+')),'| 10th pct of leftover, all places')
    for k in ['FF','SI','FC','SL','CU','CH']:
        for st in 'RL':
            i=x.index[(x.k==k)&(x.stand==st)].intersection(r.index); g=r.loc[i].groupby(yb.loc[i]).agg(['mean','size'])
            print('%-3s %s    '%(k,st),' '.join(('%+5.1f'%g['mean'].get(j) if g['size'].get(j,0)>=400 else '    .') for j in range(9)),'| %+.1f'%np.percentile(r.loc[i],10))
for nm,x in (('2024-25',s[s.yr<2026]),('2026',s[s.yr==2026])):
    print('\n=====',nm,len(x))
    f0,r0=run(x,[],'base'); 
    if nm=='2024-25': table(r0,x,'Leftover direction (degrees, + pull) with place steps, inside, height, bat speed, hitter held')
    print('One slope for all kinds: degrees a mph of gap, for each foot deeper than 30 in; then the same INSIDE each kind (its own fit)')
    for e in ('gap','spd','rise'):
        f,r=run(x,[e,e+'D'],e); print('  %-5s main %+.3f (%.3f)  x deep %+.3f (%.3f) | sd of leftover %.3f (none: %.3f)'%(e,*f[e],*f[e+'D'],r.std(),r0.std()), '| inside:',' '.join('%s %+.3f(%.3f)'%(k,*run(x[x.k==k],[e,e+'D'],e)[0][e+'D']) for k in ['FF','SI','FC','SL','CU','CH']))
    f,r=run(x,['gap','gapD','rise','riseD'],'both'); print('  gap and rise together: gap x deep %+.3f (%.3f), rise x deep %+.3f (%.3f)'%(*f['gapD'],*f['riseD']))
    table(r,x,'Leftover with gap and rise, each with its slope by depth (4 numbers, no kinds)')
