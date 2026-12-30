# 7b2f19 (685), part 1: too many low balls up the middle? Three readings that use no infielder's written place.   python3 -I -W ignore part1.py [ARM]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib19 import *
M=mlb(); O=ours(*sys.argv[1:2]); n0=len(M); lost=(M.man==0).mean(); M=M[M.man>0].reset_index(drop=True); KNOCKED=9.7
E=[75,85,95,105]; BN=['<75','75','85','95','105+','all','85 up']; O['p']=np.degrees(np.arcsin(np.clip(O.side/55,-1,1)))
g=(O.past>=0); k=min(1,KNOCKED/(1000*(g&(O.who>=6)&O.hit).mean())); f=lambda s,a:np.isin(s,a)*1.
for n,a in (('P',(1,)),('2B',(4,)),('SS',(6,)),('CF',(8,)),('C',(2,)),('left',(5,7)),('right',(3,9)),('mid',(1,4,6,8))): M[n]=f(M.man,a); O[n]=np.where(g,k*f(O.past+1,a)+(1-k)*f(O.who+1,a),f(O.who+1,a))
for d in (M,O): d['b']=np.digitize(d.ev,E)
sel=lambda d,i:d if i==5 else d[d.b>=2] if i==6 else d[d.b==i]
def se(d,c,ys):   # share of 100, its error, by year
    v=[100*d[c][d.y==y].mean() for y in ys]; m=100*d[c].mean(); return m,max(100*d[c].std()/len(d)**.5,np.std(v,ddof=1)/len(v)**.5),v
S=lambda z:'shows' if z[0]>=1.05 and z[0]-1>2*z[1] else 'no'
print('MLB %d low balls (%.2f of 100 with no man written, out), ours %d; by the glove counted %.2f'%(n0,100*lost,len(O),k))
print('\n1. FIRST TOUCHED, of 100 low balls of the band: MLB (years) | ours; implied = how many times too many within 10 degrees would do it alone')
def implied(mo,oo,mids='mid'):
    a,ea,_=se(mo,mids,YRS); b,eb,_=se(oo,mids,SEEDS); i=np.abs(oo.p)<10; p=i.mean(); mi,mu=100*oo[mids][i].mean(),100*oo[mids][~i].mean(); ps=(a-mu)/(mi-mu); r=p/ps; return r,r*np.hypot(ea,eb)/(mi-mu)/ps*1.0
for i in range(7):
    a,b=sel(M,i),sel(O,i); z=implied(a,b); print(' %-6s'%BN[i]+' | '.join('%s %.1f (%s) %.1f'%(c,se(a,c,YRS)[0],' '.join('%.1f'%x for x in se(a,c,YRS)[2]),100*b[c].mean()) for c in ('mid','left','right')),'| ratio %.3f implied x%.2f (%.2f) %s'%(b.mid.mean()/a.mid.mean(),*z,S(z)))
    print('        '+' '.join('%s %.1f/%.1f'%(c,100*a[c].mean(),100*b[c].mean()) for c in ('P','2B','SS','CF','C')))
print('\n2. NOBODY IN THE INFIELD TOUCHED IT, by direction (5 degrees, - left)')
U=M[M.man>=7].copy(); U['p']=np.degrees(np.arctan2(U.x,U.yy)); V=O[O.who>=6].copy(); V['w']=np.where(V.past>=0,1-k,1.); V['p']=np.degrees(np.arctan2(V.ox,V.oy)); U['w']=1.
print(' without a place: MLB %.2f of 100, ours %.2f'%(100*U.p.isna().mean(),100*(V.oy==0).mean())); B=np.arange(-45,46,5); nm,no=len(M),len(O)
hm,ho=np.histogram(U.p,B)[0]*1000/nm,np.histogram(V.p,B,weights=V.w)[0]*1000/no; hy=np.array([np.histogram(U.p[U.y==y],B)[0]*1000/(M.y==y).sum() for y in YRS])
print(' of 1,000 low balls: '+' '.join('%d:%.1f(%.1f-%.1f)/%.1f'%(B[j],hm[j],hy[:,j].min(),hy[:,j].max(),ho[j]) for j in range(18)))
for i in range(7):
    a,b=sel(U,i),sel(V,i); A,Bn=len(sel(M,i)),len(sel(O,i)); r=[]
    for den in (0,1):
        q=lambda d,ys,dd,full:[100*d.w[(np.abs(d.p)<10)&(d.y==y)].sum()/(d.w[d.y==y].sum() if not den else (full.y==y).sum()/10) for y in ys]
        x,y=q(a,YRS,0,sel(M,i)),q(b,SEEDS,0,sel(O,i)); X=100*a.w[np.abs(a.p)<10].sum(); Y=100*b.w[np.abs(b.p)<10].sum(); dx,dy=(a.w.sum(),b.w.sum()) if not den else (A/10,Bn/10); m,o=X/dx,Y/dy; em=max(m/(X/100)**.5,np.std(x,ddof=1)/3**.5); eo=max(o/(Y/100)**.5,np.std(y,ddof=1)/2); z=(o/m,o/m*np.hypot(em/m,eo/o)); r.append('%.1f (%s) %.1f x%.2f (%.2f) %s'%(m,' '.join('%.1f'%t for t in x),o,*z,S(z)))
    print(' %-6s untouched of 1,000 %.0f/%.0f | within 10 of 100 untouched %s | of 1,000 low balls %s'%(BN[i],1000*len(a)/A,1000*b.w.sum()/Bn,*r))
    c=sel(O,i); 
print('\n3. BY THE BATTER\'S SIDE AND THE PITCH\'S PLACE: how often (of 100), middle share, left, right: MLB/ours')
for d in (M,O): s=np.where(d.L==1,-1,1)*d.px; d['cell']=np.where(d.px.isna(),-1,d.L*3+np.digitize(s,[-.28,.28]))
CN=['R in','R mid','R away','L in','L mid','L away']; a,b=M[M.cell>=0],O[O.cell>=0]; mix=wit=0; T=[]
for c in range(6):
    x,y=a[a.cell==c],b[b.cell==c]; fa,fb=len(x)/len(a),len(y)/len(b); sa,sb=x.mid.mean(),y.mid.mean(); ww=100*(sb-sa)*(fa+fb)/2; mm=100*(fb-fa)*(sa+sb)/2; mix+=mm; wit+=ww; z=implied(x,y); ys=[100*x.mid[x.y==t].mean() for t in YRS]
    T.append(ww); print(' %-7s %.1f/%.1f | mid %.1f (%s) %.1f | left %.1f/%.1f right %.1f/%.1f | within part %+.2f, mix %+.2f | implied x%.2f (%.2f)'%(CN[c],100*fa,100*fb,100*sa,' '.join('%.1f'%t for t in ys),100*sb,100*x.left.mean(),100*y.left.mean(),100*x.right.mean(),100*y.right.mean(),ww,mm,*z))
i=np.abs(b.p)<10; p=i.mean(); mi,mu=100*b.mid[i].mean(),100*b.mid[~i].mean(); ps=p-wit/(mi-mu); e=np.hypot(se(a,'mid',YRS)[1],se(b,'mid',SEEDS)[1])/(mi-mu)/ps; z=(p/ps,p/ps*e); print(' gap %+.2f of 100 = within %+.2f + mix %+.2f; within as implied x%.2f (%.2f) %s'%(wit+mix,wit,mix,*z,S(z)))
