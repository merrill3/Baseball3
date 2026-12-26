# The brief's gates on played seasons, by contactgem.py's own way (the skill from half of a hitter's games, results from the other half), and fouls by angle and speed.   python3 -I contact24.py [mlb] NAME=DIR,DIR ..
import sys,os,glob,numpy as np,pandas as pd; H=os.path.dirname(os.path.abspath(__file__)); from multiprocessing import Pool
exec(open(H+'/../r24arch/contactgem.py').read().split('def tell(')[0].replace("swing whiff foul inplay'.split()","swing whiff foul inplay events pa_x'.split()").replace("if c not in('pitch_type','stand')","if c not in('pitch_type','stand','events')")); X=['miss','bs','ch','lift']
def ols(X,y,g):
    M=np.column_stack([np.ones(len(y))]+[x-x.mean() for x in X]); I=np.linalg.inv(M.T@M); b=I@(M.T@y); e=y-M@b; G=pd.factorize(g)[0]; U=np.zeros((G.max()+1,M.shape[1])); np.add.at(U,G,M*e[:,None]); return b,np.sqrt(np.diag(I@(U.T@U)@I))
def one(ps):
    d,s=season(ps); r=rows(d,s,None)
    q=['miss','bs','ch','lift']+Y; r[q]=r[q]-r[q].mean()
    f=s[s.fo]; n=len(s)/100; la,ev=f.launch_angle,f.launch_speed; k=la.notna(); F=np.array([(k&la.between(-20,50)&(ev<80)).sum(),(k&la.between(-20,50)&(ev>=80)).sum(),(k&(la>50)).sum(),(k&(la<-20)).sum(),(~k).sum(),s.whiff.sum(),s.ip.sum()])/n
    L=np.histogram(la[k],np.arange(-90,91,20))[0]/n; E=np.percentile(ev[k&la.between(-20,50)],[10,25,50,75,90])
    P=[]
    for o in (0,1):
        a=s[s.odd==o].groupby('batter'); t=pd.DataFrame(dict(sk=100*a.miss.mean(),n=a.size(),mb=a.bs.mean(),li=a.laip.mean())); t=t[t.n>=250]; b=s[(s.odd!=o)&s.ip&s.ev.notna()&s.bs.notna()]; P.append(b.join(t,on='batter',how='inner')[['batter','sk','mb','li','bs','release_speed','ev','easy']])
    e=d[d.events.notna()]; e=e[e.events!='']; ks=e.events.str.startswith('strikeout'); g=pd.DataFrame(dict(b=e.batter,K=ks)).groupby('b').K.agg(['mean','size']); w=s.groupby('batter').agg(m=('whiff','mean'),fo=('fo','mean')); g=g.join(w); g=g[g['size']>=350]; g['q']=pd.qcut(g.m,5,labels=False); K=[100*np.average(v['mean'],weights=v['size']) for _,v in g.groupby('q')]
    z=s[s.ip&s.ev.notna()&s.bs.notna()]; W=lambda c:z[c]-z.groupby('batter')[c].transform('mean'); own=np.polyfit(W('bs'),W('ev'),1)[0]; Z=np.column_stack([W('bs'),W('release_speed'),W('plate_z'),W('plate_x')]); m=np.linalg.lstsq(Z,W('ev').values,rcond=None)[0][0]
    return r,F,L,E,pd.concat(P),K,own,m
if __name__=='__main__':
    J=[]
    for a in sys.argv[1:]:
        if a=='mlb': J+=[('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-%d-*'%y))) for y in (2024,2025,2026)]
        else: n,_,v=a.partition('='); J+=[(n,glob.glob(x+'/pitches-*')) for x in v.split(',')]
    with Pool(4) as p: R=p.map(one,[j[1] for j in J],chunksize=1)
    for n in dict.fromkeys(j[0] for j in J):
        Q=[r for j,r in zip(J,R) if j[0]==n]; T=pd.concat([q[0] for q in Q]); o=fit(T,X,Y); k=-5/o['whiff'][0]; v=lambda y:'%+.2f (%.2f)'%(k*o[y][0],abs(k)*o[y][1]); a=lambda i:np.mean([q[i] for q in Q],0)
        ip=k*o['ip'][0]; print(f'\n{n}: saved misses put in play {100*ip/5:.0f} % ({20*abs(k)*o["ip"][1]:.0f}) | level fouls {v("lev")}, others {v("non")} | exit speed {v("ev")}, for the bat speed {v("evb")}')
        print('   for 100 swings: level fouls under 80 mph %.1f, harder %.1f | over 50 deg %.1f | under -20 %.1f | no angle %.1f | misses %.1f | in play %.1f'%tuple(a(1))+' || fouls by angle, 20 wide from -90: '+' '.join('%.1f'%x for x in a(2))+' || level fouls\' speed 10 25 50 75 90: '+' '.join('%.0f'%x for x in a(3)))
        print('   strikeouts by fifths of misses: '+' '.join('%.1f'%x for x in a(5))+' | a harder swing, mph a mph %.2f; pitch speed and place held %.2f'%(a(6),a(7)))
        q=pd.concat([x[4] for x in Q],ignore_index=True)
        for l,z in (('every ball',q),('easy',q[q.easy])):
            c=[z.sk.values,z.mb.values,z.li.values,z.bs.values,z.release_speed.values]; y=z.ev.values; b,_=ols(c[3:],y,z.batter.values); res=y-b[1]*(c[3]-c[3].mean())-b[2]*(c[4]-c[4].mean()); f=lambda y:(lambda t:'%+.2f (%.2f)'%(-5*t[0][1],5*t[1][1]))(ols(c,y,z.batter.values)); out=[]
            for p in (.05,.25,.5,.75,.95): u=np.quantile(res,p); den=(np.abs(res-u)<1.5).mean()/3; out.append('%d: %s'%(100*p,f((res>u)/den)))
            print('   exit speed, this swing\'s bat speed held,',l,'mean',f(res),'|',' | '.join(out))
