# 7b2f53 (721): part 2, the check on paper B (713's and 715's rows), then the fit of gap (late less read), lean and wait; part 3, the unfitted rows.   python3 -I -W ignore part2.py check | fit
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib53 import *
from scipy.optimize import least_squares
A='t16f'
def checkB(a):
    proof46(a); o=low(ours46(a)).reset_index(drop=True); P=chances(o,dict(split=json.load(open(W+'split44.json')),race=True,brake=20,look=.6,after=-.08,sure=1.1))
    for k in (1,2,3): o['p%d'%k]=P[k-1]
    r=runners(o,['p']); q=lambda z:'%.1f'%(100*z.p.mean()); print('%s paper B, by base, under 10 and 10 to 25: '%a+'; '.join('%d: %s %s'%(b,*(q(r[(r.b==b)&(r.la>=lo)&(r.la<hi)]) for _,lo,hi in LA[:2])) for b in (1,2,3)),'| second taken %s empty %s; third full %s not %s; first %s'%tuple(q(r[x]) for x in ((r.b==2)&r.f,(r.b==2)&~r.f,(r.b==3)&r.f,(r.b==3)&~r.f,r.b==1)))
class Paper:
    def __init__(s,a=A):
        o=s.o=low(ours46(a)).reset_index(drop=True); X=json.load(open(W+'split44.json')); M=lambda c:np.stack([o[c+str(k)].values for k in (1,2,3)],1); s.on=np.stack([o['on%d'%k].values for k in (1,2,3)],1).astype(bool); s.go=M('g')==1; s.run=s.on&~s.go
        s0,v0,v=M('s0'),M('v0'),M('v'); s.w0=split(X,s0,v); s.w1=back(dict(split=X),s0,v0,v); s.tc=o.tc.values[:,None]; s.fo=np.stack([forced(o,k) for k in (1,2,3)],1); s.low=(o.la.values<10)[:,None]
        h=M('rea')/2; s.cov=M('cov'); s.leg=s.cov-h; s.ft=s.tc+M('rel')+M('fly'); s.own=M('own'); late=~s.fo.copy(); late[:,0]=False; late[o.on1.values.astype(bool),:]=False; s.wt=late; s.v=v
    def p(s,x,one=True):
        gap,lean,wait=x[:3]; rel=x[3] if len(x)>3 else 0; L=s.fo&s.low; arr=np.where(L,s.w1+lean,s.w0); cov=np.where(s.wt,s.tc+wait+s.leg,s.cov); thr=np.maximum(s.ft+rel,cov); ball=np.minimum(s.own,thr)+gap+TAG; s.foot=s.own<thr; m=np.where(s.run,arr-ball,-99.); q=1/(1+np.exp(np.clip(-m/SD,-500,500)))
        if one: q=np.where(m>=m.max(1,keepdims=True),q,0)
        return np.where(s.run,q,0)
    def rows(s,x,**k):
        P=s.p(x,**k); d=s.o.copy()
        for i in (1,2,3): d['p%d'%i]=P[:,i-1]; d['run%d'%i]=s.run[:,i-1]
        d['st']=(d.on1*1+d.on2*2+d.on3*4).astype(int); r=runners(d,['p','run','v']); r['st']=d.st.reindex(r.i).values; return r[r.run.astype(bool)].reset_index(drop=True)
def sel(r,b,**k):   # the brief's cells, the same on both sides
    u=pd.Series(True,index=r.index) if b is None else r.b==b
    if 'f' in k: u&=r.f==k['f']
    if 'who' in k: u&=r.who.isin(k['who'])
    if 'la' in k: u&=(r.la>=k['la'][0])&(r.la<k['la'][1])
    if 'tc' in k: u&=(r.tc>=k['tc'][0])&(r.tc<k['tc'][1])
    return u.values
bi=lambda p,n:np.sqrt(np.maximum(p*(1-p),1e-9)/n)
PC=(((None,{}),),((2,dict(f=True,la=(-99,10),who=MID)),(2,dict(f=False,la=(-99,10),who=MID))),((2,dict(f=False,who=CORN)),(2,dict(f=False,who=MID))))
ROWS=[('first, under 10',1,dict(la=(-99,10))),('first, 10 to 25',1,dict(la=(10,25))),('second, under 10',2,dict(la=(-99,10))),('second, 10 to 25',2,dict(la=(10,25))),('third, under 10',3,dict(la=(-99,10))),('third, 10 to 25',3,dict(la=(10,25)))]+[('second, first %s, by %s'%(w,nm46[p]),2,dict(f=t,who=(p,))) for p in (3,4,6,5) for t,w in ((True,'taken'),(False,'empty'))]+[('first, .8 to 1.2 s in the air',1,dict(tc=(.8,1.2))),('first, by the first baseman',1,dict(who=(3,))),('first, by the first baseman, under 10',1,dict(who=(3,),la=(-99,10))),('third, full',3,dict(f=True)),('third, not full',3,dict(f=False))]
FALL=[('not forced, second and third alone, %s'%n,None,(lo,hi)) for n,lo,hi in BANDS]
def fit(pp,r0,pins,errs,z0,lo,hi,use=(0,1,2)):
    cells=[[sel(r0,b,**k) for b,k in c] for c in PC]; base=dict(one=True)
    def val(x):
        P=pp.p(x); q=P[r0.i.values,r0.b.values-1]; L=[q[c[0]].mean() for c in cells[:1]]+[q[c[0]].mean()-q[c[1]].mean() for c in cells[1:]]; return 100*np.array(L)
    return val,least_squares(lambda x:(val(x)-pins)/errs,z0,bounds=(lo,hi),diff_step=.01,x_scale=(.1,.1,.3))
if __name__=='__main__' and sys.argv[1]=='check': checkB('t14'); checkB('t16f')
if __name__=='__main__' and sys.argv[1]=='fit': exec(open(H53+'/fit53.py').read())
if __name__=='__main__' and sys.argv[1]=='second': exec(open(H53+'/second53.py').read())
