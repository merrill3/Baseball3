# 7b2f11 (664): shared: MLB's fielded low balls and ours, where met, on the same 15 ft squares, drawn the same way. Counts only. Run from this folder, python3 -I -W ignore.
import sys,os; sys.path.insert(0,'../r24-07b2f9b'); ARG=[a for a in sys.argv[1:]]; sys.argv=['x']+(['DEFL=1'] if 'DEFL=1' in ARG else []); from lib651 import *; import glob
SEEDS=(631,632,633,634); SPD=((0,75),(75,85),(85,95),(95,140)); SID=((0,5),(5,10),(10,15),(15,20),(20,99)); SN=['<75','75-85','85-95','95+']; DN=['0-5','5-10','10-15','15-20','20+']; NM={3:'first',4:'second',5:'third',6:'short'}
def lateral(sx,sy,x,y): R=np.hypot(sx,sy); return np.abs(R*np.sin(np.radians(np.clip(dg(x,y)-dg(sx,sy),-85,85))))
def sprint():
    L=[pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')[['player_id','sprint_speed']].assign(y=y) for y in (2024,2025,2026)]; return pd.concat(L).drop_duplicates(['player_id','y'])
def state3(z): return np.where(z.bases==0,0,np.where(z.bases==1,1,2))
def mark_in(z):   # infield in: a man on third, under two out, starting 15 ft or more in of his usual depth with nobody on (batter's side)
    R=np.hypot(z.stx,z.sty); u=R[z.bases==0].groupby([z.pos[z.bases==0],z.L[z.bases==0]]).mean(); d=R-pd.MultiIndex.from_arrays([z.pos,z.L]).map(u).astype(float); return (z.bases>=4)&(z.outs<2)&(d<=-15)
_J=None
def mlbmet(seed=1):   # every tracked low ball an infielder had: outs and errors, and infield hits
    global _J
    if _J is None:
        j=mlb(); j=j[(j.pos_==j.pos)&~j.thru&(j.pos>=3)].copy(); s=sprint(); j=j.merge(s,left_on=['batter','y'],right_on=['player_id','y'],how='left'); j['sp']=j.sprint_speed; j['L']=(j.stand=='L')*1; j['outs']=j.outs_when_up; j['ev'],j['la']=j.mph,j.launch_angle; j['inn']=mark_in(j); _J=j
    j=_J.copy(); r=np.random.default_rng(seed); u=lambda:r.uniform(-7.5,7.5,len(j)); a,b,c,d=j.tx+u(),j.ty+u(),j.stx+u(),j.sty+u(); j['met']=np.hypot(a,b); j['dep']=np.hypot(c,d); j['io']=j.met-j.dep; j['side']=lateral(c,d,a,b); return j
def legs(arm):
    L=[]
    for q in SEEDS:
        a=np.fromfile('/root/w/s651/%s-%d.f32'%(arm,q),'f4').reshape(-1,102); g=np.fromfile('/root/w/s651/%s-%d.f32.legs'%(arm,q),'f4').reshape(-1,52); v=np.fromfile('/root/w/s651/%s-%d.f32.v'%(arm,q),'f4'); assert len(a)==len(g)==len(v); k=(a[:,1].astype(float)<9.5)&(a[:,5]!=-1)&(a[:,5]!=-3)&(a[:,23]==0); L.append(np.c_[g[k],v[k]])
    return np.concatenate(L).astype(float)
_O={}
def all4(arm):
    if arm not in _O: o,t,d=ours(arm,SEEDS); G=legs(arm); assert len(G)==len(o); _O[arm]=(o.reset_index(drop=True),t,d,G)
    return _O[arm]
def ourmet(arm='like2',seed=1,exact=False):
    o,t,d,G=all4(arm); o=o.assign(bs=G[:,52],row=np.arange(len(o))); o=o[o.inf].copy(); n=np.arange(len(o)); S=np.stack([np.c_[o['x%d'%p],o['y%d'%p]] for p in (3,4,5,6)],1)[n,o.pos.values-3]; o['stx'],o['sty']=S[:,0],S[:,1]; o['sp']=o.bs; o['inn']=mark_in(o); o['game_pk']=n
    if exact: a,b,c,e=o.x,o.y,o.stx,o.sty
    else: r=np.random.default_rng(seed+50); u=lambda:r.uniform(-7.5,7.5,len(o)); a,b,c,e=GX(o.x)+u(),GY(o.y)+u(),GX(o.stx)+u(),GY(o.sty)+u()
    o['met']=np.hypot(a,b); o['dep']=np.hypot(c,e); o['io']=o.met-o.dep; o['side']=lateral(c,e,a,b); return o
def q3(x):   # 10th, 50th, 90th, the middle's error
    x=np.sort(np.asarray(x)); n=len(x)
    if n<40: return None
    k=.5/np.sqrt(n); lo,hi=np.quantile(x,[max(0,.5-k),min(1,.5+k)]); return (*np.quantile(x,[.1,.5,.9]),(hi-lo)/2,n)
def pool(F,cut,seeds=(1,2,3)):   # the mean over draws of the squares
    R=[q3(cut(F(s)).io) for s in seeds]; 
    return None if any(r is None for r in R) else np.mean(R,0)
def show(r): return '       too few       ' if r is None else '%4.0f %5.1f %4.0f (%.1f) %6d'%tuple(r)
def ev_(z,i): return z[(z.ev>=SPD[i][0])&(z.ev<SPD[i][1])]
def sd_(z,i): return z[(z.side>=SID[i][0])&(z.side<SID[i][1])]
