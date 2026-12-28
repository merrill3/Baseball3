# 7b2g2a 4: the bat's speed by place (SWING.slow.place), fitted on all swings of 50 mph up of even games: MLB less ours, six numbers, three rounds. Runs in a checkout that holds jam.patch.   python3 -W ignore place.py -> out/place.json
import re; src=open(__import__('os').path.dirname(__import__('os').path.abspath(__file__))+'/fit.py').read().split("S2=[")[0]; import sys; exec(src); BB=dict(B0); L0=dict(L0); V=np.zeros(6)
X=lambda x:(lambda a,h:np.c_[np.ones(len(x)),a,a*a,h,h*h,a*h])(x.ins.clip(-1.5,1.5),(x.z-2.2).clip(-1.4,1.8)); m=d[(d.bat>=50)]; bm=np.linalg.lstsq(X(m),m.bat,rcond=None)[0]
for k in range(4):
    L0['SWING.slow.place']=list(V); e=bench(BB,'v'); e=e[e.bat>=50]; be=np.linalg.lstsq(X(e),e.bat,rcond=None)[0]; print(k,T(V,'%.3f'),'left',T(bm-be,'%+.3f')); V=V+(bm-be)
json.dump([round(float(v),3) for v in V],open(ME3+'/out/place.json','w'))
