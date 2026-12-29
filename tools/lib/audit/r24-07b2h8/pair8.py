# 7b2h8: arms by the catcher's and pitcher's marks (chops under -30; catcher 30 to 70 mph, pitcher to 95), third's share at 30 to 50, all hits by band, slope on the batter's speed; by year.   python3 -I -W ignore pair8.py ARM ..
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
def st(d,p): d=d[d.band<(4 if p==2 else 6)]; h=d[d.pos==p]; return 100*len(h)/len(d),100*h.hit.mean()
def sl(d): d=d[d.band<4].dropna(subset=['v']); a=d.v-d.v.mean(); return 100*(a*d.hit).sum()/(a*a).sum()
for n in ['MLB']+sys.argv[1:]:
    o=real() if n=='MLB' else toss(n+'-v')
    for y in YS: d=o[o.y==y]; z=lambda lo:f0([100*d.hit[(d.la<lo)&d.band.isin(b)].mean() for b in ((0,1),(2,),(3,),(4,),(5,))],'%4.1f'); s=d[d.band<2]; print('%-6s %d C share %4.1f hits %4.1f | P share %4.1f hits %4.1f | third at 30-50 %2.0f | hits 30-50 50 60 70 80-95: under -30 %s, under -45 %s | slope %.1f'%(n,y,*st(d,2),*st(d,1),100*(s.pos==5).mean(),z(-30),z(-45),sl(d)))
