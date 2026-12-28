# 547b checked: (1) our pitchers' speed against MLB's, all thrown and swung at, with percentiles; (2) slow pitches: place in front by the release point sideways, inside one hitter and one hand. Run with python3 -I.
import glob,pandas as pd,numpy as np,sys
c=['game_date','pitch_type','release_speed','pitcher','batter','stand','p_throws','description','intercept_ball_minus_batter_pos_y_inches','release_pos_x','pfx_x','pfx_z','plate_x','plate_z']
def load(g): return pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob(g))])
m=load('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz'); m['yr']=pd.to_datetime(m.game_date).dt.year
o=pd.concat([load(sys.argv[1]+'/ec/d7t-%d/pitches-*.tsv.gz'%s).assign(yr=s) for s in (104,105)])
K={'FF':'FF','SI':'SI','FC':'FC','SL':'SL','ST':'ST','CU':'CU','KC':'CU','CH':'CH','FS':'FS'}
sw=lambda d: d.description.astype(str).str.contains('swinging|foul|hit_into_play')
print('Speed, mph: mean | 10 25 50 75 90 | share of pitches; MLB 2024-26 then ours (two seasons)')
for d,n in ((m,'MLB'),(o,'ours')):
    d['k']=d.pitch_type.map(K); d['release_speed']=pd.to_numeric(d.release_speed,errors='coerce')
for k in ['FF','SI','FC','SL','ST','CU','CH','FS']:
    for d,n in ((m,'MLB '),(o,'ours')):
        x=d[(d.k==k)&d.release_speed.notna()]
        if len(x)<500: print(k,n,'few'); continue
        print(k,n,'%.2f |'%x.release_speed.mean(),' '.join('%.1f'%v for v in np.percentile(x.release_speed,[10,25,50,75,90])),'| %.1f%% | swung at %.2f'%(100*len(x)/d.k.notna().sum(), x[sw(x)].release_speed.mean()))
print('MLB four-seam by year:',m[m.k=='FF'].groupby('yr').release_speed.mean().round(2).to_dict())
# (2)
for c_ in ('intercept_ball_minus_batter_pos_y_inches','release_pos_x','pfx_x','pfx_z','plate_x','plate_z'): m[c_]=pd.to_numeric(m[c_],errors='coerce').astype(float)
m=m.rename(columns={'intercept_ball_minus_batter_pos_y_inches':'y'})
fb=m[m.pitch_type.isin(['FF','SI'])].groupby(['pitcher','yr']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb')
m=m.join(fb,on=['pitcher','yr']); m['slow']=m.fb-m.release_speed
s=m[m.y.notna()&m.fb.notna()&m.release_pos_x.notna()&m.pfx_x.notna()&m.description.astype(str).str.contains('foul|hit_into_play')].copy()
sg=np.where(s.stand=='R',-1.,1.)  # Savant x: + toward first base side (catcher's right); a right-handed hitter stands at -x
s['side']=s.release_pos_x*sg      # feet to the hitter's own side
s['brk']=s.pfx_x*12*sg; s['rise']=s.pfx_z*12; s['ins']=s.plate_x*sg; s['own']=(s.stand==s.p_throws)*1.
def fit(x,cols):
    x=x.copy(); gb=pd.cut(x.slow,[-9,1.5,4,6.5,9,11.5,14,17,40],labels=False)
    X=pd.DataFrame({c:x[c] for c in cols}); 
    for i in range(1,8): X['g%d'%i]=(gb==i)*1.
    X['y']=x.y; X['b']=x.batter.values
    X=X.dropna(); n=X.groupby('b').y.transform('size'); X=X[n>=30]
    Z=X.drop(columns='b'); Z=Z-Z.groupby(X.b).transform('mean')
    Z=Z.loc[:,(Z.std()>1e-9)]; A=Z.drop(columns='y').values; b,_,_,_=np.linalg.lstsq(A,Z.y.values,rcond=None); r=Z.y.values-A@b
    se=np.sqrt(np.diag(np.linalg.inv(A.T@A))*r.var()); return dict(zip(Z.drop(columns='y').columns,zip(b,se))),len(Z)
for nm,x in (('2024-25',s[s.yr<2026]),('2026',s[s.yr==2026])):
    print('\n%s: slow pitches (6.5 mph and more under his fastball), touched; inside one hitter'%nm)
    sl=x[x.slow>=6.5]
    for cols in (['own'],['own','rise','brk','ins','plate_z'],['own','rise','brk','ins','plate_z','side']):
        f,n=fit(sl,cols); print('  held',cols[1:],'| own hand less other: %+.2f in (%.2f)'%f['own'],('| a foot to his side: %+.2f (%.2f)'%f['side'] if 'side' in f else ''),'n',n)
    print('  a foot to his side, inside one hand and one hitter:',' '.join('%s v %s %+.2f (%.2f)'%(st,pt,*fit(sl[(sl.stand==st)&(sl.p_throws==pt)],['rise','brk','ins','plate_z','side'])[0]['side']) for st in 'RL' for pt in 'RL'))
    q=sl.copy(); q['res']=q.y-q.groupby('batter').y.transform('mean')
    g=q.groupby(pd.cut(q.side,[-9,-2.75,-2,-1.25,0,1.25,2,2.75,9]),observed=False).res.agg(['median','size'])
    print('  place less his own middle, by feet to his side:',' '.join('%+.1f(%d)'%(a,b) for a,b in zip(g['median'],g['size'])))
