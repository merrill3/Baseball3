# 7b2r7b part 4: one number, two ways, on hbr's own flies (not played), sized on MLB 2024 and 2025 alone.   python3 -W ignore one.py > out/one.txt
#   ask: seconds added to what he asks when the throw is at him (a throw that starts later is the same for his goes, the other sign).   most: the most seconds to spare the lead is thrown at (.4 now); a throw turned back lets him go as often as it does now.
from count import *
X=ours('hbr'); X=X[X.lead=='made']; M=behind.R[~behind.R.off.astype(bool)]; M=M[M.lead=='made']; M2=M[M.y<2026]; M6=M[M.y==2026]
def go(x,ask=0,most=.4): w=x.leadm>=.4; r=x[~w].go.mean(); return np.where(w,np.where(x.leadm<most,r,(x.est>=x.ask+ask)*1.),x.go)
CE=[(p,a,b) for p,_ in F for a,b in zip(ED[:-1],ED[1:])]
def cells(d,g,st): d=d.assign(g=g); d=d[d.st.isin(st)]; o=[]; [o.append((lambda z:(z.g.mean(),max(.0025,z.g.mean()*(1-z.g.mean()))/max(1,len(z)),len(z)))(d[(d.pos==p)&(d.far>=a)&(d.far<b)])) for p,a,b in CE]; return np.array(o,float)
def score(m,o): k=(m[:,2]>=10)&(o[:,2]>=10); z=(o[:,0]-m[:,0])[k]; return (z**2/(m[:,1]+o[:,1])[k]).sum(),k.sum(),(abs(z)<=.1).sum(),(abs(z)>.25).sum()
if __name__=='__main__':
    S2,S1=ST[:2],ST[2:]; m2,m6,m1=cells(M2,M2.go,S2),cells(M6,M6.go,S2),cells(M2,M2.go,S1)
    print('number | from second, 2024-25: squared miss over error, cells, within 10, past 25 | all from second (MLB %.1f) | 2026 beside: the same | from first: squared miss, all (MLB %.1f)'%(100*M2[M2.st.isin(S2)].go.mean(),100*M2[M2.st.isin(S1)].go.mean()))
    B={}
    for n,V in (('ask',np.arange(-.5,.31,.05)),('most',np.arange(.4,1.61,.1))):
        for v in V:
            g=go(X,**{n:v}); o=cells(X,g,S2); s=score(m2,o); B[n]=min(B.get(n,(1e9,0)),(s[0],round(v,2))); a=lambda st:100*g[X.st.isin(st).values].mean()
            print('  %-4s %+.2f | %6.0f %2d %2d %d | %5.1f | %6.0f %2d %2d %d | %6.0f %5.1f'%((n,v)+s+(a(S2),)+score(m6,o)+(score(m1,cells(X,g,S1))[0],a(S1))))
    print('best',B)
    for n in B:
        o=cells(X,go(X,**{n:B[n][1]}),S2); print(n,B[n][1],'cells, MLB 24-25 then ours: '+' | '.join(' '.join('%.0f,%.0f'%(100*m2[i,0],100*o[i,0]) for i in range(5*j,5*j+5)) for j in range(3)))
