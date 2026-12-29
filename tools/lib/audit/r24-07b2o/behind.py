# 637b: the man on first with second base taken, singles in the air, all fields together: his tries and outs, what the man ahead did, how the throw got there.
# Written after out/singles.txt was seen (it is where that count led). python3 -I -W ignore behind.py > out/behind.txt
import io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    import importlib.util as iu,os
    s=iu.spec_from_file_location('sg',os.path.dirname(os.path.abspath(__file__))+'/singles.py'); S=iu.module_from_spec(s); s.loader.exec_module(S)
np=S.np; pd=S.pd; m,o=S.M(1),S.O(1); m['e2']=S.x.e2.reindex(m.index); o['e2']=[r[1] for r in S.q.rn.reindex(o.index)]
g=lambda d:d[(d.la>=9.5)&d.clean&d.park&d.f.notna()]; m,o=g(m),g(o); GY,GO=S.GY,S.GO
def say(n,f):
    r=[]
    for d,G in [(m[m.y==y],GY[y]) for y in (2024,2025,2026)]+[(m,GY.sum()),(o,GO)]:
        k=d[f(d)]; out=(k.e==0)&(k['at']!=4); T=(k.e>=3)|(k.e==0); r.append((len(k)*2430/G,out.sum()*2430/G,out.sum(),T.sum()))
    h=lambda z:100*z[2]/max(1,z[3]); a,u=r[3],r[4]; ea,eu=S.er(a[2],a[3]),S.er(u[2],u[3])
    print('%-34s| plays %5.0f %5.0f | tries of 100 %4.1f %4.1f | outs a season %5.1f %4.1f | of 100 tries, by year %s ; %.1f (%.1f) [%d] , ours %.1f (%.1f) [%d] ; %+.1f errors'%(n,a[0],u[0],100*a[3]/a[0]*2430/GY.sum(),100*u[3]/u[0]*2430/GO,a[1],u[1],' '.join('%.1f'%h(z) for z in r[:3]),h(a),ea,a[2],h(u),eu,u[2],(h(a)-h(u))/np.hypot(ea,eu)))
print('MLB then ours; out short of home; all three fields')
E2=lambda d:d.occ&2==0; T2=lambda d:d.occ&2>0
say('second empty, under two out',lambda d:E2(d)&(d.outs<2)); say('second empty, two out',lambda d:E2(d)&(d.outs==2)); say('second taken, under two out',lambda d:T2(d)&(d.outs<2)); say('second taken, two out',lambda d:T2(d)&(d.outs==2)); say('second taken',T2)
say('  the man ahead tried for home',lambda d:T2(d)&((d.e2==4)|(d.e2==0))); say('  and made it',lambda d:T2(d)&(d.e2==4)); say('  the man ahead stopped at third',lambda d:T2(d)&(d.e2==3))
k=m[T2(m)&(m.e==0)&(m['at']!=4)]; c=k.t.str.extract(r'\{1\} out at (b[123])(?: on the throw)?,? ?((?:<\w+> to )*<\w+>)?'); print('\nMLB\'s outs there [%d], by the hands the ball went through (first the fielder):'%len(k)); print(c[1].fillna('not said').str.replace('<(LF|CF|RF)>','OF',regex=True).str.replace('[<>]','',regex=True).value_counts().to_string()); print('through the catcher first: %d'%c[1].fillna('').str.contains('<C> to').sum())
z=S.R.loc[o[T2(o)&(o.e==0)&(o['at']!=4)].index]; print('ours [%d]: bases thrown to by the outfielder'%len(z),pd.Series([next((q[2] for q in e if q[0]=='throw'),None) for e in z.ex]).value_counts().to_dict())
b=o[T2(o)&(o.e2==4)&(o.e==3)]; print('ours, both moved up safe [%d]: base the outfielder threw to'%len(b),pd.Series([next((q[2] for q in e if q[0]=='throw'),0) for e in S.R.ex.reindex(b.index)]).value_counts().to_dict())
