# Gemini's second round (state.md 517f), one test at a time.   python3 -I contactgem2.py quant|soft|heat     MLB 2024 to 2026
import sys,os; src=open(os.path.dirname(os.path.abspath(__file__))+'/contactgem.py').read().split("def rows(")[0]; w=sys.argv[1]
src=src.replace("swing whiff foul inplay'.split()","swing whiff foul inplay attack_direction intercept_ball_minus_batter_pos_x_inches pfx_z'.split()"); exec(src); XX='intercept_ball_minus_batter_pos_x_inches'
def ols(X,y,g,c=None):
    M=np.column_stack([np.ones(len(y))]+[x-x.mean() for x in X]); I=np.linalg.inv(M.T@M); b=I@(M.T@y); e=y-M@b; G=pd.factorize(g)[0]; U=np.zeros((G.max()+1,M.shape[1])); np.add.at(U,G,M*e[:,None]); return b,np.sqrt(np.diag(I@(U.T@U)@I))
Y=[season(sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y)))[1].assign(y=y) for y in (2024,2025,2026)]
if w=='quant':
    R=[]
    for s in Y:
        for o in (0,1):
            a=s[s.odd==o].groupby('batter'); t=pd.DataFrame(dict(sk=100*a.miss.mean(),n=a.size(),mb=a.bs.mean(),lift=a.laip.mean())); t=t[t.n>=250]; b=s[(s.odd!=o)&s.ip&s.ev.notna()&s.bs.notna()&s[D].notna()]; R.append(b.join(t,on='batter',how='inner'))
    q=pd.concat(R); q[XX]=q[XX].abs()
    for l,k in (('easy fastballs',q[q.easy]),('every ball in play',q)):
        c=[k.sk.values,k.mb.values,k.lift.values,k.bs.values,k.release_speed.values]; r=k.ev.values; b,_=ols(c[3:],r,k.batter.values); res=r-b[1]*(c[3]-c[3].mean())-b[2]*(c[4]-c[4].mean()); f=lambda y,x=c:(lambda z:'%+.2f (%.2f)'%(-5*z[0][1],5*z[1][1]))(ols(x,y,k.batter.values))
        print(l,len(k),': 5 points fewer misses, exit speed with this swing\'s bat speed held: mean',f(r)); out=[]
        for p in (.05,.1,.25,.5,.75,.9,.95):
            v=np.quantile(res,p); h=1.5; den=(np.abs(res-v)<h).mean()/(2*h); out.append('%dth %s'%(100*p,f((res>v)/den)))
        print('   by quantile:',' | '.join(out)); print('   depth',f(k[D].values),' its spread',f(np.abs(k[D].values-k.groupby('batter')[D].transform('mean').values)*1.2533),' along the body-to-ball line',f(k[XX].values),' this swing\'s bat speed',f(k.bs.values,c[:3]))
        print('   mean with where it is met held too:',f(r,c+[k[D].values,k[D].values**2,k[XX].values,k[XX].values**2]))
if w=='soft':
    q=pd.concat(Y); q['x']=q[XX].abs(); L=q.launch_angle.between(-20,50); g={'soft level foul':q.fo&L&(q.launch_speed<80),'hard level foul':q.fo&L&(q.launch_speed>=80),'steep foul':q.fo&q.launch_angle.notna()&~L,'in play':q.ip,'in play, under 80':q.ip&(q.launch_speed<80)}
    b=q[q.ip&q.bs.notna()]; mu=b.groupby('batter')[[D,'x','attack_direction']].agg(['mean','std']); q=q.join(pd.DataFrame({'dm':mu[(D,'mean')],'ds':mu[(D,'std')],'xm':mu[('x','mean')],'xs':mu[('x','std')],'am':mu[('attack_direction','mean')]}),on='batter')
    for n,k in g.items():
        t=q[k]; u=t[t.bat_speed.notna()&t[D].notna()]; z=(u[D]-u.dm)/u.ds; f=u[z.abs().lt(1)&(u.bat_speed>=65)&u.launch_speed.notna()&u.release_speed.notna()]; bb,_=ols([f.release_speed.values,f.bat_speed.values],f.launch_speed.values,f.batter.values)
        print('%-18s n %6d | bat speed %.1f, under 60: %.0f %% | depth beside his usual %+.1f in; >1 sd late %.0f %%, early %.0f %% | bat direction %+.1f | reach %+.1f in, spread %.1f | two strikes %.0f %% | on time and full speed %.0f %%: exit speed a mph of pitch %+.2f, of bat %+.2f'%(n,len(t),t.bat_speed.mean(),100*(t.bat_speed<60).sum()/t.bat_speed.notna().sum(),(u[D]-u.dm).mean(),100*(z<-1).mean(),100*(z>1).mean(),(u.attack_direction-u.am).mean(),(u.x-u.xm).mean(),(u.x-u.xm).std(),100*(t.strikes==2).mean(),100*len(f)/len(u),bb[1],bb[2]))
if w=='heat':
    q=pd.concat(Y); q=q[(q.pitch_type=='FF')&(q.plate_x.abs()<=.95)&q.pfx_z.notna()]; R=[]
    for y,s in zip((2024,2025,2026),Y):
        for o in (0,1): a=s[s.odd==o].groupby('batter'); t=pd.DataFrame(dict(m=100*a.miss.mean(),n=a.size(),mb=a.bs.mean(),aa=a.attack_angle.mean(),sl=a.swing_length.mean(),dp=a[D].mean())); t=t[t.n>=250]; R.append(q[(q.y==y)&(q.odd!=o)].join(t,on='batter',how='inner'))
    k=pd.concat(R).dropna(subset=['mb','aa','sl','dp','release_speed','pfx_z','sz_top','plate_z']); k['up']=(k.plate_z-k.sz_top)*12; ab=(k.up>0).values*1.; z=lambda c:((k[c]-k[c].mean())/k[c].std()).values; y=k.whiff.values.astype(float); print(len(k),'four-seamers swung at; misses in the zone %.1f %%, above %.1f'%(100*y[ab==0].mean(),100*y[ab==1].mean()))
    def logit(X):
        M=np.column_stack([np.ones(len(y))]+X); b=np.zeros(M.shape[1])
        for _ in range(12): p=1/(1+np.exp(-M@b)); H=M.T@(M*(p*(1-p))[:,None]); b+=np.linalg.solve(H,M.T@(y-p))
        G=pd.factorize(k.batter)[0]; U=np.zeros((G.max()+1,len(b))); np.add.at(U,G,M*(y-p)[:,None]); I=np.linalg.inv(H); return b,np.sqrt(np.diag(I@(U.T@U)@I))
    B=z('mb'); base=[B,B*ab,ab,z('m'),z('m')*ab]; st=[z('release_speed'),z('pfx_z'),z('up'),z('up')**2]; sw=[z('sl'),z('sl')*ab,z('dp'),z('dp')*ab]; at=[z('aa'),z('aa')*ab]
    for n,X in (('misses held',base),('+ the pitch: speed, rise, height',base+st),('+ swing length, depth',base+st+sw),('+ attack angle',base+st+sw+at)): b,s=logit(X); print('  %-34s bat speed in the zone %+.3f (%.3f), extra above it %+.3f (%.3f) log-odds an SD'%(n,b[1],s[1],b[2],s[2]))
    for l,h in (('zone',ab==0),('above',ab==1)):
        T=pd.qcut(k.mb[h],5,labels=False); print('  '+l+': misses by hitters\' bat speed, fifths: '+' '.join('%.1f'%(100*v) for v in k.whiff[h].groupby(T).mean()))
