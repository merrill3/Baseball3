# Part 1.1 A: is it carry or the fences? MLB's balls, each given the distance our flight says (mean over its own draws). Carry: distance beside MLB's where hardly any ball or nearly every ball leaves, so no choosing by fate. Fences: homers by that same distance, MLB beside ours.   python3 why.py
from lib7d import *; from scipy.optimize import minimize; from fork import reps
R0=[-45,-30,-15,0,15,30,45]; T=lambda a,w=6,k=1:' '.join('%*.*f'%(w,k,x) for x in a)
def prep(y):
    d,N=mlb(y); d=d[~d.home_team.eq('COL')].reset_index(drop=True); d=aim(d); d['R0']=0.; n=len(d); d['rb']=np.mean([fly(d,Z=draws(n,90+i)*[1,1,1,1],far=True).r.values for i in range(4)],0); d['r5']=np.mean([fly(d,Z=draws(n,90+i),far=True).r5.values for i in range(4)],0)
    d['h']=np.mean([(o.clear>=0).values for o in reps(d,R=6)],0); return d,N
def curve(r,h,f):   # a homer's chance by distance past the average fence: where it is even (ft past our own average fence) and its width
    x=r-f; g=lambda p:-np.mean(np.clip(h,1e-3,1-1e-3)*0+h*np.log(np.clip(1/(1+np.exp(-np.clip((x-p[0])/abs(p[1]),-30,30))),1e-9,1))+(1-h)*np.log(np.clip(1-1/(1+np.exp(-np.clip((x-p[0])/abs(p[1]),-30,30))),1e-9,1))); s=minimize(g,[5,8],method='Nelder-Mead').x; return s[0],abs(s[1])
if __name__=='__main__':
    fm=FE[PARKS].mean(0); fs=(fm+fm[::-1])/2; P={}
    for y in ((2024,),(2025,),(2026,),(2024,2025)):
        d,N=prep(y); d['D']=pd.cut(d.p,R0,labels=False); f=np.interp(d.p,np.linspace(-45,45,361),fs); d['x']=d.rb-f; P[y]=d
        e=np.where(d.out>0,d.r5,d.rb)-d.dist; k=(d.ev>=88)&d.la.between(20,40)&d.dist.notna(); short=k&(d.x<-35)&(d.dist>150); lng=k&(d.x>35)&(d.hr>0)
        print(y,'feet, ours less MLB, opposite to pulled | well short of the fence',T(e[short].groupby(d.D[short]).mean()),'(%.1f)'%e[short].mean(),'| well over it',T(e[lng].groupby(d.D[lng]).mean()),'(%.1f)'%e[lng].mean())
        s=k; print('     even chance, ft past our mean fence: MLB, ours |',' | '.join('%4.1f %4.1f'%(a[0],b[0]) for a,b in ((curve(g.rb.values,g.hr.values,(g.rb-g.x).values),curve(g.rb.values,g.h.values,(g.rb-g.x).values)) for _,g in d[s].groupby('D'))),' || width |',' | '.join('%4.1f %4.1f'%(a[1],b[1]) for a,b in ((curve(g.rb.values,g.hr.values,(g.rb-g.x).values),curve(g.rb.values,g.h.values,(g.rb-g.x).values)) for _,g in d[s].groupby('D'))))
    d=P[(2024,2025)]; k=d.la.between(20,40); X=[-60,-40,-30,-20,-10,0,10,20,30,40,60]
    print('homers of 100 by our distance past our mean fence',X); 
    for D in range(6): g=d[k&(d.D==D)]; c=pd.cut(g.x,X); a=g.groupby(c,observed=False); print('  part',D+1,'MLB ',T(100*a.hr.mean(),4,0),'\n         ours',T(100*a.h.mean(),4,0),' n',a.size().tolist())
    print('by launch, all directions'); 
    for u,v in ((15,20),(20,25),(25,30),(30,35),(35,40),(40,50)): g=d[d.la.between(u,v)]; c=pd.cut(g.x,X); a=g.groupby(c,observed=False); print('  %d MLB '%u,T(100*a.hr.mean(),4,0),'\n     ours',T(100*a.h.mean(),4,0),' n',a.size().tolist())
