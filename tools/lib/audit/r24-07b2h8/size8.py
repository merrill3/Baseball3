# 7b2h8, part 7: the chop's miss in hits a league-season (29 parks' balls, 2024 to 2026 over three), by speed and by who had it.   python3 -I -W ignore size8.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
A=['MLB']+sys.argv[1:]; D={n:(real() if n=='MLB' else toss(n+'-v')) for n in A}; N=len(D['MLB'])/3; S=((-30,-45),(-45,-91)); B=(('30-50',(0,1)),('50-60',(2,)),('60-70',(3,)),('70-95',(4,5)))
print('chops a season %.0f, by year %s'%(N,D['MLB'].groupby('y').size().to_dict())); print('hits a season less MLB (MLB\'s own; its error by count for one season)')
def cnt(d,m): return m.sum()/len(d)*N
for (hi,lo) in S:
    for bn,b in B:
        m=D['MLB']; w=(m.la<hi)&(m.la>=lo)&m.band.isin(b); h=(m.hit[w]).sum()/3; print('  %d to %d, %s mph: MLB %4.0f of %4.0f (%.0f) | '%(hi,lo,bn,h,w.sum()/3,np.sqrt(h))+'  '.join('%s %+4.0f'%(n,cnt(D[n],(D[n].la<hi)&(D[n].la>=lo)&D[n].band.isin(b)&(D[n].hit>0))-h) for n in A[1:]))
m=D['MLB']; print('  all: MLB %.0f | '%(m.hit.sum()/3)+'  '.join('%s %+.0f'%(n,cnt(D[n],D[n].hit>0)-m.hit.sum()/3) for n in A[1:])); print('  by year, all: '+' | '.join('%d '%y+' '.join('%s %+.0f'%(n,(D[n].hit[D[n].y==y].mean()-m.hit[m.y==y].mean())*(m.y==y).sum()) for n in A[1:]) for y in YS))
print('by who has it: balls a season, hits a season, less MLB\'s')
for g,p in GR[:5]: b0,h0=m.pos.isin(p).sum()/3,(m.pos.isin(p)&(m.hit>0)).sum()/3; print('  %-6s MLB %4.0f %4.0f | '%(g,b0,h0)+'  '.join('%s %+4.0f %+4.0f'%(n,cnt(D[n],D[n].pos.isin(p))-b0,cnt(D[n],D[n].pos.isin(p)&(D[n].hit>0))-h0) for n in A[1:]))
