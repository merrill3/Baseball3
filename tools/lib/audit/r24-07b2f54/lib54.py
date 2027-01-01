# 7b2f54 (723): shared. Savant's tracked plays with its own mark and whole feet; the rule behind the mark; ours on the same squares. Counts only.
import os,sys; H4=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,os.path.join(H4,'../r24-07b2f52')); from lib52 import *
OUT=os.path.join(H4,'out/'); SP=[('<75',0,75),('75-95',75,95),('95+',95,200)]; FOUR=MEN[:4]; ARMS=['t16f','k50','k75','k150']; WAY=['front','side','behind']
def T():   # every tracked play
    p=W+'t54.pkl'
    if os.path.exists(p): return pd.read_pickle(p)
    import join as J
    with Pool(4) as P: a=pd.concat(P.map(J.oaa,sorted(glob.glob(W+'oaa/*.json')),chunksize=1),ignore_index=True)
    for c in a.columns.difference(['stand','way']): a[c]=pd.to_numeric(a[c],errors='coerce')
    a['man']=a.pos.astype(int); a['ev']=a.mph; a['sx'],a['sy'],a['hx'],a['hz']=a.sx+7,a.sy-6.5,a.ix+7,a.iy-6.5; a['mark']=a.way.map({'In':0,'Lateral-3B':1,'Lateral-1B':1,'Back':2}); a.to_pickle(p); return a
def geo(sx,sy,x,z):   # angle off the line home, feet in, feet across (signed: + toward first), all feet
    sx,sy,x,z=[np.asarray(v,float) for v in (sx,sy,x,z)]; r=np.hypot(sx,sy); dx,dz=x-sx,z-sy; i=-(dx*sx+dz*sy)/r; a=(dx*sy-dz*sx)/r; return np.degrees(np.arctan2(np.abs(a),i)),i,a,np.hypot(dx,dz)
def rule(sx,sy,x,z,R): an,_,_,d=geo(sx,sy,x,z); return np.where(d<1,R['same'],np.where(an<R['cut'],0,np.where(an>R['behind'],2,1)))
def getR(): return json.load(open(OUT+'rule.json'))
def had(m):   # MLB's joined plays had by the man, as prep() leaves them
    return m[m.trk&m.man.between(3,6)]
