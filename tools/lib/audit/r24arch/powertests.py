# Gemini's three tests on the price of power, plus one on its "empty corner" (state.md 527d).   python3 -I powertests.py HE.pkl EXTRA.pkl
import pandas as pd,numpy as np,sys
K=['game_pk','at_bat_number','pitch_number']; M=pd.read_pickle(sys.argv[1]).merge(pd.read_pickle(sys.argv[2])[K+['age_bat','iy','xw']],on=K,how='left')
S=M[M.swing.eq(1)&~M.description.str.contains('bunt',na=False)].copy(); S['mi']=100.*S.whiff; S['bs']=S.bat_speed.where(S.bat_speed>50); S['st']=S.strikes.clip(upper=2); S['zz']=pd.cut(S.plate_z,[-9,1,1.6,2.2,2.9,3.5,9],labels=False); S['zx']=pd.cut(S.plate_x.abs(),[-1,.4,.83,1.2,9],labels=False)
k=['pitch_type','st','zz','zx']
for a,b in (('m0','mi'),('b0','bs'),('i0','iy'),('l0','swing_length'),('a0','attack_angle')): S[a]=S[b]-S.groupby(k)[b].transform('mean')
R=M[M.pa].copy(); R['kk']=100.*R.k; R['x']=np.where(R.xw.notna(),R.xw,R.w)
A=S.groupby(['batter','y']).agg(m=('m0','mean'),b=('b0','mean'),sl=('l0','mean'),aa=('a0','mean'),n=('m0','size'),age=('age_bat','median')).join(R.groupby(['batter','y']).agg(kr=('kk','mean'),w=('w','mean'),x=('x','mean'),pa=('kk','size'))).reset_index()
for v in ('m','b','sl','aa','age','w','x','kr'): A[v]=A[v].astype(float)
def sl(x,y,w=None):
    w=np.ones(len(x)) if w is None else w; xd=x-np.average(x,weights=w); yd=y-np.average(y,weights=w); b=(w*xd*yd).sum()/(w*xd*xd).sum(); r=yd-b*xd; return b,((w*w*xd*xd*r*r).sum())**.5/(w*xd*xd).sum()
print('TEST 1 the same hitter, same type, place and strikes: misses against own average by mph against own average')
T=S[S.b0.notna()&S.iy.notna()].copy()
for a in ('b0','m0','i0','l0','a0'): T['d'+a]=T[a]-T.groupby(['batter','y'])[a].transform('mean')
E=[-99,-12,-8,-5,-3,-1,1,3,5,8,99]; T['bin']=pd.cut(T.db0,E)
def show(l,D,c='dm0'): g=D.groupby('bin',observed=True)[c].mean(); core=D[D.db0.between(-8,5)]; r=sl(core.db0,core[c]); print('  %-34s n %6d | %s | -8 to +5: %+.2f +- %.2f a mph'%(l,len(D),' '.join('%+.1f'%v for v in g),*r))
show('as measured',T); T['iq']=pd.qcut(T.di0,20,labels=False); T['ma']=T.dm0-T.groupby('iq').dm0.transform('mean'); 
# hold depth: bins of depth, average over the same depth mix
g=T.groupby(['bin','iq'],observed=True).dm0.mean().unstack(); print('  %-34s %s'%('contact depth held (20 equal bins)',' '.join('%+.1f'%v for v in g.mean(axis=1)-g.loc[g.index[5]].mean()))); print('  depth, inches, by the same bins: ',' '.join('%+.1f'%v for v in T.groupby('bin',observed=True).di0.mean()))
for q in ((0,4),(8,11),(15,19)): show('depth twentieths %d-%d'%q,T[T.iq.between(*q)])
H=T[T.pitch_type.isin(['FF','SI'])&T.plate_z.between(2.0,3.1)&(T.plate_x.abs()<.5)]; show('heart fastballs',H); show('... in 0-0, 1-0, 2-0, 3-1',H[(H.balls*10+H.strikes).isin([0,10,20,31])])
X=T[['db0','dl0','da0','di0']].astype(float).dropna(); c=X.db0.between(-8,5); X=X[c]; Y=T.loc[X.index,'dm0'].astype(float); print('  -8 to +5 together: mph %+.2f, a tenth of a foot %+.2f, attack degree %+.2f, depth inch %+.2f'%tuple((np.linalg.lstsq(np.column_stack([np.ones(len(X)),X]),Y,rcond=None)[0]*[1,1,.1,1,1])[1:]))
print('TEST 2 one hitter, year to year')
def pairs(n1,n2):
    j=A[A.n>=n1].merge(A[A.n>=n2].assign(y=lambda d:d.y-1),on=['batter','y'],suffixes=('','2'))
    for v in ('b','m','kr','w','sl','aa'): j[v]=j[v].astype(float); j[v+'2']=j[v+'2'].astype(float); j['d'+v]=j[v+'2']-j[v]; j['d'+v]-=np.average(j['d'+v],weights=1/(1/j.n+1/j.n2)) if 0 else j['d'+v].groupby(j.y).transform('mean')
    j['wt']=1/(1/j.n+1/j.n2); return j
