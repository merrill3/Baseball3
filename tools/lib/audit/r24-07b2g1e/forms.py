# 7b2g1e part 1: three forms of the bat's direction, learned on 2024 and 2025 inside the 24 cells and inside one hitter, scored on 2026: A the engine's place and the rise; B a curved place (second order, cross terms, speed), no rise; C both. And, in C, an inch of rise inside the cells and between them, with errors.   python3 -W ignore forms.py
from grid import *
D=D[D.bat_speed>=60]; D=D[D.groupby(['id',D.yr==2026]).v.transform('size')>=60]; A1,A2=D[D.yr<2026],D[D.yr==2026]; RX=[-14.8,-9.9,-5.8,-1.8,2.1,6.0,9.4,12.5,15.5,18.6]; PR=['RvR','RvL','LvL','LvR']
def hat(d): r=d.rise.values.astype(float); return np.column_stack([np.interp(r,RX,np.eye(10)[j]) for j in range(1,10)])
eng=lambda d:np.column_stack([(d.front-30)*(d.v/88)**.55,d.ins,d.z-2.4]).astype(float)
F={'0 engine, no rise':lambda d:eng(d),'A engine + rise':lambda d:np.column_stack([eng(d),hat(d)]),'B0 curved, no speed':lambda d:place(d,'cross'),'B curved + speed':lambda d:place(d,'cross+v'),'C curved + rise':lambda d:np.column_stack([place(d,'cross+v'),hat(d)]),'A+v engine, speed, rise':lambda d:np.column_stack([eng(d),d.v.values.astype(float),hat(d)])}
def dmg(d): g=pd.factorize(d.id)[0]; n=np.bincount(g); return lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
cel=lambda d:np.column_stack([(d.cell==j)*1. for j in range(24)])
def learn(d,f): dm=dmg(d); X=f(d); return np.linalg.lstsq(np.column_stack([dm(X),dm(cel(d))]),dm(d.ad.values.astype(float)[:,None])[:,0],rcond=None)[0][:X.shape[1]]
def score(d,f,b):
    r=d.ad.values.astype(float)-f(d)@b; dm=dmg(d); C=cel(d); c=np.linalg.lstsq(dm(C),dm(r[:,None])[:,0],rcond=None)[0]; g=pd.factorize(d.id)[0]; own=(np.bincount(g,r-C@c)/np.bincount(g))[g]; e=r-own; side=HL[d.cell.values]; e=e-np.array([np.median(e[side==h]) for h in (0,1)])[side]
    P=[.1,.25,.5,.75,.9]; po=np.quantile(e,P)-np.median(e); T1=np.array([np.quantile(e[d.cell.values==j],P)-po for j in range(24)]); n=np.bincount(d.cell,minlength=24); return T1,n,e
if __name__=='__main__':
    for lab,E in (('2024 and 2025, where it was learned',A1),('2026, never seen',A2)):
        print('##',lab,len(E),'| leftover by cell less all swings\' own spread: size over 24 cells at 10 25 50 75 90; worst middle; worst 10th or 90th (cells of 3,000)')
        for n,f in F.items():
            b=learn(A1,f); T1,w,e=score(E,f,b); s=np.sqrt((T1**2*w[:,None]).sum(0)/w.sum()); ok=w>=1500; j=np.abs(np.where(ok,T1[:,2],0)).argmax(); t=np.where(ok[:,None],T1[:,[0,4]],0); jj=np.unravel_index(np.abs(t).argmax(),t.shape); K6=np.array([np.average(T1[np.arange(24)//4==k,2],weights=w[np.arange(24)//4==k]) for k in range(6)])
            print('  %-26s %s | %+.1f %s %s | %+.1f %s %s | by kind %s | over 1.0: %d'%(n,T(s,'%.2f'),T1[j,2],KD[j//4],PR[j%4],t[jj],KD[jj[0]//4],PR[jj[0]%4],T(K6,'%+.1f'),(np.abs(T1[ok,2])>1).sum()))
        for n in ('0 engine, no rise','A engine + rise','B curved + speed','C curved + rise'):
            T1,w,e=score(E,F[n],learn(A1,F[n])); print('    middles,',n); [print('       %-10s %s'%(KD[k],'  '.join('%s %s'%(PR[p],T(T1[k*4+p],'%+5.1f')) for p in range(4)))) for k in range(6)]
    print('## in C: an inch of rise inside the cells, and between them'); rng=np.random.default_rng(5)
    def two(d,form='cross+v',drop=None,grp=None):
        if drop is not None: d=d[~d.cell.isin(drop)]
        rm=d.groupby('cell').rise.transform('mean').values; P=place(d,form) if form!='eng' else eng(d); X=[P,rm[:,None],(d.rise.values-rm)[:,None]]
        dm=dmg(d); b=np.linalg.lstsq(dm(np.column_stack(X)),dm(d.ad.values.astype(float)[:,None])[:,0],rcond=None)[0]; return b[P.shape[1]],b[P.shape[1]+1]
    for lab,E in (('24-25',A1),('2026',A2)):
        for form in ('cross+v','eng','plain+v'):
            b=two(E,form); jk=np.array([two(E,form,[j])[0] for j in range(24)]); se=np.sqrt(23/24*((jk-jk.mean())**2).sum()); ps=E.pitcher.unique(); bs=[]
            for r in range(8): s=pd.Series(np.bincount(rng.integers(0,len(ps),len(ps)),minlength=len(ps)),index=ps); i=np.repeat(np.arange(len(E)),E.pitcher.map(s).values); bs.append(two(E.iloc[i],form))
            print('  %s %-8s between %.3f (leave one cell out %.3f; pitchers redrawn %.3f) | inside %.3f (%.3f)'%(lab,form,b[0],se,np.std([x[0] for x in bs]),b[1],np.std([x[1] for x in bs])),flush=True)
        print('     leave one kind out, between:',' '.join('%s %.3f'%(KD[k],two(E,'cross+v',list(range(4*k,4*k+4)))[0]) for k in range(6)),'| one pair out:',' '.join('%s %.3f'%(PR[p],two(E,'cross+v',list(range(p,24,4)))[0]) for p in range(4)))
