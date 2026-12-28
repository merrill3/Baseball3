# 7b2g2a's shared parts: MLB's swings split by game (even fit, odd read), the bench on g8 with changed words, exit speed's share kept.   from g3 import *
import os,sys; ME3=os.path.dirname(os.path.abspath(__file__)); AR3=list(sys.argv); sys.path.insert(0,ME3+'/../r24-07b2g2'); os.environ.setdefault('BENCH','/root/w/b3a'); os.environ.setdefault('DUMP','/root/w/dump-r1.json'); from g2 import *
def kept(x): return x.ev/(1.23*x.bat+.2116*x.v)
def fair(D): return D[(D.c==2)&D.ev.notna()&(D.bat>=50)].assign(kp=kept)
CL=lambda t:np.where(t<2,0,np.where(t==2,1,2))
SD=[-2,-.8,-.4,0,.3,.6,.9,2]; HT=[.5,1.9,2.4,2.9,4.4]
