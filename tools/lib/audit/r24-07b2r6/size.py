# 7b2r6 part 1: the clock sized again on MLB's plays, catches as read and at the glove; each year alone.   python3 -W ignore size.py > out/size.txt
from joint import *
YS={'2024':(2024,),'2025':(2025,),'2024-25':(2024,2025),'2026':(2026,),'all three':(2024,2025,2026)}; MORE=FREE+('S3','U3','one3')
def one(a):
    y,g=a; f,x=DATA[g]; Y=YS[y]; j=J(f[f.y.isin(Y)],x[x.y.isin(Y)],(.125,.399) if y=='2026' else (.144,.4375)); s=solve(j); t=solve(j,MORE); return a,j.np,s,t,j.rates(s[0]),j.rates(N0),j.ll(N0).sum()
if __name__=='__main__':
    H_=mlbhit(); DATA={g:(mlbfly(g),H_) for g in (False,True)}; a,b=DATA[False][0],DATA[True][0]; print('catches moved in: middle %.1f ft; third to home %+.3f s to spare, second to third %+.3f'%(np.median(np.hypot(a.x,a.y_)-np.hypot(b.x,b.y_)),*[((b.m0+.45*b.ramp)-(a.m0+.45*a.ramp))[a.to==t].mean() for t in (4,3)]))
    with Pool(4) as p: R={q[0]:q for q in p.map(one,[(y,g) for y in YS for g in (False,True)],1)}
    pickle.dump({k:(v[2][:3],v[3][:3]) for k,v in R.items()},open('/root/w9/size632.pkl','wb'))
    print('in js/: '+' '.join('%s %.2f'%(k,N0[k]) for k in FREE))
    for y in YS:
        for g in (False,True): _,n,s,t,_,_,l0=R[y,g]; print('%-9s %-9s [%d] '%(y,'glove' if g else 'as read',n)+fmt(s[0],s[2],FREE)+' | %.1f points over js/'%(s[1]-l0)); print('%33s with third\'s own: '%''+fmt(t[0],t[2],MORE)+' | %+.1f points'%(t[1]-s[1]))
        a,b=R[y,False][2],R[y,True][2]; print('%22s glove less as read, in its errors: '%''+' '.join('%s %+.3f (%.1f)'%(k,b[0][k]-a[0][k],(b[0][k]-a[0][k])/b[2][k]) for k in FREE)+'\n%22s glove less js/, in its errors: '%''+' '.join('%s %+.3f (%.1f)'%(k,b[0][k]-(N0[k] if k!='S' else .337),(b[0][k]-(N0[k] if k!='S' else .337))/b[2][k]) for k in FREE))
    for y in ('2024-25','2026'):
        print(y+': MLB | js/ on catches as read, at the glove | fitted at the glove; tries, outs of 100 tries')
        for k in R[y,True][4]: q,u,v=R[y,False][5][k],R[y,True][5][k],R[y,True][4][k]; print('  %-26s %5.1f %4.1f | %5.1f %4.1f, %5.1f %4.1f | %5.1f %4.1f [%d]'%(k,*v[:2],*q[2:4],*u[2:4],*v[2:5]))
    C=R['2024-25',True][2][3]; c=C/np.sqrt(np.outer(np.diag(C),np.diag(C))); print('how they move together (glove, 24-25): '+' | '.join('%s '%FREE[i]+' '.join('%+.2f'%x for x in c[i]) for i in range(7)))
