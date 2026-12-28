# 7b2r5b: second to home under two out: three mends for b9, sized on 2024-25, tried on 2026. Paper only.   python3 -W ignore mend.py > out/mend.txt
from frames import *
from hits import D2
F_=dict(S=.75,U=.34,E=.23); fr=lambda d:(d.la<10)&((d.occ&1)==0)&(d.dirr<5); KB=[('in front',fr),('other grounder',lambda d:(d.la<10)&~fr(d)),('air',lambda d:d.la>=10)]
X={'24-25':M[M.y<2026],'2026':M[M.y==2026]}; D={(w,n,o):D2(d[(d.kind=='s2h')&(d.outs==o)&c(d)]) for w,d in X.items() for n,c in KB for o in (0,1)}
def run(w,sh,a):   # sh: seconds he starts later by kind of ball; a: asks more by outs
    L=0; r={}
    for n,_ in KB:
        for o in (0,1): x=D[(w,n,o)]; p=(-sh.get(n,0.),F_['S'],F_['U'],F_['E'],a[o]); L+=x.lls(*p).sum(); h,s,t=x.parts(*p); r[(n,o)]=(x.n,x.n-h.sum(),t.sum())
    t=lambda f:(lambda v:'%.0f %.1f'%(100*sum(z[1] for z in v)/sum(z[0] for z in v),100*sum(z[2] for z in v)/sum(z[1] for z in v)))([r[k] for k in r if f(k)])
    return L,' | '.join(t(f) for f in (lambda k:k[1]==0,lambda k:k[1]==1,lambda k:k[0]=='air',lambda k:k[0]!='air'))
def mlb(w): t=lambda f:(lambda v:'%.0f %.1f'%(100*sum(x.t.sum() for x in v)/sum(x.n for x in v),100*sum(x.o.sum() for x in v)/sum(x.t.sum() for x in v)))([D[k] for k in D if k[0]==w and f(k[1:])]); return ' | '.join(t(f) for f in (lambda k:k[1]==0,lambda k:k[1]==1,lambda k:k[0]=='air',lambda k:k[0]!='air'))
if __name__=='__main__':
    def best(f,x0): q=np.array(x0,float); q,_=nm(f,q,200,.15,.02); return q
    st=best(lambda q:-run('24-25',{'air':q[0],'in front':q[1],'other grounder':q[2]},(0,0))[0],(.3,.3,.05)); s2=best(lambda q:-run('24-25',{'air':q[0],'in front':q[1]},(0,0))[0],(.3,.3)); ao=best(lambda q:-run('24-25',{},q)[0],(.3,.2)); sp=best(lambda q:-run('24-25',{'air':q[0],'in front':q[1]},(q[2],q[2]))[0],(.2,.2,.1))
    FM=[("b9 as played",{},(0,0)),("the flies' plate, .25, on this play too (no new number)",{},(.25,.25)),("wait .4 to %.2f, front .65 to %.2f (two old numbers sized again)"%(.4+s2[0],.65-s2[1]),{'air':s2[0],'in front':s2[1]},(0,0)),("... and see .5 to %.2f"%(.5+st[2]),{'air':st[0],'in front':st[1],'other grounder':st[2]},(0,0)),("asks more by outs, %+.2f %+.2f (two new numbers)"%tuple(ao),{},tuple(ao)),("wait %+.2f front %+.2f and asks %+.2f (one new number)"%tuple(sp),{'air':sp[0],'in front':sp[1]},(sp[2],sp[2]))]
    for w in X:
        b=run(w,*FM[0][1:])[0]; print('%s: points better than b9; tries and outs of tries, none out | one out | air | ground\n  %-72s        %s'%(w,'MLB',mlb(w)))
        for n,sh,a in FM: L,r=run(w,sh,a); print('  %-72s %+6.1f %s'%(n,L-b,r))
