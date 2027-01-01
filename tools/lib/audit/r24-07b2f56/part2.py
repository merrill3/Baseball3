# 7b2f56, part 2: short's (and second's, third's) soft ball in t16f, nobody on: where the extra hits sit.   python3 -I -W ignore part2.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib56 import *; sys.path.insert(0,AUD+'/r24-07b2f54'); from lib54 import *; sys.path.insert(0,AUD+'/r24-07b2f50'); from lib50 import O48,M48
p=Out('part2.txt'); R=json.load(open('/home/user/Baseball3/tools/lib/audit/r24-07b2f54/out/rule.json')); a=M(); x=M48(); KY='y ev la bases outs L hit err x z'.split(); u=lambda d:pd.util.hash_pandas_object(d[KY].astype(float).round(3),index=False).values; ku,kx=u(a),u(x); assert (np.sort(ku)==np.sort(kx)).all(); g=pd.Series(x.bs.values,index=kx); g=g[~g.index.duplicated(keep=False)]; a['bs']=g.reindex(ku).values   # same balls in another order: joined by ten shared numbers
b=O('t16f'); y=O48('t16f'); i=(b.la<9.5).values; assert i.sum()==len(y) and (b.ev.values[i]==y.ev.values).all(); b['bs']=np.nan; b.loc[b.index[i],'bs']=y.bs.values   # 717's frame ends at 9.5 degrees, 723's at 10
m,o=prep(a,1),prep(b,0); D={}
for n,d in (('m',m),('o',o)):
    c=('tx','ty') if n=='m' else ('qx','qz'); d=d[d.trk&d.man.isin([4,5,6])&(d.ev<75)&(d.st==0)&(d.w>0)].copy(); d['mk']=rule(d.sx,d.sy,d[c[0]],d[c[1]],R); d['dep']=np.hypot(d[c[0]],d[c[1]]); d['ran']=np.hypot(d[c[0]]-d.sx,d[c[1]]-d.sy); d['hit']=d.hit.astype(float); D[n]=d
p('rule',R,'| MLB no sprint known: %.1f of 100'%(100*D['m'].bs.isna().mean()))
def cells(d,q,ref):
    f=lambda c:wq(ref[c].values,ref.w.values,(10,25,50,75,90)); E=f('dep'); G=f('ran'); bn=['under 10th','10-25','25-50','50-75','75-90','over 90th']
    z=[('launch',n,(d.la>=u)&(d.la<v)) for n,u,v in (('under -20',-99,-20),('-20 to -5',-20,-5),('-5 up',-5,10))]+[('place',WAY[i],d.mk==i) for i in range(3)]
    for c,e in (('dep',E),('ran',G)): g=np.digitize(d[c],e); z+=[({'dep':'depth','ran':'feet run'}[c],bn[i]+' (%s)'%('<%.0f'%e[0] if i==0 else '%.0f+'%e[i-1]),pd.Series(g==i,index=d.index)) for i in range(6)]
    z+=[('sprint',n,(d.bs>=u)&(d.bs<v)) for n,u,v in (('under 26',0,26),('26-27',26,27),('27-28',27,28),('28 up',28,99))]+[('side',n,d.L==l) for n,l in (('left',1),('right',0))]
    z+=[('front x launch',n,(d.mk==0)&(d.la>=u)&(d.la<v)) for n,u,v in (('under -20',-99,-20),('-20 to -5',-20,-5),('-5 up',-5,10))]+[('side x launch',n,(d.mk==1)&(d.la>=u)&(d.la<v)) for n,u,v in (('under -20',-99,-20),('-20 to -5',-20,-5),('-5 up',-5,10))]
    z+=[('launch x speed (after)','%s, %s'%(n,t),(d.la>=u)&(d.la<v)&(d.ev>=a)&(d.ev<b)) for n,u,v in (('under -20',-99,-20),('-20 up',-20,10)) for t,a,b in (('under 65',0,65),('65-75',65,75))]   # chosen after the single cells were seen
    z+=[('launch x sprint (after)','%s, %s'%(n,t),(d.la>=u)&(d.la<v)&(d.bs>=a)&(d.bs<b)) for n,u,v in (('under -20',-99,-20),('-20 up',-20,10)) for t,a,b in (('under 28',0,28),('28 up',28,99))]
    return z+[('speed',n,(d.ev>=u)&(d.ev<v)) for n,u,v in (('under 50',0,50),('50-65',50,65),('65-75',65,75))]
p('cell | of 100 had MLB, ours | hits of 100 had there: MLB (e), ours (e), errors off | excess hits of 100 had (share of the whole); the rate part alone')
for q,n in ((6,'short'),(4,'second'),(5,'third')):
    A,B=(d[d.man==q] for d in (D['m'],D['o'])); wa,wb=A.w.values,B.w.values; T=lambda d,w,k:share(d,w,d.hit.values>0,k); al=lambda d:np.ones(len(d),bool); ra,rb=T(A,wa,al(A)),T(B,wb,al(B)); ex=rb[0]-ra[0]; L=[]
    p('== %s: n %d, %d; hits of 100 had MLB %.1f (%.1f; %s), ours %.1f (%.1f; %s), %+.1f; excess %.1f'%(n,len(A),len(B),ra[0],ra[1],' '.join('%.0f'%v for v in ra[2]),rb[0],rb[1],' '.join('%.0f'%v for v in rb[2]),ex/np.hypot(ra[1],rb[1]),ex))
    for (g,t,k),(_,_,l) in zip(cells(A,q,A),cells(B,q,A)):
        k,l=k.values,l.values; sa,sb=wa[k].sum()/wa.sum(),wb[l].sum()/wb.sum()
        if min(k.sum(),l.sum())<15: s='  %-14s %-18s too few (%d, %d): of 100 had %.1f, %.1f'%(g,t,k.sum(),l.sum(),100*sa,100*sb)
        else: u,v=T(A,wa,k),T(B,wb,l); e=sb*v[0]-sa*u[0]; s='  %-14s %-18s %.0f, %.0f | %.1f (%.1f), %.1f (%.1f) %+.1f | %+.1f (%.0f); %+.1f'%(g,t,100*sa,100*sb,u[0],u[1],v[0],v[1],(v[0]-u[0])/np.hypot(u[1],v[1]),e,100*e/ex,sb*(v[0]-u[0]))
        if q==6: p(s)
        else: print(s,file=p.f); L.append((e if 'e' in dir() else 0,s)) if 'too few' not in s and g in ('launch','place','depth','feet run') else 0
    if q!=6: L.sort(key=lambda z:-z[0]); [p(s) for _,s in L[:2]]
