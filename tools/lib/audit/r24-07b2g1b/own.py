# 7b2g1c point 2: a hitter's own place in front: what goes with it, and what it does to his balls. Hitters by side and year; every spread corrected by split halves.   python3 -W ignore own.py [2026]
from hand import *
Y=(2026,) if '2026' in sys.argv else (2024,2025); A=load((2024,2025,2026),False) if 0 else load(Y,False)
R0=pd.read_pickle('/root/w/rel.pkl').merge(pd.read_pickle('/root/w/sw.pkl')[['game_pk','at_bat_number','pitch_number','batter','yr']],on=['game_pk','at_bat_number','pitch_number']); z=R0.groupby(['batter','yr'])[['sz_top','sz_bot']].median().unstack(); q=R0[R0.yr==2026].groupby('batter').sz_top.agg(lambda x:x.quantile(.9)-x.quantile(.1)); print('zone top in 2026, spread inside a hitter (median)',round(q.median(),4),'; bottom over top',z.sz_bot[2026].div(z.sz_top[2026]).describe()[['mean','std']].round(3).to_dict(),'; 2026 with 2025 r',round(z.sz_top[[2025,2026]].corr().iloc[0,1],2))
ht=(z.sz_top[2026]*12/.535).rename('height')
A['id']=A.batter.astype('i8')*100+(A.yr-2000)*2+A.R; r=np.random.default_rng(4); A['h']=r.integers(0,2,len(A)); A['oy']=A.front  # by hitter-side-year
C=A[A.c>0].reset_index(drop=True); M=ctl(C,['rise','break_','side']); M=np.column_stack([M,(C.k==5)*1.,C.same*1.])
def res(D,M,c): return fit(D[c].values.astype(float),[M[:,j] for j in range(M.shape[1])])[1]
for c in ('front','ad','aa','swing_length','swing_path_tilt','bat_speed','off'): C['e'+c]=res(C,M,c) if C[c].notna().all() else C[c]-C[c].mean()
C['fairp']=np.where((C.c==2),C.p,np.nan); C['la']=np.where(C.c==2,C.launch_angle,np.nan); C['ev']=np.where(C.c==2,C.launch_speed,np.nan); C['foul']=100.*(C.c==1); C['pull']=np.where((C.c==2)&C.p.notna(),100.*(C.p>15),np.nan); C['hard']=np.where(C.c==2,100.*(C.launch_speed>=95),np.nan); C['lowpull']=np.where((C.c==2)&(C.launch_angle<10)&C.p.notna(),100.*(C.p>15),np.nan); C['oppair']=np.where((C.c==2)&(C.launch_angle>25)&C.p.notna(),100.*(C.p<-15),np.nan)
A['miss']=100.*(A.c==0); MA=ctl(A,['rise','break_','side']); A['emiss']=res(A,MA,'miss'); 
n=C.groupby('id').size(); ids=n[n>=150].index
def tab(D,c): t=D[D.id.isin(ids)].groupby(['id','h'])[c].mean().unstack(); return t.loc[ids]
E=['efront','ead','eaa','eswing_length','eswing_path_tilt','ebat_speed','la','ev','hard','fairp','pull','lowpull','oppair','foul']; H={c:tab(C,c) for c in E}; H['emiss']=tab(A,'emiss')
st=pd.concat([pd.read_csv('/root/w/st/stance%d.csv'%y,encoding='utf-8-sig').assign(yr=y) for y in Y]); st['id']=st.id.astype('i8')*100+(st.yr-2000)*2+(st.side=='R'); st=st.drop_duplicates('id').set_index('id').reindex(ids); st['height']=ht.reindex(ids//100).values; st['height']=st.height.fillna(st.height.mean())
cv=lambda a,b:(np.cov(a[0].values,b[1].values)[0,1]+np.cov(a[1].values,b[0].values)[0,1])/2
F=H['efront']; vf=cv(F,F); print('##',Y,'hitters',len(ids),'own place, true spread %.2f in'%np.sqrt(vf)); m=F.mean(axis=1)
S={'how far off the plate (body)':st.avg_batter_x_position,'how far back':st.avg_batter_y_position,'feet apart':st.avg_foot_sep,'open stance':st.avg_stance_angle,'height (zone top)':st.height}
print('one at a time: share of the own place it takes; inches of place for one sd'); X={}
for l,x in S.items(): u=x-x.mean(); u=u.fillna(0); b=np.cov(u,m)[0,1]/u.var(); print('  %-30s sd %5.2f  %.3f  %+.2f'%(l,u.std(),b*b*u.var()/vf,b*u.std())); X[l]=u/u.std()
for l,c in (('swing length, ft','eswing_length'),('swing tilt','eswing_path_tilt'),('bat speed','ebat_speed')):
    v=cv(H[c],H[c]); k=cv(H[c],F); print('  %-30s sd %5.2f  %.3f  %+.2f'%(l,np.sqrt(v),k*k/v/vf,k/np.sqrt(v))); u=H[c].mean(axis=1); X[l]=(u-u.mean())/u.std()
def share(ks): b,e=fit(m.values,[X[k].values for k in ks]); nn=len(m); return 1-(e.var()*nn/(nn-len(ks)-1)-(m.var()-vf))/vf,b[1:]
ks=list(S); a,b=share(ks); print('  the body whole (five): %.3f'%a,dict(zip(ks,b.round(2)))); a,b=share(['swing tilt','bat speed']); print('  tilt and bat speed %.3f'%a,b.round(2)); a,b=share(ks+['swing tilt','bat speed']); print('  body, tilt and bat speed: %.3f'%a,b.round(2)); a,b=share(list(X)); print('  all, swing length too: %.3f'%a,b.round(2))
print('steps of the own place, 10 to 90 (tenths of hitters): place, then what goes with it')
print('what his balls do for an inch more of own place (halves crossed, so no shared luck): alone | bat speed and tilt held | and direction held; error by hitters drawn again')
bs,tl,ad=H['ebat_speed'],H['eswing_path_tilt'],H['ead']; rg=np.random.default_rng(1)
def iv(y,xs,ix):  # half 0's reading of x stands for half 1's
    o=[]
    for a,b in ((0,1),(1,0)):
        Z=np.column_stack([x[a].values[ix]-x[a].values[ix].mean() for x in xs]); W=np.column_stack([x[b].values[ix]-x[b].values[ix].mean() for x in xs]); yy=y[b].values[ix]; o.append(np.linalg.solve(Z.T@W,Z.T@(yy-yy.mean()))[0])
    return np.mean(o)
for l,c in (('direction of the bat','ead'),('climb of the bat','eaa'),('launch, fair','la'),('exit speed, fair','ev'),('95 mph up of 100 fair','hard'),('landing direction, fair','fairp'),('pulled past 15 of 100 fair','pull'),('low balls pulled past 15','lowpull'),('flies past 15 the other way','oppair'),('fouls of 100 touched','foul'),('misses of 100','emiss'),('swing length, ft','eswing_length')):
    y=H[c]; ok=np.flatnonzero(y.notna().all(axis=1).values); f=lambda ix:[iv(y,[F],ix),iv(y,[F,bs,tl],ix),iv(y,[F,bs,tl,ad],ix) if c!='ead' else np.nan]; v=f(ok); B=np.array([f(rg.choice(ok,len(ok))) for _ in range(200)]); print('  %-30s %s (%s) | hitters\' true spread %.2f'%(l,T(v,'%+6.2f'),T(B.std(0),'%.2f'),np.sqrt(max(0,cv(y.iloc[ok],y.iloc[ok])))))
G=cv(ad,ad); print('direction: own spread %.2f, with place %.2f'%(np.sqrt(G),cv(ad,F)/np.sqrt(G*vf)))
o=np.argsort(m.values); print('fifths of own place, middle of each hitters\' fifth: '+' | '.join('%s %s'%(l,T([np.nanmean(H[c].mean(axis=1).values[i]) for i in np.array_split(o,5)],f)) for l,c,f in (('place','efront','%+5.1f'),('direction','ead','%+5.1f'),('climb','eaa','%+5.1f'),('launch','la','%5.1f'),('exit','ev','%5.1f'),('landing','fairp','%+5.1f'),('fouls','foul','%5.1f'),('misses','emiss','%+5.1f'),('bat speed','ebat_speed','%+5.1f'),('tilt','eswing_path_tilt','%+5.1f'))))
