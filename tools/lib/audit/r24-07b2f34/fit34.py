# 7b2f34 (703), part 1 on paper: t9's and t9n's balls together; the bar, the failure, the later relay, the catcher's bar, in that order; writes arms/t10.json.   python3 -I -W ignore fit34.py FAILSHARE(the out at second of 100 gone to pin, e.g. 90.5) [arms..]
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.path.insert(0,H); from lib34 import *
pin=float(sys.argv[1]); AR=sys.argv[2:] or ['t9','t9n']; proof(AR); M=F1(mlb34()); m6=mlb26(); o=pd.concat([F1(ours34(m6,a)) for a in AR],ignore_index=True); mp,op,mc,oc=M[P_(M)],o[P_(o)],M[C_(M)],o[C_(o)]
cur=json.load(open(W+'arms/%s.json'%AR[-1])); at0=cur['BALL.two.pick']['at']['P'][0]; f0_=cur.get('BALL.two.failP',0); l0=cur.get('BALL.two.lateP',0); c0=cur.get('BALL.two.barC',.12)
ew=op.wild.sum()/max(1,op.chose.sum()); W_=pG(op,at0)*(1-ew); R0=pR(op); T_=pT(op,l0)
print('pitcher, balls: MLB %d, ours %d; with a race %d; wild feeds %.2f of 100 thrown; the cover man later than the ball %.1f of 100 gone, by %.3f s (median)'%(len(mp),len(op),(op.is34==1).sum(),100*ew,100*(op.cv2>op.rdy+op.fl-1e-6)[op.went].mean(),np.median((op.cv2-op.rdy-op.fl)[op.went&(op.cv2>op.rdy+op.fl)])))
X=lambda g,f,l:(100*g.mean(),100*(g*R0*(1-f)).sum()/g.sum(),100*(g*R0*l).sum()/(g*R0).sum())
print('replayed against played (went, out, turned): %.1f %.1f %.1f | %.1f %.1f %.1f'%(X(W_,f0_,T_)+tuple(pc(a,q)[0] for a,q in ((op,W1),(won(op),O2),(won(op)[won(op).out2],lambda d:d.turn)))))
A=[pc(mp,W1)[0],pin,pc(won(mp)[won(mp).out2],lambda d:d.turn)[0]]; print('MLB, pinned: %.1f %.1f %.1f'%tuple(A))
sl=lambda g,d:' '.join('%.1f'%(100*g[((d.ev>=a)&(d.ev<b)).values].mean()) for a,b in EV); print('went by speed: MLB %s; t9 on paper %s; its errors, MLB %s'%(sl(mp.went.values*1.,mp),sl(W_,op),' '.join('%.1f'%pc(mp[(mp.ev>=a)&(mp.ev<b)],W1)[1] for a,b in EV)))
at=brentq(lambda x:100*(pG(op,x)*(1-ew)).mean()-A[0],-1,3); g=pG(op,at)*(1-ew); f=max(0,1-A[1]/100/((g*R0).sum()/g.sum())); late=brentq(lambda l:X(g,f,pT(op,l))[2]-A[2],-.5,1.5)
print('bar %.3f (%.2f), failP %.4f, lateP %.3f: went %.1f out %.1f turned %.1f'%((at,at0,f,late)+X(g,f,pT(op,late))),'| went by speed',sl(g,op))
t=pT(op,late); print('on paper, unfitted, by speed: double plays',sl(g*R0*(1-f)*t,op),'(MLB %s); turned of lead out'%sl(mp.turn.values*1.,mp),' '.join('%.1f'%(100*(g*R0*t)[k].sum()/(g*R0)[k].sum()) for k in [((op.ev>=a)&(op.ev<b)).values for a,b in EV]))
s=oc.see34.values; h=(oc.is34==1).values; ec=oc.wild.sum()/max(1,oc.chose.sum()); w=lambda x:100*(h&(s>x)).mean()*(1-ec); C=pc(mc,W1)[0]
xs=np.sort(np.unique(s[h])); mid=(xs[1:]+xs[:-1])/2; v=np.array([w(x) for x in mid]); ok=mid[np.abs(v-C)<=np.abs(v-C).min()+1e-9]; bc=float(ok.mean()); lo_,hi_=[mid[np.abs(v-(C+z)).argmin()] for z in (pc(mc,W1)[1],-pc(mc,W1)[1])]
print('catcher, balls: MLB %d, ours %d; went replayed %.1f, played %.1f; MLB %.1f; bar %.3f gives %.1f; one error of MLB\'s either way: %.3f to %.3f'%(len(mc),len(oc),w(c0),pc(oc,W1)[0],C,bc,w(bc),lo_,hi_))
if len(sys.argv)<3:
    d=json.load(open(W+'arms/t9.json')); d['BALL.two.pick']=json.loads(json.dumps(d['BALL.two.pick'])); d['BALL.two.pick']['at']['P'][0]=round(at,3); d['BALL.two.failP']=round(float(f),4); d['BALL.two.lateP']=round(float(late),3); d['BALL.two.barC']=round(bc,3)
    for p in (H+'/arms/t10.json',W+'arms/t10.json'): json.dump(d,open(p,'w'))
    print('t10:',{k:v for k,v in d.items() if k in ('BALL.two.pick','BALL.two.failP','BALL.two.lateP','BALL.two.barC')})
