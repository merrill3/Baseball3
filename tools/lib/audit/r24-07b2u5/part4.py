# 7b2u5 part 4: what an arm would need, worked out on seasons already played (emu662.py's way; expected tries and outs, no draw of the dice). NOTHING here is an input.   python3 -W ignore part4.py > out/part4.txt
#   luck s, shift (seconds given to every runner, seen and true), judge (x today's misjudgment), pit (sd between pitchers in seconds, a fixed draw a pitcher-season, seen by the runner too). Level of tries set to MLB's.
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H,H+'/../r24-07b2u4']
from lib662 import *; from fit662 import lev,Sd,zmap; import itertools
DIR,S='/root/w/r663',(675,676,677,678); l=lev(7); ft=l['feet']; w=l['when']; A=Sd(l['luck']); Z=zmap(DIR,[7],S); rng=np.random.default_rng(6634)
def load(b):
    o=[]; q=[]
    for s in S:
        P=L._one('%s/r7-%d.st'%(DIR,s),s)[0]; m=(P.occ&2==0)&(P.occ&1>0) if b==1 else (P.occ&2>0); o.append(P[m&(P.saw>=0)][['y','p','occ','r%d'%b,'v%d'%b,'j%d'%b,'outs','left','lead','inn','saw','true','go','sb','cs']]); q.append(P[m&(P.occ==1 if b==1 else P.occ>0)][['y','r%d'%b]])
    d=pd.concat(o,ignore_index=True).rename(columns={'r%d'%b:'r','v%d'%b:'v','j%d'%b:'j'}); k=b-1; f=lambda x:np.log((c:=np.clip(x,.0005,.9995))/(1-c))*A; d['m']=f(d.true); d['e']=f(d.saw)-d.m; z=np.array([Z.get(i,0.) for i in zip(d.y,d.r)]); st=L.state(d.copy())
    d['tab']=np.array(w['outs'][k])[st.outs]*(np.array(w['score3'])[st.sc] if k else np.array(w['score'])[st.late,st.sc])*np.array(w['hand'][k])[st.left]*np.exp(l['green']*(d.v-27.5)+l['habit']*z); g,_=pd.factorize(d.p.astype(str)+'/'+d.y.astype(str)); h=rng.normal(0,1,g.max()+1); d['h']=h[g]; d['g']=g
    d['rk']=pd.factorize(d.r.astype(str)+'/'+d.y.astype(str))[0]; u=np.log(d.j/.12)/np.log(.8); d['T2']=ft*u+run(1.05-(.12+ft*(d.j-.12)),d.v); q=pd.concat(q); opp=q.groupby([('r%d'%b),'y']).size(); d['opp']=[opp.get(i,0) for i in zip(d.r,d.y)]; return d
D={b:load(b) for b in (1,2)}; R={b:D[b].groupby('rk').agg(v=('v','mean'),T2=('T2','mean'),opp=('opp','first'),y=('y','first')) for b in D}
MF={1:(.067,.68,.85),2:(.038,.78,.92)}; T={'foot':(-2.48,1.02),'out':(21.72,.62),'g1':(24.8,.9),'g2':(20.6,.8),'g3':(15.5,.7)}
# the chance the recorder calls true is by the arm as runners see it and an average pitch: what they don't see (the rest of the arm, the pitch thrown) is the played tries' own margins (rec663.js) less these, mean and spread
rc=pd.concat([pd.read_csv('%s/r7-%d.rc'%(DIR,s_),sep='\t',header=None) for s_ in S]); rc['m']=np.maximum(rc[7]+rc[8]+rc[9]+rc[10],rc[12])+rc[11]-rc[14]; HID={}
for b in D: a_=rc.m[rc[0]==b]; q_=D[b][(D[b].sb+D[b].cs>0)&(D[b].go>0)].m; HID[b]=(a_.mean()-q_.mean(),max(a_.var()-q_.var(),0)**.5)
def go(b,luck,shift,judge,pit,mn=None):
    d=D[b]; r,m0,f0=MF[b]; mn=m0 if mn is None else mn; f0=max(f0,mn+.1); s=Sd(luck); m=d.m+shift+pit*d.h; seen=1/(1+np.exp(-(m+judge*d.e)/s)); tr=1/(1+np.exp(-(m+HID[b][0])/Sd((luck**2+HID[b][1]**2)**.5))); g=np.where(seen<mn,0,r*np.minimum(1,(seen-mn)/(f0-mn)))*d.tab; return g.values,(g*(1-tr)).values,g.sum()
