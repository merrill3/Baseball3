# Part 1.3: the rule's own terms refitted on MLB's flies in bands of exit speed and of speed kept, fair and foul together (a foul: past the lines). Which term changes?   python3 terms.py [ours]
from lib7e import *; from scipy.optimize import minimize
mine=len(sys.argv)>1
if mine: m=our(*G4); m=m[(m.meant>-900)].copy(); m['p']=m.meant.where(m.meant.abs()<45)   # where the rule meant them: does the fit find the rule again on our own balls?
else: m=have(big((2024,2025)))
m=m[m.la.between(16,45)&(m.ev>=80)]; m=m[~(m.fair&m.p.isna())]; m['top']=1.2242*m.bat_speed+.2018*m.release_speed; m['kept']=100*m.ev/m.top; NM='A bat inside topped under sd'.split()
def fit(d,free=NM):
    x=d.ad.values,d.ins.values,np.clip((d.la-d.aa).values,-70,70); lost=np.clip(1-d.ev.values/(1.23*d.bat_speed.values+.2116*d.release_speed.values),0,.7); q=x[2]**2/1600; st=S['stray']; w=1/(1+np.exp(-(st['at']+st['turned']*np.maximum(0,-x[2])/20+st['lost']*lost))); air=1/(1+np.exp((10-d.la.values)/2)); sh=np.where(~d.R.values.astype(bool),.5,-.5)*((1-air)*S['left'][0]+air*S['left'][1]); K=(1-air)[:,None]*GR+air[:,None]*AI; j=np.arange(len(d))
    def bk(P): p=P-sh; i=np.clip(((p+45)//9).astype(int),0,9); y=K[j,i]+(p-FLD[i])/9*(K[j,i+1]-K[j,i]); return np.where(p<-45,K[:,0]+p+45,np.where(p>45,K[:,10]+p-45,y))
    F=d.fair.values.astype(bool)&d.p.notna().values; p=np.nan_to_num(d.p.values).clip(-46.5,46.5); lo,hi=np.floor(p/3)*3,np.floor(p/3)*3+3; a,b=np.where(F,bk(lo),bk(np.full(len(d),-45.))),np.where(F,bk(hi),bk(np.full(len(d),45.))); sa=np.where(F,ndtr((hi-st['mid'])/st['sd'])-ndtr((lo-st['mid'])/st['sd']),ndtr((45-st['mid'])/st['sd'])-ndtr((-45-st['mid'])/st['sd']))
    x0=np.array([S[k] for k in NM]); ii=[NM.index(k) for k in free]
    def cost(v,full=False):
        c=x0.copy(); c[ii]=v; mid=c[0]+c[1]*x[0]+c[2]*x[1]-c[3]*x[2]-(c[4]-c[3])*soft(x[2]); sd=np.exp(c[5]+S['lost']*lost+S['turned']*q/(1+q)); P=(1-w)*(ndtr((b-mid)/sd)-ndtr((a-mid)/sd))+w*sa; P=np.where(F,P,1-P); return -np.log(np.maximum(P,1e-9)).sum()
    r=minimize(cost,x0[ii],method='BFGS',options=dict(gtol=1)); se=np.sqrt(np.abs(np.diag(r.hess_inv))); return r.x,se,cost(x0[ii])-r.fun
fr=['A','bat','inside','under','sd']; say=lambda n,d:(lambda r:print('%-24s n %6d foul %4.1f | '%(n,len(d),100*(~d.fair.astype(bool)).mean())+' '.join('%s %6.3f±%.3f'%(k,v,s) for k,v,s in zip(fr,r[0],r[1]))+' | gain %.0f'%r[2],flush=True))(fit(d,fr))
print('the rule in play:',{k:S[k] for k in fr})
for a,b in ((80,86),(86,92),(92,98),(98,104),(104,125)): say('mph %d %d'%(a,b),m[(m.ev>=a)&(m.ev<b)])
for a,b in ((60,75),(75,85),(85,90),(90,95),(95,105)): say('kept %d %d'%(a,b),m[(m.kept>=a)&(m.kept<b)])
