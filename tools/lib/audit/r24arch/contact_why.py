import pandas as pd,numpy as np,glob
num='game_pk batter plate_x plate_z sz_top sz_bot release_speed launch_speed launch_angle hc_x hc_y estimated_woba_using_speedangle woba_value woba_denom bat_speed swing_length attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches swing whiff inplay contact bunt strikes'.split(); st=['stand','events']; R=[]; B=[]
for y in (2024,2025,2026):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=num+st,low_memory=False) for f in glob.glob(f'/root/b3-audit/cache/pitches-{y}-*.tsv.gz')],ignore_index=True)
    for c in num: d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d=d[d.bunt!=1].reset_index(drop=True); ev=d.events.fillna('').astype(str); pa=d.woba_denom.eq(1)&ev.ne(''); w=d.woba_value.fillna(0).where(pa,0.); ip=d.inplay==1
    xw=np.where(pa,np.where(ip&d.estimated_woba_using_speedangle.notna(),d.estimated_woba_using_speedangle,w),0.); sw=d.swing==1; h=(d.plate_z-d.sz_bot)/(d.sz_top-d.sz_bot); zn=(d.plate_x.abs()<=.83)&h.between(-.07,1.07); ht=(d.plate_x.abs()<=.56)&h.between(.17,.83)
    bs=d.bat_speed.where(sw&(d.bat_speed>=50)); q=(d.launch_speed/(1.23*bs+.2116*d.release_speed)>=.8).astype(float).where((d.contact==1)&bs.notna()&d.launch_speed.notna())
    la=d.launch_angle.where(ip); e=d.launch_speed.where(ip); sp=np.degrees(np.arctan2(d.hc_x-125.42,198.27-d.hc_y))*np.where(d.stand=='R',-1,1); sp=sp.where(ip); air=la.between(20,40); s=lambda v:v.where(sw)
    t=pd.DataFrame(dict(id=d.batter,pa=pa*1.,w=w,xw=xw,HR=ev.eq('home_run')*1.,K=ev.str.startswith('strikeout')*1.,bip=ip*1.,sw=sw*1.,wh=(d.whiff==1)*1.,q=q,qi=q.where(ip),bat=bs,lm=la,fly=air.astype(float).where(la.notna()),ch=(sw&~zn)*1.,oz=(~zn)*1.,zs=(sw&zn)*1.,zz=zn*1.,evair=e.where(air),sqair=q.where(air),batair=bs.where(air),pullair=(sp>15).astype(float).where(air&sp.notna()),pull=(sp>15).astype(float).where(sp.notna()),aa=s(d.attack_angle),ad=s(d.attack_direction)*np.where(d.stand=='R',-1,1),tilt=s(d.swing_path_tilt),sl=s(d.swing_length),front=s(d.intercept_ball_minus_batter_pos_y_inches),heart=(ht*1.).where(sw),early=((d.strikes<2)*1.).where(ip),bip2=bs.where(d.strikes==2),bip0=bs.where(d.strikes<2),airhr=(ev.eq('home_run')*1.).where(air),grd=(la<10).astype(float).where(la.notna())))
    g=t.groupby('id'); S=g[['pa','w','xw','HR','K','bip','sw','wh','ch','oz','zs','zz']].sum(); M=g[['q','qi','bat','lm','fly','evair','sqair','batair','pullair','pull','aa','ad','tilt','sl','front','heart','early','bip2','bip0','airhr','grd']].mean(); M['batsd']=g.bat.std(); M['bat95']=g.bat.quantile(.95); M['evsd']=0
    z=S.join(M); z['y']=y; R.append(z.reset_index())
a=pd.concat(R,ignore_index=True); a['misses']=100*a.wh/a.sw; a['chase']=100*a.ch/a.oz; a['zsw']=100*a.zs/a.zz; a['ease']=a.bip0-a.bip2
a['hrg']=37.6*a.HR/a.pa; a['run']=37.6*a.w/a.pa/1.24; a['xrun']=37.6*a.xw/a.pa/1.24; a['Kp']=100*a.K/a.pa; a.to_pickle('w.pkl')
def fit(T,y,X,w=None):
    D=pd.get_dummies(T.y,drop_first=True).astype(float).values; M=np.column_stack([np.ones(len(T))]+[T[c].values.astype(float) for c in X]+[D]); W=T.pa.values; A=np.linalg.inv(M.T@(M*W[:,None])); b=A@(M.T@(W*T[y].values)); r=T[y].values-M@b; S=np.zeros((M.shape[1],)*2)
    for i in np.unique(T.id): k=T.id.values==i; u=M[k].T@(W[k]*r[k]); S+=np.outer(u,u)
    return b[1],np.sqrt((A@S@A)[1,1])
base=['misses','qi','bat','chase','zsw','lm','fly']; F=a[a.pa>=350].dropna().copy(); print('n',len(F))
for y in ('hrg','run','xrun'):
    print(y,'base %.4f (%.4f)'%fit(F,y,base))
    for n,x in (('pulled flies',['pullair']),('all pull',['pull']),('exit speed of flies',['evair']),('squared-up flies',['sqair']),('bat speed on flies',['batair']),('top bat speed',['bat95','batsd']),('attack angle',['aa']),('attack direction',['ad']),('tilt',['tilt']),('swing length',['sl']),('meets it out front',['front']),('swings at heart',['heart']),('balls hit before two strikes',['early']),('eases up at two strikes',['ease']),('pulled flies + exit speed',['pullair','evair']),('angle+direction+front',['aa','ad','front'])): print('   + %-32s %.4f (%.4f)'%(n,*fit(F,y,base+x)))
print('by floor of PA, homers:')
for lo in (50,100,200,350,500):
    T=a[a.pa>=lo].dropna(); print(lo,len(T),'homers %.4f (%.4f)'%fit(T,'hrg',base),'runs %.4f (%.4f)'%fit(T,'run',base),'xruns %.4f (%.4f)'%fit(T,'xrun',base))
b=a.copy(); b['y']+=1; 
for lo in (150,350):
    W=a[a.pa>=lo].merge(b[b.pa>=lo],on=['id','y'],suffixes=('','0')).dropna(); D=pd.DataFrame({c:W[c]-W[c+'0'] for c in set(base+['hrg','run','xrun','pullair','evair','aa','ad','front'])}); D['id']=W.id; D['y']=W.y; D['pa']=2/(1/W.pa+1/W.pa0); print('same hitter',lo,len(D),'homers %.4f (%.4f)'%fit(D,'hrg',base),'xruns %.4f (%.4f)'%fit(D,'xrun',base))
print('what goes with a point of misses, base held:'); X=F.copy()
for c in ('pullair','evair','sqair','batair','aa','ad','tilt','sl','front','heart','early','ease','airhr','bat95'):
    b1,s1=fit(X,c,base); print('  %-8s %+.4f (%.4f)  t %.1f   per SD of the trait %.3f'%(c,b1,s1,b1/s1,b1/X[c].std()))
