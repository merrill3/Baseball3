# 7b2f54, parts 1a, 1b: Savant's mark by man, speed, state; feet to the ball; the rule behind the mark.   python3 -I -W ignore part1ab.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
t=T(); print('tracked plays %d; marks: %s; no mark %d'%(len(t),t.way.value_counts().to_dict(),t.mark.isna().sum())); F=open(OUT+'part1a.txt','w')
t=t[t.mark.notna()&t.ev.notna()]; yy=lambda d,f:[f(d[d.y==y]) for y in (2024,2025,2026)]
def mk(d,w,c): v=yy(d.assign(w_=w),lambda q:np.average(q[c]==0,weights=q.w_)); p=np.average(d[c]==0,weights=w); return p,max(np.sqrt(p*(1-p)/(w.sum()**2/(w**2).sum())),np.std(v,ddof=1)/3**.5),v
def rows(d,w,nm,show,c='mark'):
    for p,n in FOUR:
        for s,a,b in SP+[('all',0,200)]:
            k=((d.man==p)&(d.ev>=a)&(d.ev<b)).values&(w>0); x,v=d[k],w[k]; f=mk(x,v,c); side=np.average(x[c]==1,weights=v); q=lambda g:' '.join('%.0f'%z for z in wq(x.ft.values[g],v[g],(10,25,50,75,90)))
            fr_=(x[c]==0).values; z='%s %-6s %-5s n %6d front %.3f (%s) e%.3f side %.3f behind %.3f | feet all %s (50th %s) | feet when in front %s'%(nm,n,s,len(x),f[0],' '.join('%.3f'%i for i in f[2]),f[1],side,1-f[0]-side,q(np.ones(len(x),bool)),' '.join('%.0f'%wq(x.ft.values[x.y==y],v[x.y==y],(50,))[0] for y in (2024,2025,2026)),q(fr_)); print(z,file=F)
            if show and s!='all': print(z[:z.index(' (50th')] if 0 else z)
rows(t,np.ones(len(t)),'every',True)
# 1b
an,i,a,d=geo(t.sx,t.sy,t.hx,t.hz); mrk=t.mark.values; same=d<1; print('\nstart and meeting on one square: %.1f of 100; their marks %s'%(100*same.mean(),np.round(np.bincount(mrk[same].astype(int),minlength=3)/same.sum(),3)))
tr=(t.y==2024).values; S=int(np.bincount(mrk[same&tr].astype(int),minlength=3).argmax()); L=[]
for c in range(20,85,5):
    for b in range(100,165,5): L.append((np.mean((np.where(same,S,np.where(an<c,0,np.where(an>b,2,1)))==mrk)[tr]),c,b))
L.sort(reverse=True); print('best on 2024:',[(round(100*x,1),c,b) for x,c,b in L[:4]]); R=dict(cut=L[0][1],behind=L[0][2],same=S); json.dump(R,open(OUT+'rule.json','w'))
m2=rule(t.sx,t.sy,t.hx,t.hz,R); ok=m2==mrk; print('right of 100: '+' '.join('%d %.1f'%(y,100*ok[(t.y==y).values].mean()) for y in (2024,2025,2026))+' | by man '+' '.join('%s %.1f'%(n,100*ok[(t.man==p).values].mean()) for p,n in FOUR)+' | by speed '+' '.join('%s %.1f'%(s,100*ok[((t.ev>=a_)&(t.ev<b_)).values].mean()) for s,a_,b_ in SP))
print('told front: truly front %.3f; truly front told front %.3f'%((mrk[m2==0]==0).mean(),(m2[mrk==0]==0).mean()))
print('feet in, a cut: best',max((round(100*np.mean(((i>=c)==(mrk==0))[tr]),1),c) for c in range(0,31,1)),'| front or not by the angle: %.1f'%(100*np.mean((m2==0)==(mrk==0))))
print('share marked front by the angle, 10 degrees a step:',' '.join('%d:%.2f'%(c,np.mean(mrk[(an>=c)&(an<c+10)&~same]==0)) for c in range(0,100,10)))
far=d>=30; print('only plays 30 ft or more on the squares: right %.1f; share front by 5 degrees: %s'%(100*ok[far].mean(),' '.join('%d:%.2f'%(c,np.mean(mrk[(an>=c)&(an<c+5)&far]==0)) for c in range(20,80,5))))
t['mark2']=m2; print('front by the rule, every play:'); 
for p,n in FOUR: print('  %-6s %s'%(n,' '.join('%s %.3f (mark %.3f)'%(s,(m2[k]==0).mean(),(mrk[k]==0).mean()) for s,a_,b_ in SP for k in [((t.man==p)&(t.ev>=a_)&(t.ev<b_)).values])))
print('feet: whole-feet column against the squares, mean of the difference %.1f, correlation %.3f'%((t.ft-d).mean(),np.corrcoef(t.ft.fillna(0),d)[0,1]))
