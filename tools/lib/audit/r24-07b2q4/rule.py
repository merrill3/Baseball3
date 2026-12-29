# 7b2q4 part 5: the numbers the rule would need, measured on MLB 2024 to 2026.   python3 -I -W ignore rule.py > out/rule.txt
import sys; sys.path.insert(0,__import__('os').path.dirname(__import__('os').path.abspath(__file__)))
from lib639 import *
s=pd.read_pickle('/root/w/s639.pkl'); T=s[(s.occ>=4)&(s.occ<7)&(s.outs<2)].copy(); M=mlb(); M=M[M.outs<2]; f=lambda x,k:pct(x,'r%d'%k,'up')+pct(x,'r%d'%k,'out'); SC=lambda d:np.where(d>2,0,np.where(d>0,1,np.where(d==0,2,np.where(d>-3,3,4))))
T['a']=np.degrees(np.arctan2(T.sx+7,T.sy-6.5)); print('WHERE THEY STAND, feet and degrees (mean), plays'); N={3:'first',4:'second',5:'third',6:'short'}
for p in (6,4):
    for w in ('in','half','back'):
        for h in 'RL': x=T[(T.pos==p)&(T['at']==w)&(T.stand==h)]; print('  %-6s %-4s %s %4d %6.1f %6.1f'%(N[p],w,h,len(x),x.d.mean(),x.a.mean()))
for p in (3,5):
    for n,g in (('third or second and third',T.occ!=5),('first and third',T.occ==5)):
        for h in 'RL':
            for lo,hi in ((0,97),(97,200)): x=T[(T.pos==p)&g&(T.stand==h)&T.d.between(lo,hi,inclusive='left')]; print('  %-6s %-26s %s %3d to %3d ft %4d %6.1f %6.1f'%(N[p],n,h,lo,hi,len(x),x.d.mean(),x.a.mean()))
q=T[T.pos.isin((4,6))].copy(); q['s']=SC(q['diff']); q['i']=np.where(q.inning<4,0,np.where(q.inning<7,1,2)); print('\nIN; HALF of 100 (plays): third, or second and third; rows ahead 3+, 1-2, level, behind 1-2, 3+; columns innings 1-3, 4-6, 7 on')
P={}
for g,n in ((q.occ!=5,'B'),(q.occ==5,'A')):
    for u in (0,1): print('  ',{'B':'no man on first','A':'first and third'}[n],u,'out: all in %.1f half %.1f (%d)'%(100*(q[g&(q.outs==u)]['at']=='in').mean(),100*(q[g&(q.outs==u)]['at']=='half').mean(),(g&(q.outs==u)).sum()))
    for a in range(5): print('     '+'   '.join('%3.0f; %3.0f (%3d)'%(100*(x['at']=='in').mean(),100*(x['at']=='half').mean(),len(x)) for i in range(3) for x in [q[g&(q.s==a)&(q.i==i)]]))
# a play's chance of in or half way, from the table (no man on first): for men whose start isn't known
B=q[q.occ!=5]; P=B.assign(z=B['at']!='back').groupby(['s','i']).z.mean(); M['s']=SC(M['diff']); M['i']=np.where(M.inning<4,0,np.where(M.inning<7,1,2)); M['pin']=[P[a,b] for a,b in zip(M.s,M.i)]
print('\nTHE MAN ON THIRD GOES, of 100, by who had the ball and how likely the infield was in (score and inning): the line through it at back (0) and in (100)')
for n,g in (('3, none out',(M.st=='3')&(M.outs==0)),('3, one out',(M.st=='3')&(M.outs==1)),('23, none out',(M.st=='23')&(M.outs==0)),('23, one out',(M.st=='23')&(M.outs==1)),('13, none out',(M.st=='13')&(M.outs==0)),('13, one out',(M.st=='13')&(M.outs==1))):
    for m,ps in (('pitcher, catcher',(1,2)),('first',(3,)),('second, short',(4,6)),('third',(5,))):
        x=M[g&M.pos.isin(ps)&(M.r3!='over')]; z=x.r3.isin(['up','out','oth'])*1.; 
        A=np.c_[1-x.pin,x.pin]; c,*_=np.linalg.lstsq(A,z,rcond=None); go=x[z==1]; print('  %-13s %-17s %4d goes %5.1f | back %4.0f in %4.0f | out of those who go %5.1f'%(n,m,len(x),100*z.mean(),100*c[0],100*c[1],100*(go.r3!='up').mean()))
print('\nTHE MAN ON SECOND ALONE GOES, of 100 (plays; out of those who go), by who had it and direction or speed'); x=M[M.st=='2']
for p,n in ((1,'pitcher'),(3,'first'),(4,'second'),(5,'third'),(6,'short')):
    y=x[x.pos==p]; c=lambda z:'%3.0f (%3d; %2.0f)'%(f(z,2),len(z),100*(z.r2=='out').sum()/max(1,z.r2.isin(['up','out']).sum())) if len(z)>14 else '-'
    print('  %-8s all %s | 0-70 mph %s 70-85 %s 85-95 %s 95+ %s'%((n,c(y))+tuple(c(y[y.ev.between(a,b,inclusive='left')]) for a,b in ((0,70),(70,85),(85,95),(95,125)))))
    print('           by direction '+' '.join('%d:%s'%(a,c(y[y.dir.between(a,a+7.5,inclusive='left')])) for a in np.arange(-45,45,7.5)))
    print('           none out %s one out %s'%(c(y[y.outs==0]),c(y[y.outs==1])))
print('\nSECOND AND THIRD: the man on second goes, by what the man on third did'); x=M[M.st=='23']
for v in ('held','up','out'): y=x[x.r3==v]; print('  lead %-5s %4d: goes %5.1f'%(v,len(y),f(y,2)),' by who',{p:round(f(y[y.pos==p],2)) for p in (1,3,4,5,6)})
print('\nTHE BATTER ends at second or better when the throw went at a runner (out or not): by state'); 
for st in ('2','3','13','23'): y=M[(M.st==st)&M.d.isin(['him'])]; print('  on %-3s %4d %5.1f'%(st,len(y),100*(y.eB>=2).mean()))
