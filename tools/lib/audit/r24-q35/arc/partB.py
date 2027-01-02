import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v35/arc')
from lib import *
d=pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/v35/arc/slim.pkl')
g=d.groupby('unit').bs; d['n_u']=g.transform('size'); d['dv']=d.bs-g.transform('mean'); d['dvy']=d.bs-d.groupby(['unit','y']).bs.transform('mean')
print('units with 50+ balls: %d of %d; balls kept %d of %d'%((d.groupby('unit').size()>=50).sum(),d.unit.nunique(),(d.n_u>=50).sum(),len(d)))
d=d[(d.n_u>=50)&(d.dv.abs()<=10)].copy(); print('dv within 10: n=%d; dv SD %.2f, p10 %.1f p50 %.1f p90 %.1f p99 %.1f; share past +2: %.1f, past +4: %.1f of 100'%(len(d),d.dv.std(),*np.percentile(d.dv,[10,50,90,99]),100*(d.dv>2).mean(),100*(d.dv>4).mean()))
pc=np.where(d.pt.isin(['FF','SI','FC']),0,np.where(d.pt.isin(['CH','FS','FO','SC']),2,1)); d['pc']=pc
def sp(v,k=2.): return [np.minimum(v,k),np.maximum(v-k,0)]
def hold(m): return [(m.band==j).values.astype(float) for j in (1,2,3,5,6)]+[m.ins.values,m.z.values,m.ins.values**2,m.z.values**2,(m.pc==1).values.astype(float),(m.pc==2).values.astype(float)]
def spl(m,y='ev',v='dv',extra=None):
    X=sp(m[v].values)+[m.mph.values]+(extra(m) if extra else []); b,e=fe(m[y].values,X,m.unit.values,m.cl.values)
    # ratio error by delta, cluster cov not kept: use simple
    return b,e
def show(tag,m,y='ev',v='dv',extra=None,k=1):
    b,e=spl(m,y,v,extra); print('%s: below +2 %+.*f (%.*f), past +2 %+.*f (%.*f), ratio %.2f, n=%d (past +2: %d)'%(tag,2+k,b[0],2+k,e[0],2+k,b[1],2+k,e[1],b[1]/b[0],len(m),(m[v]>2).sum()))
L=(d.la>=10)&(d.la<=25); B1=d[L&(d.turn.abs()<5)]; B2=d[L]
# the model's own slope on the same spline, over MLB's dv
def model(m):
    dv=m.dv.values; paid=dv-0.9*1.4*np.log1p(np.exp((dv-2.1)/1.4)); b,_=ols(1.0276*1.2242*paid,sp(dv),m.cl.values); return b
print('OUR MODEL formula on MLB dv (no noise), spline: B1 below %+.2f past %+.2f ; B2 below %+.2f past %+.2f'%(*model(B1),*model(B2)))
for tag,m in (('B1 la10-25 |turn|<5',B1),('B2 la10-25 any turn',B2)):
    show(tag+' spline FE',m)
    for yv in (2024,2025,2026): show('    %d'%yv,m[m.y==yv])
    for n,r in (('R',True),('L',False)): show('    side '+n,m[m.R==r])
    for nm,s in (('dv<2',m.dv<2),('dv>=2',m.dv>=2)):
        q=m[s]; b,e=fe(q.ev.values,[q.dv.values,q.mph.values],q.unit.values,q.cl.values); b0,e0=ols(q.ev.values,[q.dv.values,q.mph.values],q.cl.values)
        print('    separate %s: with FE %+.3f (%.3f); no FE %+.3f (%.3f) n=%d'%(nm,b[0],e[0],b0[0],e0[0],len(q)))
    show('    + depth bands, place, pitch class held',m,extra=hold)
    q=m[(m.band>=4)&(m.band<=5)]; show('    inside bands 4-5 only, place and class held',q,extra=lambda x:hold(x)[5:])
    show('    dv from unit-year mean',m,v='dvy')
    b,e=fe(m.ev.values,[np.minimum(m.dv.values,2),np.clip(m.dv.values-2,0,2),np.maximum(m.dv.values-4,0),m.mph.values]+hold(m),m.unit.values,m.cl.values); print('    3 pieces with holds: below +2 %+.3f (%.3f), +2 to +4 %+.3f (%.3f), past +4 %+.3f (%.3f); n past +4 = %d'%(b[0],e[0],b[1],e[1],b[2],e[2],(m.dv>4).sum()))
show('B3 all launches, speed lost x100',d.assign(l100=100*d.lost),y='l100'); show('    + holds',d.assign(l100=100*d.lost),y='l100',extra=hold)
show('B3b all launches, EV',d); show('    + holds',d,extra=hold)
# B4 fine curve
ed=np.arange(-8,9)
def curve(m,extra=None):
    bn=np.digitize(m.dv.values,ed)-1; ok=(bn>=0)&(bn<16); m=m[ok]; bn=bn[ok]
    X=[(bn==j).astype(float) for j in range(16) if j!=8]+[m.mph.values]+(extra(m) if extra else []); b,e=fe(m.ev.values,X,m.unit.values,m.cl.values); return np.insert(b[:15],8,0),np.insert(e[:15],8,0),bn,m
