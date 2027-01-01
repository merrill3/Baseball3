# 7b2f49 (718): part 3 beyond read47.py's table: throws with men on and off, by length, the long throws' share, gone to second by man, runs after an error, late wild throws.   python3 -I -W ignore read49.py ARM ..
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib49 import *
A=sys.argv[1:]; M,O=load49(A); m=mlb49()
for t,f in (('men on',lambda d:(d.bases>0).values),('nobody on',lambda d:(d.bases==0).values)):
    for p in PS: show('own throw, %s %s'%(t,NP[p]),*row(M,O,p,'throw',sm=f))
t=thrM(m); t['w']=1.; t=scaled(t[t.end>1]); Z={a:thrO(o) for a,o in O.items()}; cs=[lambda q,i=i:(q.len>=LB_[i])&(q.len<LB_[i+1]) for i in range(8)]
T=rt(t,[c(t) for c in cs]); S={a:rt(z[z.end>1],[c(z[z.end>1]) for c in cs]) for a,z in Z.items()}
for i,l in enumerate(LN): show('of 100 throws, %s ft'%l,T[i][1:],{a:s[i][1:] for a,s in S.items()})
q={a:z[z.end>1] for a,z in Z.items()}; f=lambda d:100*(d.w*d.wild*(d.len>=120)).sum()/(d.w*d.wild).sum(); g=lambda d:100/max(1,d.wild.sum())**.5*.5; print('wild throws from 120 ft up, of 100 wild: MLB %.1f (%.1f) | '%(f(t),g(t))+' | '.join('%s %.1f (%.1f)'%(a,f(d),g(d)) for a,d in q.items()))
mw=sum(x*T[i][1] for i,x in enumerate([t.w[c(t)].sum()/t.w.sum() for c in cs])); print('all lengths: MLB %.2f; on MLB lengths: '%mw+' | '.join('%s %.2f (as played %.2f)'%(a,sum(t.w[c(t)].sum()/t.w.sum()*S[a][i][1] for i,c in enumerate(cs)),100*q[a].wild.mean()) for a in A))
h=m.home_ft<45; k=rate(cntM(m,1,'throw')*h,(h&(m.end==1)).values,m.y.values); show('pitcher under 45 ft',k,{a:(lambda h:rate(cntO(o,1,'throw')*h,((o.qm==1)&h).values,o.y.values))(np.hypot(o.sx_,o.sy_)<45) for a,o in O.items()}); h=~h; k=rate(cntM(m,1,'throw')*h,(h&(m.end==1)).values,m.y.values); show('pitcher 45 ft up',k,{a:(lambda h:rate(cntO(o,1,'throw')*h,((o.qm==1)&h).values,o.y.values))(np.hypot(o.sx_,o.sy_)>=45) for a,o in O.items()})
F=lambda d:((d.bases%2==1)&(d.outs<2)).values
for p in PS: print('gone to second of 100, forced, %s: '%NP[p]+' | '.join('%s %.1f'%(a,100*(o.cho[F(o)&(o.qm==p).values]==2).mean()) for a,o in O.items()))
print('wild throws to first with the batter ahead of the ball, share: '+' | '.join('%s %.1f'%(a,100*((z.tb_p<z.t1)&z.wild).sum()/z.wild.sum()) for a,z in Z.items()))
