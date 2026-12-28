# 7b2r5's copy of 7b2r4b's sea66.py, for any folder of seasons (DIR=..; /root/w/r75).  7b2r4b (566): the batter to second or past it, of 100 hits in play (no homers; infield hits in, both sides), and per 1,000 team-games, by launch and lines (38 degrees out), gaps (12 to 38), center. MLB (Denver out) and our seasons 104 to 107 (Montreal's park out).   python3 -W ignore sea75.py ARM ..
import pandas as pd,numpy as np,glob,sys,os
from multiprocessing import Pool
def mlb(f): d=pd.read_csv(f,usecols=['game_pk','at_bat_number','events','hc_x','hc_y','launch_angle','home_team','game_year','game_type'],low_memory=False); return d[(d.home_team!='COL')&(d.game_type=='R')]
def our(a): d=pd.concat([pd.read_csv(f,sep='\t',usecols=['game_pk','events','spray','launch_angle','home_team'],low_memory=False) for f in glob.glob(os.environ.get('DIR','/root/w/r75')+'/%s-%d/*.gz'%a)]); return d.assign(arm=a[0],s=a[1])
L=(('under 10',-90,10),('10 to 20',10,20),('20 up',20,90),('all',-90,90)); S=(('lines',38,90),('gaps',12,38),('center',0,12),('all',0,90))
def tab(d,g):
    h=d[d.events.isin(['single','double','triple'])&d.launch_angle.notna()]; x=h.events!='single'; o=[]
    for n,a,b in L:
        for m,p,q in S: c=h.launch_angle.between(a,b,inclusive='left')&h.sp.between(p,q,inclusive='left'); o.append((100*x[c].mean(),1000*(x&c).sum()/g,1000*(~x&c).sum()/g))
    return np.array(o)
if __name__=='__main__':
    with Pool(4) as p: M=pd.concat(p.map(mlb,glob.glob('/root/w/bip/bip-*.csv'))).drop_duplicates(['game_pk','at_bat_number']); O=pd.concat(p.map(our,[(a,s) for a in sys.argv[1:] for s in (104,105,106,107)]))
    M['sp']=np.degrees(np.arctan2(M.hc_x-126,205-M.hc_y)).abs(); O['sp']=O.spray.abs(); mt=[t for t in O.home_team.unique() if t in('MTL','MON')]; print('out:',mt); O=O[~O.home_team.isin(mt)]
    X=[('MLB 24-25',tab(M[M.game_year<2026],2*M[M.game_year<2026].game_pk.nunique())),('MLB 2026',tab(M[M.game_year==2026],2*M[M.game_year==2026].game_pk.nunique()))]
    for a in sys.argv[1:]: R=[tab(d,2*d.game_pk.nunique()) for _,d in O[O.arm==a].groupby('s')]; X.append((a,np.mean(R,0))); print(a,'error of the mean, lines under 10, all: %.1f, %.1f of 100'%(np.std([r[0,0] for r in R],ddof=1)/2,np.std([r[-1,0] for r in R],ddof=1)/2))
    print('of 100 hits (extra bases per 1,000 team-games, singles per 1,000)')
    for i,(n,_,_) in enumerate(L):
        for j,(m,_,_) in enumerate(S): print('%-9s %-7s'%(n,m)+' | '.join('%s %3.0f (%4.0f, %4.0f)'%(k,*t[4*i+j]) for k,t in X))
