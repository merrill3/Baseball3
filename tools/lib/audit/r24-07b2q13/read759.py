# 7b2q13 part 3: the free and the delivered rows, each season's own values, what a sound build shows, where the first throw goes, hits with a runner on third.   python3 -I -B -W ignore read759.py ARM .. > out/read.txt     read759.py sound: only MLB's side and the sound build's share (needs no season)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))+'/../r24-07b2q11')
import lib738,glob; from lib738 import *
SOUND=sys.argv[1:]==['sound']; ARMS=[] if SOUND else sys.argv[1:]; Q=.44; rng=np.random.default_rng(759)
def fix(q): # an all-safe throw home: a choice with nobody out (738 had none to count)
    i=(q.ch==4)&(q.code==1)&(q.e3!=0); q.loc[i,'n']=0; q=kind(q); q['safeH']=i; return q
D={'MLB':mlb()}; m=D['MLB']; m['safeH']=False
late=m.hout&(m.to!=4); print('MLB: outs at home after a first throw elsewhere, left out of every count of outs at home (the plays stay):',(late&(m.occ==7)).sum()); m.loc[late,'hout']=False; m.loc[late,'k']='X'
for a in ARMS: D[a]=fix(ours(a))
EV=((0,75),(75,85),(85,95),(95,105),(105,130)); EN=('under 75','75 to 85','85 to 95','95 to 105','105 up'); WHO=('pitcher','first','second','third','short')
def third(L): i=L.v3.notna()&L.vb.notna(); return i,L[i].v3.quantile([1/3,2/3]).values
def base(L): # shares of each play at home, second, first (hits and nowhere with it), third; MLB's all-safe choices .44 home, .56 second
    c=L.to==-1; return (L.to==4)+Q*c,(L.to==2)+(1-Q)*c,L.to.isin((0,1))*1.,(L.to==3)*1.
FREE=['out at home, slow runner','  middle','  fast']+['home first (named), one out, %s'%t for t in EN]+['home then another, none out','  one out','two of 100 throws to second, none out','  one out']+['two elsewhere, %s out, %s'%(o,t) for o in ('none','one') for t in EN]+['first throw to second, %s'%t for t in EN]+['first throw to first, %s'%t for t in EN]
def free(L):
    o0,o1=L.outs==0,L.outs==1; i,c=third(L); hm=(L.to==4)&~L.safeH; e=[(L.ev>=a)&(L.ev<b) for a,b in EV]; B=base(L)
    return [(L.hout,i&(L.v3<=c[0])),(L.hout,i&(L.v3>c[0])&(L.v3<=c[1])),(L.hout,i&(L.v3>c[1]))]+[(hm,o1&x) for x in e]+[(L.k=='H2',L.hout&o) for o in (o0,o1)]+[(L.k=='D2',(L.to==2)&o) for o in (o0,o1)]+[(L.k=='D2',o&x) for o in (o0,o1) for x in e]+[(B[1],x) for x in e]+[(B[2],x) for x in e]
DEL=['home first in all, none out','  one out','home first, level 7 on, none out','  one out']+['not home: second, %s, %s out'%(g,o) for g in WHO for o in ('none','one')]+['not home: third, third, none out','  one out']
def deliv(L):
    B=base(L); o=[L.outs==0,L.outs==1]; lv=(L['diff']==0)&(L.inning>6); nh=L.to.notna()&(L.to!=4)
    def n2(b,m): w=np.where(L.to==-1,1-Q,1.); return (b,m&nh,w) # of the not-home ones; an all-safe choice counts .56
    return [(B[0],x) for x in o]+[(B[0],lv&x) for x in o]+[n2(B[1],(L.grp==g)&x) for g in WHO for x in o]+[n2(B[3],(L.grp=='third')&x) for x in o]
def tab(R): return np.array([(np.asarray(r[0],float)[r[1].values].sum(),(r[2][r[1].values].sum() if len(r)>2 else r[1].sum())) for r in R],float)
S={k:30/29/3 if k=='MLB' else 30/28/4 for k in D}
def val(L,f):
    R=tab(f(L)); n=R[:,1]; p=R[:,0]/np.maximum(n,1); Y=sorted(L.y.unique()); by=np.array([T[:,0]/np.maximum(T[:,1],1) for y in Y for T in [tab(f(L[L.y==y]))]]); e=np.maximum((p*(1-p)/np.maximum(n,1))**.5,np.where(n/len(Y)>=100,by.std(0,ddof=1)/len(Y)**.5,0)); return 100*p,100*e,100*by,n
