# 7b2u20: every chance e4's seasons logged, through the emulator at any levers; tries drawn from the weights, read by 686's reader. Counts only, no names.
import sys,os; HD=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[HD+'/../r24-07b2u19',HD]
from lib687 import *; import copy; from scipy.optimize import brentq,minimize_scalar
HD=os.path.dirname(os.path.abspath(__file__)); L=json.load(open(HB+'/rule684.json')); RL={k:v for p in ('rows','guard') for k,v in L[p].items()}; J=list(L['rows']); MM=lists(); mm=MM.d.mean()
_c=np.arange(-8,8.1,2); _h=np.array([MM.is_throw_held[((MM.d-mm)>=v-1)&((MM.d-mm)<v+1)].mean() for v in _c]); heldof=lambda x:np.interp(x,_c,_h)
class Side:                 # the chances of seasons S of an arm
    def __init__(s,arm,S):
        C,_=load(DR,arm,S); s.S=S; s.arm=arm; s.c=C[C.base==1].reset_index(drop=True); s.c3=C[C.base==2].reset_index(drop=True); s.H,s.A=prep(s.c); s.A.attrs['nc']=len(s.c); n=len(s.c)
        q=np.sort(np.random.default_rng(676).choice(n,int(FR*n),replace=False)); s.ix=np.r_[np.arange(n),q,q]; assert (s.A.v.values==s.c.v.values[s.ix]).all()
        g=np.zeros(len(C),int)
        for y in S: i=(C.y==y).values; g[i]=pd.factorize(C.G[i])[0]
        s.g=g[(C.base==1).values]; s.Z={y:season((DR,arm,y)) for y in S}; s.nc=played_who(arm,S)[1]; s.left=s.A.left.values.astype(int); s.nh=np.bincount(s.c.left.values.astype(int)); s.B=s.A.y.values
    def run(s,l): return goes(s.c,s.H,s.A,l)
    def third(s,l): return (E0.emu(s.c3,l,2)['g0']*mult(l['when'],s.c3,1)).sum()
    def out(s,e,w,l,held): p=e['pout']; x=e['d']-(w*e['d']).sum()/w.sum(); return p*(1-heldof(x)) if held else p
    def hands(s,e,w,o):     # 687's by-hand rows: lead and gain on all tries, the rest on ordinary ones; left less right
        q=e['T2']-OM['mean']<6; f=lambda x,k:np.subtract(*[(w*x)[k&(s.left==h)].sum()/w[k&(s.left==h)].sum() for h in (1,0)]); a=w>=0; return dict(lead=f(e['T2']-e['gain'],a),release=f(e['T2'],q),gain=f(e['gain'],a),feet=f(e['d'],q),caught=100*f(o,q))
    def draw(s,e,w,o,rng):  # {season: tables}, tries and outcomes drawn
        n=rng.poisson(w*KAP); i=np.repeat(np.arange(len(w)),n); j=s.ix[i]; t=s.c[['y','p','c','r','v','left','occ']].iloc[j].reset_index(drop=True); t.attrs={}; t['base']=1; t['g']=s.g[j]
        for k in ('gain','T2','d','pop'): t[k]=e[k][i]
        t['lead']=t.T2-t.gain; t['out']=(rng.random(len(i))<o[i]).astype(int); r={}
        for y in s.S: q=t[t.y==y].reset_index(drop=True); z=dict(s.Z[y]); z['t']=q; z['T']=pd.DataFrame(dict(y=y,g=q.g,base=1,who=q.r,v=q.v,out=q.out,occ=q.occ,onpitch=ONP)); r[y]=z
        return r
ONP=1
def rowsof(Z,ft,rng): r=ours(Z,ft,halves=6,rng=rng); r.update(tens(Z)); return {k:float(v[0]) for k,v in r.items()}
def judge(r,err): off={k:(r[k]-RL[k][0])/np.hypot(RL[k][1],err[k]) for k in J}; return off,sum(abs(v)>2 for v in off.values()),sum(abs(v)>3 for v in off.values())
def hand(l,k,r,v): l=copy.deepcopy(l); l['when']['hand'][k][r]=float(v); return l
