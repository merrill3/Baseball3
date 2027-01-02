# 7b2q13 part 1: MLB's inputs, from MLB alone (2024 to 2026, Denver and bunts out). Needs /root/w/r738.pkl, s639.pkl, sprint files (../r24-07b2q11/HANDOFF.md 1, 2). Counts and shares only.   python3 -I -W ignore inputs759.py > out/inputs.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
import lib738; from lib738 import *
Y=(2024,2025,2026); s=pd.read_pickle('/root/w/s639.pkl'); s=s[(s.occ>=4)&(s.outs<2)].copy(); s['ang']=np.degrees(np.arctan2(s.sx+7,s.sy-6.5)); mid=s[s.pos.isin((4,6))].copy()
mid['at']=np.select([mid.d<118,mid.d<135],['in','half'],'back'); mid['c']=mid['at'].map({'in':2,'half':1,'back':0}); ST={4:'third',5:'first and third',6:'second and third',7:'loaded'}
def sh(x,c): return 100*(x.c==c).mean() if len(x) else float('nan')
def line(n,x):
    p=(x.c==2).mean(); k=len(x); by=[sh(x[x.y==y],2) for y in Y]; hb=[sh(x[x.y==y],1) for y in Y]; e=max((p*(1-p)/max(k,1))**.5*100,np.nanstd(by,ddof=1)/3**.5)
    print('  %-46s %4d | in %5.1f (%.1f) [%s] | half %5.1f [%s] | back %5.1f'%(n,k,100*p,e,' '.join('%3.0f'%v for v in by),sh(x,1),' '.join('%3.0f'%v for v in hb),sh(x,0)))
print('(i) THE MIDDLE INFIELD (short or second, the one with the ball and a tracked start): plays | of 100 in (error) [2024 2025 2026] | half way | back')
for o in ST:
    for u in (0,1): line('%s, %d out'%(ST[o],u),mid[(mid.occ==o)&(mid.outs==u)])
SC=[('ahead 3+',3,99),('ahead 1, 2',1,2),('level',0,0),('behind 1, 2',-2,-1),('behind 3+',-99,-3)]; IN=[('1-3',1,3),('4-6',4,6),('7 on',7,99)]
for n,occ in (('third; second and third',(4,6)),('first and third',(5,)),('loaded',(7,))):
    print(' '+n+': defense, inning')
    m=mid[mid.occ.isin(occ)]
    for a,l,h in SC:
        for b,i,j in IN: line('  %s, %s'%(a,b),m[m['diff'].between(l,h)&m.inning.between(i,j)])
print('\nTHE CORNERS (the one with the ball), under their own no-runner line, of 100')
cor=s[s.pos.isin((3,5))].copy()
for o in ST:
    for u in (0,1):
        for p in (3,5):
            x=cor[(cor.occ==o)&(cor.outs==u)&(cor.pos==p)]; print('  %-26s %s %4d | %5.1f [%s] | median depth %5.1f'%('%s, %d out'%(ST[o],u),{3:'first',5:'third'}[p],len(x),100*x.under.mean(),' '.join('%3.0f'%(100*x[x.y==y].under.mean()) for y in Y),x.d.median()))
print('\nWHERE EACH STANDS: plays, median depth, its sd; median angle, its sd (the 15 ft squares add 4.3 ft to each sd)')
s.loc[mid.index,'at']=mid['at']; s['c']=np.where(s.pos.isin((4,6)),s['at'].map({'in':2,'half':1,'back':0}),np.where(s.under,2,0)); s['g']=s.occ.map({4:'open',6:'open',5:'corners',7:'loaded'})
for g in ('open','corners','loaded'):
    for p,n in ((6,'SS'),(4,'2B'),(3,'1B'),(5,'3B')):
        for c in (2,1,0):
            for h in 'RL':
                x=s[(s.g==g)&(s.pos==p)&(s.c==c)&(s.stand==h)]
                if len(x): print('  %-8s %s %-4s %s %4d | %5.1f %4.1f | %6.1f %4.1f'%(g,n,{2:'in',1:'half',0:'back'}[c],h,len(x),x.d.median(),x.d.std(),x.ang.median(),x.ang.std()))
M=mlb(); L=M[M.occ==7].copy(); q=.44
def row(n,x):
    N=(x.err!='f').sum(); x=x[x.err!='f']
    if N==0: print('  %-40s 0'%n); return
    w=(x.to==-1).sum(); hm=(x.to==4).sum()+q*w; r=[100*v/N for v in (hm,(x.to==2).sum()+(1-q)*w,(x.to==1).sum()+(x.to==0).sum(),(x.to==3).sum())]
    print('  %-40s %4d | %5.1f (%.1f) %5.1f %5.1f %5.1f | named home %5.1f, all safe %4.1f, hits %4.1f'%(n,N,r[0],100*max((r[0]/100*(1-r[0]/100)/N)**.5,0),*r[1:],100*(x.to==4).mean(),100*w/N,100*(x.to==0).mean()))
print('\n(ii) LOADED, where the throw goes, fumbles out: home second first(with hits) third, of 100; all-safe choices .44 home, .56 second')
for o in (0,1):
    a=L[L.outs==o]; row('%d out'%o,a); [row('   %d'%y,a[a.y==y]) for y in Y]
    for g in ('pitcher','catcher','first','second','third','short'): row('   '+g,a[a.grp==g])
    for t in ('in','half','back'): row('   short or second, %s (start tracked)'%t,a[a.pos.isin((4,6))&(a['at']==t)])
    for t,c in (('first or third, under the line',True),('first or third, not under',False)):
        z=a[a.pos.isin((3,5))].merge(s[['game_pk','at_bat_number','under']],on=['game_pk','at_bat_number']); row('   '+t,z[z.under==c])
    x=a[a.pos.isin((4,6))&a['at'].isna()]; row('   short or second, no start',x)
h=L[(L.to==4)]; w=(L.to==-1).sum(); nm=(h.err=='h').sum(); o=h.hout.sum()
print('\n(iii) throws home on the force %d, out %d, named wild or dropped %d; all-safe %d: of 100 thrown, out %.1f (bounds %.1f, %.1f); with the named errors out of the count %.1f (%.1f, %.1f)'%(len(h),o,nm,w,*[100*o/(len(h)+k*w) for k in (q,1,0)],*[100*o/(len(h)-nm+k*w) for k in (q,1,0)]))
