# Part 1.4: what makes "met under" and "inside" count less on MLB's hard flies? One candidate at a time may bend the two terms (x 1 + a x its standard score); fitted on 2024-25, read on 2026 (gain: log likelihood over the plain refit; the two-number bend).   python3 cause.py [fair]
from lib7e import *; from scipy.optimize import minimize; from multiprocessing import Pool
FO='fair' in sys.argv; raw=have(big((2024,2025,2026))); raw=raw[raw.la.between(16,45)&(raw.ev>=80)&~(raw.fair&raw.p.isna())&raw.tl.notna()&(raw.bat_speed>50)]; raw=raw[raw.fair] if FO else raw
raw['kept']=raw.ev/(1.23*raw.bat_speed+.2116*raw.release_speed); raw['utl']=np.tan(np.radians(raw.tl.clip(5,60)))
raw['depth']=raw.intercept_ball_minus_batter_pos_y_inches; raw['hb']=raw.groupby('batter').ev.transform('median')
CAND={'speed':'ev','share kept':'kept','bat speed':'bat_speed','tilt of the bat':'utl','height':'z','depth':'depth','pitch speed':'release_speed','the hitter (his median mph)':'hb'}
class D:
    def __init__(s,d):
        s.n=len(d); s.ad,s.ins,s.u=d.ad.values,d.ins.values,np.clip((d.la-d.aa).values,-70,70); s.su=soft(s.u); lost=np.clip(1-d.kept.values,0,.7); q=s.u**2/1600; st=S['stray']; s.w=1/(1+np.exp(-(st['at']+st['turned']*np.maximum(0,-s.u)/20+st['lost']*lost))); s.ls=S['lost']*lost+S['turned']*q/(1+q)
        air=1/(1+np.exp((10-d.la.values)/2)); sh=np.where(~d.R.values.astype(bool),.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); K=(1-air)[:,None]*GR+air[:,None]*AI; j=np.arange(s.n)
        def bk(P): p=P-sh; i=np.clip(((p+45)//9).astype(int),0,9); y=K[j,i]+(p-FLD[i])/9*(K[j,i+1]-K[j,i]); return np.where(p<-45,K[:,0]+p+45,np.where(p>45,K[:,10]+p-45,y))
        s.F=d.fair.values.astype(bool); p=np.nan_to_num(d.p.values).clip(-46.4,46.4); lo=np.floor(p/3)*3; hi=lo+3; L,H=bk(np.full(s.n,-45.)),bk(np.full(s.n,45.)); s.a,s.b,s.L,s.H=np.where(s.F,bk(lo),L),np.where(s.F,bk(hi),H),L,H; N=lambda x:ndtr((x-st['mid'])/st['sd']); s.sin=N(45.)-N(-45.); s.sa=np.where(s.F,N(hi)-N(lo),s.sin)
        s.c={k:((d[v]-MU[v])/SD[v]).fillna(0).clip(-3,3).values for k,v in CAND.items()}
    def nll(s,v,cand=None):
        A,bat,ins,und,sd=v[:5]; z=s.c[cand] if cand else 0; gu,gi=(np.maximum(.1,1+v[5]*z),np.maximum(-.5,1+v[6]*z)) if cand else (1,1)
        mid=A+bat*s.ad+ins*gi*s.ins-gu*(S['topped']*s.u+(und-S['topped'])*s.su)+(v[7]*z if cand else 0); e=np.exp(sd+s.ls); P=(1-s.w)*(ndtr((s.b-mid)/e)-ndtr((s.a-mid)/e))+s.w*s.sa
        if FO: P=P/((1-s.w)*(ndtr((s.H-mid)/e)-ndtr((s.L-mid)/e))+s.w*s.sin)
        else: P=np.where(s.F,P,1-P)
        return -np.log(np.maximum(P,1e-9)).sum()
MU,SD=raw[list(CAND.values())].mean(),raw[list(CAND.values())].std(); A_,B_=D(raw[raw.y<2026]),D(raw[raw.y==2026]); X0=[S['A'],S['bat'],S['inside'],S['under'],S['sd']]
def job(c):
    r=minimize(A_.nll,X0+([0,0,0] if c else []),args=(c,),method='BFGS',options=dict(gtol=3,maxiter=60)); return c,r.x,r.fun,B_.nll(r.x,c)
if __name__=='__main__':
    with Pool(4) as P: R=P.map(job,[None]+list(CAND),chunksize=1)
    b=R[0]; print('%s flies 16 to 45, 80 mph up: %d in 2024-25, %d in 2026. Plain refit over the rule in play: %.0f, %.0f'%('fair' if FO else 'fair and foul',A_.n,B_.n,A_.nll(np.array(X0))-b[2],B_.nll(np.array(X0))-b[3]),b[1].round(3))
    for c,x,f,h in R[1:]: print('%-28s gain %5.0f | 2026 unseen %5.0f | a standard step (%.2f): met under x %+.3f, inside x %+.3f, middle %+.2f deg | A bat inside under sd %s'%(c,b[2]-f,b[3]-h,SD[CAND[c]],x[5],x[6],x[7],x[:5].round(3)))
