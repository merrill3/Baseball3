# 7b2f7 (624): starts M for every low ball of MLB's: 583's rule for the place, 621's pairs for the scatter (feet deep, across; drawn anew each toss); and the balls with every direction as written: /root/w/st-M.f32, qw.f32.   run.py starts7.py
src=open('place.py').read().split("for z in 'SF'")[0]; exec(src)
PAIR={'1B':(6.5,3.5),'2B':(3.5,6.),'3B':(10.,5.),'SS':(4.,5.5)}
o=make('F'); was=o.copy()
for m,p in enumerate(('1B','2B','3B','SS')): o[:,4*m+2],o[:,4*m+3]=PAIR[p]
o.tofile('/root/w/st-M.f32'); print('balls',n,'| scatter that was, deep and across:',' '.join('%s %.1f %.1f'%(p,was[:,4*m+2].mean(),was[:,4*m+3].mean()) for m,p in enumerate(('1B','2B','3B','SS'))))
Z=X.copy(); Z[:,2]=q.p.values; Z.astype('f4').tofile('/root/w/qw.f32'); d=q.p-q.q; print('written less put right, degrees: sd %.1f, 10 25 50 75 90 %s; written past the lines %.2f of 100; balls through moved %.3f'%(d[q.pos<7].std(),' '.join('%.1f'%v for v in np.percentile(d[q.pos<7],[10,25,50,75,90])),100*(q.p.abs()>45).mean(),d[q.pos>=7].abs().max()))
