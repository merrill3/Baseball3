# 7b2f11 (664), part 3: balls through (an outfielder ended with it), of 100, by feet from the nearest man's usual spot, inside launch bands and, under 3 degrees, inside speed bands; ours on MLB's mix of side, first held and speed inside the band (launch in whole degrees on both sides); the misfit of the level by launch.   python3 -I -W ignore by11.py BANDS ARM | LEVEL ARM ..
import sys; A=sys.argv[1:]; sys.path.insert(0,'../r24-07b2f9b'); src=open('../r24-07b2f10/glove10.py').read().split("if W=='BANDS'")[0]; sys.argv=['glove10.py']+A; exec(src)
F5=[0,3,6,10,15,99]; LB=((-91,-5),(-5,0),(0,3),(3,5),(5,8),(8,10)); LN=['< -5','-5..0','0..3','3..5','5..8','8..10']; EB=((0,75),(75,85),(85,95),(95,105),(105,140)); EN=['<75','75-85','85-95','95-105','105+']
whole=lambda z:np.floor(z.la.values+.5)
ins=lambda z,l,h:(whole(z)>=l)&(whole(z)<h)
def sh(m,o,c='thru'):   # MLB's; ours at MLB's mix
    M=lambda z:(z.L.astype(int)*2+state(z.bases)).values*100+pd.cut(z.ev,[0,70,75,80,85,90,95,100,105,140],labels=False,right=False).values; km,ko=M(m),M(o); w=pd.Series(km).value_counts(normalize=True); v=pd.Series(ko).value_counts(normalize=True); wt=pd.Series(ko).map(w/v).fillna(0).values; return 100*m[c].mean(),100*np.average(o[c].values,weights=wt) if wt.sum() else np.nan
ARMS=A[1:]; DR=(1,2,3)
if A[0]=='BANDS':
    a=ARMS[0]; MM=[mine(s) for s in DR]; UM=usual(None,True); OO=[oursat(a,s+9) for s in DR]; UO=usual(OO[0],False)
    for m in MM: m['f'],m['near']=aside_(m,UM)
    for o in OO: o['f'],o['near']=aside_(o,UO)
    if len(A)>2 and A[2]=='PKL': MM[0].drop(columns=[c for c in ('fid',) if c in MM[0]]).to_pickle('/root/w/m664.pkl')
    N=len(MM[0]); CON=np.zeros((6,5))
    def row(sel,keep=None):
        out=[]
        for k in range(5):
            r=[]
            for m,o in zip(MM,OO): x=m[sel(m)&(m.f>=F5[k])&(m.f<F5[k+1])]; y=o[sel(o)&(o.f>=F5[k])&(o.f<F5[k+1])]; r.append((*sh(x,y),gerr(x,'thru'),100*np.sqrt(y.thru.mean()*(1-y.thru.mean())/len(y)),len(x)))
            r=np.mean(r,0); out.append('%5.1f %5.1f %+6.1f (%.1f)'%(r[0],r[1],r[1]-r[0],np.hypot(r[2],r[3]))); 
            if keep is not None: CON[keep,k]=r[4]/N*10*(r[1]-r[0])
        return ' | '.join(out)
    print('%s: MLB ours less(error), of 100, by feet 0-3 | 3-6 | 6-10 | 10-15 | 15+. low balls MLB %d, ours %d'%(a,N,len(OO[0])))
    for i,(l,h) in enumerate(LB): print('  %-7s %4.1f of 100: '%(LN[i],100*ins(MM[0],l,h).mean()),row(lambda z:ins(z,l,h),i))
    print('under 3 degrees, by speed'); 
    for i,(l,h) in enumerate(EB): print('  %-7s'%EN[i],row(lambda z:ins(z,-91,3)&(z.ev>=l)&(z.ev<h)))
    print('5 to 10 degrees, by speed'); 
    for i,(l,h) in enumerate(EB[1:]): print('  %-7s'%EN[i+1],row(lambda z:ins(z,5,10)&(z.ev>=l)&(z.ev<h)))
    print('what each box is worth, ours less MLB, of 1,000 low balls (rows launch, columns feet; last: the row)'); 
    for i in range(6): print('  %-7s'%LN[i],' '.join('%+5.1f'%v for v in CON[i]),'| %+5.1f'%CON[i].sum())
    print('  all    ',' '.join('%+5.1f'%v for v in CON.sum(0)),'| %+5.1f'%CON.sum())
    print('by year 2024 2025 2026: near 0-10 ft; far 10+ : under 3 degrees; 3 to 10')
    for y in (2024,2025,2026):
        q=[]
        for l,h in ((-91,3),(3,10)):
            for u,v in ((0,10),(10,99)): r=[]; [r.append((lambda x,y_:(lambda s:1000*len(x)/(m.y==y).sum()*(s[1]-s[0])/100)(sh(x,y_)))(m[(m.y==y)&ins(m,l,h)&(m.f>=u)&(m.f<v)],o[ins(o,l,h)&(o.f>=u)&(o.f<v)])) for m,o in zip(MM,OO)]; q.append(np.mean(r))
        print('  %d  near %+.1f far %+.1f ; near %+.1f far %+.1f'%(y,*q))
if A[0]=='LEVEL':   # dir7.py's ruler (direction, nobody charged), by launch
    MM=[mine(s) for s in DR]
    for a in ARMS:
        OO=[oursat(a,s+9) for s in DR]; t=[level(m,o,B=20 if s==0 else 0)[:2] for s,(m,o) in enumerate(zip(MM,OO))]; yr=[np.mean([level(m[m.y==y],o)[0] for m,o in zip(MM,OO)]) for y in (2024,2025,2026)]; print('%s: all %+.1f (%.1f) by year %s'%(a,np.mean([x[0] for x in t]),t[0][1],' '.join('%+.1f'%v for v in yr)))
        for i,(l,h) in enumerate(LB):
            c=lambda z:z[ins(z,l,h)]; r=[level(c(m),c(o),B=20 if s==0 else 0)[:2] for s,(m,o) in enumerate(zip(MM,OO))]; w=ins(MM[0],l,h).mean(); print('  %-7s %4.1f of 100 balls: MLB through %5.1f of 100, ours less %+5.1f (%.1f); worth %+5.1f (%.1f) of 1,000 | by year %s'%(LN[i],100*w,100*c(MM[0]).thru.mean(),np.mean([x[0] for x in r])/10,r[0][1]/10,w*np.mean([x[0] for x in r]),w*r[0][1],' '.join('%+.1f'%(w*np.mean([level(c(m[m.y==y]),c(o))[0] for m,o in zip(MM,OO)])) for y in (2024,2025,2026))))
