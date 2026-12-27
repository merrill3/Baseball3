# Part 1.4: every homer row of Part 3 told on our own played balls flown again under an arm: hrdir.py's and hrcheck.py's readings, homers a team-game, pulled homers by hand.   python3 told.py OURS.fly,.. BASE_HR NAME=FILE ..   (BASE_HR: the base's homers a team-game on those seasons)
from lib7d import *
T=lambda a,w=5,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
o=ours(*sys.argv[1].split(',')); o=o[o.foul==0].reset_index(drop=True); o['hr']=(o.hit==4)*1.; rob=o.hr.sum()/(fly(o[(o.ev>=80)&(o.la>10)]).clear>=0).sum(); base=float(sys.argv[2])
m,N=mlb((2024,2025,2026),la=(-90,90),ev=0); V=[0,86,90,93,95,97,99,101,103,105,107,109,112,125]; K=np.r_[-91,12,np.arange(16,46,3),50,91]; D=[-91,-30,-15,0,15,30,91]
VB=[98,107]; cb=lambda d:pd.cut(d.la,LA6,right=False)
def cells(d): return [pd.cut(d.la,K,right=False,labels=False),pd.cut(d.ev,V,right=False,labels=False),pd.cut(d.p,D,labels=False)]
km=cells(m); mg=m.groupby(km).agg(n=('hr','size')); MT={}
def six(d,h): k=(d.ev>=98)&d.la.between(20,40); return 100*h[k].groupby(pd.cut(d.p[k],D6,labels=False)).mean()
def lau(d,h):   # hrcheck's three speed columns pooled by MLB's own numbers of balls
    r=[]; 
    for u,v in ((98,101),(101,104),(104,107)): k=(d.ev>=u)&(d.ev<v); r.append(h[k].groupby(pd.cut(d.la[k],LA6,right=False,labels=False)).mean())
    return pd.concat(r,axis=1)
def raw(d,h): k=(d.ev>=98)&(d.ev<107); return 100*h[k].groupby(pd.cut(d.la[k],LA6,right=False,labels=False)).mean()
nl=pd.concat([m[(m.ev>=u)&(m.ev<v)].groupby(cb(m[(m.ev>=u)&(m.ev<v)]),observed=False).size().reset_index(drop=True) for u,v in ((98,101),(101,104),(104,107))],axis=1); wl=(nl.T/nl.sum(axis=1)).T
ml=(lau(m,m.hr).values*wl.values).sum(1)*100; print('MLB            4.45 | directions',T(six(m,m.hr)),'| launch',T(ml),'| pulled past 20: right, left',T([100*(m.hr[(m.L==s)&(m.p>20)].sum()/m.hr[m.L==s].sum()) for s in (0,1)]))
for a in sys.argv[3:]:
    n,f=a.split('='); 
    if f: q=dict(Q0,**json.load(open(f))[n]) if f!='q0' else Q0; h=((fly(o,q).clear>=0)&(o.ev>=80)&(o.la>10))*rob
    else: h=o.hr
    o['h']=h; r=o.groupby(cells(o)).h.mean().rename('r'); z=mg.join(r).dropna(); row1=(z.r*z.n).sum()/z.n.sum()*100; L=(lau(o,h).values*wl.values).sum(1)*100
    print('%-10s row 1 %.2f | directions'%(n,row1),T(six(o,h)),'| launch, less MLB',T(L-ml),'| homers of 100 %.2f, a team-game %.3f'%(100*h.mean(),base*h.sum()/o.hr.sum()),'| pulled',T([100*(h[(o.L==s)&(o.p>20)].sum()/h[o.L==s].sum()) for s in (0,1)]))
