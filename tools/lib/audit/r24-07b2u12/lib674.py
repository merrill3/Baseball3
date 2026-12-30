# 7b2u12: this folder's arms found first by every reader below; both sides' tries (rel674.py's).
import sys,os,json; H4=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H4+'/../r24-07b2u9',H4+'/../r24-07b2u11',H4]
import rows671,lib673,read671; _l=rows671.lev
def lev4(n): f='%s/arms/l%s.json'%(H4,n); return dict(dict(adapt=.8,hold=0.,lead=[12.,18.],path=90.,at=1.),**json.load(open(f))) if os.path.exists(f) else _l(n)
for m in (rows671,rows671.E0,lib673,read671): m.lev=lev4
from lib673 import *; from rel674 import *; from read671 import ourrows,mrows,off,JUDGED,FIT; H=H4
