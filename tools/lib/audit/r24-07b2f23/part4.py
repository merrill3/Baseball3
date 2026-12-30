# 7b2f23 (692), part 4: sizes, of 1,000 low balls: ours less MLB.   python3 -I -W ignore part4.py
import sys; sys.path.insert(0,'.'); from lib23 import *
m=mlb23(); m=m[m.la<10].copy(); o=us(); k=1000; chop=lambda d:d.la<=(-15 if 'events' in d or 'e' in d else -15.5); st=lambda a,b:(lambda d:d.la.between(a-.5,b+.5)); s=lambda d:d.hit|d.err
def size(n,w,mix=True):
    A,B=m[w(m)],o[w(o)]; f=lambda q:(lambda D,T:k*q(D).sum()/T); r=[]
    for q in (lambda d:w(d),lambda d:w(d)&d.hit,lambda d:w(d)&d.err): a=yr(lambda d:k*q(d).sum()/len(d),m); b=yr(lambda d:k*q(d).sum()/len(d),o); r.append('%.1f (%s) %.1f %+.1f (%.1f)'%(a[0],' '.join('%.1f'%v for v in a[2]),b[0],b[0]-a[0],np.hypot(a[1],b[1])))
    da=k*(len(B)/len(o)-len(A)/len(m)); print('%-30s balls %s | hits %s | errors %s | hits+errors of 100: %.1f, %.1f%s'%((n,)+tuple(r)+(100*s(A).mean(),100*s(B).mean(),' | from how many (at their rate less MLB\'s all): %+.1f, from the rate: %+.1f'%(da*(s(A).mean()-s(m).mean()),k*len(B)/len(o)*(s(B).mean()-s(A).mean())) if mix else '')))
size('all low balls',lambda d:d.ev>0,False)
for p,n in N6: size(n+' had',lambda d:d.man==p)
size('outfield had',lambda d:d.man>=7)
size('under 50 mph',lambda d:d.ev<50); size('  under 40',lambda d:d.ev<40); size('steepest (-66), under 40',lambda d:(d.ev<40)&(d.la<=-65.5)); size('middle-steep, 35 to 65',lambda d:d.ev.between(35,64.99)&st(-65,-51)(d))
size('catcher had, under 50',lambda d:(d.man==2)&(d.ev<50)); size('pitcher had, hard chop',lambda d:(d.man==1)&chop(d)&(d.ev>=85)); size('pitcher had, soft chop',lambda d:(d.man==1)&chop(d)&(d.ev<85))
def who(n,w):   # our hits and errors with each man's share set to MLB's, less ours, five speed cells
    t=0; N=0
    for a in range(35,65,5):
        A=m[w(m)&m.ev.between(a,a+4.99)]; B=o[w(o)&o.ev.between(a,a+4.99)]; g=lambda d:np.where(d.man>6,7,np.where(d.man<1,7,d.man)); x=pd.Series(g(A)).value_counts(normalize=True); y=s(B).groupby(g(B)).agg(['mean','size']); r=s(B).mean(); z=s(A).groupby(g(A)).mean()
        sh=y['size']/len(B); t+=len(B)/len(o)*k*sum((sh.get(i,0)-x.get(i,0))*(y['mean'].get(i,z.get(i,r)) if y['size'].get(i,0)>=20 else z.get(i,r)) for i in range(1,8)); N+=len(B)
    print('%s: who has it moves hits and errors by %+.2f of 1,000 (ours less ours on MLB\'s men), on %.1f balls of 1,000'%(n,t,k*N/len(o)))
who('middle-steep',st(-65,-51)); who('steepest',lambda d:d.la<=-65.5); who('-50 to -36',st(-50,-36))
