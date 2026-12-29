# 7b2u5 part 2: MLB's race in seconds (Savant, 2024 to 2026). No names.   python3 -I -W ignore part2.py > out/part2.txt
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u3']
from lib661 import *; rng=np.random.default_rng(6632); X='/root/w/x/'
def boot(d,f,n=200):
    d=d.reset_index(drop=True); ix=list(d.groupby('id').indices.values()); return np.nanstd([f(d.iloc[np.concatenate([ix[i] for i in rng.integers(0,len(ix),len(ix))])].reset_index(drop=True)) for _ in range(n)],axis=0)
def nxt(d,c): j=d[['id','y',c]]; j=j.merge(j.assign(y=j.y-1),on=['id','y'],suffixes=('','x')); f=lambda q:np.corrcoef(q[c],q[c+'x'])[0,1]; return f(j),boot(j,f),len(j)
def fit(d,cols,hold=True):  # men caught, logistic, a catcher-season's own habit; each column a unit from its mean. In log odds
    V=np.column_stack([np.ones(len(d))]+[d[c]-np.average(d[c],weights=d.t) for c in cols]); c,s,_,se=bn(d.n_cs,d.t,V,.2,hold); return c,s,se
def spreadrow(l,q,c): r,re,n=nxt(q,c); print('   %-34s [%d] 10 50 90: %s | sd %.3f as read, %.3f of it lasting | next year r %.2f (%.2f) [%d]'%(l,len(q),pc(q[c],'%.3f'),q[c].std(),q[c].std()*max(r,0)**.5,r,re,n))
def lasting(d,x,V=()):      # points of 100 a unit of x, read from the season beside it (two-stage least squares, tries as weights)
    o=d[d.t>=LT][['id','y',x]]; o=pd.concat([o.assign(y=o.y+k) for k in (-1,1)]).groupby(['id','y'])[x].mean().rename('z').reset_index(); u=d.merge(o,on=['id','y'])
    def g(e):
        w=e.t.values.astype(float); A=np.column_stack([np.ones(len(e))]+[e[k] for k in V]); s=w**.5; R=lambda a:a-A@np.linalg.lstsq(A*s[:,None],a*s,rcond=None)[0]; z=R(e.z.values); return (w*z*100*e.n_cs/e.t).sum()/(w*z*e[x]).sum()
    return g(u),boot(u,g),len(u),int(u.t.sum())
