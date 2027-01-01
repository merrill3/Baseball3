# 7b2q11 parts 1 and 2: the force at home, MLB beside ours.   python3 -I -W ignore tables738.py > out/tables.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib738 import *
M=mlb(); J=ours('joined'); O=ours('off'); print('balls in play a game: MLB 51.3; joined %.1f; off %.1f'%(bip('joined'),bip('off')))
print('of 100 balls, bases loaded, 0 or 1 out. first throw or step: home second first third | nowhere (hit, fumble), all safe on a choice || out at home alone, home and another, two elsewhere, one elsewhere, none || OUT: of 100 first throws home, out at home (choices left out); in brackets with every all-safe choice called a throw home')
def row(n,x):
    N=len(x)
    if N<15: print('  %-34s %5d'%(n,N)); return
    p=lambda s:100*s.mean(); h=x[(x.to==4)]; u=(x.to==-1).sum(); o=h.hout.sum()
    print('  %-34s %5d | %5.1f %5.1f %5.1f %5.1f | %5.1f %4.1f || %5.1f %5.1f %5.1f %5.1f %5.1f || %5.1f (%.1f) of %d'%(n,N,p(x.to==4),p(x.to==2),p(x.to==1),p(x.to==3),p(x.to==0),p(x.to==-1),*[p(x.k==k) for k in ('H1','H2','D2','O1','N')],100*o/max(1,len(h)),100*o/max(1,len(h)+u),len(h)))
EV=((0,75),(75,85),(85,95),(95,105),(105,130))
for nm,d in (('MLB',M),('joined',J),('off',O)):
    L=d[d.occ==7]; print('\n== %s, %d plays'%(nm,len(L))); row('all',L)
    if nm=='off':
        for o in (0,1): row('%d out'%o,L[L.outs==o])
        continue
    for o in (0,1):
        a=L[L.outs==o]; row('%d out'%o,a)
        for y in sorted(L.y.unique()): row('   %d'%y,a[a.y==y])
        for g in ('pitcher','catcher','first','second','third','short'): row('   '+g,a[a.grp==g])
        for lo,hi in EV: row('   %d to %d mph'%(lo,hi),a[(a.ev>=lo)&(a.ev<hi)])
        s=a['diff']
        for t,c in (('ahead',s>0),('level',s==0),('behind',s<0)):
            for u,i in (('1-3',a.inning<4),('4-6',a.inning.between(4,6)),('7 on',a.inning>6)): row('   defense %s, %s'%(t,u),a[c&i])
    if 'at' in L: 
        z=L[L.pos.isin((4,6))&L['at'].isin(['in','half','back'])]; n=len(z); print('  short or second with a tracked start: %d; in %.1f (error %.1f), half %.1f, back %.1f; in by year %s'%(n,100*(z['at']=='in').mean(),100*(.25/n)**.5,100*(z['at']=='half').mean(),100*(z['at']=='back').mean(),[round(100*(z[z.y==y]['at']=='in').mean(),1) for y in (2024,2025,2026)]))
        for o in (0,1):
            for a in ('in','half','back'): row('%d out, short or second %s'%(o,a),z[(z.outs==o)&(z['at']==a)])
        for t,c in (('ahead 3+',z['diff']>2),('ahead 1, 2',z['diff'].between(1,2)),('level',z['diff']==0),('behind',z['diff']<0)): print('     in, defense %-10s %5.1f of %d'%(t,100*(z[c]['at']=='in').mean(),c.sum()))
    i=L[L.pos.between(1,6)]; i=i[i.v3.notna()&i.vb.notna()]; q=i.v3.quantile([1/3,2/3]).values; w=i.vb.quantile([1/3,2/3]).values
    print('  by the runner from third, slow mid fast (ft/s cut %.1f %.1f)'%tuple(q)); [row('   '+n,i[c]) for n,c in (('slow',i.v3<=q[0]),('middle',(i.v3>q[0])&(i.v3<=q[1])),('fast',i.v3>q[1]))]
    print('  by the batter (cut %.1f %.1f)'%tuple(w)); [row('   '+n,i[c]) for n,c in (('slow',i.vb<=w[0]),('middle',(i.vb>w[0])&(i.vb<=w[1])),('fast',i.vb>w[1]))]
    for o in (0,1): a=i[i.outs==o]; A=np.column_stack([np.ones(len(a)),a.v3-a.v3.mean()]); b=np.linalg.lstsq(A,a.hout*1.,rcond=None)[0]; r=a.hout-A@b; e=(r.var()*np.linalg.inv(A.T@A)[1,1])**.5; print('  out at home a ft/s of the runner, %d out: %+.1f of 100 (error %.1f)'%(o,100*b[1],100*e))
L=M[M.occ==7]; print('\nMLB errors, of %d: throw home wild or dropped %d, the throw on after an out at home astray %d, other throws %d, fumbles %d'%(len(L),(L.err=='h').sum(),((L.err=='c')&L.hout).sum(),((L.err=='o')|(L.err=='c')&~L.hout).sum(),(L.err=='f').sum()))
h=L[L.hout&(L.outs==0)]; h1=L[L.hout&(L.outs==1)]; print('home then another: none out %.1f, one out %.1f of 100 outs at home; ours %.1f, %.1f'%(100*(h.k=='H2').mean(),100*(h1.k=='H2').mean(),*[100*(J[(J.occ==7)&J.hout&(J.outs==o)].k=='H2').mean() for o in (0,1)]))
L=J[J.occ==7]; print('ours, throws home %d (carried %d): errors %d; margin at home (ball before runner, s) 10 50 90: %s'%((L.ch==4).sum(),((L.ch==4)&(L.car==1)).sum(),((L.ch==4)&(L.code==4)).sum(),np.round(np.percentile((L.rt-L.tB)[L.ch==4],[10,50,90]),2)))
