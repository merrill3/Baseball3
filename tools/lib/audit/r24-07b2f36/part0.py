# 7b2f36 (705), part 0: near second, MLB and ours.   python3 -I -W ignore part0.py ARM ..
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib36 import *
AR=sys.argv[1:]; proof(AR); M0=mlb36(); m6=mlb26(); S=[('MLB',M0)]+[(a,ours36(m6,a)) for a in AR]; g=lambda t:'%.1f (%s) %.1f'%(t[0],f0(t[2]),t[1])
for p in (4,6):
  for lo_,hi_ in ((0,30),(30,45)):
    for t,a,b in SPD:
      for n,d in S:
        x=FD(d); x=x[ck(x,p,a,b,lo_,hi_)]; w=x[x.went]; fe=w[~w.self]; print(nm[p],'%d-%d ft'%(lo_,hi_),t,'| %s %d balls: gone %s; of gone, himself %s; out at second of fed %s'%(n,len(x),g(pc(x,W1)),g(pc(w,lambda z:z.self)),g(pc(fe,O2)) if len(fe)>19 else 'few'))
for n,d in S:
    x=d[(d.bases==3)&(d.outs<2)&(d.end==5)&~d.air&(d.d3<30)]; q=(x.at3&(x.out2|x.turn|x.e.eq('force_out'))) if n=='MLB' else (x.cb==3); al=(x.men==np.where(x.turn,2,1)) if n=='MLB' else None
    print('third at third, first and second taken,',n,len(x),'balls: to third %.1f'%(100*q.mean()),'(alone or with a relay only: %.1f)'%(100*(q&(x.men<=2)).mean()) if n=='MLB' else '','to second %.1f'%(100*(x.went&~q).mean()),'no out ahead, out at first %.1f'%(100*(x.out1&~q).mean()))
