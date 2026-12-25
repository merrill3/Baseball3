# Swing length against bat speed, misses, exit speed, size: across MLB hitters and inside one hitter (state.md 506j).   python3 -I swinglen.py
import pandas as pd,numpy as np,glob; from multiprocessing import Pool
W='batter game_date stand pitch_type balls strikes plate_x plate_z release_speed bat_speed swing_length attack_angle swing whiff inplay bunt launch_speed intercept_ball_minus_batter_pos_y_inches age_bat'.split()
def load(p):
    d=pd.concat([pd.read_csv(f,sep='\t',usecols=W,low_memory=False) for f in sorted(glob.glob(p))],ignore_index=True)
    for c in W:
        if c not in('pitch_type','stand','game_date'): d[c]=pd.to_numeric(d[c],errors='coerce').astype(float)
    d['year']=int(p.split('pitches-')[1][:4]); return d[(d.swing==1)&(d.bat_speed>=50)&(d.bunt!=1)].dropna(subset=['swing_length'])
with Pool(3) as p: d=pd.concat(p.map(load,['/root/b3-audit/ruled/pitches-%d-*'%y for y in(2024,2025,2026)]),ignore_index=True)
d['wh']=d.whiff.fillna(0); d['dep']=d.intercept_ball_minus_batter_pos_y_inches; d['inn']=-d.plate_x*np.where(d.stand=='R',1,-1); print(len(d),'swings; by year bat speed, length:',d.groupby('year')[['bat_speed','swing_length']].mean().round(2).to_dict('index'))
def top(x): return x.nlargest(max(1,len(x)//10)).mean()
g=d.groupby(['batter','year']); h=g.agg(n=('bat_speed','size'),bs=('bat_speed','mean'),sd=('bat_speed','std'),ln=('swing_length','mean'),wh=('wh','mean'),aa=('attack_angle','mean'),age=('age_bat','mean')); h['mx']=g.bat_speed.apply(top); h['ev']=d[d.inplay==1].groupby(['batter','year']).launch_speed.mean(); h=h[h.n>=400]
print(len(h),'hitter seasons. correlations across hitters:'); print(h[['bs','mx','sd','ln','wh','aa','ev','age']].corr().round(2).to_string())
fit=lambda y,cs,x:np.linalg.lstsq(np.c_[np.ones(len(x)),*[(x[c]-x[c].mean()) for c in cs]],y,rcond=None)[0][1:]
print('across: mph for +.5 ft of length %.2f'%(fit(h.bs,['ln'],h)[0]*.5),'| whiff points: +1 mph %.2f, +.5 ft %.2f (both held)'%tuple(100*fit(h.wh,['bs','ln'],h)*np.array([1,.5])))
w=d.copy(); cs=['swing_length','bat_speed','wh','dep','inn','plate_z','release_speed','strikes']; w=w.dropna(subset=cs); w[cs]-=w.groupby(['batter','year'])[cs].transform('mean')
print('inside a hitter: mph for +.5 ft alone %.2f'%(fit(w.bat_speed,['swing_length'],w)[0]*.5),'| with contact depth, place, pitch speed, strikes held %.2f'%(fit(w.bat_speed,['swing_length','dep','inn','plate_z','release_speed','strikes'],w)[0]*.5),'| whiff points, +1 mph and +.5 ft, all held: %.2f, %.2f'%tuple(100*fit(w.wh,['bat_speed','swing_length','dep','inn','plate_z','release_speed','strikes'],w)[:2]*np.array([1,.5])))
k=h.reset_index(); a=k.merge(k.assign(year=k.year-1),on=['batter','year'],suffixes=('','2')); print('year to year r: speed %.2f, top tenth %.2f, length %.2f; change in length and change in speed r %.2f; spread of a yearly change, mph %.2f, ft %.2f (n %d)'%(a.bs.corr(a.bs2),a.mx.corr(a.mx2),a.ln.corr(a.ln2),(a.ln2-a.ln).corr(a.bs2-a.bs),(a.bs2-a.bs).std(),(a.ln2-a.ln).std(),len(a)))
print('spread across hitters: speed %.2f mph, length %.2f ft; fast swings by length third at the same speed, whiff %%:'%(h.bs.std(),h.ln.std()),[ '%.1f'%(100*x.wh.mean()) for _,x in h[h.bs.between(71,74)].groupby(pd.qcut(h[h.bs.between(71,74)].ln,3))])