L={k:d[d.occ==7].reset_index(drop=True) for k,d in D.items()}
def cnt(k): x=L[k]; c=np.array([x[x.y==y].hout.sum() for y in sorted(x.y.unique())])*(30/29 if k=='MLB' else 30/28); return c.mean(),max(c.std(ddof=1)/len(c)**.5,c.mean()**.5/len(c)**.5),c
def show(t,N,f,extra=None):
    M=val(L['MLB'],f); print('\n'+t)
    for a in ARMS or ['MLB']:
        V=val(L[a],f); z=(V[0]-M[0])/np.maximum(np.hypot(V[1],M[1]),1e-9); print('\n %s | loaded plays %d'%(a,len(L[a])))
        for i,n in enumerate(N): print('  %-44s MLB %5.1f (%.1f) [%s] of %d | %5.1f (%.1f) [%s] | %+.1f%s'%(n,M[0][i],M[1][i],' '.join('%2.0f'%v for v in M[2][:,i]),M[3][i],V[0][i],V[1][i],' '.join('%2.0f'%v for v in V[2][:,i]),z[i],' <<' if abs(z[i])>2 else ''))
        if extra: z=np.append(z,extra(a))
        print('  PAST TWO %d of %d, PAST THREE %d'%((abs(z)>2).sum(),len(z),(abs(z)>3).sum()))
def season(a): c,m=cnt(a),cnt('MLB'); z=(c[0]-m[0])/np.hypot(c[1],m[1]); print('  %-44s MLB %5.1f (%.1f) [%s] | %5.1f (%.1f) [%s] | %+.1f%s'%('outs at home on the force, a league-season',m[0],m[1],' '.join('%3.0f'%v for v in m[2]),c[0],c[1],' '.join('%3.0f'%v for v in c[2]),z,' <<' if abs(z)>2 else '')); return z
show('THE FREE ROWS: value (error) [each season], gap to MLB in errors. The reach rule: no more than two past two errors, none past three',FREE,free)
show('THE DELIVERED ROWS (must come back within two errors); MLB\'s all-safe choices .44 home, .56 second; ours as thrown',DEL,deliv,season)

P=L['MLB']; nn=1833; T=[]
for _ in range(1000): # one draw of MLB's size, one of a candidate's; chance errors
    u=tab(free(P.iloc[rng.integers(0,len(P),len(P))].reset_index(drop=True))); v=tab(free(P.iloc[rng.integers(0,len(P),nn)].reset_index(drop=True))); pu,pv=u[:,0]/np.maximum(u[:,1],1),v[:,0]/np.maximum(v[:,1],1); e=(pu*(1-pu)/np.maximum(u[:,1],1)+pv*(1-pv)/np.maximum(v[:,1],1))**.5; z=(pu-pv)/np.where(e>0,e,1); T.append(((abs(z)>2).sum(),(abs(z)>3).sum()))
T=np.array(T); print('\nA SOUND BUILD on the %d free rows (two draws of MLB\'s own plays, 1,000 times): past two: none %.0f, one %.0f, two %.0f, three %.0f, four or more %.0f of 100; any past three %.1f; PASSES THE RULE %.1f of 100'%(len(FREE),*[100*(T[:,0]==k).mean() for k in (0,1,2,3)],100*(T[:,0]>3).mean(),100*(T[:,1]>0).mean(),100*((T[:,0]<3)&(T[:,1]==0)).mean()))
if SOUND: sys.exit()
print('\nWHERE THE FIRST THROW GOES, of 100: home (all safe of it), second, first, third, nowhere, choice || out at home, home and another, two elsewhere, one elsewhere, none || of throws home, out')
def w(n,x): p=lambda s:100*s.mean(); h=x[x.to==4]; print('  %-26s %5d | %5.1f (%.1f) %5.1f %5.1f %5.1f %5.1f %4.1f || %5.1f %5.1f %5.1f %5.1f %5.1f || %5.1f'%(n,len(x),p(x.to==4),p(x.safeH),p(x.to==2),p(x.to==1),p(x.to==3),p(x.to==0),p(x.to==-1),*[p(x.k==k) for k in ('H1','H2','D2','O1','N')],100*h.hout.mean()))
for o in (0,1):
    for k in L: w('%s, %d out'%(k,o),L[k][L[k].outs==o])
    for g in ('pitcher','first','second','third','short'):
        for k in ('MLB',ARMS[0],ARMS[-1]): x=L[k]; w('  %s %s'%(g,k),x[(x.outs==o)&(x.grp==g)])
