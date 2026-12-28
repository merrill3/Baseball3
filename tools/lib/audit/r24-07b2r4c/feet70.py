# 7b2r4c (570g): (5) the runner's feet between the bases' edges (18 in bases: 87 ft 1 in third to home, 87 ft 9 in second to third) in place of 90; (4) third without a man ahead; (6) the lead off second.   python3 -W ignore feet70.py
from seen70 import *; import seen70
def secs(k,cut): # what the shorter way is worth on a play, at his own speed: the start's shape is done long before
    x=QF[(QF.kind==k)&((QF.la<=50) if k[0]=='f' else (QF.outs==2)&(QF.full==0))]; x=x.drop_duplicates('id'); return cut/x.v.values
def j2(a):
    n,ys,fly,hit,cut=a; D=[]
    for k in KS:
        x=QF[(QF.kind==k)&QF.y.isin(ys)&((QF.la<=50) if k[0]=='f' else (QF.two==1)&(QF.full==0))].sort_values('id')
        if cut and k=='f2t': x=x[(x.occ.astype(int)&4)==0]
        if cut==2 and k=='f3h': x=x[(x.occ.astype(int)&2)==0]
        x=x.assign(m=spare(x,PJ)+((fly if k[0]=='f' else hit)[0 if TO[k]==4 else 1])/x.v.values); r=np.clip((x.ang.values-30)/90,0,1)
        for o in ((0,1) if k[0]=='f' else (2,)): g=(x.outs==o).values; D.append((k,o,Data(x[g]),x.m.values[g],r[g]))
    z,l=fit2(D); return n,z,l,0
def lead(a):
    ys,df,ds=a; D=[]
    for k in KS:
        x=QF[(QF.kind==k)&QF.y.isin(ys)&((QF.la<=50) if k[0]=='f' else (QF.two==1)&(QF.full==0))].sort_values('id'); P=dict(PJ,lead=(0.,16.+df,19.5+ds)); x=x.assign(m=spare(x,P)); r=np.clip((x.ang.values-30)/90,0,1)
        for o in ((0,1) if k[0]=='f' else (2,)): g=(x.outs==o).values; D.append((k,o,Data(x[g]),x.m.values[g],r[g]))
    o=[]
    for i in ((4,'home'),(5,'third')): # hits alone: each base's seconds free, everything else held at 570's
        k,out,d,m0,r=D[i[0]]; z=Z0; best=[]
        S=np.exp(z[5]); E=np.exp(z[7] if i[1]=='home' else z[6]); V=np.arange(0.,1.31,.05); L=[]
        for v in V:
            d.k=np.clip(((np.clip(m0+v+.34*r,-5.9,5.9)+6)/.01).astype(int),0,1200); L.append(max(d.ll(curves(0,S,E,c,0,.011)) for c in np.arange(-1.2,1.6,.1)))
        w=slice(max(0,int(np.argmax(L))-4),int(np.argmax(L))+5); o.append(curve(V[w],np.array(L)[w]))
    return a,o
if __name__=='__main__':
    for k,c in (('f3h',2.92),('f2t',2.25)): print(NAME[k],'%.2f ft less:'%c,pc(secs(k,c),None,(10,50,90),'%.3f'),'s')
    J=[(y+' '+n,ys,f,h,c) for y,ys in Y for n,f,h,c in (('as 570',(0,0),(0,0),0),('edges on flies',(2.92,2.25),(0,0),0),('edges on flies, the last edge on hits',(2.92,2.25),(1.42,1.5),0),('f2t with nobody on third',(0,0),(0,0),1),('the same, and third to home with nobody on second',(0,0),(0,0),2))]
    R=pool(j2,J)
    for r in R: print('%-60s'%r[0],sy(r[1],r[2]))
    print('\nhits, two out, each base alone: seconds more over the clock (leads at contact 16 first, 19.5 second)')
    for a,o in pool(lead,[(ys,df,ds) for y,ys in Y for df,ds in ((0,0),(0,.5),(0,1.5),(0,2.5),(1,0))]): print('  %s first %.1f, second %.1f (%.1f longer): home %+.2f (%.2f), third %+.2f (%.2f), gap %+.2f'%(a[0],16+a[1],19.5+a[2],3.5+a[2]-a[1],*o[0],*o[1],o[0][0]-o[1][0]))
