# 7b2f2b, cause 1: seconds late by the angle between his run at the pick-up and his throw to second (0: he runs at the base, 180: straight away from it), by the lines, just inside, in the gaps, in center; low and 14 to 28; then our own .3 s for a charge (BALL.chargeGain) by angle; then the runner from first and triples.   python3 -W ignore turn.py [LOW HIGH]
from lib import *; a=sys.argv[1:] or ['il','ih']; L,H=load(a[0]),load(a[1],'hh'); # sorted by the plain ball (field.js, PLAIN): ours by itself would sort by our own luck
E=[0,30,60,80,100,120,181]; Z=[('lines, 38 up',lambda d:d.a>=38),('24 to 38',lambda d:d.a.between(24,38)),('gaps, 10 to 24',lambda d:d.a.between(10,24)),('center',lambda d:d.a<10)]
print('degrees from             '+' | '.join('%-22s'%x for x in E[:-1]))
for t,D in (('under 14',L),('14 to 28',H)):
    print(t+', second base, nobody on: seconds late (error) ours>MLB balls')
    for n,f in Z: d=D[f(D)&(D.b==0)]; show(n,[late(d[(d.q_ang>=u)&(d.q_ang<w)]) for u,w in zip(E,E[1:])])
    print('   the same at one distance of the pick-up from second (150 to 210 ft; 210 up)')
    for n,f in Z:
        for u0,w0 in ((150,210),(210,400)): d=D[f(D)&(D.b==0)&D.q_d2.between(u0,w0)]; show('  %s %d'%(n[:12],u0),[late(d[(d.q_ang>=u)&(d.q_ang<w)]) for u,w in zip(E,E[1:])])
print('\nwhere ours takes .3 s off for a charge: share of low balls so, by angle; and seconds late with it | without it')
for n,f in Z:
    d=L[f(L)&(L.b==0)]; print('%-16s'%n,' '.join('%3.0f%%'%(100*d[(d.q_ang>=u)&(d.q_ang<w)].q_charged.mean()) for u,w in zip(E,E[1:])),'| all %3.0f%%'%(100*d.q_charged.mean())); show('   charged',[late(d[(d.q_charged==1)&(d.q_ang>=u)&(d.q_ang<w)]) for u,w in zip(E,E[1:])]); show('   not',[late(d[(d.q_charged==0)&(d.q_ang>=u)&(d.q_ang<w)]) for u,w in zip(E,E[1:])])
print('\nangle itself: median by band, low:',' '.join('%s %.0f'%(n,L[(L.p>=l)&(L.p<h)&(L.b==0)].q_ang.median()) for n,l,h in BANDS)); print('14 to 28:',' '.join('%s %.0f'%(n,H[(H.p>=l)&(H.p<h)&(H.b==0)].q_ang.median()) for n,l,h in BANDS))
