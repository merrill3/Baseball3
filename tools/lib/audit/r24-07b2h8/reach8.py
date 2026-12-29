# 7b2h8, part 5: what one change to one man would have to be, under "no push", for MLB's hits when he has it, and for his share: fitted on 2024, read on 2025 and 2026 (chops under -30, 30 to 70 mph; the pitcher's to 95).   python3 -I -W ignore reach8.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
M=real(); S9='/root/w/sprint-%d.csv'
print('MEASURED on these men by MLB (Savant): sprint speed, ft/s, 10 25 50 75 90, by season')
for p in ('C','P'):
    for y in YS: d=pd.read_csv(S9%y,encoding='utf-8-sig'); d=d[(d.position==p)&(d.competitive_runs>=10)]; print('   %s %d: %s (%d)'%(p,y,pc(d.sprint_speed,'%4.1f',10),len(d)))
def st(d,p,y=None):   # share, hits when he has it, all hits, slope on the batter's speed
    d=d if y is None else d[d.y==y]; d=d[d.band<(4 if p==2 else 6)]; h=d[d.pos==p]; q=h.dropna(subset=['v']); a=q.v-q.v.mean(); sl=100*(a*q.hit).sum()/max(1e-9,(a*a).sum()); return 100*len(h)/len(d),100*h.hit.mean() if len(h) else np.nan,100*d.hit.mean(),sl,len(h)
L=dict(late=(0,.2,.4,.6,.8,1.),pace=(1,.9,.8,.7,.6,.5),pick=(0,.2,.4,.6,.8,1.)); D={}
for p in 'CP':
    for w,V in L.items():
        for v in V[1:]: D[p,w,v]=toss('N%s%s%d-v'%(p,w,round(10*v)))
D0=toss('wN-v')
def solve(xs,ys,t):   # where the line through the arms first crosses t; nan if it never does
    for i in range(len(xs)-1):
        if (ys[i]-t)*(ys[i+1]-t)<=0 and ys[i]!=ys[i+1]: return xs[i]+(t-ys[i])*(xs[i+1]-xs[i])/(ys[i+1]-ys[i])
    return np.nan
for p,k in (('C',2),('P',1)):
    print('\n%s: MLB share, hits when he has it (balls), slope on the batter\'s speed: '%p+' | '.join('%d %.1f, %.1f (%d), %.1f'%((y,)+tuple(np.array(st(M,k,y))[[0,1,4,3]])) for y in YS)); print('   no push as it is: '+' | '.join('%d %.1f, %.1f, %.1f'%((y,)+tuple(np.array(st(D0,k,y))[[0,1,3]])) for y in YS))
    for w,V in L.items():
        T={y:np.array([st(D0,k,y)]+[st(D[p,w,v],k,y) for v in V[1:]]) for y in YS}; print('   %-4s at %s: share, 2024 %s; hits, 2024 %s; chops\' hits in all, 2024 %s (MLB %.1f)'%(w,' '.join('%g'%v for v in V),f0(T[2024][:,0],'%4.1f'),f0(T[2024][:,1],'%4.1f'),f0(T[2024][:,2],'%4.1f'),st(M,k,2024)[2]))
        for nm,c in (('his hits',1),('his share',0)):
            m=st(M,k,2024); e=np.sqrt(m[c]*(100-m[c])/(m[4] if c else (M.y.eq(2024)&(M.band<(4 if k==2 else 6))).sum())); x=[solve(V,T[2024][:,c],m[c]+z*e) for z in (0,-1,1)]
            if x[0]!=x[0]: print('      for %s: no value in reach'%nm); continue
            r=[[np.interp(x[0],V if w!='pace' else V[::-1],T[y][:,j] if w!='pace' else T[y][::-1,j]) for j in range(4)] for y in YS]
            print('      for %-9s %.2f (one error: %.2f to %.2f). Read at it, ours (MLB): '%(nm,*x)+' | '.join('%d share %.1f (%.1f) hits %.1f (%.1f) all %.1f (%.1f) slope %.1f (%.1f)'%(y,a[0],b[0],a[1],b[1],a[2],b[2],a[3],b[3]) for y,a,b in zip(YS,r,[st(M,k,y) for y in YS])))