# hits on low balls with a runner on third, under two out
C='game_pk at_bat_number home_team on_1b on_2b on_3b outs_when_up events launch_angle game_type game_date'.split(); b=pd.concat([pd.read_csv(f,usecols=C,low_memory=False,encoding='utf-8-sig') for f in glob.glob('/root/w/bip/bip-*.csv')]).drop_duplicates(['game_pk','at_bat_number']); bu=pd.read_pickle('/root/w/bunt639.pkl'); b=b.merge(bu,on=['game_pk','at_bat_number']); b['occ']=b.on_1b.notna()*1+b.on_2b.notna()*2+b.on_3b.notna()*4; b=b[(b.game_type=='R')&(b.home_team!='COL')&~b.bu&(b.launch_angle<=9)&(b.occ>=4)&(b.outs_when_up<2)]; b['hit']=b.events.isin(['single','double','triple'])*1; b['outs']=b.outs_when_up; b['y']=b.game_date.str[:4].astype(int)
bad=set(range(30))-set(D[ARMS[0]].park.unique().astype(int))
def l3(a): z=pd.concat([pd.DataFrame(np.fromfile('/root/w/n738/%s-%d.l3'%(a,s),'f4').reshape(-1,18).astype('f8'),columns='outs occ inn diff ev la spray d3 d4 d5 d6 hit park a3 a4 a5 a6 f'.split()).assign(y=s) for s in SEEDS],ignore_index=True); return z[~z.park.isin(bad)].reset_index(drop=True)
G={a:l3(a) for a in ARMS}; G={'MLB':b,**G}
def hv(x): p=x.hit.mean(); v=x.groupby('y').hit.mean(); return 100*p,100*max((p*(1-p)/len(x))**.5,v.std(ddof=1)/len(v)**.5)
print('\nHITS of 100 low balls (launch 9 or under), runner on third, under two out: value (error), gap to MLB in errors')
for n,f in [('all',lambda x:x.occ>0)]+[('%s, %d out'%(t,u),lambda x,o=o,u=u:(x.occ==o)&(x.outs==u)) for o,t in ((4,'third'),(5,'first and third'),(6,'second and third'),(7,'loaded')) for u in (0,1)]:
    m=hv(G['MLB'][f(G['MLB'])]); print('  %-26s MLB %5.1f (%.1f) | '%(n,*m)+' | '.join('%s %5.1f (%.1f) %+.1f'%(a,*h,(h[0]-m[0])/np.hypot(h[1],m[1])) for a in ARMS for h in [hv(G[a][f(G[a])])]))
t=pd.read_pickle('/root/w/s639.pkl'); t=t[(t.occ>=4)&(t.outs<2)&t.pos.isin((4,6))]; print('\nBY THE PLAN at short and second: hits of 100 (MLB: balls Savant charges them with; ours: the low ball nearest them by direction, so compare the steps, not the levels)')
print('  MLB   '+' | '.join('%s %5.1f (%.1f) of %d'%(c,*hv(t[t['at']==c]),(t['at']==c).sum()) for c in ('in','half','back')))
for a in ARMS:
    z=G[a]; ang=z[['a3','a4','a5','a6']].values; j=np.abs(ang-z.spray.values[:,None]).argmin(1); dd=z[['d3','d4','d5','d6']].values[np.arange(len(z)),j]; x=z[(j==1)|(j==3)].assign(d=dd[(j==1)|(j==3)]); c=np.where(x.d<118,'in',np.where(x.d<135,'half','back')); print('  %-8s'%a+' | '.join('%s %5.1f (%.1f) of %d'%(k,*hv(x[c==k]),(c==k).sum()) for k in ('in','half','back') if (c==k).sum()>30))
