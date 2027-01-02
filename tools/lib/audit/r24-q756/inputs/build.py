# my own reader of Savant's search files (bip). Saves numbers and class codes only: no words, no names. Counts printed only.
import glob,re,numpy as np,pandas as pd
C='game_pk at_bat_number game_date game_type home_team events des bb_type stand launch_speed launch_angle hc_x hc_y hit_location inning inning_topbot on_1b on_2b on_3b outs_when_up bat_score fld_score post_bat_score fielder_2 fielder_3 fielder_4 fielder_5 fielder_6 batter'.split()
b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))],ignore_index=True)
n0=len(b); b=b.drop_duplicates(['game_pk','at_bat_number']).reset_index(drop=True); print('rows read',n0,'after dropping repeats of one play',len(b))
print('game types',b.game_type.value_counts().to_dict())
w=b.des.fillna('').str.lower()
b['bunt']=w.str.contains(r'\bbunt')
b['y']=b.game_date.str[:4].astype(int); b['mo']=b.game_date.str[5:7].astype(int)
b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4
POS=[('pitcher',1),('catcher',2),('first baseman',3),('second baseman',4),('third baseman',5),('shortstop',6),('left fielder',7),('center fielder',8),('right fielder',9)]
PR=re.compile('|'.join(p for p,_ in POS)); PM=dict(POS)
BASE={'1st':1,'2nd':2,'3rd':3,'home':4}
def read(ev,d):
    """first: where the first throw or step went (4 home,3,2,1; 0 nowhere: a hit or a fumble; -1 all safe on a choice; -2 a throwing error, base not said); f: who had it first by the words; hout: a runner out at home; err: '' f t"""
    ms=[(m.start(),PM[m.group(0)]) for m in PR.finditer(d)]
    chain=[]
    for k,(i,p) in enumerate(ms):
        if k==0: chain.append(p)
        elif d[max(0,i-4):i]==' to ' and 'assist to' not in d[max(0,i-10):i]: chain.append(p)
        else: break
    outs=[BASE[x] for x in re.findall(r'out at (1st|2nd|3rd|home)',d)]
    f=chain[0] if chain else 0; hout=int(4 in outs)
    if ev in ('single','double','triple','home_run'): return 0,f,hout,''
    if ev=='field_error':
        if 'fielding error' in d: return 0,f,hout,'f'
        if 'missed catch error by catcher' in d: return 4,f,hout,'t'
        if 'missed catch error by first baseman' in d: return 1,f,hout,'t'
        if 'missed catch' in d: return 2,f,hout,'t'
        return -2,f,hout,'t'
    if ev=='fielders_choice': return -1,f,hout,''
    rb=lambda r: 4 if r==2 else 1 if r==3 else 3 if r==5 else (2 if (2 in outs or not outs) else (3 if 3 in outs else 2)) if r in (4,6) else (4 if (4 in outs and 1 not in outs) else 1)
    if len(chain)<=1:
        if 4 in outs and (f==2 or len(outs)==1): return 4,f,hout,''
        if ev=='field_out' or not outs: return 1,f,hout,''
        return outs[0],f,hout,''
    r1=chain[1]
    if ev=='field_out': return (4 if r1==2 else 1),f,hout,''
    if len(chain)==2 and len(outs)>=2:
        other=[o for o in outs if o!=rb(r1)]
        return (other[0] if other else rb(r1)),f,hout,''
    return rb(r1),f,hout,''
i=b.on_3b.notna()&(b.outs_when_up<2)
R=[read(e,d) for e,d in zip(b.events[i].fillna(''),w[i])]
for k,c in enumerate(('to','fw','hout')): b[c]=-9; b.loc[i,c]=[r[k] for r in R]
b['terr']=''; b.loc[i,'terr']=[r[3] for r in R]
b['air_w']=w.str.contains(r'\blines |\bpops |\bflies |line drive|pop up|fly ball|\bpopped|\bflied|\blined')
b=b.drop(columns=['des'])
b.to_pickle('/root/w/v756in/bip_mine.pkl'); print('saved',len(b),'columns',list(b.columns))
print('events among runner on third, under 2 out:',b[i].events.value_counts().to_dict())
