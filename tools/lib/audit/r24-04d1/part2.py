# 4d1 (739) part 2: the parts put through MLB's own plate appearance, count by count, and games won at home.   python3 -I part2.py 2024_2025_2026   (after part1)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib739 import *
n=sys.argv[1]; d=load(n); MLB=not ours(n); sys.stdout=open(OUT+'part2-%s.txt'%n,'w'); print(n,'balls in play a game',bips(d))
if MLB: G=d.groupby('game_pk').agg(y=('y','first'),H=('post_home_score','max'),A=('post_away_score','max'),t=('home_team','first'))
else: z=d.groupby(['game_pk','h']).post_bat_score.max().unstack(); G=pd.DataFrame({'y':d.groupby('game_pk').y.first(),'H':z[1],'A':z[0]})
L=d.groupby('game_pk').inning.max(); G['last']=L; G['ex']=G['last']>9; G=G[G.H!=G.A]; G['W']=G.H>G.A; sh=lambda q:'%.1f ±%.1f (%d)'%(100*q.W.mean(),50/len(q)**.5,len(q))
print('H games won at home:',sh(G),'| by year',' | '.join('%s %s'%(y,sh(q)) for y,q in G.groupby('y')),'| nine innings',sh(G[~G.ex]),'extra',sh(G[G.ex]))
x=d[d.inning<=8].assign(r=lambda q:(q.post_bat_score-q.bat_score).clip(0)) ; r=x.groupby(['game_pk','h']).r.sum().unstack().fillna(0); D=r[1]-r[0]; print('H runs innings 1-8 a game, home less visiting %+.3f ±%.3f'%(D.mean(),D.std()/len(D)**.5),'| 1st inning %+.3f'%(lambda u:(u[1]-u[0]).mean())(x[x.inning==1].groupby(['game_pk','h']).r.sum().unstack().reindex(G.index).fillna(0)),'| runs a team-game %.2f'%((G.H+G.A).mean()/2))
mg=(G.H-G.A)
P=d[d.pa&(d.inning<9)]; w=P.groupby('h').w.mean(); pa=P.groupby('h').size()/P.game_pk.nunique()
# runs a point of wOBA: half-innings' runs on their wOBA sum against the plate appearances, within season
hi=P.groupby(["game_pk","h"]).agg(w=("w","mean"),n=("w","size")).join(x.groupby(["game_pk","h"]).r.sum()); b=np.polyfit(hi.w*hi.n.mean(),hi.r,1)[::-1]
print('H a run a game is worth %.3f of a win (normal margin, SD %.2f); runs on wOBA: %.3f runs a unit of wOBA over a game (its slope over team-games, innings 1-8); plate appearances a team, innings 1-8: %.1f'%(1/((2*np.pi)**.5*mg.std()),mg.std(),b[1],pa.mean()))
def games(pt): return 100*pt/1000*pa.mean()*b[1]/((2*np.pi)**.5*mg.std())
print('H a wOBA edge of 1 point = %.3f runs in innings 1-8 = %.2f games in 100; 7.6 points = %.1f; the raw edge in innings 1-8 (%.1f) = %.1f'%(pa.mean()*b[1]/1000,games(1),games(7.6),1000*(w[1]-w[0]),games(1000*(w[1]-w[0]))))
if not MLB: sys.exit()
# the plate appearance as a chain over the counts
q=d[d.pitch_type.ne('')|True].copy(); q=q[q.balls.le(3)&q.strikes.le(2)&q.e.notna()]; q['c']=(q.balls*3+q.strikes).astype(int); q['o']=np.select([q.pa&q.ev.eq('hit_by_pitch'),q.sw&q.whiff,q.sw&q.ev.ne(''),q.sw,q.cs,q['take']],[5,2,4,3,1,0],-1); q=q[q.o>=0]
def rate(q): a=pd.crosstab(q.c,q.o).reindex(index=range(12),columns=range(6),fill_value=0); return a.div(a.sum(axis=1),axis=0).values
cw=q[q.o==4].groupby('c').w.mean().reindex(range(12)).values
def pa_(R,cw,dc=0.):
    p=np.zeros(12); p[0]=1; k=b_=h=w=c=0.
    for bl in range(4):
        for s in range(3):
            i=bl*3+s; stay=R[i,3] if s==2 else 0; t=p[i]/(1-stay); a=t*R[i]
            if bl==3: b_+=a[0]
            else: p[i+3]+=a[0]
            x=a[1]+a[2]
            if s==2: k+=x
            else: p[i+1]+=x+a[3]
            c+=a[4]; w+=a[4]*(cw[i]+dc); h+=a[5]
    return np.array([100*k,100*b_,1000*(w+.69*b_+.72*h)]),c
