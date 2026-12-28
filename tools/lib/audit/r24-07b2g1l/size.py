# 7b2g1l step 1: three sizes on MLB alone (2024-25; 2026 beside; errors by pitchers and hitters together).   python3 -W ignore size.py
import os; HERE=os.path.dirname(os.path.abspath(__file__)); os.chdir(HERE+'/../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); from door import *
WT=np.array([[-2.6,1.31,3.6],[-3.03,.66,2.84],[-4.88,-1.08,1.97],[-4.88,-4.34,-.64]]); PR=['RvR','RvL','LvL','LvR']; CL=[('fastballs',(0,1)),('cutters',(2,)),('breaking',(3,4)),('  sliders',(3,)),('  curves',(4,)),('offspeed',(5,))]; q8=setup(json.load(open('out/door-m8.json')))
def dm(X,gs):
    for _ in range(3):
        for g in gs: n=np.bincount(g); X=X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
    return X
def reg(y,X,gs,P,H):   # hitter and cell held; coefficients and errors by people
    A=dm(np.column_stack(X+[y]).astype(float),gs); Y=A[:,-1]; A=A[:,:-1]; J=np.linalg.pinv(A.T@A); b=J@(A.T@Y); e=Y-A@b; V=0
    for g in (P,H): U=np.zeros((g.max()+1,A.shape[1])); np.add.at(U,g,A*e[:,None]); V=V+J@(U.T@U)@J
    return b,V
out={}
for Y in ((2024,2025),(2026,)):
    d=swings(None,Y); d=d[(d.bat_speed>=50)&d.front.notna()&d.ad.notna()].reset_index(drop=True); d['w']=WT[d.balls.clip(0,3).astype(int),d.strikes.clip(0,2).astype(int)]; d['pr']=(~d.R.astype(bool))*2+(~d.same.astype(bool))*1; d['cell']=d.k*4+d.pr; write(d); E=[told(d,run({**q8,'seed':s},'sz')) for s in (1,2)]
    print('##',Y,'1a. inches the ball is met deeper for each ms of the count table, touched balls; m8\'s number is 1.6156')
    for n,ks in CL:
        for p in [None]+list(range(4)):
            r=[]
            for x in [d]+E:
                for lim in (50,60):
                    if lim==60 and x is not d: continue
                    m=(d.k.isin(ks)&(x.c>0)&x.front.notna()&(d.bat_speed>=lim)).values&((d.pr==p).values if p is not None else True); D=d[m]; b,V=reg(x.front.values[m],[D.w.values,D.ins.values,D.z.values,D.gap.values],[D.cell.values.astype(int),pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); r.append((b[0],V[0,0]**.5))
            o=np.mean([r[2][0],r[3][0]]); num=1.6156*r[0][0]/o; err=1.6156*r[0][1]/abs(o); D=d[d.k.isin(ks)&(d.c>0)&((d.pr==p) if p is not None else True)]; md=[D[D.strikes==s].front.median() for s in range(3)]
            print('  %-10s %-4s MLB %+.3f (%.3f), 60 mph up %+.3f | m8 %+.3f | so the number is %.2f (%.2f) | MLB middle place 0 1 2 strikes %s, m8 %s'%(n,'all' if p is None else PR[p],*r[0],r[1][0],o,num,err,T(md),T([np.mean([e.front[D.index][(e.c[D.index]>0)&(D.strikes==s)].median() for e in E]) for s in range(3)])))
            if p is None and Y[0]==2024: out.setdefault('count',{})[n.strip()]=[round(float(num),4),round(float(err),4)]
    for n,ks in CL: 
        D=d[d.k.isin(ks)]; print('  mean of the table over %s: all swings %+.3f'%(n.strip(),D.w.mean()))
        if Y[0]==2024: out.setdefault('mean',{})[n.strip()]=round(float(D.w.mean()),4)
    # does the table's own shape hold for each class?
    for n,ks in CL[:3]+CL[5:]: D=d[d.k.isin(ks)&(d.c>0)]; X=[(D.strikes==1)*1.,(D.strikes==2)*1.,(D.balls-D.balls.mean())*1.,D.ins.values,D.z.values,D.gap.values]; b,V=reg(D.front.values,X,[D.cell.values.astype(int),pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); print('  %-9s MLB inches: one strike %+.2f (%.2f), two %+.2f (%.2f), a ball %+.2f (%.2f)'%(n,b[0],V[0,0]**.5,b[1],V[1,1]**.5,b[2],V[2,2]**.5))
    # 1b, 1c
    q=json.load(open('../r24-07b2g1i/out/meas-m8.json')); ts=np.array(q['turnside']); tu=np.array(q['turnup']); kc=np.where(d.k<2,0,np.where(d.k==2,1,2)); print('## 1b. the speed power: direction against place with m8\'s turns by side and height held')
    def power(m,lab,lo=0,hi=60,cut=28.8):
        D=d[m&(d.c>0)&d.ad.between(-60,60)&d.ins.between(-1.5,1.5)&d.front.between(lo,hi)]; k_=kc[D.index]; g=(1+ts[k_]*D.ins+tu[k_]*(D.z-2.4))*(D.front-cut); b,V=reg(D.ad.values,[g,g*np.log(D.v/88),D.ins.values,D.z.values-2.4],[D.cell.values.astype(int),pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); p=b[1]/b[0]; J=np.array([-b[1]/b[0]**2,1/b[0]]); se=(J@V[:2,:2]@J)**.5; print('  %-44s n %6d: %.3f at 88 mph, power %+.2f (%.2f)'%(lab,len(D),b[0],p,se)); return p,se
    A=d.k>=0; r=power(A,'all, 50 mph up'); 
    if Y[0]==2024: out['power']=[round(float(x),4) for x in r]
    power(d.bat_speed>=60,'60 mph up'); power(d.bat_speed>=60,'60 mph up, met 22 to 40 in',22,40)
    for n,ks in CL: power(d.k.isin(ks),'inside '+n.strip())
    for p in range(4): power(d.pr==p,PR[p])
    m2=[e for e in E]; 
    for x in m2[:1]: # the reading's own bias: m8's swings read alike (built with .55)
        D=x[(x.c>0)&x.ad.between(-60,60)&x.front.between(0,60)&d.ins.between(-1.5,1.5).values]; ix=D.index; k_=kc[ix]; dd=d.loc[ix]; g=(1+ts[k_]*dd.ins+tu[k_]*(dd.z-2.4))*(D.front-28.8); b,V=reg(D.ad.values,[g,g*np.log(dd.v/88),dd.ins.values,dd.z.values-2.4],[dd.cell.values.astype(int),pd.factorize(dd.batter)[0]],pd.factorize(dd.pitcher)[0],pd.factorize(dd.batter)[0]); print('  m8\'s own swings read the same way (built with 1.513 and .55): %.3f, power %+.2f'%(b[0],b[1]/b[0]))
    print('## 1c. the turn\'s extra a foot inside and a foot higher (share of an inch\'s turn; m8 slow .086, .103)')
    pw=r[0]
    for n,ks in [('slow, all',(3,4,5))]+CL[2:]:
        for p in [None]+(list(range(4)) if n.strip() in('sliders','curves') else []):
            D=d[d.k.isin(ks)&(d.c>0)&d.ad.between(-60,60)&d.ins.between(-1.2,1.2)&d.front.between(0,60)&((d.pr==p) if p is not None else True)]; f=(D.front-28.8)*(D.v/88)**pw; b,V=reg(D.ad.values,[f,f*D.ins,f*(D.z-2.4),D.ins.values,D.z.values-2.4,D.ins.values**2,f*f/10],[D.cell.values.astype(int),pd.factorize(D.batter)[0]],pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]); print('  %-10s %-4s n %6d an inch %.3f; inside %+.3f (%.3f), higher %+.3f (%.3f) | foot %+.2f up %+.2f'%(n.strip(),'' if p is None else PR[p],len(D),b[0],b[1]/b[0],V[1,1]**.5/b[0],b[2]/b[0],V[2,2]**.5/b[0],b[3],b[4]))
    D=d[(d.k==4)&(d.c>0)&d.pr.isin([0,3])&d.ad.between(-60,60)&d.front.between(0,60)]; f=(D.front-28.8)*(D.v/88)**pw; X=np.column_stack([f,f*D.ins,f*(D.z-2.4),D.ins,D.z-2.4,D.ins**2,D.v-80,D.pr==0,np.ones(len(D))]).astype(float); J=np.linalg.pinv(X.T@X); b=J@(X.T@D.ad.values); e_=D.ad.values-X@b; V=0
    for g in (pd.factorize(D.pitcher)[0],pd.factorize(D.batter)[0]): U=np.zeros((g.max()+1,X.shape[1])); np.add.at(U,g,X*e_[:,None]); V=V+J@(U.T@U)@J
    print('  curves, right v right less left v right at the same place, side, height and speed: MLB %+.2f degrees (%.2f)'%(b[7],V[7,7]**.5)); x=E[0].loc[D.index]
    o=[]
    for x in E: m=((x.c>0)&(d.k==4)&d.pr.isin([0,3])).values; D=d[m]; f=(x.front[m]-28.8)*(D.v/88)**.55; X=np.column_stack([f,f*D.ins,f*(D.z-2.4),D.ins,D.z-2.4,D.ins**2,D.v-80,D.pr==0,np.ones(len(D))]).astype(float); o.append(np.linalg.lstsq(X,x.ad.values[m],rcond=None)[0][7])
    print('    the same, m8: %+.2f'%np.mean(o))
json.dump(out,open(HERE+'/out/size.json','w'),indent=1)
