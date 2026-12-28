# 547d: one frame a world, every pitch: who, what kind, how fast, starter or reliever in that game, his pitch number, times through the order, day of the season.   python3 frame.py mlb | python3 frame.py ARM SEED ..   (writes /root/w/v/f-mlb.pkl, f-ARM.pkl)
import glob,json,sys,numpy as np,pandas as pd
K={'FF':0,'SI':1,'FC':2,'SL':3,'ST':4,'CU':5,'KC':5,'CS':5,'CH':6,'FS':7}
C=['game_pk','game_date','at_bat_number','pitch_number','inning','inning_topbot','batter','pitcher','stand','p_throws','balls','strikes','pitch_type','release_speed','description','events','launch_speed','launch_angle','n_thruorder_pitcher','pc','age_pit','plate_x','plate_z','sz_top','sz_bot','bat_speed','bunt','release_extension','bat_score','post_bat_score']
def one(g,wy):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in C,low_memory=False) for f in sorted(glob.glob(g))],ignore_index=True)
    d['yr']=wy if wy else d.game_date.str[:4].astype(int); d=d.sort_values(['yr','game_pk','at_bat_number','pitch_number'],kind='stable').reset_index(drop=True)
    d['k']=d.pitch_type.map(K).fillna(-1).astype(int); g=['yr','game_pk','inning_topbot']; d['sp']=d.pitcher==d.groupby(g).pitcher.transform('first'); d['v']=pd.to_numeric(d.release_speed,errors='coerce').astype(float)
    d['n']=d.groupby(['yr','game_pk','pitcher']).cumcount()+1; pa=d.groupby(['yr','game_pk','pitcher','batter']).at_bat_number.rank(method='dense').astype(int); d['tto']=pa
    t=pd.to_datetime(d.game_date); d['day']=(t-t.groupby(d.yr).transform('min')).dt.days; d['mo']=t.dt.month
    return d
if __name__=='__main__':
    if sys.argv[1]=='mlb':
        d=one('/root/b3-audit/ruled/pitches-202[456]-*.tsv.gz',None); d.to_pickle('/root/w/v/f-mlb.pkl')
    else:
        o=[];pl=[]
        for s in sys.argv[2:]:
            o.append(one('/root/w/v/%s-%s/pitches-*.tsv.gz'%(sys.argv[1],s),int(s))); P=json.load(open(glob.glob('/root/w/v/%s-%s/players-*.json'%(sys.argv[1],s))[0]))['players']
            for i,p in P.items():
                if p.get('pitches'): pl.append(dict(yr=int(s),pitcher=int(str(i).lstrip('p')),age=p['age'],role=p['role'],throws=p['throws'],**{a:p['ratings'][a] for a in ('velocity','command','stamina','extension')},gap=p['arsenal'].get('CH',{}).get('gap',np.nan),types=' '.join(p['pitches']),**{'m'+t:p['arsenal'][t]['mastery'] for t in p['pitches']}))
        pd.concat(o,ignore_index=True).to_pickle('/root/w/v/f-%s.pkl'%sys.argv[1]); pd.DataFrame(pl).to_pickle('/root/w/v/p-%s.pkl'%sys.argv[1])
    print(len(pd.read_pickle('/root/w/v/f-%s.pkl'%sys.argv[1])))
