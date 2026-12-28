# 7b2g1e: is it the pitch's sideways move against THIS pitcher's fastball (inches toward him past it) that sets what a foot inside is worth? Tested with every control free inside each pair (the test that threw out the crossing angle).   python3 -W ignore sweep.py [2026]
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('cross.py').read().split("print('##'")[0]; exec(src)
tow,rs,hin=V('tow'),V('rs'),V('hin')
f=L0[L0.k.isin([0,1])&L0.yr.isin(Y)]; W=f.groupby(['yr','pitcher','R']).agg(ft=('tow','mean'),fr=('rise','mean'),n=('tow','size')); W=W[W.n>=15]; key=pd.MultiIndex.from_arrays([d.yr,d.pitcher,d.R]); ft=W.ft.reindex(key).values; fr=W.fr.reindex(key).values; ok=~np.isnan(ft); dt=np.where(ok,tow-ft,0)/10; dr=np.where(ok,V('rise')-fr,0)/10; gp=np.clip(V('gap'),-3,20)/10; print('##',Y,'known %.2f'%ok.mean(),'| sideways past his fastball, in, by pair, slow:',T([10*dt[(pair==p)&(sl>.5)&ok].mean() for p in range(4)],'%+.1f'))
def pairfit(m,l,Hs,names):
    m=m&ok; q=d[m]; gg=pd.factorize(q.id)[0]; nn=np.bincount(gg); dd=lambda M:M-np.column_stack([np.bincount(gg,M[:,j])/nn for j in range(M.shape[1])])[gg]; z=V('z'); B=np.column_stack([S(V('gap')[m],10),V('v')[m],two(z)[m],two(z**2)[m],two(V('rise'))[m],two(tow)[m],two(rs)[m],dt[m],dr[m],cnt[m],KDm[m],two(ins**2)[m],ins[m]]+[(h*ins)[m] for h in Hs]); A=dd(B); y=dd(V('front')[m][:,None])[:,0]; b=np.linalg.lstsq(A,y,rcond=None)[0]; e=y-A@b; s=np.sqrt(np.diag(np.linalg.pinv(A.T@A))*e.var()); k=len(Hs); print('   %-5s a foot inside %.2f | %s'%(l,b[-k-1],' '.join('%s %+.2f (%.2f)'%(nm,b[i-k],s[i-k]) for i,nm in enumerate(names))),flush=True); return b[-k-1:],e.std()
for nm,H in (('gap /10 mph',[gp]),('sideways past his fastball /10 in',[dt]),('both',[dt,gp]),('both, and break itself /10',[dt,gp,tow/10]),('all: + drop past his fastball /10, crossing angle, release side',[dt,gp,tow/10,dr,hin,rs])):
    print(nm); [pairfit(pair==p,l,H,['sideways','gap','break','drop','angle','side'][:len(H)] if nm!='gap /10 mph' else ['gap']) for p,l in enumerate(['RvR','RvL','LvL','LvR'])]; pairfit(pair>=0,'all',H,['sideways','gap','break','drop','angle','side'][:len(H)] if nm!='gap /10 mph' else ['gap'])
print('does it take own hand x inside away between the pairs?'); base2=np.column_stack([base,dt,dr]); base_=base; base=base2
t('nothing',None); t('sideways past his fastball x inside',(dt*ins)[:,None]); t('sideways x inside, near and slow',two(dt*ins)); t('sideways x inside, steps by sideways',np.column_stack([S(dt,8)*ins[:,None]]))
print('steps: a foot inside by how far it moves past his fastball toward him, in, by pair (slope of place on side, cells of 1,500)')
for p,l in enumerate(['RvR','RvL','LvL','LvR']):
    o=[]
    for a,z_ in zip([-30,-18,-12,-7,-3,3,7,12,18],[-18,-12,-7,-3,3,7,12,18,30]):
        m=(pair==p)&ok&(10*dt>=a)&(10*dt<z_); 
        if m.sum()<1500: o.append('   . '); continue
        q=d[m]; gg=pd.factorize(q.id)[0]; nn=np.bincount(gg); dd=lambda M:M-np.column_stack([np.bincount(gg,M[:,j])/nn for j in range(M.shape[1])])[gg]; A=dd(np.column_stack([ins[m],V('z')[m],V('z')[m]**2,V('gap')[m],V('v')[m],tow[m],rs[m],V('rise')[m]])); o.append('%5.2f'%np.linalg.lstsq(A,dd(V('front')[m][:,None])[:,0],rcond=None)[0][0])
    print('   %s from -30 -18 -12 -7 -3 3 7 12 18: %s'%(l,' '.join(o)))
