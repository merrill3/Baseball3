# 7b2r5c: caught flies with a man on third, under two out, ours (a5 from the built game, 549 to 554) beside MLB's (2024 to 2026), on one clock: part A's.   from lean import *
#   m: seconds to spare on the PAPER's ruler (usual spot of the outfielder, both sides). own: ours only, the play's own clock. Both need the ask to be compared with.
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-07b2r4',H+'/../r24-07b2r']; os.environ.setdefault('OMP_NUM_THREADS','2')
import pandas as pd,numpy as np,clock; from clock import P0,XF,SPOT,thrown,runT,F as PHI; from both import runs,OUT
S6=(549,550,551,552,553,554); DIR='/root/w/r77'; TAU=.74; W=(30.,120.,.45); HOME=.42; TAG=.12
ZH={0:.674,1:-.202}; ASK={o:np.hypot(.2,.12)*z for o,z in ZH.items()}   # seconds he asks, by outs before the catch
QS=(10,25,50,75,90); pct=lambda x,f='%.2f':' '.join(f%v for v in np.percentile(x,QS))
def hang(ev,la): return 2*ev*1.46667*np.sin(np.radians(la))/32.17*.86
def ruler(d,arm=None,xf=None,spot=True):   # x y v L occ pos arm -> seconds to spare, with the usual spot (spot) or his own (sx sy)
    if spot:
        g=np.where(d.occ&3==1,1,2); s=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,d.L,d.pos)]; r=np.array([z[0] for z in s]); b=np.radians([z[1] for z in s]); sx,sy=r*np.sin(b),r*np.cos(b)
    else: sx,sy=d.sx.values,d.sy.values
    D=np.hypot(d.x,d.y_); gx,gy=d.x-sx,d.y_-sy; ang=np.degrees(np.arccos(np.clip((-gx*d.x-gy*d.y_)/np.maximum(1e-6,np.hypot(gx,gy)*D),-1,1))); tn=W[2]*np.clip((ang-W[0])/(W[1]-W[0]),0,1)
    b=d.pos.map(XF).values+tn+HOME+thrown(D.values,d.arm.values if arm is None else arm)+TAG; return b-(.1+runT(np.full(len(d),90.),d.v.values,np.zeros(len(d)),dict(P0,tau=TAU))),ang,np.hypot(gx,gy)
def mlb(ys=(2024,2025,2026)):
    q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[(q.kind=='f3h')&q.y.isin(ys)].drop_duplicates(['ab','frm']).copy(); q['year']=q.y; q['y_']=q.yy; q['went']=q.tried==1; q['o']=q.out==1; q['occ']=q.occ.astype(int); q['pos']=q.pos.astype(int); return fin(q)
def ours(S=S6,D=DIR,arm='a5'):
    d=runs(arm,S,D); d=d[(d.kind==1)&(d.frm==3)&(d.pos>=7)&(d.err==0)&~d.park.isin(OUT)].copy(); d['x']=d.px; d['y_']=d.py; d['v']=d.speed; d['went']=d.go==1; d['o']=(d.go==1)&(d.end==0); d['occ']=d.occ.astype(int); d['pos']=d.pos.astype(int); d['own']=d.true; d['late']=d.t0-d.tp; return fin(d)
def fin(d):
    d=d.reset_index(drop=True); d['m'],d['ang'],d['ran']=ruler(d); d['far']=np.hypot(d.x,d.y_); d['dir']=np.degrees(np.arctan2(d.x,d.y_)); d['h']=hang(d.ev,d.la); d['ask']=d.outs.map(ASK); d['s']=d.m-d.ask; d['line']=d.la<=20; return d
