# 7b2r6 part 2: first to third, MLB beside our sixteen hbf seasons in the same bands of the same reader: no size.   python3 -W ignore shapes.py > out/shapes.txt
from airlib import *
Q=[('hbf',[591,592,593,594,595,596,597,598],'/root/w/r632'),('hbf',[603,604,605,606],'/root/w/r632'),('hbf',[619,620,621,622],'/root/w/r619')]
def mean(x): w=1-x.pc; z=x.assign(w_=w,wm=w*x.m).groupby('id'); a=z[['w_','wm']].sum(); f=z[['la','outs','tried','out','y','pos','v','ab']].first(); f['m']=a.wm/a.w_; return f.reset_index(drop=True)
def go(q): return mean(mlbs()) if q=='M' else mean(ourss(*q).assign(y=0))
if __name__=='__main__':
    with Pool(4) as p: R=p.map(go,['M']+Q,1)
    M=R[0]; O=pd.concat(R[1:],ignore_index=True); B=[(-9,-.4),(-.4,0),(0,.4),(.4,.8),(.8,9),(-9,9)]
    er=lambda p,n:100*np.sqrt(max(p*(1-p),1e-9)/max(1,n)); W=[('2024',M[M.y==2024]),('2025',M[M.y==2025]),('2026',M[M.y==2026]),('all',M),('ours',O)]
    for n,c in KIND2:
        print('== '+n+': seconds to spare as the reader has them: under -.4 | -.4 to 0 | 0 to .4 | .4 to .8 | .8 up | all')
        for l,f in (('share of plays',None),('tries of 100','t'),('outs of 100 tries','o')):
            for w,d in W:
                d=d[c(d)]; s=[]
                for a,b in B:
                    x=d[(d.m>=a)&(d.m<b)]; t=x.tried.sum()
                    s.append('%5.1f'%(100*len(x)/len(d)) if f is None else '%5.1f (%.1f)'%(100*x.tried.mean(),er(x.tried.mean(),len(x))) if f=='t' else '%5.1f (%.1f) %d'%(100*x.out.sum()/max(1,t),er(x.out.sum()/max(1,t),t),x.out.sum()))
                print('  %-18s %-5s '%(l,w)+' | '.join(s))
        m,o=M[c(M)],O[c(O)]; T=m.tried.sum(); s=[]
        for a,b in B: x,y=m[(m.m>=a)&(m.m<b)],o[(o.m>=a)&(o.m<b)]; s.append('%+.2f'%(100*(x.out.sum()/T-(x.tried.sum()/T)*(y.out.sum()/max(1,y.tried.sum())))))
        print('  MLB\'s extra outs of 100 tries, made in each band at ours\' rate there: '+' | '.join(s))
        yo=100*o.out.sum()/o.tried.sum(); print('  by season of MLB\'s less ours, outs of tries: '+', '.join('%s %+.2f (%.2f)'%(w,100*d[c(d)].out.sum()/d[c(d)].tried.sum()-yo,er(d[c(d)].out.sum()/d[c(d)].tried.sum(),d[c(d)].tried.sum())) for w,d in W[:4]))
    print('== THE ROW IN THE AIR UNDER TWO OUT, no reader: tries of 100, outs of 100 tries (error) [outs]: MLB | ours'); m,o=[d[(d.la>=10)&(d.outs<2)] for d in (M,O)]
    for n,f in [('none out',lambda d:d.outs==0),('one out',lambda d:d.outs==1),('left',lambda d:d.pos==7),('center',lambda d:d.pos==8),('right',lambda d:d.pos==9),('launch 10 to 15',lambda d:d.la<15),('15 to 20',lambda d:d.la.between(15,20,inclusive='left')),('20 to 30',lambda d:d.la.between(20,30,inclusive='left')),('30 up',lambda d:d.la>=30),('under 27 ft/s',lambda d:d.v<27),('27 to 28.3',lambda d:d.v.between(27,28.3,inclusive='left')),('28.3 up',lambda d:d.v>=28.3)]:
        s=[]
        for d in (m,o): x=d[f(d)]; q=x.out.sum()/x.tried.sum(); s.append('%5.1f (%.1f), %4.1f (%.1f) [%d]'%(100*x.tried.mean(),er(x.tried.mean(),len(x)),100*q,er(q,x.tried.sum()),x.out.sum()))
        print('  %-18s '%n+' | '.join(s))
    des=pd.read_pickle('/root/w9/m.pkl').drop_duplicates('ab').set_index('ab').des; k=m[m.out>0]; w=k.ab.map(des).fillna(''); th=w.str.extract(r'on the throw, (.*?)(?:\. [A-Z]|\.$|$)')[0].fillna('').str.count(' to '); print('  MLB\'s outs in the air, how: straight to the base %d, by a cutoff %d, words don\'t say %d'%((th==1).sum(),(th>1).sum(),(th==0).sum()))
    for s_ in w.sample(14,random_state=1): print('     ',s_[:230])
