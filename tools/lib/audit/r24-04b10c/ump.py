# 4b10c part 2: the umpire's edges, each with its own place and softness, fitted to MLB's calls on taken pitches; by year and together.   python3 ump.py CACHE [ARM.json]   (writes PITCH.callAt into ARM.json)
from eyes import *; from scipy.optimize import minimize
EB=[-6,-4,-3,-2,-1,0,1,2,3,5]
def dist(d,raw=False):
    "feet outside each called edge of the box: sides, low, high (each batter's own zone, or one for all)"
    b,t=(1.6,3.5) if raw else (d.sz_bot.values-.12,d.sz_top.values+.12); return np.abs(d.x.values)-.83,b-d.z.values,d.z.values-t
def prob(D,b,k,q): c=q[6]*b+q[7]*k; r=q[8]; o=sum(np.exp(np.clip((D[i]-q[2*i]-c)/q[2*i+1]/r,-40,40)) for i in range(3))**r; return 1/(1+o)
def today(D,b,k): a=D[0]; u=np.maximum(D[1],D[2]); r=.4375; e=np.where((a>-r)&(u>-r),np.hypot(np.maximum(a+r,0),np.maximum(u+r,0))-r,np.maximum(a,u)); return 1/(1+np.exp((e-.0054-.0155*b+.0447*k)/.085))
def fit(d,raw=False,q0=(0,.07,0,.08,0,.08,.01,-.04,1.5)):
    D=dist(d,raw); y=d.cs.values; b,k=d.b.values,d.s.values; m=np.maximum(np.maximum(D[0],D[1]),D[2]); w=(m>-.7)&(m<.7); D=[x[w] for x in D]; y,b,k=y[w],b[w],k[w]
    f=lambda q:-np.mean(np.where(y>0,np.log(np.clip(prob(D,b,k,q),1e-4,1)),np.log(np.clip(1-prob(D,b,k,q),1e-4,1)))); return minimize(f,np.array(q0),method='L-BFGS-B',bounds=[(-.3,.3),(.02,.3)]*3+[(-.1,.1)]*2+[(1,6)]).x
def curves(d,ps,raw=False):
    "called strikes % by inches from the edge, 524a's reading: sides (.95 ft), low, high; each of ps, and the takes"
    D=dist(d,raw); mid=(d.sz_top+d.sz_bot).values/2 if not raw else 2.55; out={}
    for n,e,m in (('sides',D[0]-.12,np.abs(d.z.values-mid)<.5),('low',D[1],np.abs(d.x.values)<.6),('high',D[2],np.abs(d.x.values)<.6)):
        i=np.digitize(e[m]*12,EB)-1; j=(i>=0)&(i<9); c=np.bincount(i[j],minlength=9); out[n]=[100*np.bincount(i[j],p[m][j],9)/np.maximum(c,1) for p in ps]+[c]
    return out
if __name__=='__main__':
    d=load(sys.argv[1]); d=d[d['take']&d.sz_top.gt(0)].reset_index(drop=True); d['year']=d.y; ys=sorted(d.y.unique()); R={}
    print('fitted, inches: sides out, soft | low out, soft | high out, soft | a ball, a strike | corner'); f=lambda q:' | '.join('%+.2f %.2f'%(12*q[2*i],12*q[2*i+1]) for i in range(4))+' | corner %.2f'%q[8]
    for y in ys: R[y]=fit(d[d.y==y]); print('  %d'%y,f(R[y]))
    q=fit(d); r=fit(d,True); print('  all ',f(q)); print('  all, on raw heights',f(r)); [print('  %d, on raw heights'%y,f(fit(d[d.y==y],True))) for y in ys]
    print('  MLB\'s zones with the ball, bottom and top, ft: %.3f %.3f (ours 1.6, 3.5)'%(d.sz_bot.mean()-.12,d.sz_top.mean()+.12)); D=dist(d); P=prob(D,d.b.values,d.s.values,q); print('called strikes % by inches from the edge (- inside):',' '.join('%d:%d'%(a,b) for a,b in zip(EB,EB[1:])))
    for n,c in curves(d,[d.cs.values,P,today(D,d.b.values,d.s.values)]).items(): print(' ',n,'MLB / fitted / today''s:',' '.join('%.0f/%.0f/%.0f'%v for v in zip(*c[:3])),'|',' '.join('%d: %s'%(y,' '.join('%.0f'%v for v in curves(e,[e.cs.values])[n][0])) for y in ys for e in [d[d.y==y].reset_index(drop=True)]))
    D=dist(d,True); 
    for n,c in curves(d,[d.cs.values,prob(D,d.b.values,d.s.values,q),prob(D,d.b.values,d.s.values,r),today(D,d.b.values,d.s.values)],True).items(): print('  raw',n,'MLB / fitted / fitted raw / today''s:',' '.join('%.0f/%.0f/%.0f/%.0f'%v for v in zip(*c[:4])))
    print('strikes a 100 takes: MLB %.2f | on raw heights: fitted %.2f, fitted raw %.2f, today %.2f'%(100*d.cs.mean(),100*prob(D,d.b.values,d.s.values,q).mean(),100*prob(D,d.b.values,d.s.values,r).mean(),100*today(D,d.b.values,d.s.values).mean()))
    if len(sys.argv)>2: q=[round(float(v),4) for v in r]; json.dump({'PITCH.callAt':{'side':q[0:2],'low':q[2:4],'high':q[4:6],'ball':q[6],'strike':q[7],'corner':q[8]}},open(sys.argv[2],'w'))
