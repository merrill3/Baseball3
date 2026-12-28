# 7b2f (543): what does a hit's written direction being off by some degrees (ball by ball, in no direction) do to a toss? Our own balls (close.py), the hits through moved by a bell of SD degrees, tossed back.   python3 -W ignore smear.py SD
from lib43 import *
import subprocess
sd=float(sys.argv[1]); a=pd.read_pickle('/root/w/c.pkl'); x=np.fromfile('/root/w/c.f32','f4').reshape(-1,7).copy(); r=np.random.default_rng(8); t=a.thru.values; x[t,2]=x[t,2]+r.normal(0,sd,t.sum()); k=np.abs(x[:,2])<45.3; x=x[k]; a=a[k].reset_index(drop=True); a['q']=x[:,2]; x.astype('f4').tofile('/root/w/sm.f32'); subprocess.run(['sh','toss43.sh','smear','i'],env=dict(os.environ,IN='/root/w/sm.f32'),check=True)
o=pd.DataFrame(np.fromfile('/root/w/t/smear.f32','f4').reshape(-1,28).astype('f8'),columns=OC); j=o.i.astype(int).values
for c in 'R ev la'.split(): o[c]=a[c].values[j]
o=o[o.foul==0].copy(); o['pos']=o.who+1; o['hit']=(o.tb>0)*1; o['err']=(o.code==7)*1; o['out']=(o.hit==0)&(o.err==0); o['thru']=o.pos>=7; o['q']=grid(o); score('hits smeared by %g, less the season so smeared'%sd,o,a,sav(),ask=False)
