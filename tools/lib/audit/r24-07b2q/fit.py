# 7b2q part 5: the sizes, on the choice alone. Ours: hb15 599 to 602 as recorded, every option's true seconds; the chance of each choice under a rule, looked at through the reader's seconds, weighed to MLB's plays cell by cell.   python3 -W ignore fit.py > out/fit.txt
from hand import *; from math import erf
Ph=np.vectorize(lambda z:.5*(1+erf(z/2**.5))); H=pd.concat([ours(a,[591,592,593,594]) for a in ('h8','hb15')],ignore_index=True); K=learn(H); O=read(pd.concat([ours('hb15',[599,600,601,602]),ours('h8',[599,600,601,602])],ignore_index=True),K); M=read(mlb(),K)
M=M[(M['first']>0)&~M.des.str.contains('error')]; O=O[O['first']>0]; GR={'pitcher':[1],'first base':[3],'other three':[4,5,6]}; B2=[-9,-.1,.1,.25,.4,.55,.7,.85,1.,1.2,9]
def fitcurve(m,o,h,t,b,B,G,alt=None):   # MLB's share choosing base b by read seconds h; ours: chance (1-L)*Ph((t-a)/s)
    gm=np.digitize(m[h],B[1:-1]); go=np.digitize(o[h],B[1:-1]); n=np.bincount(gm,minlength=len(B)-1); k=np.bincount(gm,weights=(m['first']==b).values,minlength=len(B)-1); no=np.bincount(go,minlength=len(B)-1); ok=(n>14)&(no>14); best=[]
    for a in G[0]:
        for s in G[1]:
            z=Ph((o[t].values-a)/s); c=np.bincount(go,weights=z,minlength=len(B)-1)/np.maximum(no,1)
            for L in G[2]: p=np.clip((1-L)*c,.002,.998); best.append((-2*(k*np.log(p)+(n-k)*np.log(1-p))[ok].sum(),a,s,L,p))
    best.sort(key=lambda x:x[0]); f=best[0]; near=[x for x in best if x[0]<f[0]+1+0*1]; sat=-2*(k*np.log(np.clip(k/np.maximum(n,1),.002,.998))+(n-k)*np.log(1-np.clip(k/np.maximum(n,1),.002,.998)))[ok].sum()
    r=[(min(x[i] for x in near),max(x[i] for x in near)) for i in (1,2,3)]; return f,r,f[0]-sat,ok.sum(),k/np.maximum(n,1),n
def say(l,F): f,r,x,c,k,n=F; print('%-34s ask %.2f (%.2f to %.2f) spread %.2f (%.2f to %.2f) at first anyway %.2f (%.2f to %.2f) | off by %.0f over %d cells\n      MLB %s\n      fit %s\n      n   %s'%(l,f[1],*r[0],f[2],*r[1],f[3],*r[2],x,c,' '.join('%4.0f'%(100*v) for v in k),' '.join('%4.0f'%(100*v) for v in f[4]),' '.join('%4d'%v for v in n)))
if __name__=='__main__':
    A,S,Z=np.arange(-.4,1.21,.05),(.05,.1,.15,.2,.3,.4,.5,.6),np.arange(0,.31,.02); print('first alone: second or first, by the seconds read at second',B2)
    for Y in ((2024,2025),(2026,)):
        for g,P in GR.items(): say('%s %s'%('24-25' if len(Y)>1 else '2026',g),fitcurve(M[(M.who=='1')&M.pos.isin(P)&M.y.isin(Y)],O[(O.who=='1')&O.pos.isin(P)],'h_m2','m2',2,B2,(A,S,Z)))
    for w in ('12','13'):
        for g,P in GR.items(): d=lambda q:q[(q.who==w)&q.pos.isin(P)&(q['first']<3)]; say('all years on %s, third and home out, %s'%(w,g),fitcurve(d(M),O[(O.who==w)&O.pos.isin(P)],'h_m2','m2',2,B2,(A,S,Z)))
    x=O[(O.who=='12')&(O.pos==5)]; m=M[(M.who=='12')&(M.pos==5)]; q=lambda d:np.hypot(d.wx+63.6,d.wy-63.6)
    print('third, third baseman, by feet read; ours those who can carry it there (22 ft) with .12 s; the share of those MLB would take')
    for a,b in ((0,15),(15,25),(25,35),(35,50)): i,j=q(x).between(a,b),q(m).between(a,b); c=(x[i].c3*(x[i].m3>.12)).mean(); print('  %d to %d: MLB %.0f of %d; ours can %.0f; can and no two at second %.0f; '%(a,b,100*(m[j]['first']==3).mean(),j.sum(),100*c,100*(x[i].c3*(x[i].m3>.12)*(x[i].two2<0)).mean()))
    i,j=q(x)<50,q(m)<50; print('  all under 50: MLB %.1f, ours can %.1f'%(100*(m[j]['first']==3).mean(),100*(x[i].c3*(x[i].m3>.12)).mean()))
    print('bases full: home, by the seconds read at home'); B4=[-9,-.6,-.4,-.2,0,.2,.4,.6,9]
    for g,P in list(GR.items())+[('third base',[5]),('second, short',[4,6])]: say('  '+g,fitcurve(M[(M.who=='123')&M.pos.isin(P)],O[(O.who=='123')&O.pos.isin(P)],'h_m4','m4',4,B4,(np.arange(-.6,1.6,.05),S,(0,))))
    for l,f in (('late and close',lambda d:(d.inning>=7)&(d['diff'].abs()<=1)),('else',lambda d:~((d.inning>=7)&(d['diff'].abs()<=1))),('0 out',lambda d:d.outs==0),('1 out',lambda d:d.outs==1)): say('  '+l,fitcurve(M[(M.who=='123')&f(M)],O[(O.who=='123')],'h_m4','m4',4,B4,(np.arange(-.6,1.6,.05),S,(0,))))
