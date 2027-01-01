# 7b2f46 (715): part 3, one paper fit: a start back for a forced runner and one for a runner who isn't, sharing `sure`; no tag seconds; the covering man starts no sooner than the catch.   python3 -I -W ignore part3.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib46 import *
proof46(); m=runners(low(mlb44())); o=low(ours46('t14')).reset_index(drop=True); X=json.load(open(W+'split44.json')); base=dict(split=X,race=True,brake=20,look=.6)
q=lambda v:' '.join('%.2f'%x for x in np.nanquantile(v,[.1,.5,.9])); lib44.TAG=0.
for k in (1,2,3):
    h=o['rea%d'%k]/2; c=np.maximum(h,o.tc)+o['cov%d'%k]-h; o['thr%d'%k]=np.maximum(o.tc+o['rel%d'%k]+o['fly%d'%k],c); print('the ball at %d after the catch, covering man starting at the catch: %s'%(k,q(np.minimum(o['thr%d'%k],o['own%d'%k])-o.tc)))
o['n']=0; r=runners(o); ix=r.i.values; bb=r.b.values-1
def prob(a,u): return chances(o,dict(base,after=a,**({'sure':u} if u<99 else {})))[bb,ix]
PIN={}
for f,w in ((True,'forced'),(False,'unforced')):
    x=m[m.f==f]; E=[[a,b] for _,a,b in BANDS]; i=0
    while i<len(E):
        k=((x.tc>=E[i][0])&(x.tc<E[i][1])).sum()
        if k<60 and len(E)>1: j=i+1 if i+1<len(E) else i-1; lo,hi=min(i,j),max(i,j); E[lo:hi+1]=[[E[lo][0],E[hi][1]]]; i=0
        else: i+=1
    PIN[f]=[]
    for a,b in E:
        y=x[(x.tc>=a)&(x.tc<b)]; s=sh(y); u=((r.f==f)&(r.tc>=a)&(r.tc<b)).values; PIN[f].append((s[0],s[1],u)); print('PIN %s %s to %s: MLB %.1f (%s) %.1f of %d; ours %d runners'%(w,max(a,0),b,s[0],f0(s[2]),s[1],len(y),u.sum()))
mis=lambda p,f:sum((100*p[u].mean()-t)**2/(e**2+100*p[u].mean()*(100-100*p[u].mean())/u.sum()) for t,e,u in PIN[f])
Ga=np.round(np.arange(-.4,1.01,.04),2); R=[]
for u in list(np.round(np.arange(.9,2.01,.1),1))+[99]:
    ps=[prob(a,u) for a in Ga]; b=[min((mis(p,f),a) for p,a in zip(ps,Ga)) for f in (True,False)]; R.append((b[0][0]+b[1][0],u,b[0][1],b[1][1],b[0][0],b[1][0]))
print('by `sure` (misfit; forced, unforced): '+'; '.join('%s: %.1f; %+.2f, %+.2f'%(z[1],z[0],z[2],z[3]) for z in R)); z=min(R); print('FIT: forced %+.2f s, unforced %+.2f s, sure %s, misfit %.1f (forced %.1f, unforced %.1f)'%(z[2],z[3],z[1],z[0],z[4],z[5])); print('STOP RULE:','passes' if all(0<=a<=.6 for a in z[2:4]) else 'TRIPPED')
r['p']=np.where(r.f,prob(z[2],z[1]),prob(z[3],z[1])); print('the bands: '+'; '.join('%s %s'%(w,' '.join('%.1f for %.1f'%(100*r.p[u].mean(),t) for t,e,u in PIN[f])) for f,w in ((True,'forced'),(False,'unforced'))))
def line(n,a,y):
    s=sh(y); v=100*a.p.mean(); e=np.hypot(s[1],np.sqrt(v*(100-v)/len(a))); print('  %-24s %.1f for %.1f (%.1f), %+.1f errors, of %d and %d%s'%(n,v,s[0],s[1],(v-s[0])/e if e else 0,len(a),len(y),'' if len(y)>=30 else ' (few: not ruled on)'))
print('NOT FITTED: paper for MLB')
for b in (1,2,3):
    for n,lo,hi in LA[:2]: line('base %d, %s'%(b,n),r[(r.b==b)&(r.la>=lo)&(r.la<hi)],m[(m.b==b)&(m.la>=lo)&(m.la<hi)])
for b,f,n in ((2,True,'second, first taken'),(2,False,'second, first empty'),(3,True,'third, bases full'),(3,False,'third, not full')): line(n,r[(r.b==b)&(r.f==f)],m[(m.b==b)&(m.f==f)])
for b in (1,2):
    for p in (1,3,4,6,5): line('base %d by %s'%(b,nm46[p]),r[(r.b==b)&(r.who==p)],m[(m.b==b)&(m.who==p)])
print('WHAT CANCELS INSIDE A PIN (added after the rows were seen): paper for MLB (error), runners')
for f,w in ((True,'forced'),(False,'unforced')):
    for a,b in (BANDS[0][1:],BANDS[1][1:],BANDS[2][1:]) if f else ((0,1.2),(1.2,99)):
        L=[]
        for k in (1,2,3):
            x,y=r[(r.b==k)&(r.f==f)&(r.tc>=a)&(r.tc<b)],m[(m.b==k)&(m.f==f)&(m.tc>=a)&(m.tc<b)]
            if len(x) and len(y): s=sh(y); L.append('base %d %.1f for %.1f (%.1f), %d and %d'%(k,100*x.p.mean(),s[0],s[1],len(x),len(y)))
        print('  %s %s to %s: %s'%(w,a,b,'; '.join(L)))
