# 7b2g8 part 2: over-ceiling balls by real month (game dates from the monthly files; over.py's month table used a column that isn't a date).   python -W ignore month.py
import glob,pandas as pd,numpy as np
o=[]
for f in sorted(glob.glob('/root/b3-audit/ruled/pitches-202[456]-*')):
    d=pd.read_csv(f,sep='\t',usecols=lambda c:c in ('description','bat_speed','attack_angle','swing_path_tilt','launch_angle','launch_speed','type')); 
    for c in ('bat_speed','attack_angle','swing_path_tilt','launch_angle','launch_speed'): d[c]=pd.to_numeric(d[c],errors='coerce')
    k=d.description.astype(str).str.contains('foul|hit_into_play')&~d.description.astype(str).str.contains('tip|bunt')&(d.bat_speed>=50); t=d[k]; l=t.launch_angle.notna()&t.launch_speed.notna(); q=t[l&t.swing_path_tilt.notna()&t.attack_angle.notna()]; ov=(q.launch_angle-q.attack_angle)>95-q.swing_path_tilt; o.append((f.split('pitches-')[1][:7],len(q),100*ov.mean(),100*(1-l.mean())))
o=pd.DataFrame(o,columns=['month','n','over','touched with no launch']); print(o[o.n>2000].round(2).to_string(index=False)); b=o[o.n>2000]; print('spread between months %.2f, of it chance %.2f'%(b.over.std(),np.sqrt((b.over*(100-b.over)/b.n).mean())))
