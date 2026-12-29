# 7b2f9 (651): shared by parts 6 and 7: MLB's pairs, our seasons' rows, the starts of all four men, the ball's time, the charging rules.
import numpy as np,pandas as pd,glob,os; from scipy.spatial import cKDTree
PO={3:'1B',4:'2B',5:'3B',6:'SS'}; dg=lambda x,y:np.degrees(np.arctan2(x,y)); RR=np.arange(40,231,5.); GX=lambda v:np.floor(np.asarray(v)/15+.5)*15; GY=lambda v:np.floor((np.asarray(v)-.5)/15+.5)*15+.5; BAG=np.array([63.64,63.64])
def ours(arm="hbfw",seeds=(631,632,633,634)):
    L=[]
    for s in seeds: a=np.fromfile('/root/w/s651/%s-%d.f32'%(arm,s),'f4').reshape(-1,102); L.append(np.c_[a,np.full(len(a),s)])
    a=np.concatenate(L).astype(float); a=a[(a[:,1]<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0)]; o=pd.DataFrame(np.c_[a[:,:24],a[:,102]],columns='ev la L code who park bases outs caught sp t x y x3 y3 x4 y4 x5 y5 x6 y6 xp yp bunt s'.split()); o['hit']=o.code>=8; o['err']=o.code==7; o['thru']=o.who>=6; o['inf']=o.who.between(2,5); o['pos']=(o.who+1).astype(int); o['R']=o.L==0
    return o,a[:,24:102:2],a[:,25:102:2]     # rows; seconds and direction at RR
_T=None
def times():   # the ball's seconds to each distance, by speed and launch, middle of our own balls
    global _T
    if _T is None:
        o,t,_=ours(); e=np.clip(((o.ev-40)/4).round(),0,19).astype(int).values; l=np.clip(((o.la+60)/5).round(),0,14).astype(int).values; t=np.where(t<0,np.nan,t); D=pd.DataFrame(t).groupby([e,l]).median(); A=np.full((20,15,39),np.nan); 
        for (i,k),v in zip(D.index,D.values): A[i,k]=v
        for i in range(20):
            for r in range(39): x=A[i,:,r]; g=~np.isnan(x); A[i,:,r]=np.interp(np.arange(15),np.flatnonzero(g),x[g]) if g.any() else 9.
        _T=A
    return _T
def tball(ev,la): A=times(); return A[np.clip(((np.asarray(ev)-40)/4).round(),0,19).astype(int),np.clip(((np.asarray(la)+60)/5).round(),0,14).astype(int)]     # n x 39
def mlb(low=True):
    j=pd.read_pickle('/root/w/jb.pkl'); j=j[(j.pos<7)&~j.bunt&j.launch_angle.notna()&j.mph.notna()&(j.home_team!='COL')]; j=j[j.launch_angle<10] if low else j
    j=j[~((j.wp-j.tp).abs()>25)].copy(); j['thru']=(j.hit==1)&(j.pos_>=7); return j.reset_index(drop=True)
def state(b,o=None): return np.where((np.asarray(b)==1)|(np.asarray(b)==5),1,0)     # a man on first and second base empty: he is held
def starts(j,z,k0=25):   # every man's usual start, worked one way: the fielder's mean by side and state, drawn to his spot's; for the balls z (which name the men), n x 4 x 2 (1B 2B 3B SS)
    j=j.assign(st=state(j.bases)); S=np.zeros((len(z),4,2)); zs=state(z.bases); 
    for i,p in enumerate((3,4,5,6)):
        q=j[j.pos==p]; g=q.groupby(['stand','st'])[['stx','sty']].mean(); f=q.groupby(['fid','stand','st'])[['stx','sty']].agg(['mean','size']); D={k:(v.iloc[0],v.iloc[2],v.iloc[1]) for k,v in f.iterrows()}; G={k:v.values for k,v in g.iterrows()}
        S[:,i]=[(lambda b,d:b if d is None else (np.array(d[:2])*d[2]+b*k0)/(d[2]+k0))(G[s,t],D.get((float(a),s,t))) for a,s,t in zip(z['fielder_%d'%p].astype(float),z.stand,zs)]
    return S
def aside(S,th): r=np.hypot(S[...,0],S[...,1]); return r*np.sin(np.radians(np.clip(th[:,None]-dg(S[...,0],S[...,1]),-85,85)))   # feet from each start to the ball's line, + toward right
def clock(S,th,ev,la,L,legs=None):   # chance of the out by our clock, each man: the best point along the line (reach x throw)
    tb=tball(ev,la); k=(RR>=60)&(RR<=165); r=RR[k]; tb=tb[:,k]; x=np.sin(np.radians(th))[:,None]*r; y=np.cos(np.radians(th))[:,None]*r; run=np.where(np.asarray(L)>0,4.35,4.45); O=np.zeros((len(th),4)); B=np.zeros((len(th),4))
    A=dict(react=.35,glove=4.,v=26.,tau=.45)
    for i in range(4):
        d=np.clip(np.hypot(x-S[:,i,0,None],y-S[:,i,1,None])-A['glove'],0,None); tr=A['react']+d/A['v']+A['tau']*(1-np.exp(-d/9)); b=np.hypot(x-BAG[0],y-BAG[1]); go=np.where(i==0,np.minimum(.35+b/22,.75+b/100),.85+b/118); t=np.maximum(tb,tr*0+tb); p=1/(1+np.exp(-(tb-tr)/.08))/(1+np.exp(-(run[:,None]-t-go)/.12)); O[:,i]=p.max(1); B[:,i]=r[p.argmax(1)]
    return O,B
