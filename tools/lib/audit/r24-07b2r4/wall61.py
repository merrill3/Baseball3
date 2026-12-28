# 7b2r4 (561): bat61.py's test on the doubles our own field sends to the wall in most tosses (a cut chosen by the ball, not by what he did; the others are fielded in our tosses before they were a double). d as there.   python3 -W ignore wall61.py
from fit61 import *; from bat61 import C,ER
def one(a):
    y,k,rl,rd=a; c=C[y]; b=TO[k]; P=dict(P0,one=True,ramp=(30.,120.,c['tn']),tau=.74,eff=1.,turn=rd,rel=c['G']+{2:0.,3:c['T'],4:c['H']}[b]); q=pd.read_pickle('/root/w9/q.pkl'); x=q[(q.kind==k)&q.y.isin(c['ys'])&(q.full==0)&~((q.kind=='d1h')&(q.outs<2)&(q.la>=10))].sort_values('id').copy()
    w=(x.wall*x.w).groupby(x.id).transform('sum'); x=x[w>.8]; x['arm']=x.arm*rl; x['m']=spare(x,P); s=''
    for n,z in (('all',x),('left',x[x.pos==7]),('center',x[x.pos==8]),('right',x[x.pos==9])):
        d=Data(z); R=[]
        for D in np.arange(-1.6,1.61,.1): (_,g,t,A),l=d.fit(d=D,tau=ER[b],x0=(0,-.7,-1,.2)); R.append((l,D,g,A))
        R.sort(reverse=True); l,D,g,A=R[0]; v=[r[1] for r in R if r[0]>l-2]; o=d.rate(curves(D,g,ER[b],A)); s+=' %s %d tried %.0f out %.1f: d %+.1f (%+.1f to %+.1f) luck %.2f asks %+.2f told %.0f %.1f;'%(n,d.n,100*d.t.mean(),100*d.o.sum()/d.t.sum(),D,min(v),max(v),g,A,*o)
    return '%s, %s, relay %.2f, rounding %.2f |'%(y,NAME[k],rl,rd)+s
if __name__=='__main__':
    with Pool(4) as p:
        for r in p.imap(one,[(y,k,rl,.25) for y in C for k,rl in (('d1h',1.),('d1h',.9),('b3',1.),('b3',.9),('b2',1.))],1): print(r,flush=True)
