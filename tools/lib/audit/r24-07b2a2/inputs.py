# 7b2a2: why the map fitted on MLB's swings comes out a little off on our balls: what each side brings to the rule, and which input makes the gap (each of ours put on MLB's own spread in turn, by side and exit speed).   python3 inputs.py > out/inputs.txt
from fit72 import *
X=json.load(open('/root/w/fit.json'))['new']; D=table((2024,2025)); o=balls('g',(104,105,106,107)); m=mlb(); Q5=[.05,.2,.5,.8,.95]
def mids(d,lean=0.,wild=1.): u,l,mid,sd,w=bell(d,lean,wild); return d.assign(u=u,lost=l,mid=mid,sd=sd,st=w)
u_=np.clip((D.la-D.aa).values,-70,70); lo=np.clip(1-D.ev.values/(1.23*D.bat_speed.values+.2116*D.release_speed.values),0,.7); K=1/(1+np.exp(-(np.interp(u_,KN,X['k'])-X['kf']*(lo-.2)*5)))
A=mids(D); A['k']=K; B=mids(o,o.lean.values,o.wild.values); B['k']=1.
def q(v,w): i=np.argsort(v.values); c=np.cumsum(w.values[i]); return np.interp(np.array(Q5)*c[-1],c,v.values[i])
for R in (True,False):
    print('\n%s-handed, balls in front: mean, percentiles 5 20 50 80 95'%('Right' if R else 'Left'))
    for c in 'mid ad ins u aa la ev lost sd'.split():
        for n,d in (('MLB',A),('ours',B)): e=S(d,R); print('%-5s %-5s %7.2f | %s'%(c,n,np.average(e[c],weights=e.k),T(q(e[c],e.k),'%7.2f')))
    for a,b in EV: print('   %d to %d mph: share MLB %.3f ours %.3f | middle MLB %.1f ours %.1f | bat %.1f %.1f | inside %.2f %.2f | turn %.1f %.1f'%(a,b,*[x for f in (lambda e:e.k.sum(),) for d in (A,B) for x in [f(S(d,R)[lambda z:(z.ev>=a)&(z.ev<b)])/f(S(d,R))]],*[np.average(e[c],weights=e.k) for c in ('mid','ad','ins','u') for e in [S(d,R)[lambda z:(z.ev>=a)&(z.ev<b)] for d in (A,B)]]))
# one input at a time on MLB's spread (its quantiles, by side)
def put(ks,by=False):
    z=o.copy()
    for R in (True,False):
        for a,b in (EV if by else ((0,200),)):
            i=((z.R==R)&(z.ev>=a)&(z.ev<b)).values; e=A[(A.R==R)&(A.ev>=a)&(A.ev<b)]; w=e.sample(200000,replace=True,weights=e.k,random_state=1)
            for c in ks:
                v=(z.la-z.aa).values[i] if c=='u' else z[c].values[i]; r=(np.argsort(np.argsort(v+1e-9*np.arange(len(v))))+.5)/len(v); t=np.quantile(w[c],r)
                if c=='u': z.loc[i,'aa']=z.la.values[i]-t
                else: z.loc[i,c]=t
    return z
print('\nour balls through the fitted map, with inputs put on MLB\'s own spread')
for n,ks,l,by in (('as they are',[],1,0),('no lean, no scatter of the hitter\'s own',[],0,0),('bat',['ad'],1,0),('inside',['ins'],1,0),('turn',['u'],1,0),('bat, by speed',['ad'],1,1),('bat and inside',['ad','ins'],1,0),('all three',['ad','ins','u'],1,0),('all three, by speed',['ad','ins','u'],1,1),('all three, by speed, no lean',['ad','ins','u'],0,1)):
    z=put(ks,by) if ks else o; show(n,tell(X,z,front=False,rep=2,**(dict(lean=o.lean.values,wild=o.wild.values) if l else {})),m,n in('as they are','all three, by speed'))