R0=rate(q); base,con=pa_(R0,cw); print('S the chain: k %.1f bb %.1f w %.0f; counted k %.1f bb %.1f w %.0f'%(*base,100*P.k.mean(),100*P.bb.mean(),1000*P.w.mean()))
def whiff(a): # misses a swing + a points, off fouls and balls in play alike
    R=R0.copy(); s=R[:,2:5].sum(1); f_=1-a/100*s/(R[:,3]+R[:,4]); R[:,2]+=a/100*s; R[:,3]*=f_; R[:,4]*=f_; return pa_(R,cw)[0]-base
# umpire: points on takes within 2 in, by count
U=q[q['take']&(q.e.abs()<=2)].groupby('c').size().reindex(range(12),fill_value=0)/q.groupby('c').size()
def ump(a): R=R0.copy(); v=a/100*U.values; R[:,1]+=v; R[:,0]-=v; return pa_(R,cw)[0]-base
# the miss: every targeted pitch moved on its own line by the share; what happens at a place from smoothed maps by count
m=pd.read_pickle(W+'/oc/matched.pkl'); m=m[m.balls.le(3)&m.strikes.le(2)];
gx=np.linspace(-2.5,2.5,61); gz=np.linspace(-.5,5.5,73)
def sm(a,s=1.5): 
    k=np.exp(-.5*(np.arange(-5,6)/s)**2); k/=k.sum(); a=np.apply_along_axis(np.convolve,0,a,k,'same'); return np.apply_along_axis(np.convolve,1,a,k,'same')
def at(M,x,z): i=(np.clip(x,-2.49,2.49)+2.5)/(gx[1]-gx[0])-.5; j=(np.clip(z,-.49,5.49)+.5)/(gz[1]-gz[0])-.5; i=np.clip(i,0,58.999); j=np.clip(j,0,70.999); a,b_=i.astype(int),j.astype(int); u,v=i-a,j-b_; return M[a,b_]*(1-u)*(1-v)+M[a+1,b_]*u*(1-v)+M[a,b_+1]*(1-u)*v+M[a+1,b_+1]*u*v
def miss(pc,pt=None):
    R=R0.copy(); c2=cw.copy(); m['c']=(m.balls*3+m.strikes).astype(int)
    for c,z in q.groupby('c'):
        N=sm(np.histogram2d(z.plate_x.clip(-2.49,2.49),z.plate_z.clip(-.49,5.49),[gx,gz])[0])+1e-9; t=m[m.c==c]; x0,z0=t.plate_x.values,t.plate_z.values; x1=x0+pc/100*(t.mx-t.mx.mean()).values; z1=z0+pc/100*(t.mz-t.mz.mean()).values
        for o in range(6): Z=sm(np.histogram2d(z.plate_x[z.o==o].clip(-2.49,2.49),z.plate_z[z.o==o].clip(-.49,5.49),[gx,gz])[0])/N; R[c,o]+=(at(Z,x1,z1)-at(Z,x0,z0)).mean()
        y=z[z.o==4]; N4=sm(np.histogram2d(y.plate_x,y.plate_z,[gx,gz])[0])+1e-9; S4=sm(np.histogram2d(y.plate_x,y.plate_z,[gx,gz],weights=y.w)[0]); E=(S4+cw[c]*3)/(N4+3); I=sm(np.histogram2d(z.plate_x[z.o==4],z.plate_z[z.o==4],[gx,gz])[0])/N; a0,a1=at(I,x0,z0),at(I,x1,z1); c2[c]+=(a1*at(E,x1,z1)).sum()/a1.sum()-(a0*at(E,x0,z0)).sum()/a0.sum()
    return pa_(R,c2)[0]-base
