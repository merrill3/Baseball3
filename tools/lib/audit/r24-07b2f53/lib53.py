# 7b2f53 (721): MLB's caught balls with the runners' sprint speed and who made the out (patterns counted, no word kept). Counts only.
import os,sys,re; H53=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H53+'/../r24-07b2f46'); import lib46; from lib46 import *
lib44.W  # the older files' folder
POS='pitcher|catcher|first baseman|second baseman|third baseman|shortstop|left fielder|center fielder|right fielder'; PN={n:i+1 for i,n in enumerate(POS.split('|'))}
CORN,MID,FOUR=(3,5),(4,6),(3,4,5,6)
def mlb53():
    p=W+'m53.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb44(); d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols='game_pk at_bat_number events des on_1b on_2b on_3b'.split(),low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number'],keep='last').drop(columns='events')
    n=len(m); m=m.merge(d,left_on=['gp','ab'],right_on=['game_pk','at_bat_number'],how='left',suffixes=('','_x')); assert len(m)==n
    S=pd.concat([pd.read_csv(W+'sprint-%d.csv'%y,encoding='utf-8-sig',usecols=['player_id','sprint_speed']).assign(y=y) for y in (2024,2025,2026)]).drop_duplicates(['player_id','y']).set_index(['player_id','y']).sprint_speed
    for k,b in ((1,'on_1b'),(2,'on_2b'),(3,'on_3b')): m['v%d'%k]=S.reindex(pd.MultiIndex.from_arrays([m[b].fillna(-1).astype(int),m.y])).values
    L=m.des.fillna('').str.lower().map(lambda s:[PN[x] for x in re.findall(r'\b(%s)\b'%POS,s)]); m['men']=L.map(len); m['one']=L.map(lambda x:x[0] if x else 0); m['last']=L.map(lambda x:x[-1] if x else 0)
    m=m.drop(columns=['des','on_1b','on_2b','on_3b','game_pk','at_bat_number','game_pk_x','at_bat_number_x'],errors='ignore'); m.to_pickle(p); return m
def out(name):   # everything printed goes to out/NAME; the screen gets what say() is given
    f=open(H53+'/out/'+name,'w'); return lambda *a,top=False:(print(*a,file=f,flush=True),print(*a) if top else None)
cell=lambda d:'%.1f (%s) %.1f of %d'%(*(lambda s:(s[0],f0(s[2]),s[1]))(sh(d)),len(d)) if len(d) else '- of 0'
