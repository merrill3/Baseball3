# 4d1 (739): shared. One frame for MLB (/root/w/all) and ours (/root/w/us), own levels after the architect's homewho.py. Counts only.
import os,sys,glob,numpy as np,pandas as pd; from multiprocessing import Pool
W='/root/w'; HD=os.path.dirname(os.path.abspath(__file__)); OUT=HD+'/out/'
WT={'walk':.69,'hit_by_pitch':.72,'single':.88,'double':1.25,'triple':1.58,'home_run':2.03}; SW={'swinging_strike','swinging_strike_blocked','foul','foul_tip','hit_into_play','foul_bunt','missed_bunt','bunt_foul_tip'}; BU={'foul_bunt','missed_bunt','bunt_foul_tip'}; MI={'swinging_strike','swinging_strike_blocked','foul_tip'}
NO=['','truncated_pa','pickoff_caught_stealing_2b','pickoff_caught_stealing_3b','pickoff_caught_stealing_home','caught_stealing_2b','caught_stealing_3b','caught_stealing_home','pickoff_1b','pickoff_2b','pickoff_3b','pickoff_error_1b','pickoff_error_2b','pickoff_error_3b','other_out','other_advance','stolen_base_2b','stolen_base_3b','stolen_base_home','wild_pitch','passed_ball','game_advisory','ejection','runner_double_play','intent_walk','catcher_interf']
KEEP='game_pk game_date at_bat_number pitch_number inning h batter pitcher stand p_throws balls strikes pitch_type release_speed plate_x plate_z e launch_speed launch_angle bat_speed home_team bat_score post_bat_score post_home_score post_away_score on_2b outs_when_up vx0 vy0 ev sw whiff take cs pa k bb w bip y'.split()
def prep(d,y):
    d['y']=y; d['h']=(d.inning_topbot.astype(str).str[0]=='B').astype(int); D=d.description.astype(str)
    d['ev']=d.events.fillna('').astype(str).str.strip(); d['pa']=~d.ev.isin(NO); d['k']=d.ev.str.startswith('strikeout'); d['bb']=d.ev.eq('walk'); d['w']=d.ev.map(WT).fillna(0.)
    d['bip']=d.pa&~(d.k|d.bb|d.ev.eq('hit_by_pitch')); d['sw']=D.isin(SW)&~D.isin(BU); d['whiff']=D.isin(MI)&d.sw; d['cs']=D.eq('called_strike'); d['take']=d.cs|D.isin(['ball','blocked_ball'])
    hw=np.where(d.sz_top>0,(d.sz_top-d.sz_bot)/2,.8); mid=np.where(d.sz_top>0,(d.sz_top+d.sz_bot)/2,2.55); d['e']=np.maximum(abs(d.plate_x)-.83,abs(d.plate_z-mid)-hw-.12)*12
    d['pitch_type']=d.pitch_type.fillna('').replace({'KC':'CU','CS':'CU','SV':'ST','FO':'FS'})
    return d.reindex(columns=KEEP)
def order(d):
    d=d.sort_values(['game_pk','at_bat_number','pitch_number']).reset_index(drop=True); d['pn']=d.groupby(['game_pk','pitcher']).cumcount()+1; d['sp']=d.groupby(['game_pk','h']).pitcher.transform('first').eq(d.pitcher)
    p=d[d.pa]; bf=p.groupby(['game_pk','pitcher']).cumcount()+1; po=p.groupby(['game_pk','h']).cumcount()+1; see=p.groupby(['game_pk','pitcher','batter']).cumcount()+1
    a=p[['game_pk','at_bat_number']].assign(bf=bf,po=po,see=see); return d.merge(a.drop_duplicates(['game_pk','at_bat_number']),on=['game_pk','at_bat_number'],how='left')
def oner(a):
    s,f=a; d=pd.read_csv(f,sep='\t',low_memory=False); d['game_pk']=d.game_pk+s*10**9; return prep(d,s)
def onem(f): d=pd.read_pickle(f); return prep(d,int(d.game_date.iloc[0][:4])) if len(d) else None
def load(n):
    c=W+'/%s.pkl'%n
    if os.path.exists(c): return pd.read_pickle(c)
    with Pool(4) as P:
        if n in('joined','off'): L=P.map(oner,[(s,f) for s in (631,632,633,634) for f in sorted(glob.glob(W+'/us/%s-%d/pitches-*'%(n,s)))])
        else: L=P.map(onem,[f for y in n.split('_') for f in sorted(glob.glob(W+'/all/%s-*.pkl'%y))])
    d=order(pd.concat([x for x in L if x is not None],ignore_index=True)); d.to_pickle(c); return d
def ours(n): return n in('joined','off')
def pas(d): # every plate appearance with its residuals: k, bb, w, c (wOBA on contact), points per 100 or wOBA points
    P=d[d.pa].copy(); P['st_sh']=P.groupby(['y','pitcher']).sp.transform('mean')
    def lev(Q,c,kb,kp):
        lg=Q.groupby('y')[c].transform('mean'); g=lambda k,m:(Q.groupby(['y',k])[c].transform('sum')+lg*m)/(Q.groupby(['y',k])[c].transform('size')+m); b,p=g('batter',kb),g('pitcher',kp)
        if c=='w': e=b+p-lg
        else: o=(b/(1-b))*(p/(1-p))/(lg/(1-lg)); e=o/(1+o)
        r=Q[c]-e; return r-r.groupby([Q.stand,Q.p_throws]).transform('mean')
    P['rk']=100*lev(P,'k',60,70); P['rb']=100*lev(P,'bb',120,150); P['rw']=1000*lev(P,'w',250,300); P['rc']=1000*lev(P[P.bip],'w',200,400); return P
def sws(d): # swings (rm: misses) and pitches off the plate (rs: chases), per 100, against own level, place and strikes
    d=d.copy(); d['zx']=(d.plate_x.abs()*3).clip(0,7)//1; d['z']=(d.e//3).clip(-4,5)
    s=d[d.sw].copy(); s['f']=s.whiff.astype(float); o=d[(d.e>0)&(d.e<12)].copy(); o['f']=o.sw.astype(float)
    def r(q,pk):
        lg=q.groupby('y').f.transform('mean'); g=lambda k,m:(q.groupby(['y']+k).f.transform('sum')+lg*m)/(q.groupby(['y']+k).f.transform('size')+m); u=q.f-g(['batter'],100)-g(pk,60)+lg; return 100*(u-u.groupby([q.z,q.strikes,q.pitch_type]).transform('mean'))
    s['rm']=r(s,['pitcher','pitch_type']); o['rs']=r(o,['pitcher','pitch_type']); return s,o
def me(q,c,g='game_pk'): # mean, error with a game as the unit
    v=q[[g,c]].dropna(); 
    if len(v)<30: return np.nan,np.nan
    m=v[c].mean(); a=(v[c]-m).groupby(v[g]).sum(); return m,np.sqrt((a**2).sum())/len(v)
def f(q,c,n=1): m,e=me(q,c); return '%+.*f ±%.*f'%(n,m,n,e)
def gap(q,c,n=1): a,b=me(q[q.h==1],c),me(q[q.h==0],c); return '%+.*f ±%.*f'%(n,a[0]-b[0],n,np.hypot(a[1],b[1]))
def bips(d): x=d[d.bip].groupby('y').size()/d.groupby('y').game_pk.nunique(); return ' '.join('%.1f'%v for v in x)
BF=((1,3),(4,5),(6,9),(10,18),(19,27))
