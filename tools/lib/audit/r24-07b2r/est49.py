# 7b2r (549), Part 2.7: Savant's own estimate as the measure of the play (its tracked places: his, the ball's, the fielder's; his speed; the arm), our seconds to spare on the same balls beside it (mean over the draws, so our luck washes out). Where MLB's runners who go are out half the time he has 0 s to spare: what our clock says there is the clock's own error. python3 -W ignore est49.py [NAME]
from same49 import *
J=pd.read_pickle('/root/w6/plays.pkl')[['ab','kind','pp','pr','pf','L','A','arm']]; nm=sys.argv[1] if len(sys.argv)>1 else 'o'
d=same(nm); a=d[d.reach].groupby(['kind','ab']).apply(lambda x:pd.Series(dict(m=wav(x.u_true,x.w),go=wav(x.ugo,x.w),uo=wav(x.uout,x.w),prev=wav(x.u_atprev,x.w),nb=wav(x.u_atnb,x.w),ball=wav(x.u_ball,x.w),tried=x.tried.iloc[0],out=x.out.iloc[0],outs=x.outs.iloc[0],y=x.y.iloc[0],la=x.la.iloc[0],v=x.v.iloc[0],p=x.p.iloc[0],pos=x.pos.iloc[0]))).reset_index()
a=a.merge(J,on=['ab','kind']); a.to_pickle('/root/w9/est-%s.pkl'%nm); B=[-9,.05,.1,.2,.3,.4,.5,.6,.7,.8,.9,9]
for k in ('s13','s2h','d1h'):
    for n,ms in (('under two',a.outs<2),('two out',a.outs==2)):
        q=a[(a.kind==k)&ms]; print('\n== %s, %s: plays %d; tried MLB %.0f, ours %.0f'%(KN[k],n,len(q),100*q.tried.mean(),100*q.go.mean())); print('   estimate | plays | tried MLB, ours | out of 100 tries MLB, ours | our seconds to spare: mean, 10 25 50 75 90')
        for c,x in q.groupby(pd.cut(q.pp,B)):
            if len(x)>=40: print('   %-12s %5d | %3.0f %3.0f | %5.1f (%.1f) %4.1f | %+.2f | %s'%(c,len(x),100*x.tried.mean(),100*x.go.mean(),100*x[x.tried==1].out.mean(),100*(x[x.tried==1].out.mean()*(1-x[x.tried==1].out.mean())/max(1,(x.tried==1).sum()))**.5,100*x.uo.sum()/max(1e-9,x.go.sum()),x.m.mean(),pc(x.m)))
