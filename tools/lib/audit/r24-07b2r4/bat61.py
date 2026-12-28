# 7b2r4 (561), part 2: do the clocks of joint61.py (caught flies and two-out hits) also serve the batter's second and third and first to home, which no number of theirs was fitted to? d: the seconds still missing there (0: nothing; -: the runner has less time than those clocks say), its ridge (ll within 2), the luck, the ask, and tries and outs. Doubles' throws at .9 of the arm (hard.txt: they go to a relay man) beside full.   python3 -W ignore bat61.py
from fit61 import *
C={'24-25':dict(ys=(2024,2025),H=.44,T=.13,tn=.36,G=.10),'2026':dict(ys=(2026,),H=.38,T=-.08,tn=.59,G=.17)}; ER={2:.2,3:.33,4:.17}
def one(a):
    y,k,rl,rd=a; c=C[y]; b=TO[k]; P=dict(P0,one=True,ramp=(30.,120.,c['tn']),tau=.74,eff=1.,turn=rd,rel=c['G']+{2:0.,3:c['T'],4:c['H']}[b]); q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind==k)&q.y.isin(c['ys'])&(q.full==0)&~((q.kind=='d1h')&(q.outs<2)&(q.la>=10))].sort_values('id').copy()
    if rl!=1: x['arm']=x.arm*rl
    x['m']=spare(x,P); d=Data(x); r=[]
    for D in np.arange(-1.2,1.21,.15): (_,s,t,A),l=d.fit(d=D,tau=ER[b],x0=(0,-.7,-1,.2)); r.append((l,D,s,A))
    r.sort(reverse=True); l,D,s,A=r[0]; o=d.rate(curves(D,s,ER[b],A)); z=[v for v in r if v[0]>l-2]; at=[v for v in r if abs(v[1])<.01][0]; o0=d.rate(curves(0,at[2],ER[b],at[3]))
    lst=''
    for n,m in ([('left',x.pos==7),('center',x.pos==8),('right',x.pos==9),('slow',x.v<26.5),('mid',x.v.between(26.5,28)),('fast',x.v>28)]): e=Data(x[m]); g=e.rate(curves(0,at[2],ER[b],at[3])); lst+=' %s %.0f %.1f (told %.0f %.1f)'%(n,100*e.t.mean(),100*e.o.sum()/max(1,e.t.sum()),*g)
    return '%s, %s, relay pace %.2f, rounding %.2f: %d plays, tried %.1f out %.1f | best d %+.2f (from %+.2f to %+.2f), luck %.2f, asks %+.2f, told %.1f %.1f | at 0: %.1f ll worse, luck %.2f, asks %+.2f, told %.1f %.1f |'%(y,NAME[k],rl,rd,d.n,100*d.t.mean(),100*d.o.sum()/d.t.sum(),D,min(v[1] for v in z),max(v[1] for v in z),s,A,*o,l-at[0],at[2],at[3],*o0)+lst
if __name__=='__main__':
    J=[(y,k,rl,rd) for y in C for k,rl in (('b2',1.),('b3',1.),('b3',.9),('d1h',1.),('d1h',.9)) for rd in (.12,.30)]
    with Pool(4) as p:
        for r in p.imap(one,J,1): print(r,flush=True)
