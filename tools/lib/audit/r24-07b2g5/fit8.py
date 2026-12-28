# 7b2g5 parts 3 and 4: which words make a touched ball foul. Our swings (seeds 116 to 119) sent through the glance (hit.keep, graze) and the steer rule again, in numpy; fitted on foul or fair by turn and depth, and by height and side, on MLB's even games of 2024-25. Never on where fair balls land.   UN=share|back python -W ignore fit8.py NAME WORDS   (keep,graze,under,topped,bat,sd,lost,turned,at,sturned,inside,A; wide: keep's two widths; lean, lean1: how much farther a ball stays in front for each 10 degrees the bat points to the pull side, a ball met under / over it: two numbers or one)
from s8 import *; UN=os.environ.get('UN','share'); TOT=float(os.environ.get('TOT','0')); DIR=float(os.environ.get('DIR','0')); LAU=float(os.environ.get('LAU','0')); K0=list(G8['SWING.hit.keep'])+[0.,0.]; NK=int(os.environ.get('NK','0')); UB=[-45,-30,-20,-10,0,10,20,30,45,60]; DB=[17,23,30,38,46]; ZB=[1.9,2.9]; SB=[-.6,-.2,.2,.6]
def ready(x,n=260000,s=1):
    x=x[np.isfinite(x.x)].sample(min(n,len(x)),random_state=s).reset_index(drop=True); r=np.random.default_rng(s); l,e=met(x); g=x.r.values==1; rat=x.ev.values/e; b=np.digitize(x.x*HR,np.arange(-2.4,2.5,.3)); rr=rat.copy()
    for i in np.unique(b[g]): q=rat[(b==i)&~g]; rr[(b==i)&g]=q[r.integers(0,len(q),((b==i)&g).sum())] if len(q)>30 else .5
    x['ml'],x['me'],x['eu']=l,e,np.maximum(20,e*rr); x['lu']=np.clip(l,-89,89); D=dict(roll=r.normal(size=len(x)),z=draws(len(x),s+3),rd=r.uniform(-.5,.5,len(x))); D['caught']=caught(x,sent(x,D,ST0,K0,15.)[1]); return x,D
def sent(x,D,C,K,gz):   # the chance of a glance; where the rest land; launch as recorded, glanced and not
    g=np.where(abs(x.ml.values)>=90,1.,glance(K,x.x.values,x.ad0.values)); lost=np.clip(1-x.eu.values/(1.23*x.bat0.values+.2116*x.v.values),0,.7); I=dict(ad=x.ad0.values,aa=x.climb.values,la=x.lu.values,ev=x.eu.values,lost=lost,ins=x.ins.values,R=x.R.values.astype(bool)); z=(D['z'][0]*x.wild.values,)+D['z'][1:]; p=lawL(C,I,z,G8.get('SWING.pathPull',PP)*x.path.values)
    roll=np.cos((np.clip(TL[0]-TL[1]*(x.z.values-2.25),15,45)+D['roll']*gz)*RAD); lg=np.arcsin(np.clip(np.sin(x.ml.values*RAD)*roll,-1,1))/RAD; return g,p,lg
PP=1.938; TL=json.load(open('/root/w/tilt.json')) if os.path.exists('/root/w/tilt.json') else None
LB_=[-20,0,10,20,30,40,50,60,70]; EV_=[60,70,80,90,100]
def caught(x,p):   # a ball past a line that is caught is a ball in play, in MLB's files and in the game: the game's own rate, by launch, exit speed and side, against the replay's balls past a line
    f=lambda l,e,q:(np.digitize(l,LB_)*6+np.digitize(e,EV_))*2+(q>0); u=(x.r>1).values; i=f(x.lu.values,x.eu.values,p); j=f(x.lu.values,x.eu.values,x.land.fillna(0).values); a=np.bincount(j[u&(x.c==2).values&(abs(x.land)>45).values],minlength=120); b=np.bincount(i[u&(abs(p)>45)],minlength=120); return np.where(b>15,np.minimum(1,a/np.maximum(b,1)),0),f
def past(x,D,p): t,f=D['caught']; return (abs(p)>45)*(1-t[f(x.lu.values,x.eu.values,p)])
def cells(u,front,z,ins,foul,w,uw=None):   # three tables of shares, each inside its depth (or place)
    d=np.digitize(front,DB); a=np.zeros((6,11,2)); i=np.digitize(u,UB); np.add.at(a,(d,i,0),w*foul); np.add.at(a,(d,i,1),w*(1-foul)); h=np.digitize(z,ZB); b=np.zeros((6,3,2)); np.add.at(b,(d,h,0),w*foul); np.add.at(b,(d,h,1),w*(1-foul)); s=np.digitize(ins,SB); c=np.zeros((6,5,2)); np.add.at(c,(d,s,0),w*foul); np.add.at(c,(d,s,1),w*(1-foul)); return a,b,c
