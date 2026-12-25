# Gemini's homer checks (sent by the owner), on MLB: its bins and measures, home plate moved to 507c's place (state.md 510a).   python3 -I hrdiag.py YEAR
import pandas as pd,numpy as np,glob,sys; from multiprocessing import Pool
W='batter stand type description events bunt launch_speed launch_angle hc_x hc_y bat_speed attack_angle attack_direction'.split(); N=['batter']+W[5:]
def load(p): d=pd.read_csv(p,sep='\t',usecols=W,low_memory=False); d[N]=d[N].apply(pd.to_numeric,errors='coerce').astype(float); return d[d.launch_angle.between(20,35)&(d.bunt!=1)]
with Pool(4) as p: d=pd.concat(p.map(load,sorted(glob.glob('/root/b3-audit/ruled/pitches-%s-*'%sys.argv[1]))),ignore_index=True)
def spray(x,y): r=np.degrees(np.arctan2(d.hc_x-x,y-d.hc_y)); return np.where(d.stand=='R',-r,r)
d['spray']=spray(126.,205.); d['theirs']=spray(125.42,198.27); d['ad']=-d.attack_direction; d['miss']=d.launch_angle-d.attack_angle; d['hr']=d.events=='home_run'; d['foul']=d.description=='foul'; d['h98']=d.launch_speed>=98
C=['ad','attack_angle','miss','bat_speed','launch_speed','spray']; f=d[d.type=='X'].dropna(subset=C).copy(); pd.set_option('display.width',200); print('=====',sys.argv[1],len(f),'fair or caught at 20 to 35 | their home plate moves directions by',round((f.theirs-f.spray).abs().mean(),1),'degrees')
print('1a all together'); print(f[C].corr().round(2).to_string()); print('1b inside a hitter'); print((f[C]-f.groupby('batter')[C].transform('mean')).corr().round(2).to_string())
q=lambda g:pd.DataFrame({'n':g.size(),'share %':100*g.size()/len(f),'mph':g.launch_speed.mean(),'90th':g.launch_speed.quantile(.9),'rise':g.attack_angle.mean(),'dir':g.ad.mean(),'miss':g.miss.mean(),'bat mph':g.bat_speed.mean(),'98+ %':100*g.h98.mean(),'spray':g.spray.mean(),'HR %':100*g.hr.mean()}).round(1)
g=f.groupby(pd.cut(f.spray,[-90,-15,15,25,90]),observed=True); t=q(g); t['HR % of 98+']=f[f.h98].groupby(pd.cut(f.spray[f.h98],[-90,-15,15,25,90]),observed=True).hr.mean().mul(100).round(1); print('2 by side'); print(t.to_string()); print('3 by bat direction'); print(q(f.groupby(pd.cut(f.ad,[-90,-10,-2,6,14,90]),observed=True)).to_string())
h=d[d.h98&((d.type=='X')|d.foul)].dropna(subset=['ad']); g=h.groupby(pd.cut(h.ad,[-90,0,8,16,90]),observed=True).foul; print('5 98+ mph gone foul, %'); print((g.mean()*100).round(1).to_dict(),'balls',g.size().tolist())
