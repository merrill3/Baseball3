# The outside answer on curves met late (gemini/curves-late.md), tested on Statcast swings 2024-26 (the files stay outside the repository).
# A the plane plate_x/plate_z are read at, by year; B whiffs put back (survivors); C two strikes; D the swing's shape at the same depth; E does the ball follow the bat.
import glob,pandas as pd,numpy as np
c=['game_date','pitch_type','release_speed','release_extension','release_pos_x','release_pos_z','pitcher','batter','stand','p_throws','strikes','balls','description','vx0','vy0','vz0','ax','ay','az','hc_x','hc_y','launch_speed','launch_angle',
   'intercept_ball_minus_batter_pos_y_inches','intercept_ball_minus_batter_pos_x_inches','attack_direction','attack_angle','swing_path_tilt','swing_length','bat_speed','plate_x','plate_z']
m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'))]).reset_index(drop=True); m['yr']=pd.to_datetime(m.game_date).dt.year
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y','intercept_ball_minus_batter_pos_x_inches':'ix','attack_direction':'dir'})
for c_ in c:
    if c_ in m and c_ not in ('game_date','pitch_type','stand','p_throws','description'): m[c_]=pd.to_numeric(m[c_],errors='coerce').astype(float)
for c_ in ('y','ix','dir'): m[c_]=pd.to_numeric(m[c_],errors='coerce').astype(float)
m['dir']=-m.dir   # the file's sign is + the other way (E: the ball's spray falls as it rises); here + is pull, as in the question
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'SL','SV':'SL','CU':'CU','KC':'CU','CH':'CH','FS':'CH'}; m['k']=m.pitch_type.map(K)

print('A. Which plane are plate_x and plate_z read at? The path (from y = 50 ft) carried to the front of the plate (17 in) and to its middle (8.5 in), less the file\'s plate_z, inches: 50th percentile (10th, 90th), curves and four-seamers')
def at(x,yt):
    t=(-x.vy0-np.sqrt(x.vy0**2-2*x.ay*(50-yt)))/x.ay   # seconds from y=50 to yt
    yr=60.5-x.release_extension; tr=(-x.vy0+np.sqrt(np.maximum(x.vy0**2-2*x.ay*(50-yr),0)))/x.ay*0  # not used
    # position at y=50 isn't in the file: start from release (y = 60.5 - extension), going back along the same path
    t0=(-x.vy0-np.sqrt(x.vy0**2+2*x.ay*(yr-50)))/x.ay   # negative: seconds from y=50 back to release
    z50=x.release_pos_z-(x.vz0*t0+.5*x.az*t0**2); return z50+x.vz0*t+.5*x.az*t**2
for yr in (2024,2025,2026):
    for k in ('FF','CU'):
        x=m[(m.yr==yr)&(m.k==k)&m.vy0.notna()&m.release_extension.notna()&m.plate_z.notna()].sample(40000,random_state=1)
        o=[]
        for yt in (17/12.,8.5/12.,0.):
            d=(at(x,yt)-x.plate_z)*12; o.append('%+.2f (%+.2f, %+.2f)'%(d.median(),d.quantile(.1),d.quantile(.9)))
        print('  %d %s: front %s | middle %s | back point %s'%(yr,k,*o))

