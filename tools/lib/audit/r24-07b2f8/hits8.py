# 7b2f8 (631): Savant's own estimate for MLB's hits through the infield, as low.py joins the outs: same season, month, fielder, spot, side, home or away, exit speed. htr: 1 alone, 2 dealt, 3 a like joined one's place. Writes /root/w/ht.pkl (row for row with q.pkl: hx, hy cell middles, hp charged fielder's spot, hsx, hsy his start, htr, t direction everything tracked) and /root/w/qt.f32.   run.py hits8.py
import pandas as pd,numpy as np,glob,json; from multiprocessing import Pool; from scipy.spatial import cKDTree
K=dict(year='y',api_game_date_month_mm='mo',target_mlb_id='id',target_id='pos',resp_bat_side='stand',intercept_point_x='ix',intercept_point_y='iy',intercept_fielder_starting_position_x='sx',intercept_fielder_starting_position_y='sy',h_launch_speed='mph',is_home_fld='home')
KEY='y mo id pos stand mph home'.split()
def oaa(f): return pd.DataFrame([{K[k]:x.get(k) for k in K} for x in json.load(open(f)) if str(x.get('target_id')) in '3456' and str(x.get('is_hit_into_play_basehit'))=='1' and x.get('intercept_direction_group')!='Back'],columns=list(K.values()))
if __name__=='__main__':
    with Pool(4) as P: a=pd.concat(P.map(oaa,sorted(glob.glob('/root/w/oaa/*.json')),chunksize=1),ignore_index=True)
    for c in a.columns.difference(['stand']): a[c]=pd.to_numeric(a[c],errors='coerce')
    q=pd.read_pickle('/root/w/q.pkl').reset_index(drop=True); lc=pd.read_pickle('/root/w/lowc.pkl'); lc=lc[(lc.hit==1)&(lc.pos<7)]; L=[]   # every hit of the search files that could own a listed play (launch under 16), so that a pair alone is alone
    H=pd.read_pickle('/root/w/lowc.pkl'); H=H[H.hit==1].copy(); H['ab']=H.game_pk*1000+H.at_bat_number
    for p in (3,4,5,6): x=H[(H.pos>=7)|(H.pos==p)].copy(); x['id']=x['fielder_%d'%p]; x['pos_']=x.pos; x['pos']=p; L.append(x)
    t=pd.concat(L,ignore_index=True)[KEY+['ab','pos_','p']]; a['n']=a.groupby(KEY).id.transform('size'); t['n']=t.groupby(KEY).id.transform('size'); m=t.merge(a,on=KEY,suffixes=('','_a')); m['g']=np.degrees(np.arctan2(m.ix+7,m.iy-6.5)); m=m[(m.g-m.p).abs()<=25]
    one=m[(m.n==1)&(m.n_a==1)&(m.pos_>=7)].drop_duplicates('ab',keep=False); r=np.random.default_rng(4); two=m[(m.pos_>=7)&~m.ab.isin(one.ab)].copy(); two['u']=(two.g-two.p).abs()*0+r.random(len(two)); two['aid']=two.ix.astype(str)+two.iy.astype(str)+two.id.astype(str)+two.mo.astype(str)+two.y.astype(str)+two.mph.astype(str)+two.stand; two=two.sort_values('u').drop_duplicates('ab').drop_duplicates('aid')
    q['hx']=q['hy']=q['hsx']=q['hsy']=q['hp']=np.nan; q['htr']=0; at=pd.Series(q.index,q.ab).groupby(level=0).first()
    for h,z in ((1,one),(2,two)):
        z=z[z.ab.isin(at.index)]; i=at[z.ab].values; k=(q.pos.values[i]>=7); z=z[k]; i=i[k]; q.loc[i,'hx']=z.ix.values+7; q.loc[i,'hy']=z.iy.values-6.5; q.loc[i,'hsx']=z.sx.values+7; q.loc[i,'hsy']=z.sy.values-6.5; q.loc[i,'hp']=z.pos.values; q.loc[i,'htr']=h
    th=q.pos>=7
    for s in 'RL':
        A=q[th&(q.stand==s)&(q.htr==1)]; B=q[th&(q.stand==s)&(q.htr==0)]; f=lambda d:np.c_[d.p,(d.ev/4),d.la/3]; k=cKDTree(f(A)).query(f(B),k=5)[1][np.arange(len(B)),r.integers(0,5,len(B))]
        for c in 'hx hy hsx hsy hp'.split(): q.loc[B.index,c]=A[c].values[k]
        q.loc[B.index,'htr']=3
    print('hits through',th.sum(),'alone, dealt, a like one:',q[th].htr.value_counts().sort_index().to_dict(),'| Savant lists hits (launch any) %d'%len(a))
    r=np.random.default_rng(6); q['t']=np.where(th,np.degrees(np.arctan2(q.hx+r.uniform(-7.5,7.5,len(q)),q.hy+r.uniform(-7.5,7.5,len(q)))),q.q); X=np.fromfile('/root/w/q.f32','f4').reshape(-1,7); X[:,2]=q.t; X[:,6]=np.where(th,np.hypot(q.hx,q.hy).clip(90,180),X[:,6]); X.astype('f4').tofile('/root/w/qt.f32')
    q[['ab','hx','hy','hsx','hsy','hp','htr','t']].to_pickle('/root/w/ht.pkl'); d=q.p-q.t
    for n,k in (('all through',th),('alone only',q.htr==1),('dealt',q.htr==2)): print('written less tracked, hits through, %s: n %d mean %.2f sd %.1f, 10 25 50 75 90 %s'%(n,k.sum(),d[k].mean(),d[k].std(),' '.join('%.1f'%v for v in np.percentile(d[k],[10,25,50,75,90]))),'| by side R L','%.2f %.2f'%tuple(d[k&(q.stand==s)].mean() for s in 'RL'))
