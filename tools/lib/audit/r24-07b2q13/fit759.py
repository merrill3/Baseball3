# 7b2q13 part 1: 756's fit with 756a's mends (half way 118 to under 135 ft; the holding first baseman at the positioning pages' spot; no spreads; 30 means 30; not home by depth class; a carry is an out, so got is of THROWN balls). The lever's numbers from MLB's tables. In and half way: a logit of a (score, inning) cell plus a (bases, outs) step, for three groups (open = third alone or second and third; corners; loaded); cells under 30 plays joined to the next innings at the same score.
# The choice: home or not by who has it, outs and the plan; the all-safe choices have no start, so their .44 at home goes to the men who are in. Writes out/numbers.json.   python3 -I -W ignore fit759.py > out/fit.txt
import sys,os,json; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2q11')
from lib738 import *
s=pd.read_pickle('/root/w/s639.pkl'); s=s[(s.occ>=4)&(s.outs<2)].copy(); m0=s.pos.isin((4,6)); s.loc[m0,'at']=np.select([s.d<118,s.d<135],['in','half'],'back')[m0]; s['ang']=np.degrees(np.arctan2(s.sx+7,s.sy-6.5)); s['k']=np.select([s['diff']>2,s['diff']>0,s['diff']==0,s['diff']>-3],[0,1,2,3],4); s['i']=np.select([s.inning<4,s.inning<7],[0,1],2)
mid=s[s.pos.isin((4,6))]; G={'open':(4,6),'corners':(5,),'loaded':(7,)}
def logit(X,y,r=.25): # a weak pull to the group's mean (ridge on the steps), so a cell of none doesn't run away
    b=np.zeros(X.shape[1]); P=np.eye(len(b))*r; P[0,0]=0
    for _ in range(60):
        p=1/(1+np.exp(-X@b)); b+=np.linalg.solve(X.T@(X*(p*(1-p))[:,None])+P,X.T@(y-p)-P@b)
    return b
ALT=True; CO=s[s.pos.isin((3,5))].copy(); CO['own']=np.where(CO.pos==3,CO.under,CO.d<105); CO=CO[~((CO.occ==5)&(CO.pos==3))]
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
    if ALT: # the corners in by their own line, the same form and the same cells, joined the same way
        z=CO[CO.occ.isin(occ)]; bc=logit(X(z),z.own.values*1.); A['co']=1/(1+np.exp(-X(A)@bc))
        for o,u in st:
            for k in range(5):
                for i,(_,r) in enumerate(A[(A.occ==o)&(A.outs==u)&(A.k==k)].iterrows()): plan['%d%d'%(o,u)][k][i].append(round(float(r.co),3))
            y=z[(z.occ==o)&(z.outs==u)].merge(A,on=['k','i','occ','outs']); print('  %-8s bases %d outs %d corners (%3d) in %.3f MLB %.3f'%(g,o,u,len(y),y.co.mean(),y.own.mean()))
    q=m.merge(A,on=['k','i','occ','outs'])
    for c in cells: x=q[[J[a,b]==c for a,b in zip(q.k,q.i)]]; print('  %-8s score %d inning %d (%3d) in %.3f MLB %.3f | in or half %.3f MLB %.3f'%(g,*c,len(x),x['in'].mean(),(x['at']=='in').mean(),x.ih.mean(),(x['at']!='back').mean()))
    for o,u in st: x=q[(q.occ==o)&(q.outs==u)]; print('  %-8s bases %d outs %d (%3d) in %.3f MLB %.3f | in or half %.3f MLB %.3f'%(g,o,u,len(x),x['in'].mean(),(x['at']=='in').mean(),x.ih.mean(),(x['at']!='back').mean()))
# where each stands: mean depth and angle, corners by their own line, third base by 105 ft; under 30 plays: the same class pooled over the groups
at={}; N={6:'SS',4:'2B',3:'1B',5:'3B'}; s['c']=np.where(s.pos==5,np.where(s.d<105,2,0),np.where(s.pos==3,np.where(s.under,2,0),s['at'].map({'in':2,'half':1,'back':0})))
HOLD={'R':[85.2,41.9],'L':[86.5,41.6]} # the positioning pages' average with the men not holding taken out (r24-q756/report-inputs.txt, answer 3)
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
                d=x.d.mean(); r[n]=[round(float(d),1),round(float(x.ang.mean()),1)]; r[n]=HOLD[h] if g=='corners' and p==3 else r[n]; w=' pages' if g=='corners' and p==3 else w; print('  %-8s %s %s %s %4d%s %s'%(g,['back','half','in'][c],h,n,len(x),w,r[n]))
            at[g][c][h]=r
