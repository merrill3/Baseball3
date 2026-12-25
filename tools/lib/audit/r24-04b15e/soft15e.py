# MLB's fouls by launch and by exit speed over the pitch's speed, beside a fit's: how glancing balls leave (state.md 511).   SCR=../fe RULE=.. python3 soft15e.py FIT.json
from sim15e import *
y=pd.read_pickle(os.environ['SCR']+'/../fo/m/sw.pkl'); y=y[(y.whiff!=1)&y.launch_angle.notna()&y.launch_speed.notna()]
R=json.load(open(os.environ['RULE'])); v=prep(C.rows()); p=dict(E0); p.update(json.load(open(sys.argv[1]))); o=play(v,p,R)
Q=[0,.7,.78,.82,.86,.9,.94,.98,1.05,2]
f=y[y.inplay!=1]; r=f.launch_speed/f.release_speed
rr=o['ev']/(v['vb']/.915); w=1-o['fair']
for lo,hi in ((0,10),(10,20),(20,35),(35,50),(50,70),(70,90)):
  m=((f.launch_angle>=lo)&(f.launch_angle<hi)).values; k=(o['el']>=lo)&(o['el']<hi)
  print(lo,hi,'fouls over pitch speed, MLB',np.round(1000*np.histogram(r[m],Q)[0]/len(y)).astype(int),'ours',np.round(1000*np.histogram(rr[k],Q,weights=w[k])[0]/len(rr)).astype(int),'back',np.round(1000*np.histogram(rr[k],Q,weights=(w*o['back'])[k])[0]/len(rr)).astype(int))
