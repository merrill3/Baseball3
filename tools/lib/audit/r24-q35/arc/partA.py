import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v35/arc')
from lib import *
d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/arc/slim.pkl')
mid=(d.px.abs()<.4)&(d.z>=2)&(d.z<=3); ff=(d.pt=='FF')&(d.mph>=92)&mid
G={'a FF92+ mid <2str':ff&(d.st<2),'b FF92+ mid 2str':ff&(d.st==2),'c offspeed7 <2str':d.pt.isin('CH SL CU ST FS KC SV'.split())&(d.st<2),"c' CH SL CU <2str":d.pt.isin(['CH','SL','CU'])&(d.st<2),'d all':d.bs>0}
def row(m):
    a=m[(m.band>=2)&(m.band<=5)]; b,e=fe(a.bs.values,a.dep.values,a.unit.values,a.cl.values)
    c=m[(m.band>=4)&(m.band<=5)]; b2,e2=fe(c.bs.values,(c.band==5).values.astype(float),c.unit.values,c.cl.values)
    return '%+.3f (%.3f) n=%d | b5-b4 %+.2f (%.2f) n=%d'%(b[0],e[0],len(a),b2[0],e2[0],len(c))
for k,g in G.items():
    m=d[g]; print(k,': slope',row(m))
    print('    years:',' ; '.join('%d %s'%(y,row(m[m.y==y]).split(' | ')[0]) for y in (2024,2025,2026)))
    print('    sides:',' ; '.join('%s %s'%(n,row(m[m.R==r])) for n,r in (('R',True),('L',False))))
# (a) with pitch speed and place held; and a no-FE slope
m=d[G['a FF92+ mid <2str']]; a=m[(m.band>=2)&(m.band<=5)]
b,e=fe(a.bs.values,[a.dep.values,a.mph.values,a.ins.values,a.z.values],a.unit.values,a.cl.values); print('(a) + speed, inside, height held: %+.3f (%.3f); per mph of pitch %+.3f (%.3f)'%(b[0],e[0],b[1],e[1]))
b,e=ols(a.bs.values,[a.dep.values],a.cl.values); print('(a) no fixed effects: %+.3f (%.3f)'%(b[0],e[0]))
# per-band-step slopes for (a) and all: bands 2-3, 3-4, 4-5 within unit
for k in ('a FF92+ mid <2str','d all'):
    m=d[G[k]]; o=[]
    for lo in (2,3,4,5):
        c=m[(m.band>=lo)&(m.band<=lo+1)]; b,e=fe(c.bs.values,(c.band==lo+1).values.astype(float),c.unit.values,c.cl.values); o.append('b%d-b%d %+.2f (%.2f)'%(lo+1,lo,b[0],e[0]))
    print(k,'steps:',' ; '.join(o))
# curves
ed=np.arange(14,48,2)
for k in ('a FF92+ mid <2str','b FF92+ mid 2str','d all'):
    m=d[G[k]&(d.dep>=14)&(d.dep<46)].copy(); m['r']=dm(m.bs.values,m.unit.values).ravel(); bn=np.digitize(m.dep,ed)-1
    # FE curve: regress on bin dummies within unit (ref = bin 30-32)
    D=np.column_stack([(bn==j).astype(float) for j in range(16) if j!=8]); b,e=fe(m.bs.values,D,m.unit.values,m.cl.values); b=np.insert(b,8,0); e=np.insert(e,8,0)
    print(k,'curve (bin start: mph vs the 30-32 bin (error), n; p25/p75 of own-mean-removed speed):')
    for j in range(16):
        r=m.r[bn==j]; print('   %d: %+.2f (%.2f) n=%d  p25 %+.1f p50 %+.1f p75 %+.1f'%(ed[j],b[j],e[j],len(r),*(np.percentile(r,[25,50,75]) if len(r)>5 else (0,0,0))))
# A4 IV: FF mid <2 strikes all speeds: depth instrumented by release speed, within unit
m=d[(d.pt=='FF')&mid&(d.st<2)&(d.band>=2)&(d.band<=5)]; x=dm(m.dep.values,m.unit.values).ravel(); z=dm(m.mph.values,m.unit.values).ravel(); y=dm(m.bs.values,m.unit.values).ravel()
fs=(z@x)/(z@z); iv=(z@y)/(z@x); u=y-iv*x; S=pd.Series(z*u).groupby(m.cl.values).sum().values; se=np.sqrt((S**2).sum())/abs(z@x)
rf,re=fe(m.bs.values,m.mph.values,m.unit.values,m.cl.values); f1,f1e=fe(m.dep.values,m.mph.values,m.unit.values,m.cl.values); o,oe=fe(m.bs.values,m.dep.values,m.unit.values,m.cl.values)
print('A4 FF mid <2str all speeds n=%d: depth per mph of pitch %+.3f (%.3f); bat speed per mph of pitch %+.3f (%.3f); IV slope %+.3f (%.3f); plain within slope %+.3f (%.3f)'%(len(m),f1[0],f1e[0],rf[0],re[0],iv,se,o[0],oe[0]))
