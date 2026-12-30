# 7b2f21 (690): short's place, his low balls, all hard low balls by strip; and, chosen after rows were seen: feet on MLB's mix of men, width inside one man's balls, chops over the pitcher.   python3 -I -W ignore after21.py
import os,sys,json; H=os.path.dirname(os.path.abspath(sys.argv[0])); sys.argv=[sys.argv[0],'0']; exec(open(H+'/part1.py').read())
print('A. chops -65 to -51 by speed: ours median, on MLB\'s who, MLB | 10 50 90 of the pitcher\'s: MLB, ours; third\'s | ball over the pitcher in time: of 100 not his; the ball\'s lowest there (ft), feet from home')
for l,s in CE[:12]:
    d=cut(A,l,s); d=d[d.who>=0]; x=cut(M,l,s); x=x[x.man<=6]; q=d.who+1; w=q.map(x.man.value_counts(normalize=True)/q.value_counts(normalize=True)).fillna(0).values; i=np.argsort(d.r.values); c=np.cumsum(w[i]); r=np.interp(np.array([.1,.5,.9])*c[-1],c,d.r.values[i]) if c[-1]>0 else [0]*3
    n=d[d.who!=0]; ov=n[(n.ov>0)&(n.low>n.top)]; z=lambda v:P(v) if len(v)>25 else '-'
    print(' %-8s%-4s %s > %s; %s | %s; %s | %s; %s | %.0f; %.1f; %.0f'%(l[2],s[2],P(d.r),' '.join('%.0f'%v for v in r),P(x.r),z(x.r[x.man==1]),z(d.r[d.who==0]),z(x.r[x.man==5]),z(d.r[d.who==4]),100*len(ov)/max(1,len(n)),ov.low.median(),ov.ov_r.median()), '| in time and under it, not his: %.0f'%(100*((n.ov>0)&(n.low<=n.top)).mean()))
q=pd.concat([pd.DataFrame(np.fromfile('/root/w/s21/t5-%d.f32.q'%s,'f4').reshape(-1,40)[:,:15].astype(float),columns='ev la L px code who past inf mx my mt ox oy ot side'.split()).assign(y=s) for s in S],ignore_index=True)
q['man']=q.who+1; X=np.where(q.inf>=0,q.mx,q.ox); Z=np.where(q.inf>=0,q.my,q.oy); X=np.where(q.who>=6,q.ox,X); Z=np.where(q.who>=6,q.oy,Z); q['g']=np.where((X==0)&(Z==0),np.degrees(np.arcsin(q.side/55)),np.degrees(np.arctan2(X,Z))); print('low balls caught in the air (no place; their line at 55 ft is used): %.1f of 100'%(100*((X==0)&(Z==0)).mean())); lo=m[(m.la<10)]; 
def strips(nm,fm,fo,base):
    MM,OO=lo[(lo.L==0)&base(lo)],q[(q.L==0)&base(q)]; print(nm,'(of 1,000 such balls: %d, %d)'%(len(MM),len(OO))); t=[]
    for a in range(-30,20,5):
        v=[1000*(fm(MM[MM.y==y])&MM[MM.y==y].g.between(a,a+4.999)).mean() for y in Y]; u=1000*(fo(OO)&OO.g.between(a,a+4.999)).mean(); p=np.mean(v); t.append('%d: %.0f (%s) %.0f x%.2f'%(a,p,' '.join('%.0f'%k for k in v),u,u/max(p,.1)))
    print('   '+' | '.join(t))
al=lambda d:d.man>-9; ss=lambda d:d.man==6
print('B. right-handers'); strips('all low balls 95 up, whoever had them',al,al,lambda d:d.ev>=95); strips('all low balls 85 to 95',al,al,lambda d:d.ev.between(85,94.99)); strips('outfield had, 95 up',lambda d:d.man>=7,lambda d:d.man>=7,lambda d:d.ev>=95); strips('launch 5 to 10, 95 up, all',al,al,lambda d:(d.ev>=95)&(d.la>=5))
for a,b_ in ((0,75),(75,85),(85,95),(95,130)): strips('short had, %d to %d'%(a,b_),ss,ss,lambda d:(d.ev>=a)&(d.ev<b_))
L=[]
for f in sorted(glob.glob('/root/w/oaa/*.json')):
    for v in json.load(open(f)):
        if str(v.get('target_id'))=='6' and v.get('resp_bat_side')=='R': L.append([v.get(k) for k in ('year','intercept_fielder_starting_position_x','intercept_fielder_starting_position_y')]+[v.get('runner_on_1b',v.get('on_1b'))])
if 1: ks=[k for k in v if 'run' in k or 'base' in k or 'on_' in k or 'time' in k]; print('C. list columns on runners or time:',ks)
T=pd.DataFrame(L,columns='y x z b'.split()).astype(float); T=T[T.x.notna()]; T['x']+=7; T['z']-=6.5; c=rows('c',8,'ev la L who x z on n'.split()); c=c[c.L==0]
def st(d): g=np.degrees(np.arctan2(d.x,d.z)); r=np.hypot(d.x,d.z); return 'n %d degrees %.1f (sd %.1f; %s) depth %.0f (sd %.1f; %s)'%(len(d),g.mean(),g.std(),P1(g),r.mean(),r.std(),P(r))
P1=lambda x:' '.join('%.1f'%v for v in np.percentile(x,[10,50,90]))
for y in Y: print('  MLB %d'%y,st(T[T.y==y]))
print('  MLB, his plays',st(T)); print('  ours, all low balls',st(c)); print('  ours, his balls',st(c[c.who==5])); print('  ours, his or to left or center',st(c[c.who.isin([5,6,7])]))
for k,n in ((0,'empty'),(1,'first'),(2,'other')): print('  ours, %s'%n,st(c[c.on==k]))
