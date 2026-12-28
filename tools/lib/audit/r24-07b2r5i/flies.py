# 7b2r5i: what moved, 589's a7 to a8 (the working bat under it): the tag-up chances themselves.   python3 -W ignore flies.py > out/flies.txt
import sys,os; sys.path[:0]=[os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2r5d']; from base import *
S=[104,105,106,107]; F=mlb(); X={'a7':ours(S,'/root/w/r81','a7'),'a8':ours(S,'/root/w/r81','a8')}; X['MLB']=F
for n,d in X.items():
    print('%-4s chances %d%s | none out %.1f of 100 | left center right %s | feet from home %s | launch %s | exit speed %s | arm %.1f, legs %.2f | seconds over the price %s'%(n,len(d),'' if n=='MLB' else ' (by season '+' '.join(str((d.seed==s).sum()) for s in S)+')',100*(d.outs==0).mean(),' '.join('%.1f'%(100*(d.pos==p).mean()) for p in (7,8,9)),pct(d.far,'%.0f'),pct(d.la,'%.0f'),pct(d.ev,'%.0f'),d.arm.mean(),d.v.mean(),pct(d.s)))
    print('       depth, of 100: under 220 %.1f, 220 to 260 %.1f, 260 to 300 %.1f, 300 up %.1f | in doubt (within .6 s) %.1f'%(*[100*d.far.between(a,b,inclusive='left').mean() for a,b in ((0,220),(220,260),(260,300),(300,999))],100*d.s.between(-.6,.6).mean()))
# a7's own choice by seconds, put on a8's flies: the tries the flies alone would give
B=np.r_[-9,np.arange(-1,1.81,.1),9]; a,b=X['a7'],X['a8']; Q=dict(Q0)
r=a.groupby(np.digitize(a.s,B)).went.mean(); r_=lambda d:pd.Series(np.digitize(d.s,B)).map(r).fillna(pd.Series((d.s.values>0)*1.)).values; e=r_(b); e7=r_(a)
print('\ntries of 100: a7, a8, the change; what the flies alone would change (a7\'s own choice by seconds on a8\'s flies)')
for n,f in Q.items(): i,j=f(a).values,f(b).values; p,q=100*a.went[i].mean(),100*b.went[j].mean(); print('  %-9s %.1f %.1f | %+.1f (%.1f) | flies alone %+.1f'%(n,p,q,q-p,np.hypot(np.sqrt(p*(100-p)/i.sum()),np.sqrt(q*(100-q)/j.sum())),100*(e[j].mean()-e7[i].mean())))
