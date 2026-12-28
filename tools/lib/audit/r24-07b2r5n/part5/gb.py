# 7b2r5n part 5: infield grounders, MLB beside h8, hb10, hbg.   python3 -W ignore gb.py > out.txt
import pandas as pd,numpy as np,glob
from multiprocessing import Pool
EDGE=9.5   # MLB's angles are whole degrees, ours aren't (596)
S=[104,105,106,107,112,113,114,115]; DP=['grounded_into_double_play','double_play','triple_play']; FO=['force_out','fielders_choice_out','fielders_choice']; HT=['single','double','triple']
C=['game_pk','at_bat_number','events','launch_angle','launch_speed','on_1b','on_2b','on_3b','outs_when_up','home_team']
def cook(d): 
    d=d[d.events.notna()&d.launch_angle.notna()].copy(); d['who']=np.where(d.on_1b.notna(),'1','')+pd.Series(np.where(d.on_2b.notna(),'2',''),d.index)+pd.Series(np.where(d.on_3b.notna(),'3',''),d.index); return d
def mlb(f): d=pd.read_csv(f,usecols=C+['des','hit_location','game_type'],low_memory=False); return cook(d[(d.home_team!='COL')&(d.game_type=='R')&~d.des.fillna('').str.contains(r'\bbunt',case=False)])
def our(j):
    a,s=j; D='/root/w/r613' if a=='hbg' or (a=='h8' and s>107) else '/root/w/r88'
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=C+['bunt'],low_memory=False) for f in glob.glob('%s/%s-%d/*.gz'%(D,a,s))]).reset_index(drop=True); g=2*d.game_pk.nunique(); al=d[d.events.notna()]; lw=al[(al.launch_angle<EDGE)&(al.bunt!=1)]; h=np.fromfile('%s/%s-%d.hit'%(D,a,s),'f4').reshape(-1,30); T=dict(dp=al.events.isin(DP+['sac_fly_double_play']).sum()/g,single=(al.events=='single').sum()/g,infield=1000*((lw.events=='single').sum()-((h[:,0]==1)&(h[:,2]<EDGE)).sum())/len(lw))
    return a,s,g,T,cook(d[~d.home_team.isin(('MTL','MON'))&(d.bunt!=1)])
def read(d,G):
    low=d[d.launch_angle<EDGE]; c=low[low.on_1b.notna()&(low.outs_when_up<2)]; o={'chances a team-game':len(c)/G}
    for n,x in [('all',c)]+[('on '+w,c[c.who==w]) for w in ('1','12','13','123')]:
        if n!='all': o[n+': share of chances']=100*len(x)/len(c)
        o[n+': double plays']=100*x.events.isin(DP).mean(); o[n+': runner only']=100*x.events.isin(FO).mean(); o[n+': batter only']=100*(x.events=='field_out').mean(); o[n+': hits']=100*x.events.isin(HT).mean()
    o['double plays a team-game, low balls']=c.events.isin(DP).sum()/G; o['force plays, choices a team-game, two out']=low[(low.outs_when_up==2)].events.isin(FO).sum()/G
    for a,b in ((0,70),(70,80),(80,90),(90,100),(100,125)): x=c[c.launch_speed.between(a,b,inclusive='left')]; o['double plays, %d to %d mph'%(a,b)]=100*x.events.isin(DP).mean()
    return o
if __name__=='__main__':
    A=('h8','hbg','hb10')
    with Pool(4) as p: M=pd.concat(p.map(mlb,sorted(glob.glob('/root/w/bip/bip-*.csv')))).drop_duplicates(['game_pk','at_bat_number']); W=p.map(our,[(a,s) for a in A for s in S],1)
    m=read(M,2*M.game_pk.nunique()); il=M[(M.launch_angle<EDGE)&(M.events=='single')]; print('MLB, infield hits of 1,000 low balls: %.1f'%(1000*(il.hit_location<=6).sum()/(M.launch_angle<EDGE).sum()))
    R={(a,s):read(d,2*d.game_pk.nunique()) for a,s,g,T,d in W}; TT={(a,s):T for a,s,g,T,d in W}
    df=lambda a,b,f:(lambda v:(np.mean(v),np.std(v,ddof=1)/8**.5))([f(a,s)-f(b,s) for s in S])
    print('%-64s %7s | %7s %7s %7s | %s'%('','MLB','h8','hbg','hb10','curve on grounders (hb10-hbg) | the rest (hbg-h8) | both'))
    for k in m: f=lambda a,s:R[a,s][k]; print('%-64s %7.2f | '%(k,m[k])+' '.join('%7.2f'%np.mean([f(a,s) for s in S]) for a in A)+' | '+' | '.join('%+.3f (%.3f)'%df(a,b,f) for a,b in (('hb10','hbg'),('hbg','h8'),('hb10','h8'))))
    for k in ('dp','single','infield'): f=lambda a,s:TT[a,s][k]; print('%-64s %7s | '%('every park (infield: hits of 1,000 low balls): '+k,'')+' '.join('%7.3f'%np.mean([f(a,s) for s in S]) for a in A)+' | '+' | '.join('%+.4f (%.4f)'%df(a,b,f) for a,b in (('hb10','hbg'),('hbg','h8'),('hb10','h8'))))
