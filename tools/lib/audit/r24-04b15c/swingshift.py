# Is the swing gap by height one shift a type, and does one number (feet a degree of the pitch's approach) give the shifts?   SCR=.. PIT=.. python3 swingshift.py g7:901-902
import sys; ARM=sys.argv[1]; import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from highswing import *
n,O=arm(ARM); G=np.arange(.9,4.5,.1); V=np.array([4.9,5.8,6.1,7.3,7.4,9.2,7.0,7.2]); f=lambda d,i:(lambda q:(np.histogram(q.z[q.sw],G)[0],np.histogram(q.z,G)[0]))(d[(d.t==i)&(d.px.abs()<.9)]); c=(G[:-1]+G[1:])/2; sh=[]; W=[]
print('type: shift down in feet that fits best | average gap in swing share before, after')
def gap(i,s):
    a,b=f0[i]; x,y=f1[i]; k=(b>=200)&(y>=50); m=a/np.maximum(1,b); o=np.interp(c+s,c,x/np.maximum(1,y)); return np.average(abs(o-m)[k],weights=b[k])
f0=[f(M,i) for i in range(8)]; f1=[f(O,i) for i in range(8)]; S_=np.arange(-.6,.9,.02)
for i,t in enumerate(T): g=[gap(i,s) for s in S_]; j=int(np.argmin(g)); sh.append(S_[j]); W.append(f0[i][1].sum()); print('  %s %+.2f | %.3f %.3f'%(t,S_[j],gap(i,0),g[j]))
p=np.polyfit(V,sh,1,w=np.sqrt(W)); q=np.polyval(p,V); w=np.array(W)/sum(W); print('one line: %.3f ft a degree of approach past %.1f; shifts it gives '%(p[0],-p[1]/p[0]),' '.join('%+.2f'%v for v in q)); print('average gap in swing share, all types: %.3f today, %.3f with the line, %.3f with a shift each'%tuple(sum(w[i]*gap(i,s[i]) for i in range(8)) for s in(np.zeros(8),q,np.array(sh))))
