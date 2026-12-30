# 7b2f19 (685), part 2: how far a slow ball goes.   python3 -I -W ignore part2.py [ARM]
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib19 import *
M=mlb(); O=ours(*sys.argv[1:2]); M['r']=np.hypot(M.x,M.yy); O['man']=O.who.astype(int)+1; O['r']=np.where(O.inf>=0,np.hypot(O.mx,O.my),np.where(O.oy!=0,np.hypot(O.ox,O.oy),np.nan))
EB=[30,40,50,60]; EN=['<30','30','40','50','60']; LB=[-20,-5]; LN=['<-20','-20:-5','-5:10']; MA=['','P','C','1B','2B','3B','SS','OF']; Q=[10,25,50,75,90]
pc=lambda v:' '.join('%.0f'%x for x in np.percentile(v,Q)) if len(v)>=30 else '-'
for d in (M,O): d['e']=np.where(d.ev<70,np.digitize(d.ev,EB),9); d['l']=np.digitize(d.la,LB); d['m']=np.minimum(d.man,7)
j=None
if os.path.exists('/root/w/j.pkl'):
    j=pd.read_pickle('/root/w/j.pkl'); j=j[(j.launch_angle<10)&(j.launch_speed<70)]; tr=np.hypot(j.ix,j.iy); wr=np.hypot((j.hc_x-126)*2.375,(205-j.hc_y)*2.375); j=j.assign(tr=tr,wr=wr,e=np.digitize(j.launch_speed,EB),l=np.digitize(j.launch_angle,LB))
    print('tracked less written feet, infielders, under 70 mph: '+' | '.join('%s n %d written %s, tracked %s'%(MA[p],(j.pos==p).sum(),pc(wr[j.pos==p]),pc(tr[j.pos==p])) for p in (3,4,5,6)))
s,t=M[M.e<9],O[O.e<9]
print('1. FEET FROM HOME WHERE IT IS HAD, 10 25 50 75 90: MLB (as written; medians by year) || ours'); 
for m in (0,2,1,5,3,7):
    for e in range(5):
        for l in ((3,) if m else (0,1,2)):
            c=lambda d:d[(d.e==e)&((d.l==l)|(l==3))&((d.m==m)|(m==0))&d.r.notna()]; a,b=c(s),c(t)
            if max(len(a),len(b))<30: continue
            q=j[(j.pos==m)&(j.e==e)&(j.hit==0)] if j is not None and m in (3,5) else []
            print(' %-3s %-3s %-6s n %4d %s (%s)%s || %4d %s'%(MA[m] or 'all',EN[e],LN[l] if l<3 else 'any',len(a),pc(a.r),' '.join('%.0f'%a.r[a.y==y].median() for y in YRS),' tracked %s'%pc(q.tr) if len(q) else '',len(b),pc(b.r)))
print(' who has it, of 100: MLB/ours'); [print(' %-3s '%EN[e]+' '.join('%s %.0f/%.0f'%(MA[m],100*(s.m[s.e==e]==m).mean(),100*(t.m[t.e==e]==m).mean()) for m in range(1,8))+' | hits %.1f (%s)/%.1f'%(100*s.hit[s.e==e].mean(),' '.join('%.0f'%(100*s.hit[(s.e==e)&(s.y==y)].mean()) for y in YRS),100*t.hit[t.e==e].mean())) for e in range(5)]
print('2. OURS UNTOUCHED: end, feet | speed (ft/s) at 14 30 60 90 ft, medians, [10th 90th at 14] | gone past 30, 90 ft, of 100 | then with no push at the first bounce, later, at all: end, medians; speed at 14 with none')
for e in range(5):
    for l in (0,1,2):
        b=t[(t.e==e)&(t.l==l)]
        if len(b)>=30: print(' %-3s %-6s n %4d end %s | %s [%s] | %.0f %.0f | %.0f %.0f %.0f; %.0f'%(EN[e],LN[l],len(b),pc(b.end),' '.join('%.0f'%b[c].median() for c in ('s14','s30','s60','s90')),' '.join('%.0f'%x for x in np.percentile(b.s14,[10,90])),100*(b.end>30).mean(),100*(b.end>90).mean(),b.e1.median(),b.e2.median(),b.e3.median(),b.s3.median()))
