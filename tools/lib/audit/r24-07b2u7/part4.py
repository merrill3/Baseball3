# 7b2u7 part 4: what STEAL.level stands for on second. Worked out from an arm's played tries; no play, nothing changed by it.   python3 -W ignore part4.py DIR ARM SEED ..
import sys; from emu669 import *; from scipy.optimize import brentq
D,arm=sys.argv[1:3]; S=[int(x) for x in sys.argv[3:]]; l=lev(arm); t=tries(D,arm,S,l); t=t[t.base==1].copy(); L=l['level'][0]; af=l['after'][0]; v=t.v.values; ld=t.lead.values
def split(pa):       # his time from the catch to the bag on the curve, and the answer's part after the catch
    R=lambda x:crun(pa-ld,x); ad=.8*(R(np.full(len(v),27.5))-R(v)); go=1.05-t.start.values-l['at']*ad+t.fl.values; return R(v)-go,(1-l['at'])*ad     # go: seconds he has run at the catch
left,ans=split(l['path']); pop=np.maximum(t['pop'].values,(t['cov']-1.05-t.fl).values); m=pop+TAG-left-ans; print('%s, %d tries of second, caught %.1f (coin out %.1f). Check: these pieces add to the engine\'s own margin within %.4f s at most'%(arm,len(t),100*t.out.mean(),100*t.pout.mean(),np.abs(m-t.margin).max()))
print(' OURS, means, s: from the catch the runner needs %.3f (at %.2f ft from the bag); the ball needs %.3f (catcher %.3f); the battery\'s answer after the catch %+.3f; so he comes %+.3f after the ball; tag %.3f and level %+.3f give him %.3f'%(left.mean(),t.d.mean(),pop.mean(),t['pop'].mean(),ans.mean(),(left+ans-pop).mean(),TAG,L,TAG+L))
W=np.hypot(af,t.margin.std()); print(' the race\'s whole spread %.3f (after the catch %.3f, before it and between players %.3f)'%(W,af,t.margin.std()))
o=t.pout.mean(); f=lambda x,mm:ndtr(-(mm+x)/af).mean()-o; l90=brentq(f,-1,1.5,args=(pop+TAG-sum(split(90.)),)); lc=brentq(f,-1,1.5,args=(np.maximum(pop-(t['pop'].mean()-1.965),0)+TAG-left-ans,))
print(' THE LEVEL SPLIT, the same men caught each time: on 90 ft %+.3f, so the path took %.3f; with MLB\'s catchers (1.965 s for our %.3f) it would be %+.3f, so our catchers hide %.3f; the tag gives %.3f beside it. With 87.75 ft, MLB\'s catchers and no tag the runner must be given %.3f s'%(l90,l90-L,t['pop'].mean(),lc,lc-L,TAG,lc+TAG))
# MLB's own budget: his speed at the catch after the anchor's .910 s and the pitch's flight, 56.1 ft to go
for V,run0,fl in ((28.2,.910,.41),(28.2,.910,.43),(28.2,.838,.41)):
    T=run0+fl; go=lambda x,d=56.1:dist(T+x,V)-dist(T,V)-d; need=brentq(go,.5,4); u=V*(1-np.exp(-T/TAU)); r=[]
    for popM in (1.965,):
        for w in (W,.22,.36): r.append('spread %.2f: %.3f'%(w,need-popM-w*-0.7824))
    print(' MLB: %.1f ft/s, %.2f s run at the catch (%.1f ft/s there): 56.1 ft take %.3f, the ball %.3f: he comes %+.3f after it, and 78.3 of 100 are safe: given, s: %s'%(V,T,u,need,popM,need-popM,' | '.join(r)))
