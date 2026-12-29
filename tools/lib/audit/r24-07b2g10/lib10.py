# 7b2g10: 7b2g9's readers with a share kept along the bat that may rise as the ball slides. Import this before model9 and the rest.   from lib10 import *
import sys,os; H10=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H10+'/../r24-07b2g9'); import lib9; from lib9 import *
RISE=dict(rise=([0,40,48,60],[.60,.60,.90,.95]),rise714=([0,40,48,60],[.714,.714,.90,.95]))   # .60 on solid contact, .90 at 2 in off centre (48 degrees off the normal), .95 past 60: outside answer 22's numbers
_hit=lib9.hit
def hit10(xx,*a,bk=.714,**k):
    if isinstance(bk,str): u=np.degrees(np.abs(np.arcsin(np.asarray(xx,float)))); bk=np.interp(u,*RISE[bk])
    return _hit(xx,*a,bk=bk,**k)
lib9.hit=hit10; hit=hit10
FALL=dict(aa=1.20,ad=1.88)   # degrees a thousandth into contact, Driveline (part 1)
def later(q,T,climb=True,point=True): w=q.copy(); w['aa']=q.aa+(FALL['aa']*T if climb else 0); w['ad']=q.ad+(FALL['ad']*T if point else 0); w['h']=np.maximum(q.h,abs(w.aa)+.5); return w
