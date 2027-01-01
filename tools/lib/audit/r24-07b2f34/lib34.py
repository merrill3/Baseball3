# 7b2f34 (703): shared. 702's MLB and ours with rec34.js's rows; MLB's errors by flag (words read, never kept or printed); each of the pitcher's and catcher's balls replayed at a bar, a failure, a later relay. Counts only.
import os,sys; sys.path.insert(0,os.path.join(os.path.dirname(os.path.abspath(__file__)),'../r24-07b2f33')); from lib33 import *
SD=.07; TS=.3035; WILD=.00864; S34='is34 tb34 turn0 rel0 fl2 cvf tbt see34 m1st cv2'.split(); P_=lambda d:d.end==1; C_=lambda d:d.end==2
def mlb34():
    p=W+'m34.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb27(); L=[]
    for f in sorted(glob.glob(W+'bip/bip-*.csv')):
        d=pd.read_csv(f,encoding='utf-8-sig',usecols='launch_angle launch_speed des home_team events game_pk at_bat_number'.split()); s=d.des.fillna('').str.lower(); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~s.str.contains('bunt')&(d.home_team!='COL')]; s=d.des.fillna('').str.lower()
        L.append(pd.DataFrame(dict(gp=d.game_pk,ab=d.at_bat_number,ev3=d.launch_speed,**{k:s.str.contains(r).values for k,r in dict(tP=r'throwing error by pitcher',fP=r'(?<!throwing )(?<!catch )error by pitcher',tC=r'throwing error by catcher',c2=r'catch(?:ing)? error by (?:second|short)',c1=r'catch(?:ing)? error by first',anyE=r'\berror\b').items()})))
    x=pd.concat(L,ignore_index=True).drop_duplicates(['gp','ab'],keep='last').reset_index(drop=True).drop(columns=['gp','ab']); assert len(x)==len(m) and (x.ev3==m.ev).all(),'rows differ'; m=m.join(x); m.to_pickle(p); return m
def ours34(m,arm): o=ours33(m,arm); a=np.concatenate([np.fromfile(W+'s31/%s-%d.f32.w'%(arm,s),'f4').reshape(-1,10) for s in SE]).astype(float); assert len(a)==len(o); return o.join(pd.DataFrame(a,columns=S34))
DP1=lambda d:d[(d.bases%2==1)&(d.outs<2)&d.end.between(1,6)].copy()
lo=lambda x:1/(1+np.exp(-np.clip(x/SD,-30,30)))
Zq=(np.arange(200)+.5)/200; Zn=np.clip(norm.ppf(Zq),-2.5,2.5)
def pG(o,at,sd=.4): return np.where(o.is34==1,norm.cdf((o.see34.values-at)/sd) if sd else (o.see34.values>at)*1.,0)   # chance he chooses second
def pR(o): return np.where(o.is34==1,lo(o.see34.values),0)                                                                  # the race at second is won
def pT(o,late=0.):                                                                                                       # the relay gets the batter, over the turn's luck
    t=o.tb34.values[:,None]+np.maximum(.2,o.turn0.values[:,None]+TS*Zn-o.rel0.values[:,None])+late+o.fl2.values[:,None]; d=o.tbt.values[:,None]-np.maximum(t,o.cvf.values[:,None]); return np.where(d>-.25,lo(d),0).mean(1)
