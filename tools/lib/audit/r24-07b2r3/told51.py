# 7b2r3 (551): told numbers, from the base's own seasons before any is played with the rule: each fly with a man on third, his seconds to spare with 548's ramp on the throw home (the fielder's true start), his chance to go (judging error .14 s) and to be safe. And the angle itself.   python3 -W ignore told51.py DIR "SEEDS" ARM
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r2'); A=sys.argv[1:]; from cases50 import *; from math import erf
Phi=np.vectorize(lambda z:.5*(1+erf(z/2**.5))); D,S,a=A[0],[int(s) for s in A[1].split()],A[2]; M=mlb(); M=M[M.kind=='f3h']; d=ours(a,S,D); d=d[d.kind=='f3h'].copy()
def ang(d): gx,gy=d.px-d.sx,d.py-d.sy; r=np.hypot(gx,gy)*np.hypot(d.px,d.py); return np.degrees(np.arccos(np.clip(-(gx*d.px+gy*d.py)/np.maximum(r,1e-6),-1,1)))
if __name__=='__main__':
    d['A']=ang(d); add=.5*np.clip((d.A-30)/90,0,1); vs=M.v.quantile([0,.1,.25,.5,.75,.9,1]).values.copy(); vs[0],vs[-1]=0,99; print('the angle, 10 25 50 75 90:',pc(d.A,'%4.0f'),'| seconds added, the same:',pc(add),'mean %.2f'%add.mean())
    for n,x in (('as it is',add*0),('with the ramp',add)):
        g=Phi((d.est+x-d.dare)/.14); s=g/(1+np.exp(-(d.true+x)/.07)); o=g-s; f=lambda k:100*s[k].mean(); h=d.la>50
        print('%-14s goes %.1f scores %.1f, out of 100 tries %.1f | by outs %s | left center right %s | sprint speed %s | over 50 degrees scores %.0f, out of 100 tries %.0f'%(n,100*g.mean(),100*s.mean(),100*o.sum()/g.sum(),' '.join('%.0f'%f(d.outs==i) for i in (0,1)),' '.join('%.0f'%f(d.pos==i) for i in (7,8,9)),' '.join('%.0f'%f((d.v>vs[i])&(d.v<=vs[i+1])) for i in range(6)),f(h),100*o[h].sum()/g[h].sum()))
    print('%-14s scores %.1f'%('as played',100*d.took.mean()),'| flies a team-game %.3f'%(len(d)/(len(S)*2430*2*28/30)))
