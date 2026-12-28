# 7b2g1d: is the tie real? climb.py's reading by the ball, on the bench where the answer is known (the bat's own turn and climb drawn apart, or tied by Q.tie).   python3 -W ignore tie.py POINT..
import os; os.chdir('../r24-07b2g1b'); import sys; sys.path.insert(0,'.'); P=sys.argv[1:]; from door import *
def look(d,l):
    d=d.dropna(subset=['aa','ad','p','la','front','ins','z']); d=d[(d.ad.abs()<60)&(d.p.abs()<60)&(d.ev>=88)&d.la.between(-5,25)]; d=d[d.groupby('id').v.transform('size')>=20]; g=pd.factorize(d.id)[0]; n=np.bincount(g); dm=lambda A:A-np.column_stack([np.bincount(g,A[:,j])/n for j in range(A.shape[1])])[g]
    f=d.front-30; X=dm(np.column_stack([f,f*(d.v-88),d.ins,d.z,d.g])); r=lambda y:(lambda v:v-X@np.linalg.lstsq(X,v,rcond=None)[0])(dm(np.asarray(d[y],float)[:,None])[:,0]); ea,ed,ep,el=[r(c) for c in ('aa','ad','p','la')]; o=lambda u:u-el*(u@el)/(el@el); A,B,C=o(ea),o(ed),o(ep); print('  %-14s n %d climb a degree read %.3f | climb with spray %.3f direction with spray %.3f: a real degree %.2f | launch NOT held: %.2f'%(l,len(d),(ea@ed)/(ed@ed),(A@C)/(C@C),(B@C)/(C@C),(A@C)/(B@C),(ea@ep)/(ed@ep)))
d=mlb((2024,2025)); d=d[d.c==2].copy(); d['id']=d.batter*2+d.R; d['la']=d.launch_angle; d['ev']=d.launch_speed; look(d,'MLB')
d=swings(500000,seed=51); write(d)
for nm in P:
    for tie in (0,.6): q=setup(json.load(open('out/door-%s.json'%nm))); q['tie']=tie; e=told(d,run(q,'tie')); e=e[e.c==2].copy(); e['id']=e.hid*2+e.R; e['p']=e.land; look(e,nm+' tie %.1f'%tie)