def mlbc(m):   # MLB's table; fouls with no launch read are shared out among the read fouls met at the same depth and climb (UN=share), or all put past the edge of the turn (back)
    m=m[(m.c>0)]; no=m.la.isna().values; f=(m.c==1).values; g=np.digitize(m.front,DB)*8+np.digitize(m.aa,[-4,2,10,17,24]); w=np.ones(len(m))
    if UN=='share':
        A_,B_=np.bincount(g[f],minlength=60),np.bincount(g[f&~no],minlength=60); w[f]=(A_/np.maximum(B_,1))[g[f]]; k=~no; u=(m.la-m.aa).values
    else: k=np.ones(len(m),bool); u=(m.la-m.aa).values; u=np.where(no,np.where(np.random.default_rng(1).random(len(m))<.5,-60,70),u)
    return cells(u[k],m.front.values[k],m.z.values[k],m.ins.values[k],f[k]*1.,w[k])
def oursc(x,D,C,K,gz):
    g,p,lg=sent(x,D,C,K,gz); line=past(x,D,p); aa=x.aa.values; o=[cells(lg+D['rd']-aa,x.front.values,x.z.values,x.ins.values,np.ones(len(x)),g),cells(x.lu.values+D['rd']-aa,x.front.values,x.z.values,x.ins.values,line,1-g)]; return [a+b for a,b in zip(*o)]
def make(v,W):
    C=json.loads(json.dumps(ST0)); K=list(K0); gz=15.; k=0
    for w in W:
        if w=='keep': K[:5]=[v[0+k]]+[float(np.exp(q)) for q in v[k+1:k+5]]; k+=5
        elif w=='wide': K[1]=float(np.exp(v[k])); K[3]=float(np.exp(v[k+1])); k+=2
        elif w=='lean': K[5],K[6]=float(v[k]),float(v[k+1]); k+=2
        elif w=='leanu': K[5]=float(v[k]); k+=1
        elif w=='lean1': K[5]=K[6]=float(v[k]); k+=1
        elif w=='graze': gz=v[k]; k+=1
        elif w=='at': C['stray']['at']=float(v[k]); k+=1
        elif w=='sturned': C['stray']['turned']=float(v[k]); k+=1
        else: C[w]=float(v[k]); k+=1
    return C,K,gz
def start(W):
    v,h=[],[]
    for w in W:
        if w=='keep': v+=[K0[0]]+list(np.log(K0[1:5])); h+=[.05]+[.08]*4
        elif w=='wide': v+=[np.log(K0[1]),np.log(K0[3])]; h+=[.05,.05]
        elif w=='lean': v+=[0.,0.]; h+=[.03,.03]
        elif w in('lean1','leanu'): v+=[0.]; h+=[.03]
        elif w=='graze': v+=[15.]; h+=[2.]
        elif w=='at': v+=[ST0['stray']['at']]; h+=[.3]
        elif w=='sturned': v+=[ST0['stray']['turned']]; h+=[.3]
        else: v+=[ST0[w]]; h+=[dict(sd=.06,lost=.2,turned=.2,topped=.04,under=.05,inside=.8,bat=.07,A=.7)[w]]
    return np.array(v,float),np.array(h)
def res(O,T_):
    r=[]
    for o,t,W_ in zip(O,T_,(1.,1.5,1.)): n=t.sum((1,2),keepdims=True); a=t/n; b=o/o.sum((1,2),keepdims=True); r.append((np.sqrt(W_)*(b-a)/np.sqrt(a+.003)*np.sqrt(n/n.sum())*100).ravel())
    return np.concatenate(r)
GB=[(-90,9),(10,24),(25,90)]; EB=[(85,200),(20,84.5)]
def dirs(la,ev,R,p,w):   # where the fair ones land, launch thirds by speed by hand
    o=[]
    for lo,hi in GB:
        for a,b in EB:
            for r in (True,False): i=(la>=lo)&(la<=hi)&(ev>=a)&(ev<=b)&(R==r)&(abs(p)<=45); h=np.histogram(p[i],np.arange(-45,46,5),weights=w[i])[0]; o.append((h/h.sum(),h.sum()))
    return o
def dirT(m): m=m[m.land.notna()]; return dirs(m.la.values,m.ev.values,m.R.values.astype(bool),m.land.values,np.ones(len(m)))
def dres(O,T_): N=sum(n for _,n in T_); return np.concatenate([np.sqrt(DIR)*(o[0]-t[0])/np.sqrt(t[0]+.003)*np.sqrt(t[1]/N)*100 for o,t in zip(O,T_)])
LE=[-90,-40,-30,-20,-10,0,10,15,20,25,30,35,40,50,60,91]
def lau(l,fr_,w):   # fair balls' launch, in three depths (LAU: added after the first candidate's read, where launch broke)
    return [np.histogram(l[g],LE,weights=w[g])[0] for g in (fr_<27,(fr_>=27)&(fr_<36),fr_>=36)]
