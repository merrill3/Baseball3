# What homers want, piece by piece: balls at 20 to 40 degrees, how many of those 95+ and 100+, which way; and homers for 100 balls told by our own field from MLB's balls and from the rule's.   SCR=.. RULE=.. python3 homers15d.py FIT.json ..
import sys,os; from sim15d import *; from dir15d import con
def say(n,ev,la,p,w):
    f=(la>=20)&(la<40); h=f&(ev>=95); W=w.sum(); N,r=table(); k=ix(ev,la,p); hr=np.where(N[k]>0,r[0][k]/np.maximum(N[k],1),0); s=lambda m:100*(w*m).sum()/W
    print('%-8s 20-40 %.1f | of those 95+ %.1f, 100+ %.1f, 105+ %.1f | 95+ pulled 15+ %.1f, other %.1f | homers %.2f: pulled %.2f, middle %.2f, other %.2f'%(n,s(f),100*s(h)/s(f),100*s(f&(ev>=100))/s(f),100*s(f&(ev>=105))/s(f),100*s(h&(p>=15))/s(h),100*s(h&(p<=-15))/s(h),100*(w*hr).sum()/W,*(100*(w*hr*m).sum()/W for m in(p>=15,abs(p)<15,p<=-15))),'| exit by launch 0-10-20-30-40-50:',' '.join('%.1f'%np.average(ev[m],weights=w[m]) for a in(0,10,20,30,40) for m in[(la>=a)&(la<a+10)]),'| launch 10..90',wq(la,w,Q).round(0))
d=con(); d=d[d.fair]; say('MLB',d.launch_speed.values,d.launch_angle.values,d.pull.values,np.ones(len(d)))
for a in('d0-901','g7-901','e0-901','e0-902','e0-903'): b=np.fromfile(f'{S}/pit/{a}.bip','<f4').reshape(-1,17); say(a,b[:,0],b[:,1],b[:,3],np.ones(len(b)))
c=C.rows(); R=json.load(open(os.environ['RULE'])); v=prep(c)
for f in sys.argv[1:]:
    p=d0p(dict(P0)); p.update(json.load(open(f))); o=play(v,p,R); say(os.path.basename(f)[:-5],o['ev'],o['la'],o['pull'],o['fair'])
    m=(o['la']>=20)&(o['la']<40)&(o['ev']>=95); print('   hard flies: bat direction %.1f, depth %.1f; all balls in play %.1f %.1f'%(*(np.average(o[k][m],weights=o['fair'][m]) for k in('bd','dep')),*(np.average(o[k],weights=o['fair']) for k in('bd','dep'))))
h=(d.launch_angle>=20)&(d.launch_angle<40)&(d.launch_speed>=95); print('   MLB hard flies: bat direction %.1f, depth %.1f, attack %.1f, launch less bat %.1f; all in play %.1f %.1f %.1f %.1f'%(*(d[k][h].mean() for k in('a','front','attack_angle','u')),*(d[k].mean() for k in('a','front','attack_angle','u'))))
m=(o['la']>=20)&(o['la']<40)&(o['ev']>=95); av=lambda x,m:np.average(x[m],weights=o['fair'][m]); print('   last fit: attack %.1f, launch less bat %.1f; all %.1f %.1f; spread of attack %.1f (MLB %.1f)'%(av(o['at'],m),av(o['rel'],m),av(o['at'],m|~m),av(o['rel'],m|~m),np.sqrt(np.cov(o['at'],aweights=o['fair'])),d.attack_angle.std()))
r=np.corrcoef(d.a,d.attack_angle)[0,1]; w=np.cov(o['bd'],o['at'],aweights=o['fair']); print('   bat direction with attack angle: MLB r %.2f, ours %.2f; spread of launch less bat MLB %.1f, ours %.1f'%(r,w[0,1]/np.sqrt(w[0,0]*w[1,1]),d.u.std(),np.sqrt(np.cov(o['rel'],aweights=o['fair']))))
