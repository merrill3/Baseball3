# 7b2f54, 1b on the plays the rule is used for: tracked, joined, launch under 10, had by the man. Chosen on 2024.   python3 -I -W ignore low1b.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib54 import *
m=prep(M(),1); t=had(m).copy(); print('low balls had and tracked %d (of %d had); way %s'%(len(t),m.man.between(3,6).sum(),t.way.value_counts().to_dict()))
t['mark']=t.way.map({'In':0,'Lateral-3B':1,'Lateral-1B':1,'Back':2}).astype(int); mk=t.mark.values; an,i,a,d=geo(t.sx,t.sy,t.tx,t.ty); tr=(t.y==2024).values; same=d<1
hd=np.degrees(np.arctan2(t.tx-t.sx,-(t.ty-t.sy))).values
print('same square %.3f: marks %s'%(same.mean(),np.round(np.bincount(mk[same],minlength=3)/same.sum(),3)))
for p,n in FOUR:
    for nm,h in (('abs',hd),('home',np.degrees(np.arctan2(a,i)))):
        k=(t.man.values==p)&(d>=14); print('  %-6s %-4s'%(n,nm),' '.join('%d:%d/%d/%d(%d)'%(c,*(100*np.bincount(mk[q],minlength=3)/q.sum()).round(),q.sum()) for c in range(-180,180,20) for q in [k&(h>=c)&(h<c+20)] if q.sum()>150))
S=int(np.bincount(mk[same&tr],minlength=3).argmax()); L=[]
for c in range(20,90,5):
    for b in range(95,181,5): L.append((np.mean((np.where(same,S,np.where(an<c,0,np.where(an>b,2,1)))==mk)[tr]),c,b))
L.sort(reverse=True); print('one angle, best on 2024:',[(round(100*x,1),c,b) for x,c,b in L[:4]]); R=dict(cut=L[0][1],behind=L[0][2],same=S); json.dump(R,open(OUT+'rule.json','w'))
ok=rule(t.sx,t.sy,t.tx,t.ty,R)==mk; m2=rule(t.sx,t.sy,t.tx,t.ty,R); q=lambda o:' '.join('%d %.1f'%(y,100*o[(t.y==y).values].mean()) for y in (2024,2025,2026))+' | '+' '.join('%s %.1f'%(n,100*o[(t.man==p).values].mean()) for p,n in FOUR)+' | '+' '.join('%s %.1f'%(s,100*o[((t.ev>=x)&(t.ev<z)).values].mean()) for s,x,z in SP)
print('right:',q(ok)); print('front or not:',q((m2==0)==(mk==0)))
c=max((np.mean(((i>=c)==(mk==0))[tr]),c) for c in range(-5,31)); print('feet in, at least %d: front or not'%c[1],q((i>=c[1])==(mk==0)))
c=max((np.mean((((i>=c)&(i>=k*np.abs(a)))==(mk==0))[tr]),c,k) for c in range(0,21,2) for k in (0,.1,.2,.3,.5,.7,1)); print('feet in at least %d and at least %.1f of the feet across:'%c[1:],q(((i>=c[1])&(i>=c[2]*np.abs(a)))==(mk==0)))
for p,n in FOUR: print('  %-6s front: '%n+' | '.join('%s mark %.3f rule %.3f'%(s,(mk[k]==0).mean(),(m2[k]==0).mean()) for s,x,z in SP for k in [((t.man==p)&(t.ev>=x)&(t.ev<z)).values]))
