# 7b2h (553): the outfield's rows by exit speed, on MLB's own balls an outfielder had: where and when ours has them; how often the batter takes second (MLB, ours) and the seconds ours is too soon (+) or too late (-); 548's bands at the lines by exit speed; triples; Savant's plays behind a single.   python3 -W ignore out.py ARM ..      (field.sh COPY ARM .. first; plays.pkl from years_join.py on six.f32 = the base's)
import sys,os,shutil; N=sys.argv[1:]; sys.argv=['x']; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2f2-turn'); from lib48 import *; import lib as Z
SP=(30.,120.,0.,.5); EV=((60,75),(75,85),(85,95),(95,105),(105,125)); LINE=[(1,-46,-42),(1,-42,-38),(1,38,42),(1,42,46),(0,-46,-42),(0,-42,-38),(0,38,42),(0,42,46)]
def T_(d,b): gx,gy=d.x-d.sx,d.yy-d.sy; hx,hy=BS[b][0]-d.x,BS[b][1]-d.yy; return np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1)))
def add(d): return -(.5-.3*d.charged.values)+SP[2]+(SP[3]-SP[2])*share(T_(d,2).values,*SP[:2])
def get(n):
    for a,b in (('il','pl'),('ih','ph')):
        shutil.copy('/root/w/t/%s-%s.f32'%(a,n),'/root/w/t/%s.f32'%a); shutil.copy('/root/w/t/%s-%s.f32'%(b,n),'/root/w/t/%s.f32'%b)
    L,U=Z.load(),Z.load('ih','hh'); L['m2']=L.m2+add(L); U['m2']=U.m2+add(U); return L,U
r=lambda v,k='%3.0f':' '.join(k%x if x==x else '  .' for x in v); up=lambda d:100*d.h[d.h>0].gt(1).mean() if (d.h>0).sum()>=25 else np.nan
two=lambda d:100*np.average(Z.pr(d.m2.values,0,0),weights=1-d.pc.values) if len(d)>=40 else np.nan
D={n:get(n) for n in N}; L0=D[N[0]][0]; cut=lambda d,e:d[(d.ev>=e[0])&(d.ev<e[1])]
print('A. Low balls (launch under 14) that went to MLB\'s outfielders, bases empty or a man on first: where ours has them, feet from home 10 25 50 75 90; seconds 10 25 50 75 90; past 125 ft at (s, middle). MLB\'s written place (not trusted for depth) first')
for e in EV:
    print(' %d to %d mph'%e); q=cut(L0,e); q=q[q.h>0].drop_duplicates('i'); print('   MLB, written  %s   (%d hits)'%(r(np.percentile(q.far,[10,25,50,75,90])),len(q)))
    for n in N: q=cut(D[n][0],e); q=q[q.pc<.5]; print('   %-9s     %s | %s | %.2f'%(n,r(np.percentile(q.far0,[10,25,50,75,90])),r(np.percentile(q.t,[10,25,50,75,90]),'%5.2f'),q.t125.median()))
print('\nB. Batters to second of 100 hits, low balls, bases empty: MLB, then ours; (seconds late, error). + ours has it too soon')
G=(('all',lambda d:d),('lines, 38 up',lambda d:d[d.p.abs()>=38]),('32 to 38',lambda d:d[d.p.abs().between(32,38)]),('gaps, 12 to 24',lambda d:d[d.p.abs().between(12,24)]),('center',lambda d:d[d.p.abs()<12]))
for g,f in G:
    for e in EV:
        o=' %-15s %3d-%3d '%(g,*e); q0=None
        for n in N:
            d=f(cut(D[n][0],e)); d=d[d.b==0]; z=Z.late(d)
            if q0 is None: q0=1; o+='MLB %3.0f (%d) |'%(up(d.drop_duplicates('i')),(d.drop_duplicates('i').h>0).sum())
            o+=' %-7s %3.0f %+5.2f (%.2f) |'%(n,z[2],z[0],z[1]) if z[0]==z[0] else ' %-7s   .               |'%n
        print(o)
print('\nC. 548\'s eight bands (right-handers -46 -42 38 42; left-handers), of 100: MLB; ours less MLB, by exit speed; mean miss')
for e in ((-1,999),)+EV[1:]:
    q=lambda d:[(lambda x:x[(x.p>=a)&(x.p<b)&(x.b==0)&(x.R==bool(R))])(cut(d,e)) for R,a,b in LINE]; m=np.array([up(x.drop_duplicates('i')) for x in q(L0)]); print(' %3d-%3d MLB     '%e,r(m))
    for n in N: v=np.array([two(x) for x in q(D[n][0])])-m; print('         %-8s'%n,r(v,'%+3.0f'),'| %.1f'%np.nanmean(abs(v)))
print('\nD. the rest of 548\'s row: low: left gap, center, right gap, -38, 32 | 14 to 28: line, gap, gap, line | triples of 100: left line, gaps, right line')
GG=[(-24,-12),(-12,12),(12,24),(-38,-32),(32,38)]; HB=[(-47,-38),(-24,-12),(12,24),(38,47)]; T3=[(-47,-38),(-24,24),(38,47)]; P=lambda d,a,b:d[(d.p>=a)&(d.p<b)&(d.b==0)]; tri=lambda d:100*d.h[d.h>0].eq(3).mean()
one=lambda d:d.drop_duplicates('i'); print('   MLB      ',r([up(P(one(L0),*t)) for t in GG]),'|',r([up(P(one(D[N[0]][1]),*t)) for t in HB]),'|',r([tri(P(one(L0),*t)) for t in T3],'%4.1f'))
for n in N: l,u=D[n]; print('   %-9s'%n,r([two(P(l,*t)) for t in GG]),'|',r([two(P(u,*t)) for t in HB]),'|',r([100*np.average(Z.pr(d.m2.values,0,0)*Z.pr(d.m3.values,0,0,.35),weights=1-d.pc.values) for d in (P(l,*t) for t in T3)],'%4.1f'))
print('\nE. Savant\'s plays, low balls: seconds ours is too soon (+) for runners to go as often as MLB\'s, by exit speed (error); of 100 that go, MLB > ours in brackets')
for k in ('b2','s13','s2h'):
    for e in EV:
        o=' %-4s %3d-%3d '%(k,*e)
        for n in N:
            d=side('sx-'+n,k,lambda d:d); d=d[(d.low==1)&(d.ev>=e[0])&(d.ev<e[1])]; m=clock(d,k,SP); g=np.isfinite(m); z=late(d[g],k,m[g],d.tr.values[g]); o+=' %-7s %+5.2f (%.2f) [%2.0f %2.0f] %4d |'%(n,z[0],z[1],z[3],z[2],z[4]) if z[0]==z[0] else ' %-7s . |'%n
        print(o)
