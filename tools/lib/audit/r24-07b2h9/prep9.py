# 7b2h9: MLB's balls launched under 10 degrees (no bunts by the play's text, Denver out) for the bench, at their tracked places by 651's join by batter. After ../r24-07b2f9b/join651.py.   python3 -I -W ignore prep9.py
#   /root/w/q9.pkl one row a ball, q9.f32 the tosser's (ev la direction aa L bases feet), sp9.f32 the batter's sprint speed (0: none).
#   off: the hit went off an infielder's glove to an outfielder (hit_location an infielder's, the text sends it to an outfielder). inh: an infield hit, like for like with ours. No name leaves this script.
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
def one(f): d=pd.read_csv(f,low_memory=False,usecols=['game_pk','at_bat_number','des','attack_angle']); d['toof']=d.des.fillna('').str.contains(r'(?:to|by) (?:left|center|right) fielder'); d['ab']=d.game_pk*1000+d.at_bat_number; return d[['ab','toof']]
if __name__=='__main__':
    with Pool(4) as P: t=pd.concat(P.map(one,sorted(glob.glob('/root/w/bip/bip-*.csv')))).drop_duplicates('ab')
    b=pd.read_pickle('/root/w/bb.pkl').reset_index(); b=b[(b.launch_angle<10)&~b.bunt&(b.home_team!='COL')&b.launch_speed.notna()&b.hc_x.notna()].merge(t,on='ab',how='left')
    j=pd.read_pickle('/root/w/jb.pkl')[['ab','tx','ty','stx','sty','ds','tp','wp','pos','esr']].rename(columns={'pos':'lp','wp':'wpj'}); b=b.merge(j,on='ab',how='left'); bad=(b.tp-b.wpj).abs()>25; b.loc[bad,['tx','ty','tp']]=np.nan
    n0=len(b); r=np.random.default_rng(5); T=b.tx.notna()&(b.pos_>0); q=np.degrees(np.arctan2(b.tx+r.uniform(-7.5,7.5,n0),b.ty+r.uniform(-7.5,7.5,n0))); b['q']=np.where(T,q,b.wp); b['trk']=T
    b['far']=np.where(T,np.hypot(b.tx,b.ty).clip(90,180),np.where(b.pos_>=7,200.,60.)); b=b[b.q.abs()<45.3].reset_index(drop=True); b['ev'],b['la']=b.launch_speed,b.launch_angle; b['R']=b.stand=='R'; b['b']=b.bases; b['outs']=b.outs_when_up; b['aa']=b.attack_angle.fillna(9.); b['lj']=b.la+np.random.default_rng(7).uniform(-.5,.5,len(b))
    b['off']=(b.hit==1)&b.pos_.between(1,6)&b.toof; b['inh']=((b.hit==1)&b.pos_.between(1,6)&~b.off)*1; b['ofh']=((b.hit==1)&~(b.inh==1))*1
    s=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in (2024,2025,2026)])[['player_id','y','sprint_speed','competitive_runs','hp_to_1b']].drop_duplicates(['player_id','y']).rename(columns=dict(player_id='batter',sprint_speed='v',competitive_runs='runs',hp_to_1b='h1')); b=b.merge(s,on=['batter','y'],how='left')
    b.drop(columns=['des'],errors='ignore').to_pickle('/root/w/q9.pkl'); b[['ev','lj','q','aa','R','b','far']].assign(R=lambda x:1.-x.R).values.astype('f4').tofile('/root/w/q9.f32'); b.v.fillna(0).values.astype('f4').tofile('/root/w/sp9.f32')
    print('low balls',len(b),b.groupby('y').size().to_dict(),'| tracked %.3f'%b.trk.mean(),'| with a speed',b.groupby('y').v.apply(lambda x:round(x.notna().mean(),4)).to_dict())
    print('of 1,000: hits %.1f, infield hits as named %.1f, off a glove to an outfielder %.1f, like for like %.1f, errors %.1f, no fielder named %.1f'%tuple(1000*x.mean() for x in (b.hit,(b.hit==1)&b.pos_.between(1,6),b.off,b.inh,b.err,b.pos_==0)))
