# independent loader: MLB raw csv -> mlb.pkl ; ours raw f32 -> ours.pkl (in scratch). counts only.
import glob,os,sys,numpy as np,pandas as pd
from multiprocessing import Pool
W='/root/w'; SC=os.path.dirname(os.path.abspath(__file__))
UC='game_pk game_year at_bat_number pitch_number batter des description stand home_team launch_speed launch_angle intercept_ball_minus_batter_pos_y_inches intercept_ball_minus_batter_pos_x_inches plate_x plate_z sz_top sz_bot release_speed bat_speed swing_length attack_angle attack_direction swing_path_tilt balls strikes pitch_type'.split()
def rd(f):
    d=pd.read_csv(f,low_memory=False,encoding='utf-8-sig',usecols=lambda c:c in UC)
    d['bunt']=d.des.fillna('').str.lower().str.contains('bunt'); return d.drop(columns='des')
def mlb():
    K=['game_pk','at_bat_number','pitch_number']; L=[]
    with Pool(4) as P:
        for j,k in ((2,'bip'),(1,'foul'),(0,'miss')):
            fs=sorted(glob.glob(W+'/%s/%s-*.csv'%(k,k))); d=pd.concat(P.map(rd,fs),ignore_index=True); n=len(d); d=d.drop_duplicates(K)
            print(k,'files',len(fs),'rows',n,'after dedupe',len(d),'labels',d.description.value_counts().to_dict(),'bunt-worded',int(d.bunt.sum()),'missing cols',[c for c in UC if c not in d.columns and c!='des'])
            d['src']=j; L.append(d)
    d=pd.concat(L,ignore_index=True); n=len(d); d=d.drop_duplicates(K); print('in two lists',n-len(d)); d.to_pickle(SC+'/mlb_raw.pkl'); return d
NM='route game who high inn p R type mph ins z vaa vz bs dv dvT aa dep out0 out1 spot end x woff mean wide reach usual aim lk csd over meet sqh hz gs ne la ev ad tm'.split()+['balls','st','bytime','push','row']
def ours():
    L=[]
    for s in (631,632,633,634):
        a=np.fromfile(W+'/s749/joined3-%d.sw.f32'%s,'f4').reshape(-1,46); d=pd.DataFrame(a.astype(float),columns=NM); d['y']=s; L.append(d); print(s,'swings',len(d),'missed',int((d.route==0).sum()),'high',int((d.high==1).sum()))
    d=pd.concat(L,ignore_index=True); d.to_pickle(SC+'/ours_raw.pkl'); return d
if __name__=='__main__':
    mlb(); ours()
