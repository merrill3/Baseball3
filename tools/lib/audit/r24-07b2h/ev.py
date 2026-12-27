# 7b2h: a flight's readings on MLB's own balls (own bats, with the draws): shape by launch, speed and side, center's level, spread, what is left tied to the climb, time by side, the turn.   python3 ev.py NAME.. (fits in /root/w/fit; base)
from lib7h import *; from fit import turns; from tied import prep,reg
M={y:(d:=mlb(y),{(j,R):table(d,mask=(d.ev>=EB[j])&(d.ev<EB[j+1])&((d.R==R) if R is not None else True)) for j in range(3) for R in (None,True,False)}) for y in ((2024,2025),(2026,))}
TB={}
def one(n):
    q=Q0 if n=='base' else dict(Q0,**json.load(open('/root/w/fit/%s.json'%n))); print('\n## '+n,'|',' '.join('%s %.4g'%(k,q[k]) for k in Q0 if abs(q[k]-Q0[k])>1e-9),'| turns',T3(turns(q)))
    for y in M:
        d,A=M[y]; s=aim(d,q); e=again(d,q,s=s); row=[]; full=[]
        for (j,R),a in A.items():
            m=(e.ev>=EB[j])&(e.ev<EB[j+1])&((e.R==R) if R is not None else True); X=table(e,mask=m); r,w=off(shape(X[:,:,3]),shape(a[:,:,3]),a[:,:,4]); r2,_=off(shape(X[:,:,1]),shape(a[:,:,1]),a[:,:,4]); row.append('%.1f/%.1f(%.0f)'%(r,r2,w))
            if R is None: full.append((X,a))
        X,a=full[1]; W=lambda T:np.nansum((T[:,:,2]-T[:,:,0])*a[:,:,4],1)/a[:,:,4].sum(1); print(y[0],'shape off mean/middle(worst) all R L | 88',' '.join(row[:3]),'| 95',' '.join(row[3:6]),'| 101',' '.join(row[6:]),'\n     center less MLB 95 to 101',T3(X[:,4,3]-a[:,4,3],1),'| level by speed',T3([np.nansum((x[:,:,3]-b[:,:,3])*b[:,:,4])/b[:,:,4].sum() for x,b in full],1),'| spread',T3(W(X)),'MLB',T3(W(a)))
        if y[0]==2024:
            T=fly(d.ev,d.la0,s,d.aa,q)[:,T_]; TB.setdefault('b',fly(d.ev,d.la0,aim(d),d.aa)[:,T_]); f=lambda k:(T-TB['b'])[k].mean(); print('     time less the base by launch',T3([f(np.digitize(d.la0,LB[1:-1])==i) for i in range(7)],3,6),'| opposite, center, pull (18 to 35)',T3([f(d.la0.between(18,35)&(d.p>=a)&(d.p<a+30)) for a in (-45,-15,15)],3,6))
            g=prep(y,q); print('     left tied to the climb',' '.join('%+.3f'%reg(g,['aa'],g.la0.between(a,b))[0][0] for a,b in ((10,17),(18,25),(26,31),(32,40))),"| to the bat's direction with it",' '.join('%+.3f'%reg(g,['aa','ad'],g.la0.between(a,b))[0][1] for a,b in ((10,17),(18,25),(26,31),(32,40))))
if __name__=='__main__':
    for n in sys.argv[1:]: one(n)
