# 7b2g4 part 1c: our balls read through MLB's 15 ft cells.   python3 -W ignore grid.py ARM ..
from dd import *; M=mlb(); D=np.arange(-45,46,2.5); h=lambda v:1000*np.histogram(v[abs(v)<45],D)[0]/(abs(v)<45).sum(); rough=lambda v:np.abs(np.diff(h(v),2)).mean()
for n in AR4[1:]:
    x=ours(n); x['g']=gridded(x.land.values,x.R.values,x.ev.values); print('\n####',n,'low 85 up; of 1,000 in the wrong 5 degrees, years 24 25 26')
    for R in (True,False):
        u=sel(x,'low','85 up',R); m=sel(M,'low','85 up',R); print(' ','right' if R else 'left','as they are',T([off(u.land,m[m.yr==y].land) for y in (2024,2025,2026)],'%.0f'),'| read as MLB\'s are',T([off(u.g,m[m.yr==y].land) for y in (2024,2025,2026)],'%.0f'),'| the cells alone move ours %.0f'%off(u.g,u.land),'| roughness ours %.1f, in cells %.1f, MLB %.1f'%(rough(u.land.values),rough(u.g.values),rough(m.land.values)))
        z=m[m.yr<2026]; print('     cells: less MLB %s\n     plain: less MLB %s\n     cells less plain %s'%(T(H(u.g)-H(z.land),'%+4.0f'),T(H(u.land)-H(z.land),'%+4.0f'),T(H(u.g)-H(u.land),'%+4.0f')))
        print('     10 25 50 75 90 less: plain %s | cells %s'%(T(u.land.quantile(Q5).values-z.land.quantile(Q5).values,'%+.1f'),T(u.g.quantile(Q5).values-z.land.quantile(Q5).values,'%+.1f')))
    for s in BS: print('  %-5s'%s,' | '.join('%s plain %s cells %s'%('right' if R else 'left',T([off(sel(x,'low',s,R).land,sel(M[M.yr==y],'low',s,R).land) for y in (2024,2025,2026)],'%.0f'),T([off(sel(x,'low',s,R).g,sel(M[M.yr==y],'low',s,R).land) for y in (2024,2025,2026)],'%.0f')) for R in (True,False)))
