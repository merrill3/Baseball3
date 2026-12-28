import sys,glob,pandas as pd,numpy as np
c=['game_pk','game_date','inning_topbot','pitcher','pitch_type','release_speed','at_bat_number','pitch_number','home_team']
for a in sys.argv[1:]:
    lab,g=a.split('=',1); fs=sorted(glob.glob(g))
    m=pd.concat([pd.read_csv(f,sep='\t',usecols=lambda x:x in c,low_memory=False).assign(src=f.split('/')[-2]) for f in fs]); m=m[m.home_team!='MON']
    m['release_speed']=pd.to_numeric(m.release_speed,errors='coerce'); m=m[m.release_speed.notna()&m.pitch_type.notna()]; m['yr']=m.src+m.game_date.astype(str).str[:4]
    m=m.sort_values(['src','game_pk','at_bat_number','pitch_number']); first=m.groupby(['src','game_pk','inning_topbot']).pitcher.transform('first'); m['st']=(m.pitcher==first)
    role=m.groupby(['yr','pitcher']).st.mean()>.5; m=m.join(role.rename('sp'),on=['yr','pitcher']); f=m[m.pitch_type=='FF']
    out=[]
    for nm,d in (('by the pitcher (most pitches in relief)',f[~f.sp]),('by the pitch (thrown in relief)',f[~f.st]),('relief pitches of relief pitchers',f[~f.sp&~f.st])):
        u=d.groupby(['yr','pitcher']).release_speed.agg(['mean','size']); u=u[u['size']>=50]; out.append('%s: %s (n %d)'%(nm,' '.join('%.2f'%v for v in np.percentile(u['mean'],(10,50,90))),len(u)))
    sw=m.groupby(['yr','pitcher']).st.mean(); print(lab,'|',' | '.join(out),'| pitchers who do both, of 100: %.1f'%(100*((sw>.1)&(sw<.9)).mean()))
