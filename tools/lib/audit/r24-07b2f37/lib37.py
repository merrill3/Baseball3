# 7b2f37 (706): shared. 705's MLB and ours with rec37.js's rows; each near ball replayed both ways (carried, fed) under the rule and a carrier's turn. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f36')); from lib36 import *
N37='is37 tC tF rt7 see7 ask bf lC fC cC aC lF fF cF aF tb7 wF car7'.split(); PIV,BACK,FAIL=.5942,.0047,.0448
def ours37(m,arm):
    p=W+'o37-%s.pkl'%arm
    if os.path.exists(p): return pd.read_pickle(p)
    o=ours36(m,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.o'%(arm,s),'f4').reshape(-1,18) for s in SE]).astype(float); assert len(a)==len(o); o=o.join(pd.DataFrame(a,columns=N37)); o.to_pickle(p); return o
TU1=lambda d:d.turn
def both(o,rule,own):   # near balls: chance of two (turned), of going, whether himself, chance of the out at second. own: seconds a row, or None (the pivot's turn)
    g=lambda c:o[c].values; q=(g('is37')==1); trn=PIV+BACK*g('bf'); oc=trn if own is None else own
    def rel(t,tu,l,f,c): x=t[:,None]+np.maximum(.2,tu[:,None]+TS*Zn-l[:,None])+f[:,None]; d=g('tb7')[:,None]-np.maximum(x,c[:,None]); return np.where(d>-.25,lo(d),0).mean(1)
    oc=oc*np.ones(len(o)); mid=lambda t,tu,l,f,c:np.maximum(t+np.maximum(.2,tu-l)+f,c); rC=mid(g('tC'),oc,g('lC'),g('fC'),g('cC')); rF=mid(g('tF'),trn,g('lF'),g('fF'),g('cF'))
    sC,sF=g('see7')-g('tC'),g('see7')-g('tF'); fed=g('tF')<g('tC')
    if rule: k=(sC>g('ask'))&(sF>g('ask')); fed=np.where(k,(rF<rC)|((rF==rC)&fed),fed)
    go=np.where(fed,sF,sC)>g('ask'); wC=lo(g('rt7')-g('tC')); wF=lo(g('rt7')-g('tF'))*(1-FAIL)*(1-g('wF'))
    dp=go*np.where(fed,wF*(1-g('aF'))*rel(g('tF'),trn,g('lF'),g('fF'),g('cF')),wC*(1-g('aC'))*rel(g('tC'),oc,g('lC'),g('fC'),g('cC')))
    return q,dp,go,~fed.astype(bool),np.where(fed,wF,wC)
def dpr(o,rule,own): q,dp,go,s,w=both(o,rule,own); return np.where(q,dp,o.turn.values*1.)
