# 7b2b's marks from season folders beside MLB 2024 to 2026: fouls and fair balls of 100 touched by launch, the share in the wrong place, misses by type and count, fouls' speed, runs and rates.   python3 read7b.py NAME=DIR,DIR ..
import pandas as pd,numpy as np,glob,sys,os; from multiprocessing import Pool
C='game_pk inning_topbot description events pitch_type stand p_throws strikes balls launch_speed launch_angle swing whiff foul inplay bunt bat_score post_bat_score plate_z release_speed bat_speed'.split(); T='FF SI FC SL ST CU CH FS'.split(); LA=np.arange(-70,81,10.); LB=[-91,-25,0,25,50,91]; EV=np.array([0,60,70,75,80,85,90,95,130.]); L7=[-91,-25,-10,10,25,50,70,91]
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in C:
        if c not in('inning_topbot','description','events','pitch_type','stand','p_throws'): d[c]=pd.to_numeric(d[c],errors='coerce') if c in d else np.nan
    d['pitch_type']=d.pitch_type.replace({'KC':'CU','CS':'CU'}); d['src']=p; return d
H=lambda v,e:np.histogram(np.clip(v,e[0]+1e-6,e[-1]-1e-6),e)[0]
def read(n,ps):
    with Pool(4) as P: d=pd.concat(P.map(one,ps),ignore_index=True)
    s=d[(d.swing==1)&(d.bunt!=1)]; t=s[s.whiff!=1]; N=len(t)/100; fa=t[t.inplay==1]; fo=t[t.foul==1]; ev=d.events.fillna('').astype(str); pa=ev.ne('').sum() if 0 else ev.isin(PA).sum(); G=2*d.groupby('src').game_pk.nunique().sum()
    j=fo[fo.launch_angle.notna()&fo.launch_speed.notna()]; J=np.histogram2d(j.launch_angle,j.launch_speed,[L7,EV])[0]; J=J/J.sum()*100
    return dict(n=n,fouls=len(fo)/N,fair=np.histogram(fa.launch_angle.dropna(),LB)[0]/N,foul=np.histogram(fo.launch_angle.dropna(),LB)[0]/N,la=H(fa.launch_angle.dropna(),LA)/len(fa),J=J,mi=100*s.whiff.mean(),mt=[100*s.whiff[s.pitch_type==k].mean() for k in T],mc=[100*s.whiff[s.strikes==k].mean() for k in (0,1,2)],ft=[100*(t.foul[t.pitch_type==k]==1).mean() for k in T],fc=[100*(t.foul[t.strikes==k]==1).mean() for k in (0,1,2)],runs=np.maximum(0,d.post_bat_score-d.bat_score).sum()/G,hr=ev.eq('home_run').sum()/G,k=100*ev.str.startswith('strikeout').sum()/pa,bb=100*ev.eq('walk').sum()/pa,dp=(ev.str.contains('double_play')&~ev.str.startswith('strikeout')).sum()/G,ppa=len(d)/pa)
PA='single double triple home_run strikeout strikeout_double_play walk intent_walk hit_by_pitch field_out force_out grounded_into_double_play double_play fielders_choice fielders_choice_out field_error sac_fly sac_fly_double_play sac_bunt sac_bunt_double_play catcher_interf triple_play'.split()
if __name__=='__main__':
    c='/root/w/read7b-mlb.pkl'; M=pd.read_pickle(c) if os.path.exists(c) else read('MLB',sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*'))); pd.to_pickle(M,c); f=lambda v,w=5:' '.join('%*.1f'%(w,x) for x in v); R=[M]+[read(a.split('=')[0],[p for x in a.split('=')[1].split(',') for p in sorted(glob.glob(x+'/pitches-*'))]) for a in sys.argv[1:]]
    print('of 100 touched: fouls | fair below -25, -25, 0, 25, 50 up | fouls the same | fair launch wrong % | fouls\' launch and speed wrong %'); 
    for r in R: print('%-8s %5.1f | %s | %s | %4.1f | %4.1f'%(r['n'],r['fouls'],f(r['fair']),f(r['foul']),50*np.abs(r['la']-M['la']).sum(),.5*np.abs(r['J']-M['J']).sum()))
    print('runs, homers, strikeouts, walks, double plays, pitches a plate appearance')
    for r in R: print('%-8s %.2f %.3f %.2f %.2f %.3f %.3f'%(r['n'],r['runs'],r['hr'],r['k'],r['bb'],r['dp'],r['ppa']))
    print('misses a swing, all; by type '+' '.join(T)+'; by strikes 0 1 2 | fouls a ball touched, the same')
    for r in R: print('%-8s %5.2f; %s; %s | %s; %s'%(r['n'],r['mi'],f(r['mt']),f(r['mc']),f(r['ft']),f(r['fc'])))
    print('fair launch from -70 by 10 to 80, %')
    for r in R: print('%-8s %s'%(r['n'],f(r['la']*100,4)))