# the choice
M=mlb(); mm=M.pos.isin((4,6))&M.d.notna(); M['at']=M['at'].astype(object); M.loc[mm,'at']=np.select([M.d<118,M.d<135],['in','half'],'back')[mm]; L=M[(M.occ==7)&(M.err!='f')].copy(); q=.44; home={}; print('\nHOME, of 1, by who and outs: [back, half, in]')
W=mid[mid.occ==7]; 
for u in (0,1):
    Pin=(W[W.outs==u]['at']=='in').mean(); Pih=(W[W.outs==u]['at']!='back').mean(); z=L[L.outs==u]; Pco=CO[(CO.occ==7)&(CO.outs==u)].own.mean()
    cor=z[z.pos.isin((3,5))&z.d.notna()].copy(); cor['c']=np.where(cor.pos==3,cor.d<97,cor.d<105)
    for p in (3,5):
        x=cor[cor.pos==p]; a=x[x.c]; a=a if len(a)>=30 else cor[cor.c]; b=x[~x.c]; al=z[z.pos==p]; f=q*(al.to==-1).sum()/(Pco*len(al)); i=(a.to==4).mean()*(1-f)+f; home.setdefault(N[p],[None,None])[u]=[round(float(v),3) for v in ((b.to==4).mean(),i,i)]
    x=z[z.pos.isin((4,6))]; f=q*(x.to==-1).sum()/(Pin*len(x)); b2=L[L.pos.isin((4,6))]; t=[((x if (x['at']==c).sum()>=30 else b2)[lambda w:w['at']==c].to==4).mean() for c in ('back','half','in')]; print('   short and second, %d out, back half in:'%u,[int((x['at']==c).sum()) for c in ('back','half','in')],'plays (half under 30: both out counts)'); t[2]=t[2]*(1-f)+f
    for p in ('SS','2B'): home.setdefault(p,[None,None])[u]=[round(float(v),3) for v in t]
    x=z[z.pos.isin((1,2))]; v=round(float(((x.to==4).sum()+q*(x.to==-1).sum())/len(x)),3)
    for p in ('P','C'): home.setdefault(p,[None,None])[u]=[v,v,v]
for p in home: print('  ',p,home[p])
# after lost time today's race decides, and MLB's shares count those plays too: clean = (H - L h) / (1 - L), L the share of plays with lost time and h the race's home share on them, both from the base arms (joined4, joined4n), by who and outs (under 30 lost plays: both outs)
allh=json.loads(json.dumps(home)); b=pd.concat([ours('joined4'),ours('joined4n')]); b=b[b.occ==7]; print('\nCLEAN BALLS: L, h (lost plays), and the lever [back, half, in]')
for p in home:
    for u in (0,1):
        x=b[b.pos.isin((4,6))] if p in ('SS','2B') else b[b.pos.isin((1,2))] if p in 'PC' else b[b.pos=={'1B':3,'3B':5}[p]]; x=x if ((x.outs==u)&(x.lost>0)).sum()<30 else x[x.outs==u]; l=x[x.lost>0]; Ls=len(l)/len(x); hl=(l.ch==4).mean(); v=[(h-Ls*hl)/(1-Ls) for h in home[p][u]]; home[p][u]=[round(float(min(1,max(0,t))),3) for t in v]
        print('   %-2s %d out L %.3f h %.3f (%3d) | %s%s'%(p,u,Ls,hl,len(l),home[p][u],' CAPPED' if max(v)>1 else ' FLOORED at 0' if min(v)<0 else ''))
# NOT HOME: second, first (with the hits and where the throw was to nobody), third. The LEVEL by who and outs is from all plays (.56 of the all-safe choices at second); the STEP by depth class from the plays with a tracked start
# (hits and all-safe choices join less, so their levels are off). A class under 30 plays is put with the other out count, then gets the same man's share of all classes (no step is made up); the steps are turned so that the classes' mean gives the level.
B3_=(2,1,3); L['b']=L.to.map({2:2,-1:2,1:1,0:1,3:3}); L['cl']=np.where(L.pos.isin((4,6)),L['at'],np.where(L.pos==3,np.where(L.d<97,'in','back'),np.where(L.d<105,'in','back'))); L.loc[L.d.isna()|L.pos.isin((1,2)),'cl']='none'
NH=L[(L.to!=4)&L.to.notna()]; wt=lambda x:np.where(x.to==-1,1-q,1.); vec=lambda x:np.array([wt(x)[(x.b==b).values].sum() for b in B3_]); rest={}; Y=(2024,2025,2026)
fm=lambda x:'%4d | '%len(x)+' '.join('%5.1f'%v for v in 100*vec(x)/max(vec(x).sum(),1))+' ['+' | '.join(' '.join('%.0f'%v for v in 100*vec(t)/max(vec(t).sum(),1)) for y in Y for t in [x[x.y==y]])+']'
print('\nNOT HOME, MLB raw: plays | second, first, third of 100 [2024 | 2025 | 2026]')
for p,g in (('P',(1,2)),('1B',(3,)),('2B',(4,)),('3B',(5,)),('SS',(6,))):
    r=[]; cs=['none'] if p=='P' else ['back','in'] if p in ('1B','3B') else ['back','half','in']
    for u in (0,1):
        x=NH[NH.pos.isin(g)&(NH.outs==u)]; lev=vec(x)/vec(x).sum(); print('  %-3s %d out all    %s'%(p,u,fm(x)))
        if p=='P': lev=vec(NH[NH.pos.isin(g)])/vec(NH[NH.pos.isin(g)]).sum() if len(x)<30 else lev; r.append([[round(float(v),3) for v in lev]]*3); continue
        C={}; n={}
        for c in cs:
            z=x[x.cl==c]; n[c]=len(z); print('  %-3s %d out %-6s %s'%(p,u,c,fm(z))); w='own'
            if len(z)<30: z=NH[NH.pos.isin(g)&(NH.cl==c)]; w='both outs'
            if len(z)<30: z=x; w='under 30: the same man, all classes'
            C[c]=(vec(z)+.25*lev)/(vec(z).sum()+.25); print('        %-4s used %3d plays (%s)'%(c,len(z),w))
        a=np.ones(3); N=np.array([n[c] for c in cs],float); N/=N.sum()
        for _ in range(500): Q=np.array([C[c]*a for c in cs]); Q/=Q.sum(1,keepdims=True); got=N@Q; a*=np.where(got>0,lev/np.maximum(got,1e-9),1)
        Q={c:v for c,v in zip(cs,Q)}; r.append([[round(float(v),3) for v in Q[c if c in Q else 'in']] for c in ('back','half','in')])
    rest[p]=r; print('  ',p,'lever [back, half, in] by outs',r)
