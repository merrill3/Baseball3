# 7b2f (543): how much ground infielders cover: of 100 balls, how many get by, by the seconds the ball takes to his depth (our flight) and the feet its line passes from his spot (toward third, toward first); MLB's plays joined to launch (weighted as bytime.py), and MLB's balls through our field. Last: the feet where half get by.   python3 -W ignore cover.py ARM
from lib43 import *; from scipy.interpolate import RegularGridInterpolator as I; from scipy.optimize import minimize
T_=pd.read_pickle('/root/w/time.pkl'); tt=I((T_['ev'],T_['la'],T_['r']),T_['t'],bounds_error=False,fill_value=None)
A=sav(); j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.y<2026)&(j.launch_angle<10)].copy(); j['ev']=j.mph; j['la']=j.launch_angle; j['out']=j.out==1; j=feet(j,[j.sx+7,j.sy-6.5,j.ix+7,j.iy-6.5]); j['thru']=(j.hit==1)&(j.hit_location>=7)
O=asked(toss(sys.argv[1])); k=lambda d:d.pos*100+np.clip(d.ev//5,0,24)+1000*(d.hit>0); w=k(A).value_counts()/k(j).value_counts(); j['w']=k(j).map(w).fillna(0); O['w']=1.
TB=[.7,.9,1.05,1.2,1.35,1.5,1.75]; 
def half(q,s):   # a bell's edge: past = b + (1-b) Phi((|feet|-h)/w)
    from scipy.stats import norm; z=q[(q.feet*s>-4)&(q.feet.abs()<45)]; x=z.feet.values*s; y=z.thru.values*1.; W=z.w.values
    if len(z)<150: return np.nan,np.nan
    f=lambda v:-(W*np.log(np.where(y>0,1e-9+(p:=np.clip(1/(1+np.exp(-v[2]))+(1-1/(1+np.exp(-v[2])))*norm.cdf((x-v[0])/np.exp(v[1])),1e-6,1-1e-6)),1-p))).sum()/W.sum()
    r=minimize(f,[20,2,-2],method='Nelder-Mead',options=dict(maxiter=600)).x; return r[0],np.exp(r[1])
for p in (5,3,6,4):
    for t,d in (('MLB',j),('ours',O)):
        q=d[(d.pos==p)&(d.ev>=70)].copy(); q['t']=tt(np.c_[q.ev,q.la,q.deep])
        for a,b in zip(TB,TB[1:]):
            z=q[(q.t>=a)&(q.t<b)]; c=pd.cut(z.feet,F,labels=False); g=((100.*z.thru*z.w).groupby(c).sum()/z.w.groupby(c).sum()).where(z.groupby(c).size()>=40).reindex(range(11)); l,r=half(z,-1),half(z,1); print('%s %-4s %.2f to %.2f s  %s | half get by at %.0f ft toward third (edge %.0f), %.0f toward first (%.0f)'%(PN[p],t,a,b,s4(g),l[0],l[1],r[0],r[1]))