BASE0={b:go(b,l['luck'],0,1,0)[2] for b in (1,2)}
BASE={b:x/100*R[b].opp.sum() for b,x in ((1,100*2894/142931),(2,100*466/107285))}   # the level of tries: MLB's of opportunities (661)
def rows(b,*a):
    g,o,t=go(b,*a); n=len(R[b]); e=R[b].assign(t=np.bincount(D[b].rk,g,n)*BASE[b]/t,k=np.bincount(D[b].rk,o,n)*BASE[b]/t); e=e[e.t>.05]; x=dict(tries=t/BASE0[b],out=100*e.k.sum()/e.t.sum()); q=resid(e,'T2',e.t); y=100*e.k/e.t; x['foot']=(e.t*q*y).sum()/(e.t*q*q).sum(); V=np.column_stack([np.ones(len(e)),e.v-27.5,e.T2-e.T2.mean()]); 
    f=e.assign(q=q)[(e.t>=5) if b==1 else (e.t>=3)].sort_values('q'); i=np.minimum((f.t.cumsum()/f.t.sum()*3).astype(int),2)
    for k in range(3): x['g%d'%(k+1)]=100*f.k[i==k].sum()/f.t[i==k].sum()
    Q=e[e.opp>=162]; c=np.digitize(Q.v,np.quantile(R[b].v[R[b].opp>=162],[1/3,2/3])); 
    for k in range(3): x['s%d'%(k+1)]=100*Q.t[c==k].sum()/max(1,R[b].opp[(R[b].opp>=162)&(np.digitize(R[b].v,np.quantile(R[b].v[R[b].opp>=162],[1/3,2/3]))==k)].sum())
    N=D[b].g.max()+1; pt=np.bincount(D[b].g,g,N)*BASE[b]/t; po=np.bincount(D[b].g,o,N)*BASE[b]/t; h=np.zeros(N); h[D[b].g]=D[b].h; mm=np.average(h,weights=pt); x['pitcher']=((pt*(h-mm)*(100*po/np.maximum(pt,1e-9))).sum()/(pt*(h-mm)**2).sum()/a[3]*.044 if a[3] else np.nan); return x
def one(a): return a,rows(1,*a)
def line(a,x): z={k:(x[k]-T[k][0])/T[k][1] for k in T}; y=rows(2,*a); return ' %.3f %+.3f %.2f %.2f%s | x%.2f | %5.1f | %+.1f | %.1f %.1f %.1f | %.2f %.2f %.2f | %s | %s | %.1f, x%.2f'%(*a[:4],'' if len(a)<5 else ' min %.2f'%a[4],x['tries'],x['out'],x['foot'],x['g1'],x['g2'],x['g3'],x['s1'],x['s2'],x['s3'],'%+.1f'%x['pitcher'] if a[3] else ' - ','%.1f'%max(abs(v) for v in z.values()),y['out'],y['tries'])
if __name__=='__main__':
    HD=' luck shift judge pit | tries at the same rate, x now | outs of 100 | a lasting foot | thirds by gain | tries thirds of speed, level set | a foot of the pitcher\'s | worst row in MLB\'s errors | THIRD: outs of 100, tries x now'
    print('what the runner does not see on a try, mean and sd, s: second %+.3f %.3f, third %+.3f %.3f; played: out of 100 21.3 and 25.4'%(*HID[1],*HID[2])); print('MLB: outs 21.7 (.6), a foot -2.5 (1.0), thirds 24.8 20.6 15.5 (.9 .8 .7), tries thirds .67 1.81 3.78, a pitcher\'s foot -4.0 (.9); third 19.1 of 100\n'+HD); a=(l['luck'],0,1,0); print(line(a,rows(1,*a))+'   <- the arm as it is')
    G=list(itertools.product((.08,.12,.16,.2,.25,.3),(-.03,0,.03,.06,.09,.12,.15,.18),(.4,.6,.8,1.),(0,.02,.04)))
    with Pool(4) as p: z=list(p.map(one,G,chunksize=8))
    sc=lambda x:max(abs(x[k]-T[k][0])/T[k][1] for k in T); z.sort(key=lambda t:sc(t[1])); ok=[t for t in z if sc(t[1])<=1]; print('\nsets worked out %d; every one of the five rows within one error: %d; within two: %d\nthe best seven:'%(len(z),len(ok),sum(sc(x)<=2 for _,x in z)))
    for a,x in z[:7]: print(line(a,x))
    print('the best at each luck:'); 
    for k in (.08,.12,.16,.2,.25,.3): t=[t for t in z if t[0][0]==k][0]; print(line(*t))
    print('one thing at a time, from the best:'); a0,_=z[0]
    for i,v in ((0,.16),(1,0),(2,1.)): a=list(a0); a[i]=v; print(line(tuple(a),rows(1,*a)))
    F=[(a,b,c,d) for a in (.2,.22,.24,.26,.28,.3) for b in (.04,.05,.06,.07,.08,.09,.1,.11) for c in (.4,.7,1.) for d in (.02,.04)]
    with Pool(4) as p: f=list(p.map(one,F,chunksize=8))
    f.sort(key=lambda t:sc(t[1])); print('a finer look, %d sets: every row within one error %d, within 1.5 %d, within two %d; the best three:'%(len(f),*[sum(sc(x)<=q for _,x in f) for q in (1,1.5,2)]))
    for a,x in f[:3]: print(line(a,x))
