# 7b2f6 (567), A and B: his hands and feet from having the ball to letting it go, read from who is out: nobody on, balls a third baseman, shortstop or second baseman has and makes an out or a hit of. Seconds to spare = the batter's time (average + k x his own difference) - the ball's clock at the place - the throw's flight - [h0 of his position + h1 x feet he ran past 8 + h2 x feet of that run that went away from first (toward it: minus) + h3 on chops under -30]; the chance of an out is a slope on that, and a share never made. The same fit on our own field, where the truth is known, is the control: what the fit adds or loses there comes off MLB's.   python3 -W ignore hands.py ARM-3 [YEARS=2026] [BOOT=20] [CHOPS]
from lib66 import *; from margin import AR
from scipy.optimize import minimize
from margin import add
NB=int(next((a[5:] for a in sys.argv if a[:5]=='BOOT='),0)); LO_=-91 if 'CHOPS' in sys.argv else -30; ARM=[a for a in ARM if a!='CHOPS']; SX=.7; SL=float(next((a[6:] for a in sys.argv if a[:6]=='SLOPE='),0))
def prep(d):
    d=add(d); d=d[(d.b==0)&(d.ev>=50)&(d.la>=LO_)&(d.la<10)&(d.err==0)&(d.pos>=4)&(d.w>0)]
    if 'dive' in d: d=d[d.dive==0]
    a,s=np.radians(d.dp),np.radians(d.ds); px,py=d.pd*np.sin(a),d.pd*np.cos(a); rx,ry=px-d.deep*np.sin(s),py-d.deep*np.cos(s); ux,uy=63.64-px,63.64-py; m=np.hypot(ux,uy); away=-(rx*ux+ry*uy)/m
    tb=4.49-.12*(~d.R)-.128*(d.v-27.5); return dict(av=(4.49-.12*(~d.R)).values,dv=(-.128*(d.v-27.5)).values,base=(d.left-tb).values,pos=d.pos.values.astype(int),ran=np.maximum(d.ran-8,0).values,away=away.values,chop=(d.la<-30).values*1.,out=(d.out*1.).values,w=d.w.values)
NM=['h0 2B','h0 3B','h0 SS','h1 a foot run','h2 a foot away','h3 chop','k batter','slope','never']
def nll(x,z,fix=None):
    h=np.array([0,0,0,0,x[0],x[1],x[2]])[z['pos']]+x[3]/100*z['ran']+x[4]/100*z['away']+x[5]*z['chop']; m=z['av']+x[6]*z['dv']+z['base']-h; s=np.exp(x[7]); q=1/(1+np.exp(-x[8])); p=(1-q)/(1+np.exp(np.clip(-m/s,-50,50))); p=np.clip(p,1e-5,1-1e-5); return -(z['w']*(z['out']*np.log(p)+(1-z['out'])*np.log(1-p))).sum()/z['w'].sum()
def fit(z,x0=(.8,.9,.9,1.,0,0,.6,-1.5,-3.)):
    x=np.array(x0)
    bd=[(-3,3)]*3+[(-5,8)]*2+[(-2,3),(-1,2),(np.log(.05),np.log(SX)),(-7,-1)]
    if SL: bd[7]=(np.log(SL),)*2; x[7]=np.log(SL)
    x=minimize(nll,x,args=(z,),method='L-BFGS-B',bounds=bd,options=dict(maxiter=400)).x; x=x.copy()
    if LO_>-60: x[5]=0
    y=x.copy(); y[7]=np.exp(x[7]); y[8]=100/(1+np.exp(-x[8])); return x,y
sub=lambda z,i:{k:v[i] for k,v in z.items()}
if __name__=='__main__':
    print(YR,'launch from',LO_,'| h1 and h2 in hundredths of a second a foot; k: how much of a batter\'s own speed counts; never: of 100 balls, not made whatever the time'); print('%-8s'%''+' '.join('%14s'%n for n in NM)+'      n')
    mm=mlbplays(); ww=mm.copy(); ww['pd']=np.hypot(ww.wx,ww.wy).clip(20,200); ww['dp']=ww.dp; ww=clock(ww[ww.wx.notna()])
    for n,d in (('MLB',mm),('written',ww),*((a,ourplays(a)) for a in ARM)):
        z=prep(d); x,y=fit(z); N=len(z['out']); e=''
        if NB: r=np.random.default_rng(1); B=np.array([fit(sub(z,r.integers(0,N,N)),x)[1] for _ in range(NB)]); e='\n      +- '+' '.join('%14.3f'%v for v in B.std(0))
        print('%-8s'%n+' '.join('%14.3f'%v for v in y)+'  %6d%s'%(N,e),flush=True)
