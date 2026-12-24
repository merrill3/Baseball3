# MLB's landing maps in sim.js's 25 boxes, and hit batters by type and side (2024-25).   python3 -I mlbmap.py D.pkl OUT.json
import sys, json, numpy as np, pandas as pd
d = pd.read_pickle(sys.argv[1]); d = d[d.y.isin([2024,2025]) & d.t.notna() & (d.balls<4) & (d.strikes<3)].dropna(subset=['plate_x','plate_z','sz_top','sz_bot'])
T = ['FF','SI','FC','SL','ST','CU','CH','FS']; r = 1.45/12; x = d.plate_x.values*np.where(d.p_throws=='L',1,-1)/(17/24+r); z = (d.plate_z-(d.sz_top+d.sz_bot)/2).values/((d.sz_top-d.sz_bot)/2+r).values
b, s = d.balls.values, d.strikes.values; g = np.select([s==2,(b==3)&(s==0),s>b,s==b],[3,4,0,1],2); side = (d.stand.astype(str)!=d.p_throws.astype(str)).values.astype(int); t = d.t.map({k:i for i,k in enumerate(T)}).astype(int).values; c = t*10+side*5+g
e = np.array([-1,-1/3,1/3,1]); q = np.digitize(x,e)*5+np.digitize(z,e); M = np.bincount(c*25+q, minlength=2000).reshape(80,25)
h = (d.description=='hit_by_pitch').values; H = {f'{T[i]}|{["same","opp"][k]}': [int(((t==i)&(side==k)).sum()), int((h&(t==i)&(side==k)).sum())] for i in range(8) for k in range(2)}
json.dump(dict(map=M.tolist(), hbp=H), open(sys.argv[2],'w'))
