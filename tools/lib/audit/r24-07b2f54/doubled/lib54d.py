# 7b2f54 (742): MLB's low liners caught by the pitcher or an infielder, man on, under two out: 721's rows with the count, the runner's steals tried, feet from home, the score, and words as flags (no word kept). Counts only.
import os,sys,re; HD=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HD+'/../../r24-07b2f53'); import lib53; from lib53 import *
CATCH=('diving','dives','dove','leaping','leaps','jumping','jumps','running','runs down','sliding','slides','on the run','over-the-shoulder','over the shoulder','backhand','barehand','stretching','lunging','tumbling','falling','shoestring','reaching','spectacular','robs','foul territory')
SOFT,HARD='softly','sharply'; num=lambda s:pd.to_numeric(s,errors='coerce')
def steals():
    L=[]
    for y in (2024,2025,2026): x=pd.read_csv(W+'st/tot-%d.csv'%y,encoding='utf-8-sig'); L.append(pd.DataFrame(dict(id=num(x.player_id),y=y,n=num(x.r_total_stolen_base).fillna(0)+num(x.r_total_caught_stealing).fillna(0))))
    return pd.concat(L).groupby(['id','y']).n.max()
def rows():
    p=W+'m54d.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    m=mlb53(); C='game_pk at_bat_number events des balls strikes hit_distance_sc on_1b on_2b on_3b bat_score fld_score'.split()
    d=pd.concat([pd.read_csv(f,encoding='utf-8-sig',usecols=C,low_memory=False) for f in sorted(glob.glob(W+'bip/bip-*.csv'))]); d=d[d.events.notna()].drop_duplicates(['game_pk','at_bat_number'],keep='last').drop(columns='events').rename(columns={'hit_distance_sc':'ft'})
    m=m[[c for c in m.columns if c not in C and c!='ft']]; n=len(m); m=m.merge(d,left_on=['gp','ab'],right_on=['game_pk','at_bat_number'],how='left'); assert len(m)==n
    S=steals()
    for k,b in ((1,'on_1b'),(2,'on_2b'),(3,'on_3b')): m['sb%d'%k]=S.reindex(pd.MultiIndex.from_arrays([m[b].fillna(-1).astype(int),m.y])).fillna(0).values
    s=m.des.fillna('').str.lower()
    for i,w in enumerate(CATCH): m['w%d'%i]=s.str.contains(r'\b%s\b'%re.escape(w))
    m['word']=m[['w%d'%i for i in range(len(CATCH))]].any(axis=1); m['soft'],m['hard']=s.str.contains(SOFT),s.str.contains(HARD)
    m['full']=(m.balls==3)&(m.strikes==2); m['two']=(m.strikes==2)&~m.full; m['st']=(m.on1*1+m.on2*2+m.on3*4).astype(int); m['diff']=(m.bat_score-m.fld_score).abs()
    m=m.drop(columns=['des','on_1b','on_2b','on_3b','game_pk','at_bat_number']); m.to_pickle(p); return m
def say(name):
    f=open(HD+'/out/'+name,'w'); return lambda *a:(print(*a,file=f,flush=True),print(*a))
def c(d,k='db'):
    if not len(d): return '- of 0'
    s=sh(d,k); return '%.1f (%s) %.1f of %d%s'%(s[0],f0(s[2]),s[1],len(d),' THIN' if len(d)<30 else '')
def g(a,b,k='db'):
    if not len(a) or not len(b): return '-'
    s,t=sh(a,k),sh(b,k); e=np.hypot(s[1],t[1]); return '%+.1f (%.1f)%s'%(s[0]-t[0],e,' PAST TWO' if e>0 and abs(s[0]-t[0])>2*e else '')
