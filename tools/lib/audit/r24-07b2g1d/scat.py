# 7b2g1d parts 2, 3, 4: the arc; the scatter of the bat's direction beside the place; missed against touched.   python3 -W ignore scat.py [2026]
import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): src=open('rise.py').read().split("T0,M0=")[0]; exec(src)
kd=lambda d:np.column_stack([(d.k*4+d.pr==j)*1. for j in range(1,24)]); D['f']=(D.front-30); D['miss']=(D.c==0)*1.
def left(d,cols,y='ad',least=60,arc=False,kinds=False):
    d=d[d.groupby('id').v.transform('size')>=least].copy(); g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda X:X-np.column_stack([np.bincount(g,X[:,j])/n for j in range(X.shape[1])])[g]
    X=np.column_stack([base(d)]+[S(d[c].values.astype(float),10) for c in cols]+([kd(d)] if kinds else [])); Xd=dm(X); Y1=dm(d[y].values.astype(float)[:,None])[:,0]; b=np.linalg.lstsq(Xd,Y1,rcond=None)[0]; d['e']=Y1-Xd@b; return d
print('##',Y); h=D[(D.r==3)&(D.launch_speed>=90)&D.p.notna()&(D.p.abs()<60)&D.launch_angle.notna()]
print('-- the arc: does the ball turn with the swing length once the direction read is held? degrees of spray')
for c in (['ad','launch_angle'],['swing_length','launch_angle'],['ad','swing_length','launch_angle'],['ad','swing_length','rise','launch_angle']): b,s,n=fitw(h,c,'p',extra=kd); print('  ',' | '.join('%s %+.3f (%.3f)'%(x,u,v) for x,u,v in zip(c,b,s)))
x=left(D[D.c>0],[]); xl=left(D[D.c>0],[],y='swing_length'); print('   swing length at one place, side and height, inside a hitter, ft, by kind and pair less the middle:',' | '.join('%s %s'%(KD[k][:6],' '.join('%+.2f'%xl.e[(xl.k==k)&(xl.pr==p)].mean() for p in range(4))) for k in range(6)))
print('   length against direction, both less place, side, height and hitter: r %.2f; share of the length the place, side and height tell inside a hitter %.2f'%(np.corrcoef(x.e,xl.e)[0,1],1-xl.e.var()/(xl.swing_length-xl.groupby('id').swing_length.transform('mean')).var()))
print('   same hitter, same place (2 in) and same length (.2 ft): kind less his four-seamers, direction:'); z=D[D.c>0].copy(); z['b1']=(z.front//2).astype(int); z['b2']=(z.swing_length//.2).astype(int); m=z[z.k==0].groupby(['id','b1','b2']).agg(a=('ad','mean'),i=('ins','mean'),q=('z','mean'),n=('ad','size')); m1=z[z.k==0].groupby(['id','b1']).agg(a=('ad','mean'),i=('ins','mean'),q=('z','mean'))
bI,_,_=fitw(D[D.c>0],['ins','z'],extra=lambda d:np.zeros((len(d),1)))
bI=np.polyfit(x.ins,x.ad,1)[0]*0+2.99; bU=-.49
for k in range(1,6):
    u=z[z.k==k]; o=[]
    for lab,mm,on in (('place',m1,['id','b1']),('place and length',m,['id','b1','b2'])): j=u.merge(mm,left_on=on,right_index=True); e=j.ad-j.a-bI*(j.ins-j.i)-bU*(j.z-j.q); o.append('%s %s (n %d)'%(lab,' '.join('%s %+.2f'%(PR[p],e[j.pr==p].median()) for p in range(4)),len(j)))
    print('     %-8s %s'%(KD[k],' || '.join(o)))
print('-- the scatter beside the place (rise held too): 10 25 50 75 90 of the leftover by kind and pair; sd; camera and real by the turn of the ball')
t=left(D[D.c>0],['rise'])
for k in range(6): print('  %-10s %s'%(KD[k],'  | '.join('%s %s sd %.2f'%(PR[p],T(q5(t.e[(t.k==k)&(t.pr==p)].values),'%+5.1f'),t.e[(t.k==k)&(t.pr==p)].std()) for p in range(4))))
t['a']=t.e.abs(); sg=lambda e:(np.quantile(e,.9)-np.quantile(e,.1))/2.563
print('   scatter (10th to 90th over 2.56) by place:'); FB=[6,12,18,24,30,36,42,48,60]
for k in (0,1,3,4,5): print('     %-10s %s'%(KD[k],T([sg(t.e[(t.k==k)&t.front.between(u,v)]) if ((t.k==k)&t.front.between(u,v)).sum()>300 else np.nan for u,v in zip(FB,FB[1:])],'%5.2f')))
for nm,c,B in (('bat speed','bat_speed',[60,64,67,70,73,76,90]),('gap','gap',[-5,1.5,5,8,11,14,30]),('speed','v',[60,78,82,86,90,94,103]),('height','z',[0,1.5,2,2.5,3,3.5,5]),('inside','ins',[-2,-.8,-.4,0,.4,.8,2]),('strikes','strikes',[-.5,.5,1.5,2.5])): print('     by %-10s'%nm,' '.join('%g: %.2f'%(u,sg(t.e[t[c].between(u,v)])) for u,v in zip(B,B[1:])))
A=t.assign(ae=np.minimum(t.a,20)); cols=['bat_speed','gap','rise','z','ins','strikes','f']; b,s,n=fitw(A.assign(low=A.z.clip(upper=2.5),out=A.ins.clip(upper=0),f2=(A.f/10)**2),['bat_speed','gap','rise','low','out','strikes','f','f2'],'ae',extra=kd); print('   what the size of the scatter goes with inside the cells (degrees of mean size, per unit):',' | '.join('%s %+.3f (%.3f)'%(x,u,v) for x,u,v in zip(['bat speed','gap','rise','height under 2.5','outside','strikes','place','place squared /100'],b,s)))
print('-- missed against touched: direction at one place, side, height, rise, inside a hitter: missed less touched (error), by kind and by place')
a=left(D,['rise'])
for k in range(6):
    o=[]
    for u,v in zip([12,24,30,36,42,48],[24,30,36,42,48,60]): w=(a.k==k)&a.front.between(u,v); A1,B1=a.e[w&(a.c==0)],a.e[w&(a.c>0)]; o.append('%d: %+.1f (%.1f)'%(u,A1.mean()-B1.mean(),np.hypot(A1.std()/len(A1)**.5,B1.std()/len(B1)**.5)) if min(len(A1),len(B1))>150 else '%d:      .     '%u)
    print('  %-10s %s'%(KD[k],' '.join(o)))
print('   misses of 100 by the leftover direction, fifths, slow kinds:',{KD[k]:[round(100*float(v),1) for v in a[a.k==k].groupby(pd.qcut(a[a.k==k].e,5,labels=False)).miss.mean()] for k in range(6)})
