# 7b2f18 (683): shared: MLB's low balls with where they were met (Savant's hc_x, hc_y), and ours with rec18.js's OUT.p. Counts only.
import sys; sys.path.insert(0,'../r24-07b2f17'); exec(open('../r24-07b2f17/part1.py').read().split("if __name__")[0])
import json
KIND=(('hard, no chop',1,0),('hard chop',1,1),('soft, no chop',0,0),('soft chop',0,1)); KN=[k[0] for k in KIND]
SB=[0,2,4,6,8,10,1e9]; SN=['0-2','2-4','4-6','6-8','8-10','10+']; ZN=['plate','middle','lines']
def kind(ev,chop): return np.where(ev>=85,np.where(chop,1,0),np.where(chop,3,2))
def zone(x,y): r=np.hypot(x,y); a=np.abs(np.degrees(np.arctan2(x,y))); return np.where(r<30,0,np.where(a<=22,1,2))
def mlb18():
    p='/root/w/mlb18.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=['launch_angle','launch_speed','hit_location','des','home_team','game_year','events','hc_x','hc_y']); t=d.des.fillna('').str.lower(); d=d[~t.str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&(d.launch_angle<10)&d.launch_speed.notna()]
        x,y=(d.hc_x-126)*2.375,(205-d.hc_y)*2.375; hit=d.events.isin(['single','double','triple'])
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,x=x,yy=y,side=55*np.sin(np.arctan2(x,y)),hit=hit,err=d.events=='field_error',w=1.)))
    m=pd.concat(L,ignore_index=True); m['chop']=m.la<-15; m['kind']=kind(m.ev,m.chop); m.to_pickle(p); return m
def ours18(a,nset):   # low balls; man: first touched by (1 P .. 6 SS, 7+ outfield, by the glove at 675's share as part1.py's Pballs)
    o=ours17(a); q=[]
    for s in SEEDS: q.append(np.fromfile('/root/w/s15/%s-%d.f32.p'%(a,s),'f4').reshape(-1,10+2*nset))
    q=np.concatenate(q); names='side mx my mt px py tn near end tend'.split(); keep=o.index.values; o=o[o.la<9.5]; q=q[o.index.values]
    for i,n in enumerate(names): o[n]=q[:,i].astype(float)
    P=q[:,10:]; o=o.reset_index(drop=True); g=(o.past>=0)&(o.who>=6)&o.hit; k=min(1,KNOCKED/(1000*g.sum()/len(o))); o['by']=(o.past==0)&(o.who!=0); o['chop']=o.la<-15.5; o['kind']=kind(o.ev,o.chop); o['pw']=np.where(o.who==0,1.,np.where(o.by,k,0.)); return o,P[:,0::2].astype(int),P[:,1::2],k
