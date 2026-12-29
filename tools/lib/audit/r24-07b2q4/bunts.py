# 7b2q4: bunts the words don't name (a choice reads the same bunted or not), found in Retrosheet's codes: the k-th ball in play of a half is the k-th in both, checked by bases and outs. Writes /root/w/bunt639.pkl (game_pk, at_bat_number, code's bunt).   python3 -I -W ignore bunts.py > out/bunts.txt
import pandas as pd,glob,os,importlib.util as iu
s=iu.spec_from_file_location('m',os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2w/mlb638.py'); m=iu.module_from_spec(s); s.loader.exec_module(m)
c='game_pk game_date home_team at_bat_number inning inning_topbot on_1b on_2b on_3b outs_when_up events des game_type'.split()
b=pd.concat([pd.read_csv(f,usecols=c,low_memory=False,encoding='utf-8-sig') for f in sorted(glob.glob('/root/w/bip/bip-*.csv'))]).drop_duplicates(['game_pk','at_bat_number']); b=b[(b.game_type=='R')&(b.events!='catcher_interf')].sort_values(['game_pk','at_bat_number'])
b['h']=(b.inning_topbot=='Bot')*1; b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b['k']=b.groupby(['game_pk','inning','h']).cumcount()
R=pd.read_pickle('/root/w/retro.pkl'); R=R[R.type=='regular'].copy(); e=R.ev.str.replace(r'[!?#]','',regex=True); p=e.str.match(r'(?:\d|FC|E\d|S(?!B)|D(?!I)|T|H(?!P))')&~e.str.match(r'FLE|\d*E\d/TH$'); R=R[p&~e.str.match(r'FLE')].copy(); R['home']=R.home.map(lambda t:m.TEAM.get(t,t)); R['date']=R.gid.str[3:7]+'-'+R.gid.str[7:9]+'-'+R.gid.str[9:11]; R['k']=R.groupby(['gid','inn','half']).cumcount(); R['bu']=R.ev.str.contains(r'/B[GPLF]?(?:\d|/|\.|$|-|S|\+)')|R.ev.str.contains('/SH')
S={g:x.set_index(['inning','h','k'])[['occ','outs_when_up']] for g,x in b.groupby('game_pk')}; D=b.drop_duplicates('game_pk').groupby(['game_date','home_team']).game_pk.apply(list).to_dict(); out=[]; lost=0
for g,x in R.groupby('gid'):
    y=x.rename(columns={'inn':'inning','half':'h'}).set_index(['inning','h','k'])[['occ','outs','bu','ev']]; best=None
    for q in D.get((x.date.iloc[0],x.home.iloc[0]),[]):
        j=S[q].join(y,how='inner',rsuffix='_r'); a=((j.occ==j.occ_r)&(j.outs_when_up==j.outs)); 
        if best is None or a.mean()>best[0]: best=(a.mean(),q,j[a])
    if best is None or best[0]<.5: lost+=1; continue
    j=best[2].reset_index(); j['game_pk']=best[1]; out.append(j[['game_pk','inning','h','k','bu','ev']])
o=pd.concat(out); z=b.merge(o,on=['game_pk','inning','h','k']); w=z.des.fillna('').str.contains(r'\bbunt',case=False); print('balls in play',len(b),'joined',len(z),'games lost',lost); print('bunts: both %d, words only %d, codes only %d'%((w&z.bu).sum(),(w&~z.bu).sum(),(~w&z.bu).sum())); print('codes only, by event',z[~w&z.bu].events.value_counts().to_dict()); print('by year',z[~w&z.bu].game_date.str[:4].value_counts().to_dict())
z[['game_pk','at_bat_number','bu']].to_pickle('/root/w/bunt639.pkl')
