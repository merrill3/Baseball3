# 7b2f15 (677): shared: MLB's balls first touched by an infielder with the batter's season home to first (Savant), and ours from rec15.js. Counts only.
import csv,glob,os,numpy as np,pandas as pd
SEEDS=(631,632,633,634); COL='ev la code who bases outs v L past k st stt str dive stran g T0 up ran xfer hurry thft tht cov tb t1 carry base margin arm feet'.split()
EDGE=[0,4.15,4.25,4.35,4.45,4.55,4.65,4.8,99]; BN=['<4.15','4.15','4.25','4.35','4.45','4.55','4.65','4.8+']; MEN=((3,'first'),(4,'second'),(5,'third'),(6,'short'),(1,'pitcher')); KNOCKED=9.7   # of 1,000 low balls, MLB's hits touched by an infielder and ended with an outfielder (675)
def mlb():
    p='/root/w/mlb15.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    H={}
    for y in (2024,2025,2026):
        for r in csv.DictReader(open('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig')):
            try: H[y,int(r['player_id'])]=float(r['hp_to_1b'])
            except ValueError: pass
    L=[]
    for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols=['launch_angle','launch_speed','hit_location','des','home_team','game_year','batter','events','game_pk','stand']); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')]
        L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,h2f=[H.get((a,b),np.nan) for a,b in zip(d.game_year,d.batter)],hit=d.events.isin(['single','double','triple']),err=d.events=='field_error',L=d.stand=='L')))
    m=pd.concat(L,ignore_index=True); m.to_pickle(p); return m
def ours(arm,seeds=SEEDS):
    L=[]
    for s in seeds: f='/root/w/s15/%s-%d.f32'%(arm,s); a=np.fromfile(f,'f4').reshape(-1,31).astype(float); x=np.fromfile(f+'.x','f4').reshape(-1,3).astype(float); assert len(a)==len(x); d=pd.DataFrame(a,columns=COL); d['h2f'],d['lost'],d['clean']=x.T; d['y']=s; L.append(d)
    o=pd.concat(L,ignore_index=True); o['hit']=o.code>=8; o['err']=o.code==7; o['man']=np.where(o.who<6,o.who+1,7).astype(int); o['glove']=(o.past>=0)&(o.man==7); o['w']=1.0; return o
def touch(o,r='c'):   # the balls first touched by an infielder: reading a none, b all, c MLB's 9.7 of those by the glove
    t=o[(o.man<7)|o.glove].copy(); g=t.glove; w={'a':0,'b':1,'c':KNOCKED/(1000*(g&t.hit).sum()/len(o))}[r]; t['w']=np.where(g,w,1.0); t['man']=np.where(g,t.past+1,t.man).astype(int); return t[t.w>0]
def prep(d): d=d.copy(); d['hard']=d.ev>=85; d['chop']=d.la<(-15.5 if 'code' in d else -15); d['b']=np.digitize(d.h2f,EDGE)-1; d['s']=d.hit|d.err; return d
def cell(d,what,ys=None):   # level of 100, its error (the larger of the count's and the years' or seasons'), balls
    w=d.w.values if 'w' in d else np.ones(len(d)); x=d[what].values.astype(float); n=w.sum()
    if n<1: return np.nan,np.nan,0
    p=(w*x).sum()/n; c=np.sqrt(max(p*(1-p),1e-4)/n); q=[(w[k]*x[k]).sum()/w[k].sum() for k in (d.y.values==y for y in d.y.unique()) if k.any()]; return 100*p,100*max(c,np.std(q,ddof=1)/np.sqrt(len(q)) if len(q)>2 else 0),n
def curve(d,what): return np.array([cell(d[d.b==i],what) for i in range(8)]).T
pct=lambda x,q=(10,50,90),f='%.2f':' '.join(f%v for v in np.percentile(x,q)) if len(x) else '-'
