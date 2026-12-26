# 4b10a's shared loader: pitches as (toward the arm side, height), feet.   python3 base10a.py OUT.pkl DIR..   (one pickle for each side: MLB's ruled cache, or ours)
import pandas as pd,numpy as np,glob,sys,os,warnings; from multiprocessing import Pool; warnings.filterwarnings('ignore')
C='game_pk at_bat_number pitch_number pitcher batter pitch_type plate_x plate_z balls strikes stand p_throws arm_angle events description sz_top sz_bot on_1b on_2b on_3b release_speed'.split(); S='pitch_type stand p_throws description events'.split(); T='FF SI FC SL ST CU CH FS'.split()
def one(a):
    k,p=a; d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c not in S: d[c]=pd.to_numeric(d[c],errors='coerce')
    d['full']=d.on_1b.notna()&d.on_2b.notna()&d.on_3b.notna(); d['bb']=(d.events=='walk'); d['hbp']=d.description=='hit_by_pitch'; d['pa']=d.events.notna()&(d.events!='')
    d['t']=d.pitch_type.replace({'KC':'CU','CS':'CU','SV':'ST'}); d['y']=k; d=d[d.plate_z.notna()&d.plate_x.notna()&d.t.isin(T)&(d.strikes<3)&(d.balls<4)].copy()
    d['a']=np.where(d.p_throws=='R',-d.plate_x,d.plate_x); d['z']=d.plate_z; d['same']=d.stand==d.p_throws; d['c']=(d.balls*10+d.strikes).astype(int)
    return d[['y','game_pk','at_bat_number','pitch_number','pitcher','batter','t','a','z','plate_x','same','stand','p_throws','c','arm_angle','sz_top','sz_bot','full','bb','hbp','pa','description','release_speed']]
def resid(d,by=('y','pitcher','t','c','same'),n=8):
    "each pitch off its own group's mean; groups of n or more; scaled so a group's spread is unbiased"
    g=d.groupby(list(by),sort=False); m=g.a.transform('size'); d=d.assign(ga=g.a.transform('mean'),gz=g.z.transform('mean'),m=m)[m>=n]; k=np.sqrt(d.m/(d.m-1)); return d.assign(ea=(d.a-d.ga)*k,ez=(d.z-d.gz)*k)
def shape(a,z):
    "angle of the long axis (degrees, 0 flat to the arm side, 90 straight up, below 0 up to the glove side), spread along, across, r"
    A,Z,X=(a*a).mean(),(z*z).mean(),(a*z).mean(); h=np.hypot((A-Z)/2,X); return np.degrees(.5*np.arctan2(2*X,A-Z)),np.sqrt((A+Z)/2+h),np.sqrt((A+Z)/2-h),X/np.sqrt(A*Z)
if __name__=='__main__':
    L=[(os.path.basename(p)[8:12] if 'ruled' in x or 'cache' in x else x.rstrip('/').split('-')[-1],p) for x in sys.argv[2:] for p in sorted(glob.glob(x+'/pitches-*.tsv.gz'))]
    with Pool(4) as P: D=pd.concat(P.map(one,L)).reset_index(drop=True)
    for c in ('y','t','stand','p_throws','description'): D[c]=D[c].astype('category')
    D.to_pickle(sys.argv[1]); print(len(D),D.groupby('y',observed=True).size().to_dict(),'hbp',int(D.hbp.sum()),'arm',round(D.arm_angle.notna().mean(),2))
