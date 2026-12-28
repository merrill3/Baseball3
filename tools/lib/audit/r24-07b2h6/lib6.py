# 7b2h6's shared parts: MLB's flies and the game's flight for them (fly.js, four processes).   from lib6 import *
import numpy as np,pandas as pd,json,os,subprocess,sys; HERE=os.path.dirname(os.path.abspath(__file__)); TMP='/root/w/h6'; os.makedirs(TMP,exist_ok=True)
# the real parks' height over the sea, ft (public figures, rounded)
ELEV=dict(AZ=1080,ATL=1050,BAL=30,BOS=20,CHC=600,CWS=595,CIN=490,CLE=660,COL=5190,DET=600,HOU=45,KC=860,LAA=160,LAD=510,MIA=10,MIL=600,MIN=815,NYM=10,NYY=40,ATH=25,PHI=20,PIT=730,SD=20,SEA=15,SF=10,STL=455,TB=45,TEX=545,TOR=270,WSH=25)
IN='ev la p L aa spinZ cutZ dragZ airZ elev'.split(); OUT='r dir t r5 dir5 s0 hrs fence hr1 clear fence1 k1 top _a _b _c'.split()
def fly(d,name='x',levers=None,mul=None,aim=True,parks=4,seed=1,air=''):
    f='%s/%s.in'%(TMP,name); d[IN].values.astype('f4').tofile(f); e=dict(os.environ,LEVERS=json.dumps(levers or {}),MUL=json.dumps(mul or {}),AIM='1' if aim else '0',PARKS=str(parks),SEED=str(seed),AIR=air); P=[subprocess.Popen(['node',HERE+'/fly.js',f,f+'.out',str(i),'4'],env=e) for i in range(4)]
    assert all(p.wait()==0 for p in P); o=np.concatenate([np.fromfile('%s.out.%d'%(f,i),'f4') for i in range(4)]).reshape(-1,16).astype(float); assert len(o)==len(d); [os.remove('%s.out.%d'%(f,i)) for i in range(4)]; return pd.DataFrame(o,columns=OUT,index=d.index)
def draws(d,seed): g=np.random.default_rng(seed); z=g.normal(0,1,(len(d),4)); return d.assign(spinZ=z[:,0],cutZ=z[:,1],dragZ=z[:,2],airZ=z[:,3],la=d.la0+g.uniform(-.5,.5,len(d)),ev=d.ev0+g.uniform(-.05,.05,len(d)))
def mlb(ev=85,la=(10,60),col=True):
    d=pd.read_pickle('/root/w/f.pkl'); d=d[(d.ev>=ev)&d.la.between(*la)&d.dist.notna()&d.p.notna()&(d.p.abs()<=46)&~d.foul].copy(); d=d if col else d[d.park!='COL']; d['p']=d.p.clip(-45,45); d['has']=d.aa.between(-30,50); m=d.aa.where(d.has).groupby([d.la//3,d.p//10,d.R]).transform('mean'); d['aa']=d.aa.where(d.has,m.fillna(9.)); d['elev']=d.park.map(ELEV).astype(float); d['L']=(~d.R)*1.; d['la0']=d.la.astype(float); d['ev0']=d.ev; return d.drop(columns=['des']).reset_index(drop=True)
T=lambda a,f='%5.1f':' '.join('%5s'%'.' if x!=x else f%x for x in a)
