# 7b2g6 link 2: MLB's chance of a foul by turn and where the bat points, by year, and what depth adds.   python -W ignore foul2.py
from fit1 import *
U2=np.array([-50,-35,-20,-5,10,20,30,38,46,54]); nm=['<-50','-50','-35','-20','-5','10','20','30','38','46','>54']
def tab(q,w=None): k=np.digitize(q.ad,AB)*11+np.digitize(q.u,U2); w=q.w.values if w is None else w; return np.bincount(k,w*(q.c.values==1),77),np.bincount(k,w,77)
if __name__=='__main__':
    for h in ('shared','edge'):
        Y=[tab(mlb6((y,),h)) for y in (2024,2025,2026)]; P=np.array([100*a/np.maximum(b,1) for a,b in Y]); ok=np.min([b for a,b in Y],0)>300; print(h,'years apart, 50 90 max:',T(np.quantile(np.ptp(P,0)[ok],[.5,.9,1]),'%.1f')); print('      bat points / turn',' '.join('%5s'%n for n in nm))
        F=sum(a for a,b in Y); N=sum(b for a,b in Y); [print('      %-17s'%n,' '.join('%5.0f'%z for z in (100*F/N).reshape(7,11)[i])) for i,n in enumerate(['to -16','-8','-1','6','14','22','past'])]
    q=mlb6(); k=np.digitize(q.ad,AB)*11+np.digitize(q.u,U2); r=q.front-q.front.groupby(k).transform('median')-0; d=q.groupby(k).front.rank(pct=True).values; f=(q.c==1).values*100.; o=[]
    # direction itself runs on inside a cell, so take it out by a line first
    for a in range(77):
        j=np.where(k==a)[0]
        if len(j)<1500: continue
        A=np.column_stack([np.ones(len(j)),q.ad.values[j],q.u.values[j],q.front.values[j]-q.front.values[j].mean()]); sw=np.sqrt(q.w.values[j]); b=np.linalg.lstsq(A*sw[:,None],f[j]*sw,rcond=None)[0]; o.append((a//11,a%11,len(j),b[1]*7,b[3]*10))
    o=np.array(o); print('inside a cell, of 100 fouls: 7 degrees more to the pull side / 10 in further out front, by direction (rows) and turn'); 
    for i in range(7): print('     ',' '.join('%+3.0f/%+3.0f'%tuple(z[3:]) for z in o[o[:,0]==i]))
