# 7b2u17: 682's emulator rows with this folder's arms first, and the shorter lead on a try off a left-hander (leftLead, ft; second only).
import sys,os,json; HA=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HA+'/../r24-07b2u16',HA]
import lib682 as L2; from lib682 import *; HA=os.path.dirname(os.path.abspath(__file__)); _l9=lev9; _g=goes
def lev10(n): f='%s/arms/l%s.json'%(HA,n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else _l9(n)
for m in (L2,L0,E6,rows671,rows671.E0,lib673,read671,sys.modules['lib676']): m.lev=m.lev5=lev10
lev5=lev10
def goes(c,H,A,l):              # a lead shorter by leftLead: the same as an own lead (scaled by `feet`) that much shorter
    s=l.get('leftLead',0.)
    if s:
        a=c.attrs; c=c.copy(); H=H.copy(); c.attrs={k:v for k,v in a.items() if k!='K10'}
        for d in (c,H): d['ld']=d.ld-s/l['feet']*d.left
    return _g(c,H,A,l)