rest['C']=rest['P']; h=L[(L.to==4)&(L.thrown==1)]; w=(L.to==-1).sum(); got=round(float(h.hout.sum()/(len(h)-(h.err=='h').sum()+q*w)),3); print('\nTHROWN home',len(h),'carried',((L.to==4)&(L.thrown==0)).sum(),'all safe',w,'out',h.hout.sum())
json.dump(dict(plan=plan,at=at,home=home,rest=rest,got=got),open(H+'/out/numbers.json','w')); print('got',got)
print('\nTHE CORNERS IN by their own line (first under 97 ft, third under 105), of 100 [2024 2025 2026] (plays) | the middle in, in or half way | the lever for both corners (first and third: the third baseman only, first holds)')
for o in (4,5,6,7):
    for u in (0,1):
        m=mid[(mid.occ==o)&(mid.outs==u)]; f=CO[(CO.occ==o)&(CO.outs==u)]; w=lambda y:'%3.0f [%s] (%d)'%(100*y.own.mean(),' '.join('%3.0f'%(100*y[y.y==t].own.mean()) for t in Y),len(y)) if len(y) else 'holds'
        print('  bases %d, %d out: first %s, third %s | %3.0f %3.0f | %3.0f'%(o,u,w(f[f.pos==3]),w(f[f.pos==5]),100*(m['at']=='in').mean(),100*(m['at']!='back').mean(),100*np.mean([plan['%d%d'%(o,u)][k][i][2] for k,i in zip(f.k,f.i)])))
# PAPER CHECK on MLB's own loaded plays: the table's home first beside MLB's, where neither the speed of the ball nor the score was used in the choice
Lx=L[L.pos.between(1,6)].copy(); k=np.select([Lx['diff']>2,Lx['diff']>0,Lx['diff']==0,Lx['diff']>-3],[0,1,2,3],4); i=np.select([Lx.inning<4,Lx.inning<7],[0,1],2)
def pr(p,u,k,i):
    a,b,co=plan['7%d'%u][k][i]; h=allh[{1:'P',2:'C',3:'1B',4:'2B',5:'3B',6:'SS'}[p]][u]; return (1-co)*h[0]+co*h[2] if p in (3,5) else (1-b)*h[0]+(b-a)*h[1]+a*h[2]
Lx['pr']=[pr(*t) for t in zip(Lx.pos,Lx.outs,k,i)]; Lx['hm']=(Lx.to==4)*1.+q*(Lx.to==-1)
def show(n,x): m=x.hm.mean(); print('  %-34s %4d | MLB %5.1f (%.1f) table %5.1f'%(n,len(x),100*m,100*(m*(1-m)/len(x))**.5,100*x.pr.mean()))
print('\nPAPER CHECK'); [show('%d out'%u,Lx[Lx.outs==u]) for u in (0,1)]
for u in (0,1):
    for a,b in ((0,75),(75,85),(85,95),(95,105),(105,130)): show('%d out, %d to %d mph'%(u,a,b),Lx[(Lx.outs==u)&(Lx.ev>=a)&(Lx.ev<b)])
    show('%d out, level, 7 on'%u,Lx[(Lx.outs==u)&(Lx['diff']==0)&(Lx.inning>6)]); show('%d out, pitcher, level, 7 on'%u,Lx[(Lx.outs==u)&(Lx.pos<3)&(Lx['diff']==0)&(Lx.inning>6)]); show('%d out, pitcher, ahead 3+'%u,Lx[(Lx.outs==u)&(Lx.pos<3)&(Lx['diff']>2)])
