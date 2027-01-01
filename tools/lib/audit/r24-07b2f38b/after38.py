# 7b2f38b (707b): written AFTER read38's rows were seen: the feed's errors by man with their errors and by state; why under MLB's; the men together.   python3 -I -W ignore after38.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib38b import *
AR=['t12b','t13']; proof(AR); M=mlb38(); m6=mlb26(); O={a:ours38(m6,a) for a in AR}; T=O['t13']; pe=lambda k,n:(100*k/n,100*np.sqrt(k)/n)
F4=(3,4,5,6)
for lab,sm in (('all states',lambda d:d.bases>=0),('first only',lambda d:d.bases==1),('other men on',lambda d:d.bases.isin([3,5,7]))):
    for t,ps in (('first',(3,)),('second',(4,)),('third',(5,)),('short',(6,)),('the four',F4),('pitcher',(1,))):
        a=pe((M.ch.isin(ps)&(M.kind==1)&sm(M)).sum(),M.end.isin(ps).sum()); b=pe((T.qe.isin(ps)&(T.q0==1)&sm(T)).sum(),T.qm.isin(ps).sum()); print('feed errors of 100 balls had, %s, %s: MLB %.2f (%.2f) | t13 %.2f (%.2f): %+.2f, %.1f errors'%(lab,t,*a,*b,b[0]-a[0],(b[0]-a[0])/np.hypot(a[1],b[1])))
g=T[(T.bases==1)&(T.outs<2)&T.end.isin(F4)&T.went&(T.qo==0)]; print('the four, first only: failures %d, flat %d, of those with an error %.1f; races lost %d'%(len(g),(g.q0==1).sum(),100*(g.qe[g.q0==1]>0).mean(),(g.q0==0).sum()))
for t,ps in (('the four',F4),('men 1, 3 to 6',(1,)+F4)):
    h=M.end.isin(ps); e=(h&M.err)
    for lab,ks in (('code',[]),('A',[1,2,3,4]),('B',[1,2])): x=pe((e*1+(M.ch.isin(ps)&M.kind.isin(ks))*1).sum(),h.sum()); print(t,lab,'MLB %.2f (%.2f) | '%x+' '.join('%s %.2f (%.2f)'%((a,)+pe((o.qm.isin(ps)&(o.qE==1)).sum()+((o.qe.isin(ps)).sum() if ks else 0),o.qm.isin(ps).sum())) for a,o in O.items()))
G=sum(float(open(W+'s31/t13-%d.f32.b'%s).read().split()[0]) for s in SE); q=T[(T.q0==1)&(T.qe>0)]; print('feed errors a game %.3f; a base more %.3f; batter to second %.3f; (low balls; games incl. high parks)'%(len(q)/G,(q.e0==3).sum()/G,(q.bt==2).sum()/G))
