# 4c: the outside answer on the flat gap against the same hand, its own tests (state.md 533b). Opposite less same; hitters held; type, shifted place (.04 ft a degree) and strikes held.   python3 -I samehand.py LIBDIR years
import sys; sys.path.insert(0,sys.argv[1]); from lib4c import *
D=pd.concat([pd.read_pickle('/tmp/claude-0/s/436410762147/scratchpad/hang-%s.pkl'%y) for y in sys.argv[2].split(',')],ignore_index=True); D['u']=D.bat.astype('i8')*100+D.y-2000; s=D.groupby('u').L.nunique(); D=D[~D.u.isin(s.index[s==2])&(D.t>=0)&D.z.notna()&D.in_.notna()&D.a.notna()&D.v.notna()].copy()
D['ai']=D.a.clip(-8,8); D['f']=D.in_+.04*D.ai; D['sq']=100*D.ev/(1.23*D.bs+.2116*D.v*.915); D.loc[~(D.X&(D.bs>50)),'sq']=np.nan; D.loc[~(D.bs>50),'bs']=np.nan
D=D.sort_values(['y','game','ab'],kind='stable'); k=D[D.pa|D.sw].drop_duplicates(['game','ab','bat','pit'])[['game','ab','bat','pit']]; k['time']=k.groupby(['game','bat','pit']).cumcount()+1; D=D.merge(k,on=['game','ab','bat','pit'],how='left')
first=D.drop_duplicates(['game','PL','pit']).copy(); st=D.groupby(['game','pit']).ab.min().reset_index(); D=D.merge(st.rename(columns={'ab':'a0'}),on=['game','pit']); D['starter']=D.a0<=6   # his first batter is among the game's first six
D['key']=((D.t*24+np.clip(((D.f+1.8)/.15).astype(int),0,23))*10+np.clip((D.z/.45).astype(int),0,9))*3+D.s
def gap(q,w,y,cov=(),bat=True):
    "coefficient of the opposite hand; cells absorbed, covariates (straight and squared, by fast or slow) taken out"
    v=q[y].values.astype(float); C=[q[c].values.astype(float) for c in cov]+([q.bs.values.astype(float)] if bat and y=='sq' else []); m=np.isfinite(v)&(w>0)
    for c in C: m&=np.isfinite(c)
    if m.sum()<400: return np.nan,np.nan
    k=pd.factorize(q.key.values[m])[0]; ww=w[m]; W=np.bincount(k,ww); dm=lambda x:x-(np.bincount(k,ww*x)/W)[k]; g=(q.t.values[m]<3)*1.; X=[(~q.same.values[m])*1.]
    for c in C: z=c[m]; z=np.clip((z-z.mean())/z.std(),-4,4); X+=[z,z*z,z*g,z*z*g]
    X=np.stack([dm(x) for x in X],1); yy=dm(v[m]); A=np.linalg.pinv((X*ww[:,None]).T@X); b=A@((X*ww[:,None]).T@yy); e=yy-X@b; V=A@((X*(ww*e)[:,None]).T@(X*(ww*e)[:,None]))@A; return b[0],V[0,0]**.5
D['m']=D.miss*100.; H={}
for L in (True,False): q=D[D.L==L]; w,_=hold(q); i=(w>0)&q.sw.values; H[L]=(q[i],w[i]/w[i].mean())
def both(t,y,sel=lambda q:np.ones(len(q),bool),cov=()):
    r=[]
    for L in (True,False): q,w=H[L]; j=np.asarray(sel(q)); r.append(gap(q[j],w[j],y,cov))
    (a,ea),(b,eb)=r; e=np.hypot(ea,eb)/2; print('  %-46s %-3s left %+.2f±%.2f right %+.2f±%.2f | hand alone %+.2f±%.2f | left-handers %+.2f±%.2f'%(t,y,a,ea,b,eb,(a+b)/2,e,(a-b)/2,e))
print('A. pitch speed held as well (its first check)')
for y in ('bs','m','sq'): both('plain',y); both('pitch speed held',y,cov=('v',))
print('B. its test 1: hitter\'s counts (2-0, 3-1, 3-0) against 0-2, 1-2; pitch speed held')
hc=lambda q:((q.b-q.s)>=2).values; pc=lambda q:((q.s==2)&(q.b<=1)).values
for n,g in (('sinkers',[1]),('four-seamers',[0]),('all fastballs',[0,1,2]),('all pitches',list(range(8)))):
    for c,h in (("hitter's",hc),("pitcher's",pc)):
        for y in ('sq','bs','m')[: 3 if len(g)!=1 or g==[1] else 2]: both('%s, %s counts'%(n,c),y,lambda q:h(q)&np.isin(q.t.values,g),cov=('v',))
for y in ('tilt','iy','ad','aa'): both("shape, fastballs, hitter's",y,lambda q:hc(q)&(q.t.values<3),('v',)); both("shape, fastballs, pitcher's",y,lambda q:pc(q)&(q.t.values<3),('v',))
print('C. its test 2, first half: what taking the shape out leaves')
for n,c in (('pitch speed',('v',)),('+ sideways and up movement',('v','arm','rise')),('+ tilt, bat direction, depth',('v','arm','rise','tilt','ad','iy')),('tilt, direction, depth only',('v','tilt','ad','iy')),('+ along the bat (ix)',('v','arm','rise','tilt','ad','iy','ix')),('all, launch too',('v','arm','rise','tilt','ad','iy','ix','la'))): both(n,'sq',cov=c)
print('D. its second half: is the swing more scattered against the same hand? same / opposite')
for L in (True,False):
    q,w=H[L]; q=q.assign(w=w)
    for c in ('bs','iy','ad','tilt','aa'):
        for n,g in (('all',range(8)),('fast',[0,1,2]),('slow',[3,4,5,6,7])):
            z=q[q.t.isin(g)&q[c].notna()]; r=z[c]-z.groupby('key')[c].transform('mean'); gk=[z.u,z.t,z.same]; nn=r.groupby(gk).transform('size'); r=(r-r.groupby(gk).transform('mean'))[nn>=8]*np.sqrt(nn[nn>=8]/(nn[nn>=8]-1)); o=z.same[nn>=8]; ww=z.w[nn>=8]
            f=lambda b:(np.sqrt(np.average(r[b]**2,weights=ww[b])),-np.percentile(r[b],10)+np.percentile(r[b],50),-np.percentile(r[b],25)+np.percentile(r[b],75)); A,B=f(o),f(~o); print('  %-5s %-4s %-4s sd %.2f / %.2f (%+.0f%%)  middle to 10th %.2f / %.2f (%+.0f%%)  middle half %+.0f%%'%('left' if L else 'right',c,n,A[0],B[0],100*(A[0]/B[0]-1),A[1],B[1],100*(A[1]/B[1]-1),100*(A[2]/B[2]-1)))
print('E. seen him before, and starters')
for n,f in (('first time facing him that day',lambda q:(q.time==1).values),('third time or later',lambda q:(q.time>=3).values),('starters, first time',lambda q:((q.time==1)&q.starter).values),('starters',lambda q:q.starter.values),('relievers',lambda q:~q.starter.values)):
    for y in ('sq','bs','m'): both(n,y,f,('v',))
