import sys,glob,re,itertools,math,numpy as np,pandas as pd
from concurrent.futures import ProcessPoolExecutor
D=sys.argv[1]
U='game_pk at_bat_number pitch_number batter pitcher balls strikes pitch_type plate_x plate_z sz_top sz_bot description events woba_value woba_denom'.split()
def rd(f):
    d=pd.read_csv(f,sep='\t',usecols=U,low_memory=False); d['y']=int(re.search(r'pitches-(\d{4})',f).group(1)); return d
if __name__=='__main__':
    with ProcessPoolExecutor(4) as p: d=pd.concat([x for x in p.map(rd,sorted(glob.glob(D+'/pitches-20*'))) if len(x)],ignore_index=True)
    d=d[(d.balls<4)&(d.strikes<3)].sort_values(['game_pk','at_bat_number','pitch_number'],kind='stable')
    pa=d.groupby(['game_pk','at_bat_number'],sort=False).ngroup().values
    last=np.r_[pa[1:]!=pa[:-1],True]; ev=d.events.astype(str).values; wd=d.woba_denom.fillna(0).values; wv=d.woba_value.fillna(0).values
    ok=np.zeros(pa.max()+1,bool); ok[pa[last]]=(wd[last]==1)&(ev[last]!='intent_walk')&(ev[last]!='nan')
    pw=np.zeros(len(ok)); pw[pa[last]]=wv[last]
    k=ok[pa]; d=d[k]; pa=pa[k]; last=last[k]; ev=ev[k]; wv=wv[k]
    c=(d.balls*3+d.strikes).astype(int).values; W=pw[pa]; n=len(d); print('plate appearances',ok.sum(),'pitches',n)
    ds=d.description.astype(str).values
    o=np.full(n,-1)  # 0 ball 1 called 2 whiff 3 foul 4 in play 5 hbp
    for i,L in enumerate((['ball','blocked_ball','automatic_ball','pitchout'],['called_strike','automatic_strike'],['swinging_strike','swinging_strike_blocked','foul_tip','missed_bunt','bunt_foul_tip','swinging_pitchout'],['foul','foul_bunt','foul_pitchout'],['hit_into_play'],['hit_by_pitch'])): o[np.isin(ds,L)]=i
    print('unlabelled',(o<0).sum()); 
    bb=wv[last&(ev=='walk')].mean(); hb=wv[last&(ev=='hit_by_pitch')].mean(); print('walk',round(bb,3),'hbp',round(hb,3))
    # place cells: x in 7, z in 7, plus far; three pitch groups
    r=.12; x=d.plate_x.abs().values/(.7083+r); z=(d.plate_z.values-(d.sz_top+d.sz_bot).values/2)/((d.sz_top-d.sz_bot).values/2+r)
    xb=np.digitize(np.nan_to_num(x,nan=0),[.4,.8,1,1.2,1.5,2.2]); zb=np.digitize(np.nan_to_num(z,nan=0),[-2,-1.5,-1.2,-1,-.6,.6,1,1.2,1.5])
    t=d.pitch_type.astype(str).values; g=np.where(np.isin(t,['FF','SI','FC']),0,np.where(np.isin(t,['CH','FS']),2,1))
    cell=(xb*10+zb)*3+g; cell[np.isnan(x)|np.isnan(z)]=210; N=211; auto=np.isin(ds,['automatic_ball','automatic_strike']); cell[auto]=210
    def tab(m,v=None): return np.bincount((c*N+cell)[m],None if v is None else v[m],12*N).reshape(12,N)
    A=np.ones(n,bool); sw=np.isin(o,[2,3,4]); tk=~sw&(o>=0); ct=np.isin(o,[3,4]); ip=o==4
    def rate(num,den,K):  # by count and cell, shrunk K pitches toward (cell pooled + count shift)
        p=num.sum(0)/np.maximum(den.sum(0),1); e=(num.sum(1)/np.maximum((den*p).sum(1),1e-9))[:,None]; return np.minimum((num+K*np.minimum(p*e,1.5))/(den+K),2.1),p
    loc=tab(A); PL=loc/loc.sum(1,keepdims=True); PL0=np.repeat((loc.sum(0)/loc.sum())[None],12,0)
    f={}
    hbp=tab(o==5).sum(0)/np.maximum(tab(tk).sum(0),1)
    for nm,nu,de,K in(('swing',tab(sw),tab(A),30),('ump',tab(o==1),tab(tk&(o!=5)),30),('whiff',tab(o==2),tab(sw),40),('foul',tab(o==3),tab(ct),40),('contact',tab(ip,wv),tab(ip),150)):
        a,p=rate(nu.astype(float),de.astype(float),K); f[nm]=(np.repeat(p[None],12,0),a)
    f['pitcher']=(PL0,PL)
    names=['pitcher','ump','swing','whiff','foul','contact']; lab={'pitcher':'where and what is thrown','ump':'umpire calls','swing':'when hitters swing','whiff':'misses per swing','foul':'fouls','contact':'quality of contact'}
    def V(on):
        q={k:f[k][k in on] for k in names}; P=q['pitcher']; s=q['swing']; T=(1-s)
        h=(P*T*hbp).sum(1); cs=(P*T*(1-hbp)*q['ump']).sum(1); b=(P*T*(1-hbp)*(1-q['ump'])).sum(1); w=(P*s*q['whiff']).sum(1); cc=P*s*(1-q['whiff']); fo=(cc*q['foul']).sum(1); i=cc*(1-q['foul']); iw=(i*q['contact']).sum(1)
        v=np.zeros((5,4)); v[4,:]=bb
        for B in(3,2,1,0):
            for S in(2,1,0):
                j=B*3+S; nx=0 if S==2 else v[B,S+1]; st=cs[j]+w[j]
                R=h[j]*hb+b[j]*(bb if B==3 else v[B+1,S])+iw[j]+st*nx
                v[B,S]=(R)/(1-fo[j]) if S==2 else R+fo[j]*nx
        return v[:4,:3].ravel()
    C=[f'{b}-{s}' for b in range(4) for s in range(3)]
    seen=pd.DataFrame({'pa':pa,'c':c,'W':W}).drop_duplicates(['pa','c']); real=seen.groupby('c').W.mean().values
    endm=last; end=pd.Series(W[endm]).groupby(c[endm]).mean().values
    # who gets there: batter and pitcher season averages
    P1=pd.DataFrame({'pa':pa,'b':d.batter.values,'p':d.pitcher.values,'y':d.y.values,'W':W}).drop_duplicates('pa'); m=P1.W.mean()
    def lo(col):
        G=P1.groupby([col,'y']).W; S,N1=G.transform('sum'),G.transform('count'); return ((S-P1.W+200*m)/(N1-1+200)-m)
    P1['e']=m+lo('b')+lo('p'); who=seen.merge(P1[['pa','e']],on='pa').groupby('c').e.mean().values
    full=V(names); neu=V([])
    # Shapley share of each factor
    cache={}; 
    def vv(s):
        s=tuple(sorted(s)); 
        if s not in cache: cache[s]=V(s)
        return cache[s]
    Sh={}
    for a in names:
        z0=np.zeros(12); R=[b for b in names if b!=a]
        for r_ in range(6):
            for S in itertools.combinations(R,r_): z0+=math.factorial(r_)*math.factorial(5-r_)/720*(vv(S+(a,))-vv(S))
        Sh[a]=z0
    print('\ncount  ends-here  after(real)  chain  arithmetic-only  who'); 
    for i in range(12): print(C[i],*(f'{x[i]:.3f}' for x in(end,real,full,neu,who)))
    sp=lambda x:x-x[0]
    print('\nchange from 0-0: real | arithmetic | rest'); 
    for i in range(12): print(C[i],f'{sp(real)[i]:+.3f} {sp(neu)[i]:+.3f} {(sp(full)-sp(neu))[i]:+.3f} |',' '.join(f'{a} {sp(Sh[a])[i]:+.3f}' for a in names),'| who',f'{sp(who)[i]:+.3f}')
    dv=sp(real); print('\nslope of arithmetic on real, 11 counts',round(np.polyfit(dv,sp(neu),1)[0],3),'; full chain',round(np.polyfit(dv,sp(full),1)[0],3))
    cz=(x<=1)&(np.abs(z)<=1); y=~np.isnan(x)&~np.isnan(z)
    print('\ncount zone% chase% zone-swing% whiff/swing% wOBA-in-play fastball%')
    for i in range(12):
        q=(c==i)&y; print(C[i],*(round(v,3 if v<1 else 1) for v in(100*cz[q].mean(),100*sw[q&~cz].mean(),100*sw[q&cz].mean(),100*(o[q&sw]==2).mean(),wv[q&ip].mean(),100*(g[q]==0).mean())))
    np.random.seed(1)
