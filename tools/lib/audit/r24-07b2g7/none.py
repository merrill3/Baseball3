# 7b2g7 part 1: which balls in play have a bat tracked but no hang.   python -W ignore none.py
import glob,pandas as pd,numpy as np
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    h=pd.read_csv(f,nrows=1).columns
    if 'swing_path_tilt' not in h: print(f[-14:],'no such column'); continue
    d=pd.read_csv(f,usecols=[c for c in ('swing_path_tilt','bat_speed','launch_speed','launch_angle','plate_z') if c in h]); b=d.bat_speed.notna(); n=b&d.swing_path_tilt.isna(); print(f[-14:],'balls %d, bat tracked %.1f of 100, of those no hang %.2f | no bat at all v rest: speed %.1f %.1f, launch %.1f %.1f'%(len(d),100*b.mean(),100*n.sum()/max(1,b.sum()),d.launch_speed[~b].median(),d.launch_speed[b].median(),d.launch_angle[~b].median(),d.launch_angle[b].median()))