for a,b in ((300,300),(300,100),(300,40),(100,100)): j=pairs(a,b); print('  year one %d+, year two %d+ swings (%d): misses a mph %+.2f +- %.2f, weighted by swings %+.2f +- %.2f, K %% %+.2f +- %.2f'%(a,b,len(j),*sl(j.db,j.dm),*sl(j.db,j.dm,j.wt),*sl(j.db,j.dkr,j.wt)))
j=pairs(100,100)
for l,q in (('27 or younger',j.age<=27),('28 to 30',j.age.between(28,30)),('31 or older',j.age>=31)): e=j[q]; g=e[e.db>0]; h=e[e.db<=0]; print('  %-14s (%d) all %+.2f +- %.2f | gainers %+.2f +- %.2f | losers %+.2f +- %.2f'%(l,len(e),*sl(e.db,e.dm,e.wt),*sl(g.db,g.dm,g.wt),*sl(h.db,h.dm,h.wt)))
raw=pairs(100,100); raw['rb']=raw.b2-raw.b; raw['rm']=raw.m2-raw.m
def grp(l,e): se=e.dm.std()/max(1,len(e))**.5; print('  %-46s n %3d: mph %+.2f, misses %+.2f +- %.2f, a mph %+.2f'%(l,len(e),e.db.mean(),e.dm.mean(),se,e.dm.mean()/e.db.mean()))
for l,ag in (('27 or younger',j.age<=27),('any age',j.age>0)): grp('gained 1+, swing shape alike, '+l,j[ag&(j.db>=1)&(j.dsl.abs()<.05)&(j.daa.abs()<1)]); grp('gained 1+, swing longer or steeper, '+l,j[ag&(j.db>=1)&((j.dsl>=.1)|(j.daa>=1.5))])
grp('lost 1+, 31 or older',j[(j.db<=-1)&(j.age>=31)]); grp('lost 1+, 27 or younger',j[(j.db<=-1)&(j.age<=27)])
X=j[['db','dsl','daa']].to_numpy(); W=np.sqrt(j.wt.to_numpy())[:,None]; b=np.linalg.lstsq(np.c_[np.ones(len(X)),X]*W,j.dm.to_numpy()*W[:,0],rcond=None)[0]; print('  together: mph %+.2f, a tenth of a foot %+.2f, degree %+.2f'%(b[1],b[2]/10,b[3]))
c=A[(A.n>=300)&(A.y<2026)].merge(A.assign(y=A.y-1)[['batter','y','n']].rename(columns={'n':'n2'}),on=['batter','y'],how='left'); c['gone']=c.n2.fillna(0)<100
print('  who had 300+ swings and then under 100: %d of %d; mph %+.2f against %+.2f, misses %+.2f against %+.2f, wOBA %.3f against %.3f, age %.1f against %.1f'%(c.gone.sum(),len(c),*sum(([c[c.gone][v].mean(),c[~c.gone][v].mean()] for v in ('b','m','w','age')),[])))
print('  aging, change to the next year, by age (100+ swings both): '+' | '.join('%s: mph %+.2f, misses %+.2f +- %.2f, K %+.2f (%d)'%(l,np.average(e.b2-e.b,weights=e.wt),np.average(e.m2-e.m,weights=e.wt),(e.m2-e.m).std()/len(e)**.5,np.average(e.kr2-e.kr,weights=e.wt),len(e)) for l,e in ((l,j[j.age.between(*q)]) for l,q in (('to 24',(0,24)),('25-27',(25,27)),('28-30',(28,30)),('31-33',(31,33)),('34 up',(34,60))))))
print('TEST 3 between hitters (300+ swings)'); a=A[A.n>=300].copy(); print('  all (%d): %+.2f +- %.2f'%(len(a),*sl(a.b,a.m)))
for v,e in (('x',[0,.28,.3,.32,.34,.36,.6]),('w',[0,.28,.3,.32,.34,.36,.6])): print('  in bands of '+('expected wOBA' if v=='x' else 'wOBA')+': '+' | '.join('%s %+.2f +- %.2f (%d)'%(i.left,*sl(g.b,g.m),len(g)) for i,g in a.groupby(pd.cut(a[v],e),observed=True)))
a['aq']=pd.qcut(a.aa,5,labels=False); a['lq']=pd.qcut(a.sl,5,labels=False)
for l,g in (('attack angle fifths',['aq']),('length fifths',['lq']),('both, 25 bins',['aq','lq'])): c=a[a.groupby(g).b.transform('size')>=8]; print('  within %s: %+.2f +- %.2f'%(l,*sl(c.b-c.groupby(g).b.transform('mean'),c.m-c.groupby(g).m.transform('mean'))))
print('CORNER can choosing alone, from a pool with NO tie, make MLB\'s table?'); X=np.c_[np.ones(len(a)),a.b,a.m]; q=np.linalg.lstsq(X,a.w,rcond=None)[0]; r=(a.w-X@q).std(); sb,sm=a.b.std(),a.m.std(); print('  MLB: wOBA a mph at the same misses %+.4f, a point of misses at the same mph %+.4f; tie %.2f'%(q[1],q[2],np.corrcoef(a.b,a.m)[0,1]))
def tab(b,m,w=None): bq=pd.qcut(b,5,labels=False); mq=pd.qcut(m,5,labels=False); t=pd.crosstab(bq,mq,normalize='index').to_numpy()*100; f=[np.quantile(np.asarray(m)[np.asarray(bq)==i],[.1,.5,.9]) for i in (0,4)]; return 'slope %+.2f; slowest bats, few to many misses: %s; fastest: %s; slowest to fastest shifts the 10th/50th/90th by %s'%(sl(pd.Series(np.asarray(b)),pd.Series(np.asarray(m)))[0],' '.join('%.0f'%v for v in t[0]),' '.join('%.0f'%v for v in t[4]),' '.join('%+.1f'%v for v in f[1]-f[0]))
print('  MLB                         ',tab(a.b,a.m)); rng=np.random.default_rng(3); N=6000000
for p in (.01,.001):
    for d in (.5,1,1.5,2.5):
        s,c,z=rng.standard_normal((3,N)); va=abs(q[1])*sb; vc=abs(q[2])*sm
        A1,B1=va,vc
        for _ in range(12): # widen the pool until those chosen spread like MLB's
            v=A1*s-B1*c+d*np.hypot(va,vc)*z; t=np.quantile(v[:1000000],1-p) if p>=.01 else np.quantile(v,1-p); o=v>t; ps,pm=va/s[o].std(),vc/c[o].std(); 
            if abs(ps-A1)+abs(pm-B1)<.0002: break
            A1,B1=ps,pm
        print('  chosen 1 in %d, others\' worth %.1fx: pool sd %.1f mph, %.1f points;'%(1/p,d,A1/abs(q[1]),B1/abs(q[2])),tab(pd.Series(s[o]*A1/abs(q[1])),pd.Series(c[o]*B1/abs(q[2]))))
