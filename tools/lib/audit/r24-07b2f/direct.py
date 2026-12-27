# 7b2f, 1.2: no matching: our own seasons' low balls beside Savant's tracked plays, by tracked direction (ours put on the same 15 ft grid), outs of 100; and beside the written map the brief used.   python3 -W ignore direct.py DIR,DIR.. [MLB years]
from lib import *; import glob; from multiprocessing import Pool
C='events stand launch_speed launch_angle hc_x hc_y spray inplay bunt on_1b on_2b on_3b hit_location'.split(); HIT=['single','double','triple','home_run']
def one(p):
    d=pd.read_csv(p,sep='\t',usecols=lambda c:c in C,low_memory=False)
    for c in d.columns:
        if c not in('events','stand'): d[c]=pd.to_numeric(d[c],errors='coerce')
    return d[(d.inplay==1)&(d.bunt!=1)&(d.launch_angle<10)&(d.launch_speed>=80)]
def sm(p,r=122): q=np.random.default_rng(3); X,Y=[GX(r*f(np.radians(p)))+q.uniform(-7.5,7.5,len(p)) for f in (np.sin,np.cos)]; return np.degrees(np.arctan2(X,Y))
if __name__=='__main__':
    with Pool(4) as P: o=pd.concat(P.map(one,[q for v in sys.argv[1].split(',') for q in sorted(glob.glob(v+'/pitches-*'))]))
    Y=[int(x) for x in (sys.argv[2] if len(sys.argv)>2 else '2024,2025').split(',')]; o['out']=~o.events.isin(HIT)&o.events.ne('field_error'); o['p']=sm(o.spray.values); a=plays(y=Y); a=a[a.ev>=80]; b=pd.read_pickle('/root/w/b.pkl'); b=b[b.y.isin(Y)&(b.la<10)&(b.ev>=80)]
    s=lambda v,k='%4.0f':' '.join(k%x if x==x else '   .' for x in v); print('years',Y,'| below 10 degrees, 80 mph up, all bases'); 
    for R in 'RL':
        print({'R':'Right','L':'Left'}[R]+'-handed, from      '+s(D[:-1])); T={}
        for n,d,c in (('MLB written',b[b.stand==R],'p'),('MLB tracked',a[a.side==R],'dp'),('ours, on the grid',o[o.stand==R],'p')):
            k=pd.cut(d[c],D,labels=False); T[n]=(100.*d.out).groupby(k).mean().reindex(range(16)); m=d.groupby(k).size().reindex(range(16)); print('%-18s outs %s\n%-18s of 1,000 %s'%(n,s(T[n]),'',s(1000*m/len(d))))
            if n=='MLB tracked': N=m
        G=T['ours, on the grid']-T['MLB tracked']; print('gap to tracked          '+s(G,'%+4.0f')+'  | mean |gap| %.1f'%((G.abs()*N).sum()/N.sum()))
