# 7b2r (549): MLB's plays with a runner on, 2024 to 2026 (and 2021 to 2023 if fetched), one row a runner: where he ends, from the play's own words. /root/w9/m.pkl.   python3 -I -W ignore mlb.py     (after r24-07b2f/fetch.sh bip and r24-07b2f2b/fetch.sh, fetch6.sh)
#   end: 0 out, 1 to 4; how: how many of the runners could not be read. Checked against who stands where at the next at bat (check.py).
import pandas as pd,numpy as np,glob,re,unicodedata
bare=lambda t:''.join(c for c in unicodedata.normalize('NFD',t) if not unicodedata.combining(c))   # the 2021 to 2023 texts drop the accents
C='game_pk game_date at_bat_number batter player_name events des stand home_team launch_speed launch_angle hc_x hc_y hit_location on_1b on_2b on_3b outs_when_up inning inning_topbot bat_score fld_score post_bat_score hit_distance_sc fielder_2 fielder_7 fielder_8 fielder_9'.split()
d=pd.concat([pd.read_csv(f,low_memory=False,usecols=C) for f in sorted(glob.glob('/root/w/bip/bip-*.csv')+glob.glob('/root/w21/bip/bip-*.csv'))],ignore_index=True).drop_duplicates(['game_pk','at_bat_number'])
d['y']=d.game_date.str[:4].astype(int); d['des']=d.des.fillna('').str.replace(r'\s+',' ',regex=True).map(bare)
nm=d.drop_duplicates('batter').set_index('batter').player_name.map(lambda s:bare(' '.join(reversed([p.strip() for p in s.split(',',1)])))).to_dict()
o=[]; miss=0; tot=0; pat={}
for r in d[d.on_1b.notna()|d.on_2b.notna()|d.on_3b.notna()].itertuples():
    t=r.des
    for f,i in ((1,r.on_1b),(2,r.on_2b),(3,r.on_3b)):
        if i!=i: continue
        tot+=1; n=nm.get(int(i))
        if n is None: o.append((r.Index,f,int(i),-1,0)); miss+=1; continue
        if n not in pat: pat[n]=re.compile(re.escape(n)+r' (scores|to (1st|2nd|3rd)|out at (1st|2nd|3rd|home)|doubled off|(?:advances|steals|caught|picked|is out|was out|out))')
        e,ob=f,0; m=[x for x in pat[n].finditer(t)]
        if not m and re.search(r'(double|triple) play',t) and re.search(re.escape(n)+r'\b',t) is None and r.events in('grounded_into_double_play',): pass
        for x in m:
            w=x.group(1)
            if w=='scores': e=4
            elif x.group(2): e=int(x.group(2)[0])
            elif x.group(3): e=0; ob={'1st':1,'2nd':2,'3rd':3,'home':4}[x.group(3)]
            elif w.startswith('doubled'): e=0; ob=f
            elif w in('out','is out','was out'): e=0
        o.append((r.Index,f,int(i),e,ob))
R=pd.DataFrame(o,columns='ix frm run end ob'.split()).join(d.drop(columns=['player_name']),on='ix')
V=pd.concat([pd.read_csv(f,encoding='utf-8-sig').assign(y=int(f[-8:-4])) for f in glob.glob('/root/w/sprint-*.csv')+glob.glob('/root/w21/sprint-*.csv')])[['player_id','y','sprint_speed']].drop_duplicates(['player_id','y']).rename(columns={'player_id':'run','sprint_speed':'v'}); R=R.merge(V,on=['run','y'],how='left')
R=R.rename(columns=dict(launch_speed='ev',launch_angle='la',hit_location='pos',outs_when_up='outs')); R['p']=np.degrees(np.arctan2(R.hc_x-126,205-R.hc_y)); R['far']=2.375*np.hypot(R.hc_x-126,205-R.hc_y); R['occ']=R.on_1b.notna()*1+R.on_2b.notna()*2+R.on_3b.notna()*4; R['diff']=R.bat_score-R.fld_score; R['ab']=R.game_pk*1000+R.at_bat_number; R['bunt']=R.des.str.contains(r'\bbunt'); R['err']=R.des.str.contains('error'); R['dgr']=R.des.str.contains('ground-rule'); R['runs']=R.post_bat_score-R.bat_score
R.to_pickle('/root/w9/m.pkl'); print('balls in play',len(d),'runners',tot,'no name',miss,R.groupby('y').size().to_dict()); print('speed known %.3f'%R.v.notna().mean())