print('3. HOW MANY, of 1,000 low balls (years) / ours; chops (under -15)')
F=[0,30,40,50,60,70,80,90,100,130]
for nm,a,b in (('low',M,O),('chops',M[M.la<-15],O[O.la<-15.5])):
    for i in range(9):
        f=lambda d,w:1000*((d.ev>=F[i])&(d.ev<F[i+1])).sum()/len(w); print(' %-5s %3d %.1f (%s) %.1f x%.2f'%(nm,F[i],f(a,M),' '.join('%.1f'%f(a[a.y==y],M[M.y==y]) for y in YRS),f(b,O),f(b,O)/max(1e-9,f(a,M))),end=' |' if i%3<2 else '\n')
c=M.groupby(['y',M.la.round().astype(int),(M.ev*10).round().astype(int)]).size().rename_axis(['y','la','v']).reset_index(name='n'); D={(r.y,r.la,r.v):r.n for r in c.itertuples()}; fl={k for k,n in D.items() if n>=8 and n>6*np.mean([D.get((k[0],k[1],k[2]+i),0) for i in range(-10,11) if i])}
M['fill']=[z in fl for z in zip(M.y,M.la.round().astype(int),(M.ev*10).round().astype(int))]
print(' filled in: %d stock pairs; of 100: '%len(fl)+', '.join('%s %.1f'%(n,100*M.fill[k].mean()) for n,k in (('all low',M.ev>0),('under 50',M.ev<50),('50 to 70',(M.ev>=50)&(M.ev<70)),('chops under 50',(M.ev<50)&(M.la<-15))))+'; most common pair under 70: n %d'%c.n[c.v<700].max())
for nm,z in (('low',-99),('chops',1)):
    a=M[(M.la<-15)|(z<0)]; b=O[(O.la<-15.5)|(z<0)]; g=lambda d,w,lo,hi:1000*((d.ev>=lo)&(d.ev<hi)).sum()/len(w); print(' %s under 50: MLB %.1f (%s), ours %.1f x%.2f; 20 to 50 only: %.1f, %.1f'%(nm,g(a,M,0,50),' '.join('%.1f'%g(a[a.y==y],M[M.y==y],0,50) for y in YRS),g(b,O,0,50),g(b,O,0,50)/g(a,M,0,50),g(a,M,20.05,50),g(b,O,20.05,50)))
print('4. THE BALL OR THE MEN, at 14 ft')
w=M[(M.m==2)&(M.ev<70)&M.r.notna()]; o=O[(O.ev<70)]; ch=o[o.la<-15.5]; tq=ch.tc.median(); print(' MLB catcher has %d under 70 mph: feet %s, exit %s, launch %s, outs %.0f of 100'%(len(w),pc(w.r),pc(w.ev),pc(w.la),100*(1-w.hit.mean())))
sp=pd.concat([pd.read_csv('/root/w/sprint-%d.csv'%y,encoding='utf-8-sig') for y in YRS]); h=sp.hp_to_1b.dropna(); thr=np.hypot(63.6,63.6-14)
for n,fs in (('quickest',0),('slowest',.2)):
    a=tq+fs; print(' his seconds to a ball 14 ft out (%s first step) %.2f: the ball may do at most %.1f ft/s at 14 ft; + release .65/1.10 + throw of %.0f ft at 75 mph %.2f = %.2f/%.2f; batters %.2f %.2f %.2f'%(n,a,14/a,thr,thr/110,a+.65+thr/110,a+1.1+thr/110,*np.percentile(h,[10,50,90])))
for e in range(5):
    b=ch[ch.e==e]; print(' ours, chops %-3s n %d: at 14 ft %s ft/s, there at %.2f s (median); when he gets there it is %s ft out; within 17 ft then: %.1f of 100; of all, never past 17: %.1f'%(EN[e],len(b),pc(b.s14),b.t14[b.t14>0].median(),pc(b.atc),100*(b.atc<=17).mean(),100*(b.end<=17).mean()))
print('5. FIRST BOUNCE OR AFTER, ours, chops: forward speed in, down, spin\'s rim speed, out (medians); pushed forward (of 100); at 14 ft; with no push at the first bounce, at all')
for e in range(5):
    b=ch[(ch.e==e)&(ch.b1<14)]; print(' %-3s n %d in %.0f down %.0f rim %.0f out %.0f; pushed %.0f; s14 %.0f -> %.0f -> %.0f; bounces by 30 ft %.1f; need %.0f'%(EN[e],len(b),b.vin.median(),b.down.median(),b.rim.median(),b.von.median(),100*(b.von>b.vin).mean(),b.s14.median(),b.s1.median(),b.s3.median(),b.nb.mean(),14/tq))
