# 7b2f37 (706), part 0: double plays of 100 chances near second, by man and speed, MLB and ours.   python3 -I -W ignore part0.py ARM ..
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib37 import *
AR=sys.argv[1:]; proof(AR); m6=mlb26(); S=[('MLB',FD(mlb36()))]+[(a,FD(ours37(m6,a))) for a in AR]
for lo_,hi_ in ((0,30),(30,45)):
  for p in (4,6):
    for t,a,b in SPD+[('both',0,200)]:
        r=[]
        for n,d in S: x=d[ck(d,p,a,b,lo_,hi_)]; v=pc(x,TU1); r.append('%s %d of %d: %.1f (%s) %.1f'%(n,x.turn.sum(),len(x),v[0],f0(v[2]),v[1]))
        print(nm[p],'%d-%d ft'%(lo_,hi_),t,'|',' | '.join(r))
