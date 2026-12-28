# 7b2g4 part 1: the ruler and its controls; ours (g8's seasons 104 to 107) less MLB's by 5 degrees, by hand, launch and speed, each year alone.   python3 -W ignore ruler.py ARM ..
from dd import *; M=mlb(); arms=AR4[1:] or ['g8a']; Y=(2024,2025,2026); print('MLB balls',M.groupby('yr').size().to_dict(),'low 85 up',len(sel(M,'low','85 up')))
a,b=ours(arms[0],(104,105)),ours(arms[0],(106,107)); rg=np.random.default_rng(4)
def bend(v,k): c=np.median(v); z=np.arcsinh(0)+v-c; y=z+k*np.sin(np.radians(z*6))*1.; return c+(y-np.median(y))*np.std(v)/np.std(y)
print('\ncontrols, low balls 85 up, of 1,000 in the wrong 5 degrees')
for R in (True,False):
    u,v=sel(a,'low','85 up',R).land.values,sel(b,'low','85 up',R).land.values; print('  %s: other luck %.0f | a shift of 2: true %.0f, read %.0f, middle moved %.2f | shape changed, middle and spread held: true %.0f, read %.0f (middle %.2f, spread %.2f)'%('right' if R else 'left',off(u,v),off(u+2,u),off(u+2,v),np.median(u+2)-np.median(v),off(bend(u,4),u),off(bend(u,4),v),np.median(bend(u,4))-np.median(u),np.std(bend(u,4))-np.std(u)))
    m=sel(M,'low','85 up',R); print('     MLB: one year against another',T([off(m[m.yr==i].land,m[m.yr==j].land) for i,j in ((2024,2025),(2025,2026),(2024,2026))],'%.0f'),'; half against half %.0f'%off(m[m.game_pk%2==0].land,m[m.game_pk%2==1].land),'; as written against put right %.0f'%off(m.written,m.land))
    t=np.where(rg.random(len(u))<.75,rg.normal(0,2.9,len(u)),rg.normal(0,1.,len(u))); print('     MLB\'s own error put on ours moves it %.0f; ours so blurred against MLB %.0f, plain %.0f'%(off(u+t,u),off(u+t,m.land),off(u,m.land)))
for n in arms:
    x=ours(n); print('\n#### %s: of 1,000 in the wrong 5 degrees, 2024 2025 2026'%n)
    for l in BL:
        for s in (['85 up'] if l=='low' else [])+list(BS): print('  %-4s %-5s'%(l,s),' | '.join('%s %s (n %d)'%('right' if R else 'left ',T([off(sel(x,l,s,R).land,sel(M[M.yr==y],l,s,R).land) for y in Y],'%3.0f'),len(sel(x,l,s,R))) for R in (True,False)))
    print('  by 5 degrees from the other way to the pull side, low 85 up',D5)
    for R in (True,False):
        u=sel(x,'low','85 up',R); print('   %s MLB  %s'%('right' if R else 'left ',T(H(sel(M[M.yr<2026],'low','85 up',R).land),'%4.0f'))); [print('        less %d %s'%(y,T(H(u.land)-H(sel(M[M.yr==y],'low','85 up',R).land),'%+4.0f'))) for y in Y]; m=sel(M[M.yr<2026],'low','85 up',R); print('        5 10 25 50 75 90 95 less: %s; spread %.1f, MLB %.1f'%(T(u.land.quantile(Q7).values-m.land.quantile(Q7).values,'%+.1f'),u.land.std(),m.land.std()))
