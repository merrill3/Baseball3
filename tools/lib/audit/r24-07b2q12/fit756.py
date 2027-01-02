# 7b2q12 part 1: the lever's numbers from MLB's tables. In and half way: a logit of a (score, inning) cell plus a (bases, outs) step, for three groups (open = third alone or second and third; corners; loaded); cells under 30 plays joined to the next innings at the same score.
# The choice: home or not by who has it, outs and the plan; the all-safe choices have no start, so their .44 at home goes to the men who are in. Writes arms/home.json.   python3 -I -W ignore fit756.py > out/fit.txt
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2q11')
from lib738 import *
s=pd.read_pickle('/root/w/s639.pkl'); s=s[(s.occ>=4)&(s.outs<2)].copy(); s['ang']=np.degrees(np.arctan2(s.sx+7,s.sy-6.5)); s['k']=np.select([s['diff']>2,s['diff']>0,s['diff']==0,s['diff']>-3],[0,1,2,3],4); s['i']=np.select([s.inning<4,s.inning<7],[0,1],2)
mid=s[s.pos.isin((4,6))]; G={'open':(4,6),'corners':(5,),'loaded':(7,)}
def logit(X,y,r=.25): # a weak pull to the group's mean (ridge on the steps), so a cell of none doesn't run away
    b=np.zeros(X.shape[1]); P=np.eye(len(b))*r; P[0,0]=0
    for _ in range(60):
        p=1/(1+np.exp(-X@b)); b+=np.linalg.solve(X.T@(X*(p*(1-p))[:,None])+P,X.T@(y-p)-P@b)
    return b
plan={}; print('THE PLAN: share in, and in or half, as the lever holds it, beside MLB\'s raw share (plays)')
for g,occ in G.items():
    m=mid[mid.occ.isin(occ)]; n=m.groupby(['k','i']).size().reindex(pd.MultiIndex.from_product([range(5),range(3)]),fill_value=0); J={}
    for k in range(5):
        for i in range(3): J[k,i]=(k,i)
        if n[k,0]<30: J[k,0]=(k,1)
        if n[k,2]<30: J[k,2]=(k,1)
    cells=sorted(set(J.values())); st=sorted({(o,u) for o in occ for u in (0,1)})
    X=lambda d:np.column_stack([np.ones(len(d))]+[[1.*(J[a,b]==c) for a,b in zip(d.k,d.i)] for c in cells]+[[1.*((o,u)==t) for o,u in zip(d.occ,d.outs)] for t in st])
    bi=logit(X(m),(m['at']=='in').values*1.); bh=logit(X(m),(m['at']!='back').values*1.); A=pd.DataFrame([(k,i,o,u) for k in range(5) for i in range(3) for o,u in st],columns=['k','i','occ','outs']); A['in']=1/(1+np.exp(-X(A)@bi)); A['ih']=np.maximum(A['in'],1/(1+np.exp(-X(A)@bh)))
    for o,u in st: plan['%d%d'%(o,u)]=[[[round(float(r['in']),3),round(float(r.ih),3)] for _,r in A[(A.occ==o)&(A.outs==u)&(A.k==k)].iterrows()] for k in range(5)]
    q=m.merge(A,on=['k','i','occ','outs'])
    for c in cells: x=q[[J[a,b]==c for a,b in zip(q.k,q.i)]]; print('  %-8s score %d inning %d (%3d) in %.3f MLB %.3f | in or half %.3f MLB %.3f'%(g,*c,len(x),x['in'].mean(),(x['at']=='in').mean(),x.ih.mean(),(x['at']!='back').mean()))
    for o,u in st: x=q[(q.occ==o)&(q.outs==u)]; print('  %-8s bases %d outs %d (%3d) in %.3f MLB %.3f | in or half %.3f MLB %.3f'%(g,o,u,len(x),x['in'].mean(),(x['at']=='in').mean(),x.ih.mean(),(x['at']!='back').mean()))
# where each stands: mean depth and angle, the sds less the squares' own 4.3 ft; corners by their own line, third base by 105 ft; under 30 plays: the same class pooled over the groups
at={}; N={6:'SS',4:'2B',3:'1B',5:'3B'}; s['c']=np.where(s.pos==5,np.where(s.d<105,2,0),np.where(s.pos==3,np.where(s.under,2,0),s['at'].map({'in':2,'half':1,'back':0})))
sq=lambda v,f:round(float(max(v*v-f*f,1)**.5),1)
print('\nWHERE THEY STAND: mean depth, angle (plays, pooled or not)')
for g,occ in G.items():
    at[g]=[{},{},{}]
    for c in (0,1,2):
        for h in 'RL':
            r={}
            for p,n in N.items():
                cc=c if p in (4,6) else (2 if c>0 else 0)
                x=s[s.occ.isin(occ)&(s.pos==p)&(s.c==cc)&(s.stand==h)]; w=''
                if len(x)<30: x=s[(s.pos==p)&(s.c==cc)&(s.stand==h)&(True if p!=3 else s.occ.isin(occ if g=='corners' else (4,6,7)))]; w='*'
                if len(x)<30: x=s[s.occ.isin(occ)&(s.pos==p)&(s.stand==h)]; w='**'
                d=x.d.mean(); r[n]=[round(float(d),1),round(float(x.ang.mean()),1),sq(x.d.std(),4.3),sq(np.radians(x.ang.std())*d,4.3)]; print('  %-8s %s %s %s %4d%s %s'%(g,['back','half','in'][c],h,n,len(x),w,r[n]))
            at[g][c][h]=r