def lres(O,T_): N=sum(t.sum() for t in T_); W=sum(o.sum() for o in O); return np.concatenate([np.sqrt(LAU)*(o/W-t/N)/np.sqrt(t/N+.001)*100 for o,t in zip(O,T_)])
def foulby(t): return 100*t[...,0]/t.sum(-1)
BB=mlb(); M=mlbs(); GM=M.game_pk.values%2
if __name__=='__main__':
    NM,WD=AR7[1],[w for w in AR7[2].split(',') if w!='-']; x,D=ready(our8(seeds=(116,117,118,119))); TT=mlbc(M[(M.yr<2026)&(GM==0)]); v,h=start(WD); DT=dirT(BB[(BB.yr<2026)&(BB.game_pk%2==0)]) if DIR else None
    def F(v):
        a=make(v,WD); O=oursc(x,D,*a); r=[res(O,TT)]
        if TOT: r.append([TOT*(100*O[0][...,0].sum()/O[0].sum()-100*TT[0][...,0].sum()/TT[0].sum())])
        if DIR: g,p,_=sent(x,D,*a); r.append(dres(dirs(x.lu.values,x.eu.values,x.R.values.astype(bool),p,1-g),DT))
        if LAU: g,p,_=sent(x,D,*a); r.append(lres(lau(x.lu.values+D['rd'],x.front.values,(1-g)*(1-past(x,D,p))),LT))
        return np.concatenate(r)
    q_=M[(M.yr<2026)&(GM==0)&(M.c==2)&M.la.notna()]; LT=lau(q_.la.values+.0,q_.front.values,np.ones(len(q_)))
    f=F(v); f0=f@f; mu=.02
    for it in range(12 if WD else 0):
        J_=np.column_stack([(F(v+np.eye(len(v))[i]*h[i])-F(v-np.eye(len(v))[i]*h[i]))/2 for i in range(len(v))]); A=J_.T@J_; ok=0
        for _ in range(6):
            s=np.clip(-np.linalg.solve(A+mu*np.diag(np.diag(A)+1e-6),J_.T@f),-3,3); n=v+s*h; fn=F(n)
            if fn@fn<f@f: ok=1; break
            mu=mu*5+.01
        if not ok: break
        d=f@f-fn@fn; v,f=n,fn; mu/=4
        if d<.002*(f@f): break
    C,K,gz=make(v,WD); json.dump(dict(steer=C,keep=[float(q) for q in K],graze=float(gz)),open(ME8+'/out/w-%s.json'%NM,'w')); O=oursc(x,D,C,K,gz)
    print('\n#### %s: left over %.0f to %.0f | keep %s graze %.0f |'%(NM,f0,f@f,T(K,'%.3f'),gz),{w:round(C['stray'][{'at':'at','sturned':'turned'}[w]] if w in('at','sturned') else C[w],3) for w in WD if w not in('keep','graze','wide','lean','lean1','leanu')})
    g,p,_l=sent(x,D,C,K,gz); print('  fouls of 100 touched %.1f; glanced %.1f'%(100*(g+(1-g)*past(x,D,p)).mean(),100*g.mean()),'| MLB %s'%T([100*(q.c==1).mean() for q in (M[(M.yr==y)&(M.c>0)] for y in (2024,2025,2026))],'%.1f'))
    for l,k in (('odd 24-25',(M.yr<2026)&(GM==1)),('2026',M.yr==2026)):
        Q=mlbc(M[k]); print('  %-10s left over %.0f | foul by depth MLB %s less %s | by height, low mid high'%(l,(res(O,Q)**2).sum(),T(foulby(Q[1].sum(1)),'%.0f'),T(foulby(O[1].sum(1))-foulby(Q[1].sum(1)),'%+.1f')),' / '.join(T((foulby(O[1])-foulby(Q[1]))[:,j],'%+.0f') for j in range(3)),'| by turn',T(foulby(O[0].sum(0))-foulby(Q[0].sum(0)),'%+.0f'))
    fr=1-g; import warnings
    for b,(lo,hi) in BL.items():
        for R in (True,False):
            i=(x.lu.values.round()>=lo)&(x.lu.values.round()<=hi)&(abs(p)<=45)&(x.R.values==R)&(x.eu.values>=85); h_=H(p[i],fr[i]); print('   %s %s, 85 up, wrong 5 degrees: %s'%(b,'R' if R else 'L',T([abs(h_-H(sel(BB[BB.yr==y],b,'85 up',R).land)).sum()/2 for y in (2024,2025,2026)],'%.0f')),end=' |')
    print()
    LB=[-20,0,10,25,40,60]; q=lambda l,w:T(100*np.bincount(np.digitize(l,LB),w,7)/w.sum(),'%.1f'); fw=fr*(1-past(x,D,p)); print('  fair balls by launch (-20 0 10 25 40 60) ours %s was %s'%(q(x.lu.values+D['rd'],fw),q(x.la0.values[x.c==2],np.ones((x.c==2).sum()))),'MLB',' / '.join(q(m.la.values,np.ones(len(m))) for m in (M[(M.yr==y)&(M.c==2)&M.la.notna()] for y in (2024,2025,2026))))
