# 7b2q2: tell.py of 7b2q with the floor at home, on hb15 599 to 606 as recorded (nothing played).   python3 -W ignore tell.py > out/tell.txt
import sys; sys.path[:0]=['../r24-07b2q']; from hand import *; from math import erf
Ph=np.vectorize(lambda z:.5*(1+erf(z/2**.5))); O=ours('hb15',[599,600,601,602,603,604,605,606]); T=O.nout.sum()
r=np.random.default_rng(1); e=r.normal(size=(2,len(O))); late=(O.inning>=7)&(O['diff'].abs()<=1); f3=O.occ.isin([3,7]); f4=O.occ==7
a2=O.pos.map({1:1.,3:.45}).fillna(.12)+O.pos.map({1:.4,3:.3}).fillna(0)*e[0]; new=np.where(f4&(O.m4>np.maximum(.12,.6-.55*late+.6*e[1])),4,np.where(f3&(O.c3==1)&(O.m3>.12),3,np.where(O.m2>a2,2,1)))
sd=np.hypot(.3035,.07)
def out(ch):   # the first out's chance, then two, from the seconds (spreads: .07 a play, the turn's .3)
    m=np.choose(ch-1,[O.m1,O.m2,O.m3,O.m4]); t=np.choose(ch-1,[O.m1*0-9,O.two2,O.two3,O.two4]); p1=Ph(np.nan_to_num(m)/.07); return p1,p1*Ph(np.nan_to_num(t,nan=-9)/sd)*(ch>1)
a,b=out(O.choice.astype(int).values),out(new); print('of 100 chances: two, hb15 as recorded / as reckoned / candidate; choice home third second first, before and after')
for s in S4: i=(O.who==s).values; c=O.choice.values; print('%-4s %5d two %.1f / %.1f / %.1f | '%(s,i.sum(),100*O.two[i].mean(),100*a[1][i].mean(),100*b[1][i].mean()),' '.join('%4.1f'%(100*(c[i]==k).mean()) for k in (4,3,2,1)),'|',' '.join('%4.1f'%(100*(new[i]==k).mean()) for k in (4,3,2,1)))
g=8*2430*2; print('double plays a team-game: candidate less hb15 %+.3f; outs of all kinds %+.3f'%((b[1]-a[1]).sum()/g,((b[0]+b[1])-(a[0]+a[1])).sum()/g))
