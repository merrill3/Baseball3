# 7b2f30 (699): item 1's two things read29.py doesn't print: outs of 100 uncaught level balls (70 up), and what the balls `air` knocked down became.   python3 -I -W ignore level30.py t7 t7b
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib30 import *
for a in sys.argv[1:]:
    m,o=both29(a); o=k30(o,a); w=o.w.values; T=10*rM(m,slice(None),lambda d:(d.P&d.hit&(d.lb==3))*1.)[0]
    b=rO(o,slice(None),(o.P&o.hit&(o.lb==3)).values*1.,w); print('%-4s level hits by the bat %.2f (%.2f; %s), MLB %.2f'%(a,10*b[0],10*b[1],' '.join('%.2f'%(10*v) for v in b[2]),T))
    q=(o.P&(o.lb==3)&(o.ev>=70)&(o.air==0)).values; u=rO(o,q,(~o.hit&~o.err).values*1.,w); print('     outs of 100 uncaught, 70 up: %.1f (%.1f; %s), MLB 40.5'%(u[0],u[1],' '.join('%.0f'%v for v in u[2])))
    for n,k in (('air knocked down',q&(o.air9>0).values),('time lost another way',q&(o.air9==0).values&(o.lost_p>0).values),('clean',q&(o.lost_p==0).values)): print('     %-22s %.2f of 1,000: outs %.0f, hits %.0f, errors %.0f of 100'%(n,1000*w[k].sum()/w.sum(),*(100*w[k&x.values].sum()/max(w[k].sum(),1e-9) for x in (~o.hit&~o.err,o.hit,o.err))))
