# 7b2f49 (718): the paper, on t15's own throws in every state; writes arms/t16f.json (no man's multiplier) and arms/t16.json.   python3 -I -W ignore fit49.py i|ii V1 V2
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib49 import *; from scipy.optimize import fsolve; from scipy.stats import norm
K,V1,V2=sys.argv[1],float(sys.argv[2]),float(sys.argv[3]); M,O=load49(['t15']); o=O['t15']; m=mlb49(); B={1:(FX,FX),2:(0,127.28),3:(-FX,FX),4:(0,0)}
b=o.cho.astype(int); L=np.full(len(o),np.nan)
for k,(u,v) in B.items(): L=np.where(b==k,np.hypot(o.sx_-u,o.sy_-v),L)
feet=np.hypot(o.sx_,o.sy_); forced2=(b==2)&(o.bases%2==1)&(o.outs<2)
draw=o.qm.isin(PS)&(b>0)&~forced2&((L>=22)|((b==2)&(o.nfed==1))); hd=o.hd_p.values; p0=np.where(draw,.00864*hd*L/100,0.)
f=(lambda x:V1*x**V2) if K=='i' else (lambda x:V2+2*norm.sf(1/np.maximum(1e-6,V1*x))); p1=np.where(draw,f(np.nan_to_num(L)/100)*hd,0.); cl=1.  # a misplayed ball is still thrown (check49.py)
n={p:(o.qm==p).values for p in PS}; g=(feet<45).values; D={}
for p in PS: print('replay check %-8s of 100: drawn %.3f, was %.3f'%(NP[p],100*(p0*cl)[n[p]].sum()/n[p].sum(),100*cntO(o,p,'throw').sum()/n[p].sum()))
mg=(m.end==1)&(m.home_ft<45); k=rate(cntM(m,1,'throw')*mg,mg.values,m.y.values); z=100*(p1*cl)[n[1]&g].sum()/(n[1]&g).sum(); by=k[0]/z; print('pitcher under 45 ft, all states: MLB %.2f (%.2f), form %.2f: x %.2f (%.2f)'%(k[0],k[1],z,by,k[1]/z)); pin=p1*np.where(n[1]&g,by,1)
for p in PS:
    a=rate(cntM(m,p,'throw'),(m.end==p).values,m.y.values); q=(pin*cl)[n[p]].sum()/n[p].sum(); e=np.hypot(a[1],100*np.sqrt(q/n[p].sum())); x=(100*q-a[0])/e; flag=abs(x)>2 and p!=1
    if flag: D[{3:'1B',4:'2B',5:'3B',6:'SS'}[p]]=round(a[0]/100/q,3)
    print('all states %-8s MLB %.2f (%.2f), paper %.2f, %+.1f errors %s'%(NP[p],a[0],a[1],100*q,x,'-> x %.2f'%(a[0]/100/q) if flag else ''))
ev=o.ev.values; dr=n[1]&(o.el==1).values; T=[]
for c in BD3: w=band(m,c)&(m.end==1).values; T.append(rate(cntM(m,1,'glove')*w,w,m.y.values))
s=lambda v:1/(1+np.exp(-(v[0]+v[1]*(ev-90)/10))); R=lambda v:[100*(s(v)*dr)[band(o,c)].sum()/(n[1]&band(o,c)).sum() for c in BD3]
v=fsolve(lambda v:[np.log(R(v)[0]/T[0][0]),np.log(max(R(v)[2],1e-6)/T[2][0])],[-4,-1.3]); print('pitcher fumble share: at %.3f, v %.3f; MLB %s; paper %s; share at 65, 85, 100: %s'%(v[0],v[1],' '.join('%.2f (%.2f)'%t[:2] for t in T),' '.join('%.2f'%r for r in R(v)),' '.join('%.3f'%(1/(1+np.exp(-(v[0]+v[1]*(e-90)/10)))) for e in (65,85,100))))
A=json.load(open(W+'arms/t15.json')); A['ERR.far']={'at':V1,'pow':V2} if K=='i' else {'q':V1,'floor':V2}; A['ERR.throwIn']={'ft':45,'by':round(by,3)}; A['BALL.misplay']['P']['err']={'at':round(v[0],3),'v':round(v[1],3)}
def put(nme):
    for f_ in (H+'/arms/%s.json'%nme,W+'arms/%s.json'%nme): json.dump(A,open(f_,'w'))
put('t16f'); A['ERR.throwBy']=D; put('t16'); print('multipliers',D)
