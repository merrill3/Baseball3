# 4c part 1: is it where the ball comes from? Pitchers of ONE hand differ in how sharply their pitches cross the plate; if the crossing angle is the cause, its slope among same-handed pitchers, and among opposite-handed ones, is the slope between the hands.   python3 -I path.py ruled YEARS
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib4c import *
D=load(sys.argv[1],[int(k) for k in sys.argv[2].split(',')]); D=D[(D.t>=0)&~D.switch&D.z.notna()&D.in_.notna()&D.relx.notna()&D.arm.notna()]
st=np.where(D.L,-1,1); pt=np.where(D.PL,-1,1); D['ang']=np.degrees((-D.in_-D.relx-st*pt*D.arm/12)/54)   # degrees, + : crossing away from the hitter
D['ti']=pd.factorize(D.u)[0]; D['c']=(cell(D)*3+D.s)*8+D.t
print('pitches by hands: balls taken or not in the zone, %; speed; angle')
for L in (1,0):
    for P in (1,0): q=D[(D.L==L)&(D.PL==P)]; f=q[(q.b==0)&(q.s==0)]; print('  %s hitter %s pitcher n %d zone %.1f first pitch zone %.1f | FF %.1f mph | angle %s | walks %.1f'%('RL'[L],'RL'[P],len(q),100*((q.in_.abs()<=.83)&q.z.between(1.6,3.4)).mean(),100*((f.in_.abs()<=.83)&f.z.between(1.6,3.4)).mean(),q.v[q.t==0].mean(),' '.join('%s %.1f'%(T[t],q.ang[q.t==t].mean()) for t in range(8)),100*q.bb[q.pa].mean()))
def dm(x,k,w=None): n=np.bincount(k); return x-(np.bincount(k,x)/np.maximum(n,1))[k]
def slope(q,v):
    m=np.isfinite(v); q=q[m]; y=v[m].astype(float); a=q.ang.values.copy(); s=q.v.values.copy(); k1=pd.factorize(q.u)[0]; k2=pd.factorize(q.c)[0]
    for _ in range(6): y,a,s=(dm(dm(x,k1),k2) for x in (y,a,s))
    X=np.c_[a,s]; A=np.linalg.inv(X.T@X); b=A@(X.T@y); e=(y-X@b)[:,None]*X; p=pd.factorize(q.pit)[0]; S=np.c_[np.bincount(p,e[:,0]),np.bincount(p,e[:,1])]; V=A@(S.T@S)@A; return b[0],V[0,0]**.5
S=D[D.sw]; Y={'bat speed':S.bs.values,'exit speed':S.ev.values,'launch':S.la.values,'miss %':100.*S.miss.values,'direction':S.ad.values}
print('a degree of crossing away from the hitter (hitter, type, place, strikes and pitch speed held; errors by pitcher): among same-handed pitchers | among opposite-handed | between the hands')
for n,ts in (('all',range(8)),('FF',[0]),('SI',[1]),('FC',[2]),('SL',[3]),('ST',[4]),('CU',[5]),('CH',[6])):
    for L in (True,False):
        r=[]
        for k,v in Y.items():
            m=S.t.isin(list(ts)).values&(S.L==L).values; o=[]
            for g in (True,False): i=m&(S.same==g).values; o.append(slope(S[i],v[i]))
            o.append(slope(S[m],v[m])); r.append(k+' '+' | '.join('%+.2f±%.2f'%x for x in o))
        print('%-3s %s  '%(n,'L' if L else 'R')+'   '.join(r))