# the choice
M=mlb(); L=M[(M.occ==7)&(M.err!='f')].copy(); q=.44; home={}; print('\nHOME, of 1, by who and outs: [back, half, in]')
W=mid[mid.occ==7]; 
for u in (0,1):
    Pin=(W[W.outs==u]['at']=='in').mean(); Pih=(W[W.outs==u]['at']!='back').mean(); z=L[L.outs==u]
    cor=z[z.pos.isin((3,5))&z.d.notna()].copy(); cor['c']=np.where(cor.pos==3,cor.d<97,cor.d<105)
    for p in (3,5):
        x=cor[cor.pos==p]; a=x[x.c]; a=a if len(a)>=29 else cor[cor.c]; b=x[~x.c]; al=z[z.pos==p]; f=q*(al.to==-1).sum()/(Pih*len(al)); i=(a.to==4).mean()*(1-f)+f; home.setdefault(N[p],[None,None])[u]=[round(float(v),3) for v in ((b.to==4).mean(),i,i)]
    x=z[z.pos.isin((4,6))]; f=q*(x.to==-1).sum()/(Pin*len(x)); t=[(x[x['at']==c].to==4).mean() for c in ('back','half','in')]; t[2]=t[2]*(1-f)+f
    for p in ('SS','2B'): home.setdefault(p,[None,None])[u]=[round(float(v),3) for v in t]
    x=z[z.pos.isin((1,2))]; v=round(float(((x.to==4).sum()+q*(x.to==-1).sum())/len(x)),3)
    for p in ('P','C'): home.setdefault(p,[None,None])[u]=[v,v,v]
for p in home: print('  ',p,home[p])
# the rest of the throws (second, first with the hits, third), given not home, by who and outs
rest={}; print('\nNOT HOME: second, first, third of 1')
for p,g in (('P',(1,2)),('1B',(3,)),('2B',(4,)),('3B',(5,)),('SS',(6,))):
    r=[]
    for u in (0,1):
        x=L[L.pos.isin(g)&(L.outs==u)]; x=x if ((x.to!=4).sum()>=30) else L[L.pos.isin(g)]; v=np.array([(x.to==2).sum()+(1-q)*(x.to==-1).sum(),(x.to==1).sum()+(x.to==0).sum(),(x.to==3).sum()],float); r.append([round(float(t),3) for t in v/v.sum()])
    rest[p]=r; print('  ',p,r)
rest['C']=rest['P']; h=L[L.to==4]; w=(L.to==-1).sum(); got=round(float(h.hout.sum()/(len(h)-(h.err=='h').sum()+q*w)),3)
json.dump(dict(plan=plan,at=at,home=home,rest=rest,got=got),open(H+'/out/numbers.json','w')); print('\ngot',got)
# PAPER CHECK on MLB's own loaded plays: the table's home first beside MLB's, where neither the speed of the ball nor the score was used in the choice
Lx=L[L.pos.between(1,6)].copy(); k=np.select([Lx['diff']>2,Lx['diff']>0,Lx['diff']==0,Lx['diff']>-3],[0,1,2,3],4); i=np.select([Lx.inning<4,Lx.inning<7],[0,1],2)
def pr(p,u,k,i): a,b=plan['7%d'%u][k][i]; h=home[{1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS'}[p]][u]; return (1-b)*h[0]+(b-a)*h[1]+a*h[2]
Lx['pr']=[pr(*t) for t in zip(Lx.pos,Lx.outs,k,i)]; Lx['hm']=(Lx.to==4)*1.+q*(Lx.to==-1)
def show(n,x): m=x.hm.mean(); print('  %-34s %4d | MLB %5.1f (%.1f) table %5.1f'%(n,len(x),100*m,100*(m*(1-m)/len(x))**.5,100*x.pr.mean()))
print('\nPAPER CHECK'); [show('%d out'%u,Lx[Lx.outs==u]) for u in (0,1)]
for u in (0,1):
    for a,b in ((0,75),(75,85),(85,95),(95,105),(105,130)): show('%d out, %d to %d mph'%(u,a,b),Lx[(Lx.outs==u)&(Lx.ev>=a)&(Lx.ev<b)])
    show('%d out, level, 7 on'%u,Lx[(Lx.outs==u)&(Lx['diff']==0)&(Lx.inning>6)]); show('%d out, pitcher, level, 7 on'%u,Lx[(Lx.outs==u)&(Lx.pos<3)&(Lx['diff']==0)&(Lx.inning>6)]); show('%d out, pitcher, ahead 3+'%u,Lx[(Lx.outs==u)&(Lx.pos<3)&(Lx['diff']>2)])
