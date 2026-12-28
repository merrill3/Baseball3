# 7b2g2 part 4: is the timing's slope by speed too flat against the other hand? The place it's met and the bat's direction against the gap, pair by pair, MLB's and ours, the pitch's place held.   python3 -W ignore slope.py [2026]
from g2 import *; M=real(); E=pd.read_pickle('/root/w/g2-bench%s.pkl'%YY[0]); A={'MLB':M[M.bat>=50],'bench':E[E.bat>=50],'m9':played('m9')}; A['m9']=A['m9'][A['m9'].bat>=50]
gb=[-1.5,1.5,4,6.5,9,11.5,14,18]
def adj(x,c): X=np.c_[np.ones(len(x)),x.ins,x.z-2.4,x.ins*(x.z-2.4)]; b=np.linalg.lstsq(X,x[c],rcond=None)[0]; return x[c]-X[:,1:]@b[1:]
for c,l in (('ad','bat\'s direction, degrees, pull +'),('front','place in front, in')):
    print('\n## %s, touched, middle by gap %s (place held); then the line\'s slope a mph (error by hitters), 0 to 12'%(l,gb))
    for p in range(4):
        r={}
        for n,D in A.items():
            x=D[(D.pr==p)&(D.c>0)&D[c].notna()].copy(); x['y']=adj(x,c); r[n]=(np.array([x[x.gap.between(a,b)].y.median() if x.gap.between(a,b).sum()>150 else np.nan for a,b in zip(gb,gb[1:])]),x)
        for n,(v,x) in r.items():
            q=x[x.gap.between(-1.5,12)]; ids=q.batter.unique(); s=[]; g=np.random.default_rng(2); sl=np.polyfit(q.gap,q.y,1)[0]; 
            H=q.groupby('batter').agg(n=('gap','size'),sx=('gap','sum'),sy=('y','sum')); H['xx']=(q.gap**2).groupby(q.batter).sum(); H['xy']=(q.gap*q.y).groupby(q.batter).sum(); h=H.values
            for _ in range(200): z=h[g.integers(0,len(h),len(h))].sum(0); s.append((z[4]-z[1]*z[2]/z[0])/(z[3]-z[1]**2/z[0]))
            print('  %s %-6s %s | slope %+.3f (%.3f)%s'%(PR[p],n,T(v if n=='MLB' else v-r['MLB'][0],'%+6.1f'),sl,np.std(s),'' if n!='MLB' else '   (ours below: less MLB)'))
print('\n## the other-hand cells that fail, by what: direction less MLB by movement toward him inside the kind (10 to 90 of MLB\'s, five parts), then by speed, height, side; season m9')
for t,p in ((1,1),(3,1),(3,3),(4,3),(6,3)):
    m,x,e=[D[(D.t==t)&(D.pr==p)&(D.c>0)&D.ad.notna()] for D in (A['MLB'],A['m9'],A['bench'])]; print('  %s %s all %+.1f (bench %+.1f), 10 90 %s'%(PR[p],NT8[t],x.ad.median()-m.ad.median(),e.ad.median()-m.ad.median(),T(x.ad.quantile([.1,.9]).values-m.ad.quantile([.1,.9]).values,'%+.1f')))
    for c in ('tow','vz','gap','v','z','ins'):
        q=m[c].quantile([0,.2,.4,.6,.8,1]).values.copy(); q[0]-=99; q[-1]+=99; f=lambda D,col='ad':np.array([D[D[c].between(a,b)][col].median() for a,b in zip(q,q[1:])]); print('     %-4s cut %s | seasons %s | bench %s | share ours %s'%(c,T(q[1:-1],'%.1f'),T(f(x)-f(m),'%+5.1f'),T(f(e)-f(m),'%+5.1f'),T([100*x[c].between(a,b).mean() for a,b in zip(q,q[1:])],'%3.0f')))
# whose: MLB's bat on our pitches (a linear curve of the pitch, inside kind and pair) 
print('\n## the pitches\' part of each miss: MLB\'s direction told by the pitch (inside type and pair, second order), on our pitches less on MLB\'s; and what is left; middle of touched')
def Z(D): v=np.c_[D.v-88,D.gap-5,D.ins,D.z-2.4,(D.vz-5)/5,D.tow/10,D.ext-6.4]; return np.c_[np.ones(len(D)),v,np.column_stack([v[:,i]*v[:,j] for i in range(7) for j in range(i,7)]),(D.strikes==2),D.balls]
for p in range(4):
    o=[]
    for t in range(8):
        m,x,e=[D[(D.t==t)&(D.pr==p)&(D.c>0)&D.ad.notna()] for D in (A['MLB'],A['m9'],A['bench'])]
        if len(m)<900: o.append('%s .'%NT8[t]); continue
        b=np.linalg.lstsq(Z(m),m.ad,rcond=None)[0]; pp=(Z(x)@b).mean()-(Z(m)@b).mean(); o.append('%s %+.1f = pitches %+.1f, bat %+.1f (bench %+.1f)'%(NT8[t],x.ad.mean()-m.ad.mean(),pp,x.ad.mean()-m.ad.mean()-pp,e.ad.mean()-m.ad.mean()))
    print('  %s '%PR[p]+' | '.join(o))
