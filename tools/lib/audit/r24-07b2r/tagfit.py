# 7b2r (549): tag-ups, the clock's own error and the choice fitted together (apart49.py's model; our margin taken second for second): his true seconds to spare M = ours + clock + N(0, sig); he goes if M + N(0, tau) > ask, but `never` of 100 stay whatever the clock says; out by the game's close-play curve. Run on our own seasons too, where the clock's error is 0 and the ask is known: the model's test. python3 -W ignore tagfit.py
from tag49 import *; from apart49 import nm,F,Z,PZ
def cells(x): k=np.round(x.m.clip(-1.6,1.6)/.05)*.05; return pd.DataFrame(dict(m=k,h=(x.tried==0)*1.,s=((x.tried==1)&(x.out==0))*1.,o=x.out)).groupby('m',as_index=False).sum()
def P(p,m): d,ls,lt,c,n=p; M=m[:,None]+d+np.exp(ls)*Z[None]; st=1/(1+np.exp(-n)); g=(1-st)*F((M-c)/np.exp(lt)); q=1/(1+np.exp(np.clip(M/.07,-50,50))); return ((1-g)*PZ).sum(1),(g*(1-q)*PZ).sum(1),(g*q*PZ).sum(1)
def nll(p,C):
    if not(-4<p[1]<.7 and -4<p[2]<.7 and -9<p[4]<2 and abs(p[0])<2): return 1e9
    h,s,o=P(p,C.m.values); return -(C.h*np.log(h+1e-9)+C.s*np.log(s+1e-9)+C.o*np.log(o+1e-9)).sum()
def best(C): return min((nm(lambda p:nll(p,C),x0) for x0 in ([.2,-1.2,-1.8,.1,-4],[0,-2,-2,0,-3],[.5,-1,-1,.4,-4])),key=lambda t:t[1])
def err(p,C,i,h=.02):   # profile by curvature, others free: a rough error from splitting in ten
    return 0
if __name__=='__main__':
    rng=np.random.default_rng(1)
    for k in ('f3h','f2t'):
        m,o=M[(M.kind==k)&(M.la<=50)],O[(O.kind==k)&(O.sk==6)]; print('\n== '+KN[k]+' (launch to 50 degrees)')
        for n,x in [('ours, seasons',o),('MLB 2021 to 2025',m[m.y<2026]),('MLB 2024, 2025',m[m.y.isin([2024,2025])]),('MLB 2026',m[m.y==2026]),('MLB, none out',m[m.outs==0]),('MLB, one out',m[m.outs==1]),('MLB, slow (under 26.5)',m[m.v<26.5]),('MLB, fast (28.5 up)',m[m.v>28.5]),('MLB, throw under 270 ft',m[m.L<270]),('MLB, throw over 270 ft',m[m.L>=270])]:
            p,l=best(cells(x)); B=[best(cells(x.iloc[rng.integers(0,len(x),len(x))]))[0] for _ in range(6)]; e=np.std(B,0); print('  %-26s %5d | clock %+.2f (%.2f) s | sig %.2f | asks %+.2f (%.2f) s, +- %.2f; never %.0f of 100 | half go at %+.2f on our clock'%(n,len(x),p[0],e[0],np.exp(p[1]),p[3],e[3],np.exp(p[2]),100/(1+np.exp(-p[4])),p[3]-p[0]))
