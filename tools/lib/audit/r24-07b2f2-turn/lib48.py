# 7b2f2 (548): MLB's plays on Savant's extra-bases page (r24-07b2f2b's plays.pkl) beside our own clock on the same balls: the batter to second, a runner from first to third and from second to home on a single, and (to see that they stay) the plays on doubles.   from lib48 import *
#   clock(d,k,spec): our seconds to spare for the runner (+: he is there first), each at his own sprint speed. spec: None the game as it is (gather .5, .3 off for coming in 15 ft); (from,to,least,most) BALL.pickTurn.   go(m,k,two): our chance that he goes (his judging error .14 s; the game's own margins)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2f2b'); from years_lib import *; from math import erf
CC='i who t x yy sx sy ft back2 bat2 back3 bat3 back4 home ang turn charged wall t90 t125 t150 t200 t250 t300 dir130 stop d2 pc need xfer vball ready'.split(); BS={2:(0,127.28),3:(-63.64,63.64),4:(0,0)}; TO=dict(b2=2,b3=3,s13=3,s2h=4,d1h=4); FR=dict(b2=0,b3=0,s13=1,s2h=2,d1h=1)
def field(n): h=pd.read_pickle('/root/w6/h.pkl'); o=pd.DataFrame(np.fromfile('/root/w/t/%s.f32'%n,'f4').reshape(-1,32).astype('f8'),columns=CC); o=o[o.who>=0]; o['ab']=h.ab.values[o.i.astype(int).values]; return o
def side(n,k,on=None):   # one row a play and toss: the play's own columns (A, L: the plain ball's), ours with a u_ before them
    o=field(n).drop(columns=['i']).add_prefix('u_').rename(columns={'u_ab':'ab'}); d=J[J.kind==k]; return (mid(d) if on is None else on(d)).merge(o,on='ab',how='inner')
def runT(d,v,v0=0.,a=20.): v0=np.minimum(v0,v); q=(v*v-v0*v0)/(2*a); return np.where(d<=0,0,np.where(d<=q,(np.sqrt(v0*v0+2*a*np.maximum(d,0))-v0)/a,(v-v0)/a+(d-q)/v))
def turnA(d,b): gx,gy=d.u_x-d.u_sx,d.u_yy-d.u_sy; hx,hy=BS[b][0]-d.u_x,BS[b][1]-d.u_yy; return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1)))
def share(a,lo,hi): return np.clip((a-lo)/(hi-lo),0,1)
def clock(d,k,spec=None,old=False):
    b=TO[k]; back=d['u_back%d'%b].values
    if spec is not None and (old or k in('b2','s13','s2h')): back=back-(.5-.3*d.u_charged.values)+spec[2]+(spec[3]-spec[2])*share(turnA(d,b).values,spec[0],spec[1])
    if k in ('b2','b3'): return back-d['u_bat%d'%b].values
    f=FR[k]; s=[0,18,26][f]; v=d.vr.fillna(27.5).values; n=b-f; t0=np.full(len(d),.2)
    if k=='s2h': hold=(d.two.values==0)&(np.degrees(np.arctan2(d.u_x,d.u_yy)).values<5)&d.on_1b.isna().values; t0=np.where(hold,np.maximum(.2,d.u_t125.fillna(0).values+.2),.2)
    return back-(t0+runT(90*n-s,v,np.where((k=='s2h')&(t0>.21),0.,5.))+(n-1)*.12)
def dare(d,k):
    if k=='b2': return .08
    if k=='b3': return .35
    q=np.minimum(2,d.outs_when_up.values).astype(int); p=np.array([.73,.73,.9] if TO[k]==3 else [.93,.75,.42])[q]; return .07*np.log(p/(1-p))
Phi=lambda z:.5*(1+np.vectorize(erf)(np.clip(z,-8,8)/2**.5))
def go(d,k,m,add=0.): return Phi((m+add-dare(d,k))/.14)
def late(d,k,m,y,w=None):   # seconds added to every ball that make ours go as often as y says; error; ours now, y (of 100)
    if not len(d): return np.nan,np.nan,np.nan,np.nan,0
    w=d.w.values if w is None else w; q=np.average(y,weights=w); n=d.ab.nunique()
    if n<25: return np.nan,np.nan,np.nan,np.nan,n
    f=lambda s:np.average(go(d,k,m,s),weights=w); a,b=-3.,5.
    for _ in range(26): c=(a+b)/2; a,b=(c,b) if f(c)<q else (a,c)
    s=(a+b)/2; g=(f(s+.1)-f(s-.1))/.2; return s,np.sqrt(max(q*(1-q),.25/n)/n)/max(g,1e-3),100*f(0),100*q,n
def cellL(r): return '%5.2f (%.2f) %3.0f>%3.0f %5d'%r if r[0]==r[0] else '     .               %5d'%r[4]
