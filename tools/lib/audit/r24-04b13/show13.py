import sys; sys.argv=['x','p1:104,105,106,107']+sys.argv[1:]
from ballfit13 import *
A,B,TS=sys.argv[1:4]; base=json.load(open(B)); d,info=load(A,4); p0=read13(base); F=Fit13(d,info,p0,TS)
for f in sys.argv[4:]:
    J=json.load(open(f)); J=J if 'BAT.launchK' in J else list(J.values())[0]; tell13('\n== '+f,F.out(read13(J))[0])
