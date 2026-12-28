# 7b2g4 part 3b: the fitted rules on our own seasons' balls (g8, as each truly was), told before a season: the shape, the tie to the bat, the scatter, fair of the low balls, hitters' spread.   python3 -W ignore told4.py NAME ..
from lawd import *; import io,contextlib
src=open(ME4+'/fit4.py').read(); src=src[src.index('def lawL'):src.index("if __name__")]; exec(src)
M=mlb(); m=swung((2024,2025)); m=m[(m.la<=9)&(m.ev>=85)&(m.land.abs()<=45)]; x=played('g8a',[104,105,106,107]); x=x[(x.c==2)|((x.c==1)&(x.la<9.5)&(x.ev>=30))]; x=x[(x.la<9.5)&~x.parkname.str.contains('Mile|Denver|Colorado')&x.bat.notna()].reset_index(drop=True); played_=x.land.values; F0=(x.c==2).values
x=x[F0].reset_index(drop=True); x['ad']=x.adt; x['aa']=x.aat; hd=(x.ev>=85).values; rg=np.random.default_rng(6); e1,e2=rg.normal(0,3.8,len(x)),rg.normal(0,3.6,len(x)); z=draws(len(x),31)
gm=x.groupby('batter').adt.transform('size')
def res(d,l,ad,aa): X=np.c_[np.ones(len(d)),ad,np.minimum(d.la-aa,0),np.maximum(d.la-aa,0),d.ins]; b=np.linalg.lstsq(X,l,rcond=None)[0]; r=l-X@b; return '%.2f, %.1f, %.1f'%(b[1],r.std(),np.subtract(*np.quantile(r,[.75,.25]))/1.349)
def spread(b,l): d=pd.DataFrame(dict(b=b,l=l)); g=d.groupby('b').l.agg(['mean','var','size']); g=g[g['size']>=60]; return np.sqrt(max(0,g['mean'].var()-(g['var']/g['size']).mean()))
print('tie to the bat (land a degree), scatter, its middle half | MLB',res(m,m.land,m.ad,m.aa),'| hitters\' spread',' %.2f'%spread(m.batter.astype(str)+m.R.astype(str)+m.yr.astype(str),m.land)); P={}
for n in ['played']+AR4[1:]:
    p=x.land.values if n=='played' else lawL(ST0 if n=='was' else json.load(open(ME4+'/out/steer-%s.json'%n)),inp(x),z); k=abs(p)<=45; o=[]
    for R in (True,False):
        i=k&hd&(x.R==R).values; o.append('%s hard %s soft %s'%('right' if R else 'left',T([off(p[i],sel(M[M.yr==y],'low','85 up',R).land) for y in (2024,2025,2026)],'%.0f'),T([off(p[k&~hd&(x.R==R).values],sel(M[M.yr==y],'low','soft',R).land) for y in (2024,2025,2026)],'%.0f')))
    i=k&hd; print('%-8s'%n,' | '.join(o),'| tie',res(x[i],p[i],x.ad[i]+e1[i],x.aa[i]+e2[i]),'(true bat',res(x[i],p[i],x.ad[i],x.aa[i])+')','| stay fair %.3f'%(abs(p)<=45).mean(),'| spread %.2f'%spread((x.batter.astype(str)+x.yr.astype(str))[i],p[i]))
    for R in (True,False): i=k&hd&(x.R==R).values; print('          %s'%('right' if R else 'left '),T(H(p[i])-H(sel(M[M.yr<2026],'low','85 up',R).land),'%+4.0f'),'10 50 90',T(np.quantile(p[i],[.1,.5,.9])-np.quantile(sel(M[M.yr<2026],'low','85 up',R).land,[.1,.5,.9]),'%+.1f'))
