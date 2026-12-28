# 7b2r5p step 1: where do the reader's seconds part from the game's, piece by piece (first to third, standing, under two out)?   python3 -W ignore parts.py > out/parts.txt
from zero import *
N=played('hb10','/root/w/r88'); N=N[N.outs<2].copy(); C=['sk','steal','ball','tp','px','py','sx','sy','atnb','true','ready','far','t0','s0','v0','airm','p','arm']
for k in C: N['g_'+k]=O[k].reindex(N.id).values
N=N[N.g_steal==0]; P=dict(PS); t,s,v,c=start(N,P); half=N.g_sk==3
y=N.copy(); y['airm']=np.where(half,9.,np.where(N.g_sk==2,-9.,N.airm)); N['run']=run(y,P); N['bal']=ball(N,P); N['gD']=np.hypot(-63.64-N.g_px,63.64-N.g_py); N['gx']=np.hypot(N.g_px-N.g_sx,N.g_py-N.g_sy); N['rx']=np.hypot(N.x-N.sx,N.yy-N.sy)
N['thr']=thrown(N.D.values,N.arm.values); N['gthr']=thrown(N.gD.values,N.g_arm.values); N['rest']=N.bal-N.t-N.thr; N['grest']=N.g_ball+.12-N.g_tp-N.gthr
A=lambda q,k:(q[k]*q.w).groupby(q.id).sum()
for n,q in (('ground',N[N.la<10]),('air, at once',N[(N.la>=10)&~half[N.index]]),('air, halfway',N[(N.la>=10)&half[N.index]])):
    d=lambda a,b:(lambda z:'%+.3f (%.3f)'%(z.mean(),z.std()/len(z)**.5))(A(q,a)-A(q,b)); print('%-13s %5d | ball there %s = pick-up %s, throw %s (%s ft), hands and turn %s | runner there %s | he ran %s ft | sides: who has it the same %.0f%%'%(n,q.id.nunique(),(lambda z:'%+.3f'%z.mean())(A(q,'bal')-A(q,'g_ball')-.12),d('t','g_tp'),d('thr','gthr'),(lambda z:'%+.1f'%z.mean())(A(q,'D')-A(q,'gD')),d('rest','grest'),d('run','g_atnb'),d('rx','gx'),100*(q.w*(q.who==q.pos)).sum()/q.id.nunique()))
    # medians and the draw
    x=q.assign(z=q.t-q.g_tp); print('      pick-up difference by toss: 10 25 50 75 90: '+pc(x.z,x.w)+' | game wall balls? tp over 5 s: reader %.1f%%, game %.1f%%'%(100*(q.w*(q.t>5)).sum()/q.id.nunique(),100*(q.w*(q.g_tp>5)).sum()/q.id.nunique()))
q=N[(N.la>=10)&~half]; e=A(q,'t')-A(q,'g_tp'); g=q.groupby('id').first()
for k,b in (('la',(10,14,18,22,26,30,40,90)),('ev',(0,70,80,90,100,125)),('far',(0,180,220,250,280,320,450))):
    if k not in g: g[k]=O[k].reindex(g.index)
    z=pd.cut(g[k],b); print(k+': '+' | '.join('%s: %d, pick-up %+.2f, all %+.2f'%(i,len(j),e[j.index].mean(),((A(q,'bal')-A(q,'run'))-(A(q,'g_ball')+.12-A(q,'g_atnb')))[j.index].mean()) for i,j in g.groupby(z)))
