# Why homers move: balls in play, share hit at 20 to 40 degrees, of those 95+ mph, 100+, homers of each; by direction.   SCR=.. python3 homers15c.py ARM:901-902,..
import sys,os; H=os.path.dirname(os.path.abspath(__file__)); sys.path[:0]=[H+'/../r24-04b18b']; import holes
m,G=holes.mlb(); D=[('MLB 2025',m,G)]+[holes.load('+'+a) for a in sys.argv[1].split(',')]
print('balls in play a team-game | % at 20-40 degrees | of those 95+ %, 100+ % | homers in 100 balls | homers of 95+ at 20-40, pulled 15+, middle, other 15+ | share of those balls pulled 15+, other 15+')
for n,d,g in D: f=d[d.la.between(20,40)]; h=f[f.ev>=95]; hr=lambda x:100*(x.k==4).mean(); p,o=h[h.pull>=15],h[h.pull<=-15]; c=h[h.pull.abs()<15]; print('%-9s %.2f | %.1f | %.1f %.1f | %.2f | %.0f %.0f %.0f | %.0f %.0f'%(n,len(d)/g,100*len(f)/len(d),100*(f.ev>=95).mean(),100*(f.ev>=100).mean(),hr(d),hr(p),hr(c),hr(o),100*len(p)/len(h),100*len(o)/len(h)))
