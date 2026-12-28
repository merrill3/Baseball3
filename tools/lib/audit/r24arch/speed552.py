# The architect's own read of pitch speeds (552a): one code for MLB's files and our replay seasons. Usage: python3 -I speed552.py LABEL=GLOB [LABEL=GLOB ...]
import sys,glob,pandas as pd,numpy as np
c=['game_pk','game_date','inning','inning_topbot','pitcher','pitch_type','release_speed','description','events','at_bat_number','pitch_number','home_team']
P=lambda x,q=(10,25,50,75,90):' '.join('%.2f'%v for v in np.percentile(x,q))
for a in sys.argv[1:]:
    lab,g=a.split('=',1); fs=sorted(sum([glob.glob(x) for x in g.split(',')],[]))
    m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False).assign(src=f.split('/')[-2]) for f in fs]); m=m[m.home_team!='MON'] if 'MON' in set(m.home_team) else m
    m['release_speed']=pd.to_numeric(m.release_speed,errors='coerce'); m=m[m.release_speed.notna()&m.pitch_type.notna()]; m['pitch_type']=m.pitch_type.replace({'KC':'CU'}); m['yr']=m.src+m.game_date.astype(str).str[:4]
    m=m.sort_values(['src','game_pk','at_bat_number','pitch_number'])
    first=m.groupby(['src','game_pk','inning_topbot']).pitcher.transform('first'); m['st']=(m.pitcher==first)
    role=m.groupby(['yr','pitcher']).st.mean()>.5; m=m.join(role.rename('sp'),on=['yr','pitcher'])
    print('\n=====',lab,'| pitches',len(m),'| seasons',m.yr.nunique())
    ff=m[m.pitch_type=='FF'].groupby(['yr','pitcher','sp']).release_speed.agg(['mean','size']).reset_index(); ff=ff[ff['size']>=50]
    print('  average four-seamer by pitcher (50 up), 10 25 50 75 90: starters %s (n %d) | relievers %s (n %d)'%(P(ff[ff.sp]['mean']),ff.sp.sum(),P(ff[~ff.sp]['mean']),(~ff.sp).sum()))
    by=[P(x[~x.sp]['mean'],(10,)) for _,x in ff.groupby('yr')]; print('  relievers\' 10th, season by season:',' '.join(by))
    fb=m[m.pitch_type.isin(['FF','SI'])].groupby(['yr','pitcher']).release_speed.agg(['mean','size']); fb=fb[fb['size']>=50]['mean'].rename('fb'); m=m.join(fb,on=['yr','pitcher'])
    print('  the step under his own fastball, by pitcher (50 of the kind up), 10 25 50 75 90; then the kind\'s own mean (10th, 90th) and its spread inside a game')
    for k in ('FF','SI','FC','SL','ST','CU','CH','FS'):
        x=m[(m.pitch_type==k)&m.fb.notna()]; s=x.groupby(['yr','pitcher']).agg(d=('release_speed','mean'),n=('release_speed','size'),fb=('fb','first')); s=s[s.n>=50]
        gsd=x.groupby(['yr','pitcher','game_pk']).release_speed.agg(['std','size']); gsd=gsd[gsd['size']>=8]
        y=m[m.pitch_type==k].release_speed
        print('   %s: %s | %.1f (%.1f %.1f) | %.2f'%(k,P(s.d-s.fb),y.mean(),*np.percentile(y,[10,90]),np.sqrt((gsd['std']**2).mean())))
    sw=m.description.astype(str); swing=sw.str.contains('swinging_strike|foul|hit_into_play')&~sw.str.contains('bunt'); miss=sw.str.contains('swinging_strike|foul_tip')&~sw.str.contains('bunt')
    pa=m[m.events.notna()&(m.events.astype(str)!='')&(m.events.astype(str)!='nan')]; ev=pa.events.astype(str)
    print('  misses of 100 swings %.2f | strikeouts %.2f %% | walks %.2f %% | batters %d'%(100*miss[swing].mean(),100*ev.str.contains('strikeout').mean(),100*(ev=='walk').mean(),len(pa)))
    print('  misses by kind:',' '.join('%s %.1f'%(k,100*miss[swing&(m.pitch_type==k)].mean()) for k in ('FF','SI','FC','SL','ST','CU','CH','FS')))