fb=m[m.pitch_type.isin(['FF','SI'])].groupby(['pitcher','yr']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb'); m=m.join(fb,on=['pitcher','yr'])
d_=m.description.astype(str); m['touch']=d_.str.contains('foul|hit_into_play'); m['whiff']=d_.str.contains('swinging_strike')
s=m[m.y.notna()&m.dir.notna()&m.k.notna()&(m.bat_speed>=60)&(m.touch|m.whiff)&(m.yr<2026)].copy()
s['ins']=np.where(s.stand=='R',-s.plate_x,s.plate_x)
yb=pd.cut(s.y,[-99,6,12,18,24,30,36,42,48,99],labels=False)
def run(x,target='dir',more=()):
    X=pd.DataFrame({'ins':x.ins,'z':x.plate_z-2.4,'bs':x.bat_speed-70},index=x.index); b_=yb.loc[x.index]
    for i in range(1,9): X['y%d'%i]=(b_==i)*1.
    for e in more: X[e]=x[e]
    X['t']=x[target]; X['b']=x.batter.astype(str)+x.stand; X=X.dropna(); n=X.groupby('b').t.transform('size'); X=X[n>=40]
    Z=X.drop(columns='b'); Z=Z-Z.groupby(X.b).transform('mean'); Z=Z.loc[:,Z.std()>1e-9]
    A=Z.drop(columns='t').values; co,_,_,_=np.linalg.lstsq(A,Z.t.values,rcond=None); return pd.Series(Z.t.values-A@co,index=X.index),dict(zip(Z.drop(columns='t').columns,co))
def table(r,x,title,least=300,kinds=('FF','FC','SL','CU','CH')):
    print(title); print('%-9s'%'from',' '.join('%5s'%v for v in ('<6',6,12,18,24,30,36,42,'48+')),'|     n')
    for k in kinds:
        for st in 'RL':
            i=x.index[(x.k==k)&(x.stand==st)].intersection(r.index); g=r.loc[i].groupby(yb.loc[i]).agg(['mean','size'])
            print('%-3s %s    '%(k,st),' '.join(('%+5.1f'%g['mean'].get(j) if g['size'].get(j,0)>=least else '    .') for j in range(9)),'| %6d'%len(i))
print('\nB. Survivors. swings touched %d, missed %d (2024-25, bat speed 60 up). Share missed by place (from <6 .. 48+): '%(s.touch.sum(),s.whiff.sum()))
for k in ('FF','CU','SL','CH'): print('   %s'%k,' '.join('%4.0f'%(100*v) for v in s[s.k==k].groupby(yb[s.k==k]).whiff.mean()))
rt,_=run(s[s.touch]); table(rt,s,'  Leftover direction, touched only (the question\'s table, remade; degrees, + pull)')
ra,_=run(s); table(ra.loc[ra.index.intersection(s.index[s.touch])],s,'  Fitted on all swings: the touched ones'); table(ra.loc[ra.index.intersection(s.index[s.whiff])],s,'  Fitted on all swings: the missed ones',150)
print('\nC. Two strikes (touched only, the fit of B): leftover with fewer than two strikes, then with two')
table(rt.loc[rt.index.intersection(s.index[s.strikes<2])],s,'  fewer than two',200,('FF','SL','CU')); table(rt.loc[rt.index.intersection(s.index[s.strikes==2])],s,'  two strikes',200,('FF','SL','CU'))
print('\nD. The swing\'s shape at the same depth (touched, place 6 to 24 in): each kind less four-seamers inside one hitter (hitters with 12 of each), mean over hitters; then at 30 to 42 in')
for lo,hi in ((6,24),(30,42)):
    x=s[s.touch&(s.y>=lo)&(s.y<hi)]; print('  place %d to %d'%(lo,hi))
    for k in ('CU','SL','FC','CH','SI'):
        a=x[x.k==k].groupby(['batter','stand']); f=x[x.k=='FF'].groupby(['batter','stand']); ok=(a.size()>=12)&(f.size()>=12); ok=ok[ok].index
        o=[]
        for v,nm in (('dir','direction'),('swing_length','length ft'),('swing_path_tilt','tilt'),('attack_angle','attack angle'),('bat_speed','bat mph'),('ix','side in'),('y','place in'),('plate_z','height ft'),('strikes','strikes')):
            dd=(a[v].mean()-f[v].mean()).reindex(ok).dropna(); o.append('%s %+.2f'%(nm,dd.mean()))
        print('   %s (%d hitters): '%(k,len(ok))+'  '.join(o))
print('\nE. Does the ball follow the bat? Fair balls at 90 mph and more: spray (degrees, + pull) on direction, place steps, inside, height, bat speed, launch angle, hitter held; the leftover by kind and place')
h=s[s.touch&s.hc_x.notna()&(s.launch_speed>=90)&d_.loc[s.index].str.contains('hit_into_play')].copy()
sp=np.degrees(np.arctan2(h.hc_x-125.42,198.27-h.hc_y)); h['spray']=np.where(h.stand=='R',-sp,sp); h['la']=h.launch_angle
re,co=run(h,'spray',('dir','la')); print('  n %d; degrees of spray for a degree of direction %.3f'%(len(re),co['dir'])); table(re,h,'  Leftover spray with direction held (a kind whose bat really points the other way shows nothing here)',120,('FF','FC','SL','CU','CH'))
re2,_=run(h,'spray',('la',)); table(re2,h,'  Leftover spray, direction NOT held (does the ball itself go the other way on deep curves?)',120,('FF','FC','SL','CU','CH'))

print('\nF. The ball\'s side where it is met, not at the plate\'s front (ix: the meeting point\'s side from the hitter\'s body), and the swing\'s tilt, held as well (touched only)')
s['ixs']=s.ix.abs()
r1,c1=run(s[s.touch],'dir',('ixs',)); print('  degrees for an inch farther from the body: %+.3f'%c1['ixs']); table(r1,s,'  with the side where met held',300,('FF','FC','SL','CU','CH'))
r2,c2=run(s[s.touch],'dir',('ixs','swing_path_tilt','swing_length')); print('  and tilt %+.3f a degree, length %+.3f a foot'%(c2['swing_path_tilt'],c2['swing_length'])); table(r2,s,'  with side, tilt and length held',300,('FF','FC','SL','CU','CH'))
print('\nG. By the count (touched, the fit of B; mean leftover at places 12 to 42 in; + pull): hitter ahead (2-0 3-0 3-1 2-1 1-0), even (0-0 1-1), behind with fewer than two strikes (0-1), two strikes; n')
cnt=np.where(s.strikes==2,'two strikes',np.where(s.balls>s.strikes,'ahead',np.where(s.balls==s.strikes,'even','0-1')))
for k in ('FF','SL','CU','CH'):
    o=[]
    for g in ('ahead','even','0-1','two strikes'):
        i=s.index[(s.k==k)&(cnt==g)&(s.y>=12)&(s.y<42)].intersection(rt.index); o.append('%s %+.2f (%d)'%(g,rt.loc[i].mean(),len(i)))
    print('  %s: '%k+' | '.join(o))
print('  By how often that pitcher throws the kind (thirds of his share that year), curves and sliders, fewer than two strikes:')
sh=m[m.k.notna()].groupby(['pitcher','yr']).k.value_counts(normalize=True).rename('share').reset_index(); s=s.merge(sh,on=['pitcher','yr','k'],how='left').set_index(s.index)
for k in ('CU','SL','CH'):
    x=s[(s.k==k)&(s.strikes<2)&(s.y>=12)&(s.y<42)]; x=x.loc[x.index.intersection(rt.index)]; q=pd.qcut(x.share,3,labels=['seldom','mid','often'])
    print('   %s: '%k+' | '.join('%s (share %.2f) %+.2f'%(g,x.share[q==g].median(),rt.loc[x.index[q==g]].mean()) for g in ('seldom','mid','often')))
