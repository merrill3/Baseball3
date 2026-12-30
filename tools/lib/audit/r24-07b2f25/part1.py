# 7b2f25 (694), part 1: like for like by exit speed, launch, man, feet from home.   python3 -I -W ignore part1.py
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); from lib25 import *
m,n=men(); o=legs(); a4=o[o.man.between(3,6)&(o.t>0)].reset_index(drop=True); q=blur(a4); no=len(o); nm=dict(N4)
print('MLB low balls %d, his %d; ours %d, his %d; ours his with no race at first (back door and the like): %.1f of 1,000'%(n,len(m),no,len(q),1000*(a4.race==0).sum()/no))
# 693's own: its 2.09 s band by its map
mp=lambda d:d.r/(d.ev*1.4667); key=lambda d:np.clip(d.ev//10,3,11)*100+np.digitize(d.la,[-50,-35,-20,-10,-5,0,5])*10+np.digitize(d.r,[70,100,115,130,145]); z=a4.t/mp(a4); M=z.groupby(key(a4)).agg(['median','size']); M=M['median'][M['size']>=20]; F=z.groupby(np.clip(a4.ev//10,3,11)).median()
tm=lambda d:mp(d)*key(d).map(M).fillna(np.clip(d.ev//10,3,11).map(F)); m['t']=tm(m); q['tm']=tm(q); H=0;HB=0
print("693's band, 2.09 s and more: hits of 100, MLB (years) | ours | ours blurred | surplus of 1,000 low balls, headline, blurred | late balls of 1,000: MLB, ours, ours blurred")
for p in (3,4,5,6):
    a=m[(m.man==p)&(m.t>=2.09)]; b=a4[(a4.man==p)&(a4.t>=2.09)]; c=q[(q.man==p)&(q.tm>=2.09)]; s,sb=[(v.hit.mean()-a.hit.mean())*len(a)/n*1000 for v in (b,c)]; H+=s; HB+=sb
    print('  %-7s%.1f (%s) | %.1f | %.1f | %+.2f %+.2f | %.1f %.1f %.1f'%(nm[p],100*a.hit.mean(),' '.join('%.1f'%(100*a.hit[a.y==y].mean()) for y in Y),100*b.hit.mean(),100*c.hit.mean(),s,sb,1000*len(a)/n,1000*len(b)/no,1000*len(c)/no))
print('  together %+.2f headline, %+.2f blurred; half the headline %.2f'%(H,HB,H/2))
def show(t,O,keep,ref=None):
    r,k=like(m,O,keep,n); S=sum(v['s1000'] for v in r.values()); i=cell(m).isin(keep) if keep is not None else m.man>0; print('\n%s: %d cells; MLB balls in them of 1,000 %.1f, left out as thin %.0f of 100'%(t,len(k),1000*i.sum()/n,100*(1-cell(m)[i].isin(k).mean())))
    for p,v in r.items(): print('  %-7shits of 100 MLB %.1f (%s; error %.1f) ours %.1f | surplus of 1,000 %+.2f (%.2f)%s'%(nm[p],v['M'],' '.join('%.1f'%x for x in v['yrs']),v['se'],v['O'],v['s1000'],v['e1000'],' past two errors' if v['s1000']>2*v['e1000'] else ''))
    print('  together %+.2f'%S); return r,k
late=lambda O:set((lambda g:g.index[(g['median']>=2.09)])(O.groupby(cell(O)).t.agg(['median','size'])))
lb,la_=late(q),late(a4)
show('MAIN, late cells, ours blurred as MLB',q,lb); show('late cells, ours not blurred',a4,la_)
c=np.percentile(mp(m),80); q2,m2=q[mp(q)>=c],m
r,k=None,None; mm=m; m=mm[mp(mm)>=c].reset_index(drop=True); show("no clock: MLB's fifth with most feet per mph, blurred",q2.reset_index(drop=True),None)
print('  such balls of 1,000 by man: MLB',' '.join('%.1f'%(1000*(m.man==p).sum()/n) for p in nm),'ours',' '.join('%.1f'%(1000*(q2.man==p).sum()/no) for p in nm)); m=mm
show('all cells, blurred',q,None)
print('\nballs in the late cells of 1,000 low balls: MLB (years) | ours'); cm,cq=cell(m).isin(lb),cell(q).isin(lb)
ny=mlb().groupby('y').size()
for p in nm: print('  %-7s%.1f (%s) | %.1f'%(nm[p],1000*(cm&(m.man==p)).sum()/n,' '.join('%.1f'%(1000*(cm&(m.man==p)&(m.y==y)).sum()/ny[y]) for y in Y),1000*(cq&(q.man==p)).sum()/no))
print('\nhits of 1,000 low balls in the late cells, MLB, ours: rate at MLB\'s balls, then the balls');
print('\nlate cells: hits of 100 by feet from home (under 75, 75, 90, 105, 120, 135 up): MLB | ours blurred | ours true feet; balls of 1,000 MLB, ours')
i3=cell(a4).isin(la_)
for p in nm: 
    f=lambda d,i:' '.join('%.0f'%(100*x.hit.mean()) if len(x)>=30 else '-' for x in (d[i&(d.man==p)&(np.digitize(d.r,FT)==j)] for j in range(6))); g=lambda d,i,N:' '.join('%.1f'%(1000*(i&(d.man==p)&(np.digitize(d.r,FT)==j)).sum()/N) for j in range(6)); print('  %-7s%s | %s | %s ; %s | %s'%(nm[p],f(m,cm),f(q,cq),f(a4,i3),g(m,cm,n),g(q,cq,no)))
