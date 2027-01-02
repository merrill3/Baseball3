# independent loader: MLB from the raw csvs, ours from the raw f32 (+ the session's pkl only for its replaced ev)
import os,glob,sys,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'; S=os.path.dirname(os.path.abspath(__file__))
CB='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle attack_angle attack_direction swing_path_tilt intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches plate_x plate_z release_speed bat_speed'.split()
def rd(f):
    h=pd.read_csv(f,nrows=0,encoding='utf-8-sig').columns; return pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=[c for c in CB if c in h])
def build(d,fair):
    s=np.where(d.stand=='R',-1.,1.)
    m=pd.DataFrame(dict(y=d.game_year.values,game=d.game_pk.values,who=d.batter.values,R=(d.stand=='R').values,mph=d.release_speed.values,ins=d.plate_x.values*s,z=d.plate_z.values,bs=d.bat_speed.values,aa=d.attack_angle.values,ad=-d.attack_direction.values,dep=d.intercept_ball_minus_batter_pos_y_inches.values,la=d.launch_angle.values,ev=d.launch_speed.values,high=(d.home_team=='COL').values)); m['fair']=fair; return m
def mlb():
    p=S+'/mlb.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    with Pool(4) as P:
        a=pd.concat(P.map(rd,sorted(glob.glob(W+'/bip/bip-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
        b=pd.concat(P.map(rd,sorted(glob.glob(W+'/foul/foul-*.csv'))),ignore_index=True).drop_duplicates(['game_pk','at_bat_number','pitch_number'])
    print('rows fair',len(a),'foul file',len(b),'foul labels',b.description.value_counts().to_dict())
    a=a[~a.des.fillna('').str.lower().str.contains('bunt')]; b=b[b.description=='foul']
    m=pd.concat([build(a,True),build(b,False)],ignore_index=True); m=m[~m.high].reset_index(drop=True); m.to_pickle(p); return m
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()
def ours():
    p=S+'/ours.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    L=[]
    for s in (631,632,633,634):
        d=pd.DataFrame(np.fromfile(W+'/s749/joined3-%d.f32'%s,'f4').reshape(-1,41),columns=NM)[['route','who','high','mph','ins','z','bs','aa','dep','la','ev','ad','x']].astype('f8'); d['y']=s; L.append(d)
    d=pd.concat(L,ignore_index=True); q=pd.read_pickle(W+'/o749.pkl'); assert len(q)==len(d) and np.allclose(q.evw.values,d.ev.values) and np.allclose(q.dep.values,d.dep.values)
    d['evw']=d.ev; d['ev']=q.ev.values; d['fair']=d.route>=6; d['la']=np.round(d.la); d=d[d.high!=1].reset_index(drop=True); d.to_pickle(p); return d
if __name__=='__main__':
    m=mlb(); F=['ad','aa','bs','ins','la','ev','dep','mph']
    print('MLB Colorado out: fair %d fouls %d'%(m.fair.sum(),(~m.fair).sum()))
    t=m[F].notna().all(axis=1); print('tracked with speed: fair %d fouls %d'%((t&m.fair).sum(),(t&~m.fair).sum()))
    f=m[~m.fair]; print('fouls lacking ev %.1f of 100; of those with dep+bs %.1f'%(100*f.ev.isna().mean(),100*f[f.ev.isna()][['dep','bs']].notna().all(axis=1).mean()))
    print('fouls by year lacking ev',(100*f.ev.isna().groupby(f.y).mean()).round(1).to_dict(), 'lacking dep',(100*f.dep.isna().groupby(f.y).mean()).round(1).to_dict())
    o=ours(); print('ours rows',len(o),'fair',int(o.fair.sum()),'routes',o.route.value_counts().sort_index().to_dict()); print('ours ev!=evw by route',(o.ev!=o.evw).groupby(o.route).mean().round(3).to_dict())
    print('ours ev mean by route (used, as recorded)',o.groupby('route').ev.mean().round(1).to_dict(),o.groupby('route').evw.mean().round(1).to_dict())
