# Part 1.1 A: MLB's balls in MLB's own parks (Savant's five distances and heights a park, straight walls between) and in ours: is it the flight or the fences?   python3 own.py
import lib7d as L7; from lib7d import *
W_=json.load(open('/home/user/Baseball3/docs/overhaul/r24/data/mlb-fences.json')); A5=[-45,-22.5,0,22.5,45]; G=np.linspace(-45,45,361)
def wallline(d):   # straight walls in space between the five points
    o=np.empty(361)
    for i,(a,b) in enumerate(zip(A5,A5[1:])):
        k=(G>=a)&(G<=b); x0,y0=d[i]*np.sin(np.radians(a)),d[i]*np.cos(np.radians(a)); x1,y1=d[i+1]*np.sin(np.radians(b)),d[i+1]*np.cos(np.radians(b)); s,c=np.sin(np.radians(G[k])),np.cos(np.radians(G[k])); o[k]=(x0*(y1-y0)-y0*(x1-x0))/(s*(y1-y0)-c*(x1-x0))
    return o
ang=lambda d:np.interp(G,A5,d)
def setparks(shape):
    K=sorted(W_); fe=np.array([(wallline if shape=='straight' else ang)(W_[k]['d']) if shape!='mid' else (wallline(W_[k]['d'])+ang(W_[k]['d']))/2 for k in K]); wa=np.array([ang(W_[k]['h']) for k in K]); return K,fe,wa
if __name__=='__main__':
    H=np.array([w['h'] for w in W_.values()]); D=np.array([w['d'] for w in W_.values()]); pl=[k for k in W_ if k[:3]!='COL']; print('MLB: mean distance',D.mean(0).round(1),'height',H.mean(0).round(2),'median',np.median(H,0),'without Boston',np.array([w['h'] for k,w in W_.items() if k[:3]!='BOS']).mean(0).round(2)); print('ours: distance',FE[PARKS][:,[0,90,180,270,360]].mean(0).round(1),'height',WA[PARKS][:,[0,90,180,270,360]].mean(0).round(2))
    T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a); fe0,wa0,ai0=L7.FE.copy(),L7.WA.copy(),L7.AIR.copy()
    for y in ((2024,2025),(2026,)):
        d,N=mlb(y); d=d[~d.home_team.eq('COL')].reset_index(drop=True); N=N*29/30; d=aim(d); n=len(d); R={'MLB':d.hr.values}
        for s in ('ours','straight','angle','mid'):
            if s=='ours': L7.FE,L7.WA,L7.AIR=fe0,wa0,ai0; pk=[parks(n,40+i) for i in range(4)]
            else: K,L7.FE,L7.WA=setparks(s); L7.AIR=np.ones(len(K)); ix={k:i for i,k in enumerate(K)}; pk=[np.array([ix['%s %d'%(t,q)] for t,q in zip(d.home_team,d.y)])]*4
            R[s]=np.mean([(fly(d,park=pk[i],Z=draws(n,70+i)).clear>=0).values for i in range(4)],0)
        L7.FE,L7.WA,L7.AIR=fe0,wa0,ai0; q=(d.ev>=98)&d.la.between(20,40); h=d.ev.between(98,107)
        for k,v in R.items(): print(y,'%-9s of 100 fair %.2f | six directions'%(k,v.sum()/N*100),T(100*pd.Series(v[q]).groupby(pd.cut(d.p[q],D6,labels=False).values).mean()),'| 98 to 107 by launch',T(100*pd.Series(v[h]).groupby(pd.cut(d.la[h],LA6,labels=False).values).mean()),'| speeds 86 95 98 101 104 107',T(100*pd.Series(v).groupby(pd.cut(d.ev,[86,95,98,101,104,107,125],labels=False).values).mean()))