# the infield in and half way, by state, delivered
t=pd.read_pickle('/root/w/s639.pkl'); t=t[(t.occ>=4)&(t.outs<2)&t.pos.isin((4,6))]; print('\nDELIVERED: THE INFIELD IN (under 118 ft) | half way (118 to under 135), of 100, by bases and outs: MLB (error), then each arm with its gap in errors (ours: short and second averaged)')
for o,nm in ((4,'third'),(5,'first and third'),(6,'second and third'),(7,'loaded')):
    for u in (0,1):
        q=t[(t.occ==o)&(t.outs==u)]; r=[]
        for lo,hi in ((0,118),(118,135)):
            b=(q.d>=lo)&(q.d<hi); p=b.mean(); e=max((p*(1-p)/len(q))**.5,b.groupby(q.y).mean().std(ddof=1)/3**.5); w='%5.1f (%.1f)'%(100*p,100*e)
            for a in ARMS: x=G[a]; x=x[(x.occ==o)&(x.outs==u)]; v=(((x.d4>=lo)&(x.d4<hi)).mean()+((x.d6>=lo)&(x.d6<hi)).mean())/2; w+='  %s %5.1f %+.1f'%(a,100*v,(v-p)/np.hypot(e,(v*(1-v)/len(x))**.5))
            r.append(w)
        print('  %-18s %d out: '%(nm,u)+' | '.join(r))
q=pd.read_pickle('/root/w/s639.pkl'); q=q[(q.occ>=4)&(q.outs<2)&q.pos.isin((3,5))&~((q.occ==5)&(q.pos==3))]; q['own']=np.where(q.pos==3,q.d<97,q.d<105)
print('\nDELIVERED: THE CORNERS IN by their own line (first under 97 ft, third under 105), and how often a corner and the middle part: [the corner in, short and second both 135 ft or deeper | the corner back, either of them under 118] of 100 (MLB tracks one start a play, so it can\'t show the last two)')
for o,nm in ((4,'third'),(5,'first and third'),(6,'second and third'),(7,'loaded')):
    for u in (0,1):
        for p,c,ln in ((3,'d3',97),(5,'d5',105)):
            if o==5 and p==3: continue
            b=q[(q.occ==o)&(q.outs==u)&(q.pos==p)]; m=b.own.mean(); e=max((m*(1-m)/len(b))**.5,b.groupby('y').own.mean().std(ddof=1)/3**.5); w=''
            for a in ARMS: x=G[a]; x=x[(x.occ==o)&(x.outs==u)]; i=x[c]<ln; v=i.mean(); bk=(x.d4>=135)&(x.d6>=135); n=(x.d4<118)|(x.d6<118); w+=' | %s %5.1f %+.1f [%.0f | %.0f]'%(a,100*v,(v-m)/np.hypot(e,(v*(1-v)/len(x))**.5),100*(i&bk).mean(),100*(~i&n).mean())
            print('  %-18s %d out %-5s MLB %5.1f (%.1f) of %d%s'%(nm,u,{3:'first',5:'third'}[p],100*m,100*e,len(b),w))
# the base drawn and the base taken; home first on clean and on lost plays
for a in ARMS:
    f=['/root/w/n738/%s-%d.w3'%(a,s) for s in SEEDS]; w=np.concatenate([np.fromfile(x,'f4').reshape(-1,5) for x in f]) if all(map(os.path.exists,f)) else np.zeros((0,5))
    if len(w): print('\n%s, not home, clean: %d plays; drawn to taken: %s; DROPPED to the next base %.1f of 100 (third drawn %.0f of 100 dropped, second %.0f)'%(a,len(w),{'%d to %d'%(i,j):int(((w[:,3]==i)&(w[:,4]==j)).sum()) for i in (2,3,1) for j in (3,2,1) if ((w[:,3]==i)&(w[:,4]==j)).any()},100*(w[:,3]!=w[:,4]).mean(),*[100*(w[w[:,3]==b][:,4]!=b).mean() for b in (3,2)]))
    x=L[a]; print('  %s home first, as thrown: '%a+'; '.join('%d out, clean %.1f of %d, after lost time %.1f of %d'%(o,100*(c.to==4).mean(),len(c),100*(l.to==4).mean(),len(l)) for o in (0,1) for y in [x[x.outs==o]] for c,l in [(y[y.lost<=0],y[y.lost>0])]))
