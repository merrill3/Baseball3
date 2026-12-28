# Runners' advances on hits, one reader for MLB's files and our seasons (from who stands where at the next at bat of the same half inning).
import glob,sys,pandas as pd,numpy as np
def load(pat):
    c=['game_pk','at_bat_number','pitch_number','inning','inning_topbot','events','on_1b','on_2b','on_3b','outs_when_up','launch_angle']
    return pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False) for f in sorted(glob.glob(pat))])
def read(d,name):
    d=d.sort_values(['game_pk','at_bat_number','pitch_number']); last=d.groupby(['game_pk','at_bat_number']).tail(1).copy()
    first=d.groupby(['game_pk','at_bat_number']).head(1)[['game_pk','at_bat_number','inning','inning_topbot','on_1b','on_2b','on_3b','outs_when_up']]
    nx=first.copy(); nx['at_bat_number']=nx.at_bat_number-1; nx=nx.rename(columns={'on_1b':'n1','on_2b':'n2','on_3b':'n3','inning':'ni','inning_topbot':'nt','outs_when_up':'no'})
    e=last.merge(nx,on=['game_pk','at_bat_number'],how='left'); e=e[(e.ni==e.inning)&(e.nt==e.inning_topbot)]
    o=[]
    s=e[(e.events=='single')&e.on_1b.notna()&e.on_2b.isna()]; o.append('first to third on a single %4.1f (by outs %s)'%(100*(s.n3==s.on_1b).mean(),' '.join('%2.0f'%(100*(x.n3==x.on_1b).mean()) for _,x in s.groupby('outs_when_up'))))
    s=e[(e.events=='single')&e.on_2b.notna()]; held=(s.n3==s.on_2b); out=(s.no>s.outs_when_up)&~held; o.append('second on a single: held at third %4.1f, an out on the play %4.1f (by outs, held: %s)'%(100*held.mean(),100*out.mean(),' '.join('%2.0f'%(100*(x.n3==x.on_2b).mean()) for _,x in s.groupby('outs_when_up'))))
    s=e[(e.events=='double')&e.on_1b.notna()]; held=(s.n3==s.on_1b); o.append('first on a double: held at third %4.1f (by outs %s)'%(100*held.mean(),' '.join('%2.0f'%(100*(x.n3==x.on_1b).mean()) for _,x in s.groupby('outs_when_up'))))
    f=e[e.events.isin(['field_out','sac_fly'])&(pd.to_numeric(e.launch_angle,errors='coerce')>=20)]
    s=f[f.on_3b.notna()&(f.outs_when_up<2)]; o.append('third, a caught fly at 20 degrees up, under two out: still at third %4.1f'%(100*(s.n3==s.on_3b).mean()))
    s=f[f.on_2b.notna()&f.on_3b.isna()&(f.outs_when_up<2)]; o.append('second, the same: took third %4.1f'%(100*(s.n3==s.on_2b).mean()))
    s=e[e.events.isin(['field_out','force_out','grounded_into_double_play'])&(pd.to_numeric(e.launch_angle,errors='coerce')<10)&e.on_2b.notna()&e.on_3b.isna()&e.on_1b.isna()&(e.outs_when_up<2)]; o.append('second alone, a ground out, under two out: took third %4.1f'%(100*(s.n3==s.on_2b).mean()))
    print(name+':\n  '+'\n  '.join(o))
if len(sys.argv)>1:
    for n in sys.argv[1:]: read(load('/tmp/claude-0/s/436410762147/scratchpad/ec/%s/pitches-*.gz'%n),n)
else:
    for y in (2024,2025,2026): read(load('/root/b3-audit/ruled/pitches-%d-*.tsv.gz'%y),'MLB %d'%y)
