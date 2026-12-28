# 548's side finding, read with one reader on MLB's files and on our seasons: a runner on first (second empty) when a single is hit: where is he after it?
# From the pitch files alone: the next pitch of the same half inning shows who stands where; a run scored shows in the score. Run with python3 -I.
import glob,sys,pandas as pd,numpy as np
def load(pat):
    c=['game_pk','at_bat_number','pitch_number','inning','inning_topbot','events','on_1b','on_2b','on_3b','outs_when_up','bat_score','post_bat_score','launch_angle','hc_x','hc_y','hit_location','batter','stand','game_date','launch_speed']
    return pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob(pat))])
def read(d,name):
    d=d.sort_values(['game_pk','at_bat_number','pitch_number']); 
    last=d.groupby(['game_pk','at_bat_number']).tail(1).copy(); first=d.groupby(['game_pk','at_bat_number']).head(1)[['game_pk','at_bat_number','inning','inning_topbot','on_1b','on_2b','on_3b']]
    nx=first.copy(); nx['at_bat_number']=nx.at_bat_number-1; nx=nx.rename(columns={'on_1b':'n1','on_2b':'n2','on_3b':'n3','inning':'ni','inning_topbot':'nt'})
    e=last.merge(nx,on=['game_pk','at_bat_number'],how='left'); same=(e.ni==e.inning)&(e.nt==e.inning_topbot)
    s=e[(e.events=='single')&e.on_1b.notna()&e.on_2b.isna()&same].copy()
    for c in ('launch_angle','hc_x','hc_y','bat_score','post_bat_score'): s[c]=pd.to_numeric(s[c],errors='coerce') if c in s else np.nan
    r=s.on_1b; s['third']=(s.n3==r); s['second']=(s.n2==r); s['home']=(~s.third)&(~s.second)&(s.n1!=r)&(((s.post_bat_score-s.bat_score)>=1+(s.on_3b.notna()*1)) if s.bat_score.notna().any() else False); s['gone']=~(s.third|s.second|s.home)
    s['ang']=np.degrees(np.arctan2(s.hc_x-125.42,198.27-s.hc_y)); s['fld']=np.where(s.ang<-15,'left',np.where(s.ang>15,'right','center'))
    def row(x): return '%4.0f %4.0f %4.0f %4.0f (n %6d)'%(100*x.second.mean(),100*x.third.mean(),100*x.home.mean(),100*x.gone.mean(),len(x))
    print('\n%s: runner on first, second empty, a single. Of 100: stays at second, takes third, scores, out or unread'%name)
    print('all            ',row(s)); lo=s[s.launch_angle<10]; print('low (under 10) ',row(lo)); print('10 up          ',row(s[s.launch_angle>=10]))
    for f in ('left','center','right'): print('low, to %-6s '%f,row(lo[lo.fld==f]))
    for o in (0,1,2): print('low, %d out     '%o,row(lo[lo.outs_when_up==o]))
    
if len(sys.argv)>1:
    for n in sys.argv[1:]: read(load('/tmp/claude-0/s/436410762147/scratchpad/ec/%s/pitches-*.gz'%n),n)
else:
    for y in (2024,2025,2026): read(load('/root/b3-audit/ruled/pitches-%d-*.tsv.gz'%y),'MLB %d'%y)
