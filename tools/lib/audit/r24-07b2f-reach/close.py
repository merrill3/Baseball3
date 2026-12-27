# 7b2f (543): is tossing sound? Our own seasons' low balls, read by low.py's rule and tossed back from those places as MLB's are, beside what they became in the season.   python3 -W ignore close.py make|read ARM
from lib43 import *
S4=(104,105,106,107); n=sys.argv[2]
if sys.argv[1]=='make':
    a=season(n,S4); m=real(); r=np.random.default_rng(2); a=a[a.q.abs()<45.3]; a['aa']=a.aa.fillna(9); b=r.choice(m.b.values,len(a)); g=a.pos.between(3,6); far=np.where(g,np.hypot(GX(a.x),GY(a.yy)).clip(90,180),np.where(a.pos>=7,200.,60.))
    la=np.round(a.la)+r.uniform(-.5,.5,len(a)); a.assign(b=b,y=2024,ab=0).to_pickle('/root/w/c.pkl'); np.c_[a.ev,la,a.q,a.aa,a.L,b,np.nan_to_num(far,nan=120.)].astype('f4').tofile('/root/w/c.f32'); print(len(a))
else:
    a=pd.read_pickle('/root/w/c.pkl'); o=pd.DataFrame(np.fromfile('/root/w/t/close.f32','f4').reshape(-1,28).astype('f8'),columns=OC); j=o.i.astype(int).values
    for c in 'R ev la'.split(): o[c]=a[c].values[j]
    o=o[o.foul==0].copy(); o['pos']=o.who+1; o['hit']=(o.tb>0)*1; o['err']=(o.code==7)*1; o['out']=(o.hit==0)&(o.err==0); o['thru']=o.pos>=7; o['q']=grid(o); score('season tossed back, less the season',o,a,None if 0 else sav(),ask=False)
