# 7b2f51 (719): shared. t15's balls near second (first only, under two outs) replayed with the carrier's turns, the flip g, the beliefs and the bar. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f45')); from lib45 import *
OUT=os.path.join(os.path.dirname(os.path.abspath(__file__)),'out/'); ARM='t15'; LEVEL=os.environ.get('LEVEL')=='1'   # the architect's change: one level at any distance
TODAY=dict(c4=.66,c6=.46,g=None,b4=0.,b6=0.,bar=0.)
def base51(o): return replay(o)
def near51(o,q,c4=.66,c6=.46,g=None,b4=0.,b6=0.,bar=0.,parts=False):   # the near balls only: two, gone, himself, out at second
    o=o[q]; v=lambda c:o[c].values.astype(float); four=o.end.values==4; up=v('nup'); d=v('td2')
    r0=up+np.maximum(.3,v('xf')-.253)+.55*v('ran_'); r0=np.where(v('nrdy')>up+FLIP+1e-3,v('nrdy'),r0)
    nr=np.maximum(up+FLIP,r0) if g is None else up+np.maximum(.3,g+0*d if LEVEL else g*(1-d/22)+(r0-up)*d/22)
    tC=v('tC'); tF=np.maximum(nr+v('nfl'),v('ncv')); trn=PIV_+BACK_*v('bf'); own=np.where(four,c4,c6); bel=np.where(four,b4,b6)
    mid=lambda t,tu,l,f_,c:np.maximum(t+np.maximum(.2,tu-l)+f_,c); rC=mid(tC,own,v('lC'),v('fC'),v('cC')); rF=mid(tF,trn,v('lF'),v('fF'),v('cF'))+bel
    ask=v('ask')+bar; sC,sF=v('see7')-tC,v('see7')-tF; fed=tF<tC; kk=(sC>ask)&(sF>ask); fed=np.where(kk,(rF<rC)|((rF==rC)&(tF<tC)),fed).astype(bool)
    G=np.where(fed,sF,sC)>ask; wC=lo(v('rt7')-tC); wF=lo(v('rt7')-tF)*(1-FAIL2); w=np.where(fed,wF,wC)
    P=np.where(fed,(1-v('aF'))*rel(tF,trn,v('lF'),v('fF'),v('cF'),v('tb7')),(1-v('aC'))*rel(tC,own,v('lC'),v('fC'),v('cC'),v('tb7')))
    r=(G*w*P,G*1.,G*(~fed)*1.,G*w)
    return r+((fed,kk,tC-up,tF-up,nr-up,(np.maximum(.2,own[:,None]+TS*Zn-v('lC')[:,None])).mean(1),(np.maximum(.2,trn[:,None]+TS*Zn-v('lF')[:,None])).mean(1)),) if parts else r
def full51(o,B,**k):   # every ball: today's replay, the near ones put in
    t,g,h,q=B; t,g,h=t.copy(),g.copy(),h.copy(); x=near51(o,q,**k); t[q],g[q],h[q]=x[:3]; return t,g,h
def best(a,b): return np.hypot(a[1],b[1])
