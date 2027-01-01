# 7b2f50 (722): the set-up's proof on spent seasons: 717's own table (../r24-07b2f48/out/rows.txt) against this set-up's, every printed number, for today's game and t14; MLB's squares; the strips on mended squares; the two ways of telling a wild throw.   SQ=0 python3 -W ignore same50.py
import os,sys,re; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib50 import *; import lib48
assert SQ==0; proof(['none','t14','t16f']); M,Z,T=[T48(a) for a in ('MLB','none','t14')]; yy=lambda v:' '.join('%.1f'%x for x in v); st=lambda z:'%+.1f%s'%(z,'**' if abs(z)>3 else '*' if abs(z)>2 else ''); z0,z1=off(Z,M),off(T,M); bad=0
S=[s.rstrip('\n') for s in open(H5+'/../r24-07b2f48/out/rows.txt')][1:]; assert len(S)==75
for i,n in enumerate(M['n']):
    s='%s %-38s | %.1f (%s) %.2f n %d | %.1f %.2f %s | %.1f (%s) %.2f %s'%(M['g'][i],n,M['lv'][i],yy(M['yv'][i]),M['er'][i],M['N'][i],Z['lv'][i],Z['er'][i],st(z0[i]),T['lv'][i],yy(T['yv'][i]),T['er'][i],st(z1[i]))
    if s!=S[i]: bad+=1; print('DIFFERS\n  717 %s\n  now %s'%(S[i],s)) if bad<6 else 0
print('717\'s 75 rows: %d the same to the last printed figure, %d differ'%(75-bad,bad))
m=M48(); t=m[m.trk.astype(bool)&m.man.between(3,6)]; print('MLB\'s tracked places, feet past 15n and 15n + .5 (x, z): %s %s'%(sorted(set(np.round(np.mod(t.tx,15),2))),sorted(set(np.round(np.mod(t.ty-.5,15),2)))))
for a in ('none','t14','t16f'):
    o=O48(a); b=table(o); q=o.copy(); q['g']=squares(o); c=table(q); d=[i for i in range(75) if abs(b['lv'][i]-c['lv'][i])>1e-9]; print(a,'rows moved by the mended squares:','; '.join('%s %.1f to %.1f (%+.1f to %+.1f)'%(M['n'][i],b['lv'][i],c['lv'][i],off(b,M)[i],off(c,M)[i]) for i in d))
    for p,n in MP: e=((o.qm==p)&(o.qE==1)).values; t1=(e&(o.tb1>0)&(o.el!=1)).sum(); t2=(e&(o.el!=1)).sum(); print('   %s: throws by 7b2f48 %d, by 7b2f49 %d, all errors %d'%(n,t1,t2,e.sum()),end=';' if p!=1 else '\n')
