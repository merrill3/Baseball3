# By pitch kind and depth (five fifths, the last split in tenths): what our balls carry beside MLB's own: place along the bat, feet inside, bat speed, bat angle, pitch speed, the miss.   SCR=.. python3 cells.py FIT.json
from sim23 import *
p=dict(P0); p.update(json.load(open(sys.argv[1]))); d=rows(); v=prep(d); o=play(v,p); m=pd.read_pickle(S+'/m/own.pkl'); m=m[m.pull.abs()<45]; w=o['fair']*(abs(o['pull'])<45)
mk=dict(place=m.place,depth=m.front,ins=m.ins,bat=m.bat_speed,ang=m.attack_angle,velo=m.release_speed,z=m.plate_z,miss=m['miss'],pull=m.pull,bd=-m.attack_direction,top=m.top,kept=m.kept,ev=m.launch_speed); ok=dict(place=o['a'],depth=o['dep'],ins=v['ins'],bat=v['bat'],ang=o['at'],velo=v['vb']/.915,z=v['z'],miss=o['b'],pull=o['pull'],bd=o['bd'],top=1.2242*v['bat']+.2242*v['vb'],kept=o['ev']/(1.2242*v['bat']+.2242*v['vb']),ev=o['ev'])
k=KI[v['t']]; mt=m.k.map(dict(fast=0,breaking=1,slow=2)).values
for n in mk:
    x,y=mk[n].values.astype(float),ok[n]; print(n,'MLB mean (spread) / ours')
    for j in range(3):
        g=np.flatnonzero((mt==j)&np.isfinite(x)); g=g[np.argsort(m.front.values[g])]; h=np.flatnonzero(k==j); h=h[np.argsort(o['dep'][h])]; c=np.cumsum(w[h]); c=c/c[-1]; s=''
        for a,b in zip(PO,PO[1:]): u=x[g[int(a*len(g)):int(b*len(g))]]; i=h[(c>a)&(c<=b)]; M_=np.average(y[i],weights=w[i]); s+=' | %6.2f (%4.2f) %6.2f (%4.2f)'%(u.mean(),u.std(),M_,np.average((y[i]-M_)**2,weights=w[i])**.5)
        print('  %-8s'%KN[j],s)