# a slower fastball: misses a swing and contact on speed, within pitcher and type
S,O=sws(d); s=S[S.pitch_type.eq('FF')]; dv=s.release_speed-s.groupby(['y','pitcher']).release_speed.transform('mean'); ok=dv.notna(); vs=np.polyfit(dv[ok],s.rm[ok],1)[0]; ffs=s.sp.sum()/S.sp.sum()
pw,pu,pm=whiff(1.),ump(1.),miss(1.); sh3=lambda v:'k %+.3f bb %+.3f w %+.2f'%tuple(v); print('S one point of misses a swing:',sh3(pw),'| one point of called strikes within 2 in:',sh3(pu),'| one %% more miss of target:',sh3(pm),'| a four-seamer 1 mph faster: %+.2f misses per 100 swings, %.2f of starters\' swings'%(vs,ffs))
# the parts at the even ids' sizes (home hitters less visitors), put on every plate appearance, judged on the odd ids
P=pas(d); st=P.sp; sS=S[S.sp&S.bf.notna()]; ev=lambda z:z[z.game_pk%2==0]; gp=lambda z,c:(lambda a,b:(a[0]-b[0]))(me(z[z.h==1],c),me(z[z.h==0],c))
T=d[d.sp&(d.pitch_type=='FF')]; bb_=T[T.pn.between(26,50)].groupby(['game_pk','pitcher']).release_speed.mean().rename('b'); T=T.join(bb_,on=['game_pk','pitcher']); T['dv']=T.release_speed-T.b
Q=d[d['take']&(d.e.abs()<=2)].copy(); Q['f']=100.*Q.cs; Q['ru']=Q.f-Q.groupby(['y',(Q.e*2).round(),'stand','pitch_type','balls','strikes']).f.transform('mean')
B3=((1,3),(4,5),(6,9)); mcut=None
def sizes(sel):
    a={b:gp(sel(sS[sS.bf.between(*b)]),'rm') for b in B3}; c={b:gp(sel(P[st&P.bf.between(*b)]),'rc') for b in B3[:2]}; v=gp(sel(T[T.pn<=5]),'dv'); u=gp(sel(Q),'ru'); return a,c,v,u
def tot(sz,tm,who):
    a,c,v,u=sz; Z=np.zeros((len(who),4,3)); bf=who.bf.values; sp=who.sp.values
    for b in B3: Z[sp&(bf>=b[0])&(bf<=b[1]),0]=pw*(a[b]-(v*vs*ffs/3 if b==(1,3) else 0))
    for b in B3[:2]: Z[sp&(bf>=b[0])&(bf<=b[1]),1]=[0,0,con*c[b]]
    Z[sp&(bf==1),1]+=pw*v*vs*ffs; Z[:,2]=pm*tm; Z[:,3]=pu*u; return Z
TM=[float(v) for v in os.environ.get('TM','0.8 0.8 0.8').split()]; nm=('read','visiting starter cold','miss of target','umpire')
for (l,sz,jd),tm in zip((('sized on even ids, judged on odd',sizes(ev),P[P.game_pk%2==1]),('sized on odd, judged on even',sizes(lambda z:z[z.game_pk%2==1]),P[P.game_pk%2==0]),('the brief\'s own sizes, all ids',({(1,3):-3.,(4,5):-3.,(6,9):-1.},{(1,3):20.,(4,5):20.},-.3,-.6),P)),TM):
    print('A',l,'| sizes: misses',' '.join('%+.1f'%v for v in sz[0].values()),'contact',' '.join('%+.0f'%v for v in sz[1].values()),'mph %+.2f umpire %+.2f target %+.2f %%'%(sz[2],sz[3],tm))
    for il,(i0,i1) in (('innings 1-8',(1,8)),('1',(1,1)),('2-3',(2,3)),('4-6',(4,6)),('7-8',(7,8))):
        z=jd[jd.inning.between(i0,i1)]; Z=tot(sz,tm,z); e=Z.sum(1).mean(0); r=[me(z[z.h==1],c) for c in('rk','rb','rw')]; r0=[me(z[z.h==0],c) for c in('rk','rb','rw')]; rr=[(a[0]-b_[0],np.hypot(a[1],b_[1])) for a,b_ in zip(r,r0)]
        raw=[s_*(z[z.h==1][c].mean()-z[z.h==0][c].mean()) for c,s_ in(('k',100),('bb',100),('w',1000))]
        print('   %-11s parts: k %+.2f bb %+.2f w %+.1f | measured (own levels) k %+.2f ±%.2f bb %+.2f ±%.2f w %+.1f ±%.1f; raw k %+.2f bb %+.2f w %+.1f | left: k %+.2f bb %+.2f w %+.1f'%(il,*e,*(v for p in rr for v in p),*raw,*(raw[i]-e[i] for i in range(3))),'' if il!='innings 1-8' else '| by part '+'; '.join('%s %s'%(a,sh3(Z[:,i].mean(0))) for i,a in enumerate(nm)))