c1=curve(B1); c2=curve(B2); c3=curve(B2,hold)
print('B4 curve, EV vs the 0..+1 bin: bin start | B1 (err) | B2 (err) | B2 held (err) | B2 n, EV p50 p75 p90')
for j in range(16):
    r=c2[3].ev.values[c2[2]==j]; print('  %+d | %+.2f (%.2f) | %+.2f (%.2f) | %+.2f (%.2f) | %d  %.1f %.1f %.1f'%(ed[j],c1[0][j],c1[1][j],c2[0][j],c2[1][j],c3[0][j],c3[1][j],len(r),*np.percentile(r,[50,75,90])))
# B6 noise
mid=(d.px.abs()<.4)&(d.z>=2)&(d.z<=3); a=d[(d.pt=='FF')&(d.mph>=92)&mid&(d.st<2)&(d.band>=2)&(d.band<=5)]
X=np.column_stack([a.dep.values,a.dep.values**2,a.mph.values]); Xd=dm(X,a.unit.values); yd=dm(a.bs.values,a.unit.values).ravel(); r=yd-Xd@np.linalg.lstsq(Xd,yd,rcond=None)[0]
p=np.percentile(r,[16,25,50,75,84]); print('B6i like pitches (group a, depth+speed out, own mean out) n=%d: SD %.2f; IQR/1.349 %.2f; p84-p50 %.2f; p50-p16 %.2f'%(len(r),r.std(),(p[3]-p[1])/1.349,p[4]-p[2],p[2]-p[0]))
for nm,m in (('all balls',d),('B2',B2)):
    p=np.percentile(m.dv,[16,50,84]); print('   for scale, %s dv: SD %.2f, p84-p50 %.2f, p50-p16 %.2f'%(nm,m.dv.std(),p[2]-p[1],p[1]-p[0]))
q=B2.lost_raw.values; p=np.percentile(q,[.1,.5,1,2,5,10,25,50]); print('B6ii raw speed lost, la 10-25: share under 0: %.2f of 100; p0.1 %.3f p0.5 %.3f p1 %.3f p2 %.3f p5 %.3f p10 %.3f p25 %.3f p50 %.3f'%(100*(q<0).mean(),*p))
# B6iii Tweedie
def tweedie(m,s):
    x=m.dv.values; gr=np.arange(-12,12.01,.25); h,_=np.histogram(x,bins=np.append(gr-.125,gr[-1]+.125)); kx=np.arange(-3,3.01,.25); k=np.exp(-.5*(kx/.6)**2); f=np.convolve(h,k/k.sum(),'same')+1e-9
    dl=np.gradient(np.log(f),gr); T=x+s*s*np.interp(x,gr,dl); b,_=ols(T,sp(x),m.cl.values); return b
for nm,m in (('B1',B1),('B2',B2)):
    print('B6iii Tweedie shrink (below +2, past +2) in %s:'%nm,' ; '.join('s=%.1f: %.2f, %.2f (ratio %.2f)'%(s,*tweedie(m,s),tweedie(m,s)[1]/tweedie(m,s)[0]) for s in (1,1.5,2,2.5,3)))
# B6iv IV: count and pitch class as instruments for dv (within unit), EV outcome, release speed + place held
def iv(m,Z,W):
    f=lambda A:dm(np.column_stack(A),m.unit.values); Zd=f(Z+W); Wd=f(W); x=dm(m.dv.values,m.unit.values).ravel(); y=dm(m.ev.values,m.unit.values).ravel()
    xh=Zd@np.linalg.lstsq(Zd,x,rcond=None)[0]; Xh=np.column_stack([xh,Wd]); X=np.column_stack([x,Wd]); A=np.linalg.pinv(Xh.T@Xh); b=A@(Xh.T@y); u=y-X@b
    S=pd.DataFrame(Xh*u[:,None]).groupby(m.cl.values).sum().values; V=A@(S.T@S)@A; r2=1-((x-xh)**2).sum()/((x-Wd@np.linalg.lstsq(Wd,x,rcond=None)[0])**2).sum(); return b[0],np.sqrt(V[0,0]),r2
for nm,m in (('B2',B2),('all launches',d)):
    W=[m.mph.values,m.ins.values,m.z.values,m.ins.values**2,m.z.values**2]; Zc=[(m.st==2).values.astype(float),(m.st==0).values.astype(float),((m.balls-m.st)>=2).values.astype(float)]
    o,oe=fe(m.ev.values,[m.dv.values]+W,m.unit.values,m.cl.values)
    print('B6iv %s: plain slope %+.3f (%.3f); IV by count %+.2f (%.2f) [partial R2 %.4f]; IV by count with depth bands held %+.2f (%.2f)'%(nm,o[0],oe[0],*iv(m,Zc,W),*iv(m,Zc,W+hold(m)[:5])[:2]))
# B6v depth-adjusted dv
X=np.column_stack([d.dep.values,d.dep.values**2,d.dep.values**3]); Xd=dm(X,d.unit.values); yd=dm(d.bs.values,d.unit.values).ravel(); d['dva']=yd-Xd@np.linalg.lstsq(Xd,yd,rcond=None)[0]
for nm,s in (('B1',L&(d.turn.abs()<5)),('B2',L)): show('B6v %s on depth-adjusted dv (cubic depth out), place and class held'%nm,d[s],v='dva',extra=lambda x:hold(x)[5:])
