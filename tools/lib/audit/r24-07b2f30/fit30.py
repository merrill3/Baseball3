# 7b2f30 (699): the paper: seconds more on t7's balls knocked down in the air, for his level hits by the bat. Writes arms/t7b.json and /root/w/arms/t7b.json.   python3 -I -W ignore fit30.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib30 import *
m,o=both29('t7'); o=k30(o,'t7'); w=o.w.values/o.w.sum()*1000; q=(o.P&(o.air9>0)).values; z=o[q]; wz=w[q]; T=10*rM(m,slice(None),lambda d:(d.P&d.hit&(d.lb==3))*1.)[0]
sd=float(sys.argv[1]) if len(sys.argv)>1 else None
import re; sd=float(re.search(r'playSd: *([0-9.]+)',open('/root/w/c30/js/core/tune.js').read()).group(1)); er=.0863
L=lambda x:1/(1+np.exp(-np.clip(x/sd,-50,50)))
def play(A):   # chance of an out; the wild throws (kind 3) stay as played
    m1=z.a_tb-np.maximum(z.a_t1+A,z.a_cov); two=(z.a_b>1)&(z.a_m-A>.12); p=np.where(two,L(z.a_m-A),L(m1)).astype(float); f=(1-p)*np.where(z.a_clean>0,er,0); h=(1-p)*np.where(z.a_clean>0,1-er,1); wl=(z.kind==3).values; return np.where(wl,0,p),np.where(wl,0,h),np.where(wl,1,f)
lev=(o.P&(o.lb==3)).values; base=(w*(lev&~q&o.hit.values)).sum(); zl=(z.lb==3).values
U=(lev&(o.ev>=70)&(o.air==0)).values; r7=(z.ev>=70).values&zl
def tell(A): p,h,f=play(A); return base+(wz*zl*h).sum(),100*((w*(U&~q&~(o.hit|o.err).values)).sum()+(wz*r7*p).sum())/w[U].sum(),(wz*f).sum()
print('knocked down by air: %.2f of 1,000 low balls, %.2f of them level; as played outs %.0f of 100, hits %.0f; paper at 0: outs %.0f, hits %.0f'%(wz.sum(),(wz*zl).sum(),100*wz[~(z.hit|z.err).values].sum()/wz.sum(),100*wz[z.hit.values].sum()/wz.sum(),100*(wz*play(0)[0]).sum()/wz.sum(),100*(wz*play(0)[1]).sum()/wz.sum()))
print('his margin at first had he lost none, 10 50 90:',pct(z.a_clean.values),'| level hits not from these %.2f | played %.2f | MLB %.2f'%(base,(w*(lev&o.hit.values)).sum(),T))
for A in (0,.5,1,1.5,2,2.5,3,4,6): print('  %.1f s: level hits %.2f, outs of 100 uncaught at 70 up %.0f, errors %.2f'%((A,)+tell(A)))
A=6. if tell(6.)[0]<T else brentq(lambda a:tell(a)[0]-T,0,6); print('airLost %.3f%s: level hits %.2f, outs of 100 uncaught %.0f, errors %.2f'%((A,' (the cap)' if A==6 else '')+tell(A)))
J=json.load(open('/root/w/arms/t7.json')); J['BALL.misplay']['P']['airLost']=round(float(A),3)
for f in ('/root/w/arms/t7b.json',os.path.join(os.path.dirname(os.path.abspath(sys.argv[0])),'arms/t7b.json')): json.dump(J,open(f,'w'))