for b,B in (('2B','2b'),('3B','3b')):
    k=tab('cat',b,'').rename(columns=dict(sb_attempts='t')); pp=pd.concat([pd.read_csv(X+'pop-%d.csv'%y,encoding='utf-8-sig').drop(columns='entity_name').assign(y=y) for y in Y]).rename(columns=dict(entity_id='id')); k=k.merge(pp[['id','y','pop_%s_sba'%B,'pop_%s_sba_count'%B,'pop_%s_cs'%B,'pop_%s_sb'%B]],on=['id','y'],how='left')
    k=k[(k.t>0)&k.pop_time.notna()&k.runner_distance_from_second.notna()&k.seasonal_runner_speed.notna()].reset_index(drop=True); k['pop']=k.pop_time; k['dist']=k.runner_distance_from_second; k['v']=k.seasonal_runner_speed; m0=k.n_cs.sum()/k.t.sum(); pt=lambda x:100*x*m0*(1-m0); LT=10 if b=='2B' else 3
    print('\n==== TARGET %s. THE CATCHER: catcher-seasons with a pop time %d, tries %d, out of 100 %.1f; Savant\'s two pages\' pop times agree within %.3f s (sd)'%(b,len(k),k.t.sum(),100*m0,(k['pop']-k['pop_%s_sba'%B])[k.t>=LT].std()))
    q=k[k.t>=(20 if b=='2B' else 5)]; spreadrow('time to the base (pop), s',q,'pop'); e=q[q.exchange_time.notna()&q.arm_strength.notna()]; spreadrow('exchange, s',e,'exchange_time'); spreadrow('arm, mph',e,'arm_strength'); e=e.assign(fly=e['pop']-e.exchange_time); spreadrow('the throw in the air (pop less exchange)',e,'fly')
    for l,c in (('alone',['pop']),("where the runner was at the plate and the runners' speed held",['pop','dist','v'])):
        z,s,se=fit(k,c); print('   men caught, a tenth of a second slower, %s: %+.3f (%.3f) log odds = %+.1f points (%.1f); habit left %.2f'%(l,z[1]/10,se[1]/10,pt(z[1]/10),pt(se[1]/10),s)+('' if len(c)<2 else '; a foot farther from the base at the plate %+.3f (%.3f) = %+.1f points'%(z[2],se[2],pt(z[2]))))
    print('     by season: '+' '.join('%d %+.1f'%(y,pt(fit(k[k.y==y].reset_index(drop=True),['pop'])[0][1]/10)) for y in Y))
    lo=k.sort_values('pop'); i=np.minimum((lo.t.cumsum()/lo.t.sum()*5).astype(int),4); print('   fifths of his time, quick to slow: '+' | '.join('%.1f (%.1f) at %.2f s'%(100*(p:=lo.n_cs[i==j].sum()/lo.t[i==j].sum()),100*(p*(1-p)/lo.t[i==j].sum())**.5,np.average(lo['pop'][i==j],weights=lo.t[i==j])) for j in range(5)))
    g,ge,n,t=lasting(k,'pop'); print('   a LASTING tenth of a second (read from the season beside it) %+.1f points (%.1f) [%d catcher-seasons, %d tries]'%(g/10,ge/10,n,t)); g2=lasting(k,'pop',('dist','v')); print('     the runner\'s place and speed held %+.1f (%.1f)'%(g2[0]/10,g2[1]/10)); tenth=pt(fit(k,['pop'])[0][1]/10); lt=(g/10,ge/10)
    w=k[k['pop_%s_cs'%B].notna()&k['pop_%s_sb'%B].notna()&(k.n_cs>0)&(k.n_sb>0 if 'n_sb' in k else k.t>k.n_cs)]; d=w['pop_%s_cs'%B]-w['pop_%s_sb'%B]; wt=1/(1/w.n_cs+1/(w.t-w.n_cs)); m=np.average(d,weights=wt); print('   the same catcher, his throws that got the man less those that didn\'t: %+.3f s (%.3f) [%d]'%(m,((wt**2*(d-m)**2).sum()**.5)/wt.sum(),len(w)))
    k['slow']=k['pop']-np.average(k['pop'],weights=k.t); ro=k[k.t>=LT]; print('   is it the catcher that runners choose by? his time against: how far the runner was at the plate r %+.2f, their speed r %+.2f'%(wcorr(ro['pop'],ro.dist,ro.t.astype(float)),wcorr(ro['pop'],ro.v,ro.t.astype(float))))
    # the pitcher
    p=tab('pit',b); L=tab('pit',b,'All-L')[['id','y']].assign(left=1.); p=p.merge(L,on=['id','y'],how='left').fillna({'left':0}); p['t']=p.n_sb+p.n_cs; h=tab('pit',b,'Hold')[['id','y','n_init','G']].rename(columns=dict(n_init='nh',G='HG')); p=p.merge(h,on=['id','y'],how='left')
    e=p[(p.t>0)&p.TG.notna()].reset_index(drop=True); e['T2x']=e.T1+e.TG; m1=e.n_cs.sum()/e.t.sum(); P1=lambda x:100*x*m1*(1-m1); print(' THE PITCHER, tries %d:'%e.t.sum()); foot={}
    for l,c in (('gain he allows on the tries',['TG','left']),('lead and gain together (off the base at release)',['T2x','left'])):
        z,s,se=fit(e,c); foot[c[0]]=(z[1],se[1]); print('   men caught, a foot of %s: %+.3f (%.3f) log odds = %+.1f points (%.1f)'%(l,z[1],se[1],P1(z[1]),P1(se[1])))
    LT=3 if b=='2B' else 2
    for l,c in (('gain on tries','TG'),('off the base at release','T2x')): g=lasting(e,c,('left',)); print('     a LASTING foot of %s: %+.1f points (%.1f) [%d pitcher-seasons, %d tries]'%(l,*g)); foot[c+'l']=g
    j=e[e.HG.notna()&(e.nh>=162)].copy(); j['hg']=j.HG-j.groupby('left').HG.transform('mean'); z,s,se=fit(j,['hg','left']); print('     a foot of the gain he allows on HELD pitches: men caught %+.1f points (%.1f)'%(P1(z[1]),P1(se[1])))
    q=p[(p.n_init>=162)&p.HG.notna()].copy(); q['hg']=q.HG-q.groupby('left').HG.transform('mean'); V=np.column_stack([np.ones(len(q)),q.left,q.hg]); z,s,_,se=bn(q.t,q.n_init,V); r0=q.t.sum()/q.n_init.sum(); print('     tries of 100 opportunities (%.2f in all): a foot of gain on held pitches %+.2f (%.2f) log odds = %+.2f tries (%.2f); 10th to 90th pitcher inside a hand %.1f ft: x%.2f'%(100*r0,z[2],se[2],100*r0*(1-r0)*z[2],100*r0*(1-r0)*se[2],(D:=np.subtract(*np.percentile(q.hg,[90,10]))),np.exp(z[2]*D)))
    # together
    c1,_,s1=fit(k,['pop']); ct,ce=c1[1],s1[1]
    print(' TOGETHER (worked out from the slopes above):')
    for l,f in (('gain, same tries',foot['TG']),('at release, same tries',foot['T2x'])):
        a=f[0]/ct; ae=abs(a)*((f[1]/f[0])**2+(ce/ct)**2)**.5; print('   a foot (%s) stands for %.3f s (%.3f) of the catcher\'s time; the legs alone at 28 ft/s: %.3f s'%(l,a,ae,1/28))
    a=(foot['T2xl'][0])/(lt[0]*10); print('   the same from the LASTING slopes: %.3f s (%.3f)'%(a,abs(a)*((foot['T2xl'][1]/foot['T2xl'][0])**2+(lt[1]/lt[0])**2)**.5))
    from scipy.stats import norm; zq=norm.ppf(1-m0); dens=norm.pdf(zq)
    for l,s,se in (('the catcher\'s time, all tries',tenth*10/100,pt(ce)/100),('the catcher\'s lasting time',lt[0]*10/100,lt[1]*10/100),('a foot at release at 28 ft/s, same tries',P1(foot['T2x'][0])*28/100,P1(foot['T2x'][1])*28/100),('a lasting foot at release (pitchers)',foot['T2xl'][0]*28/100,foot['T2xl'][1]*28/100),('661\'s lasting foot of the runner',-.0248*28 if b=='2B' else -.0179*28,.0102*28 if b=='2B' else .0211*28)): S=dens/abs(s); print('   the race\'s whole spread, a normal one, at %.1f out of 100, from %-44s sd %.2f s (%.2f to %.2f)'%(100*m0,l+':',S,dens/(abs(s)+se),dens/max(abs(s)-se,1e-3)))
