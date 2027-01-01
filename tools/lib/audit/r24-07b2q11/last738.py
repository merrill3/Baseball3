# 7b2q11: rundowns inside the tag's share; a league-season's counts (written after the tables were seen).   python3 -I -W ignore last738.py > out/last.txt
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__)))
from lib738 import *
M=mlb(); J=ours('joined'); O=ours('off'); T=M[M.occ.isin((4,6))]; h=T['to']==4; u=(T['to']==-1).sum(); o=(h&T.hout).sum(); r=(h&T.hout&(T.rd3==1)).sum()
print('tag, third alone; second and third (every play, no race needed): throws and choices %d, outs %d, of them three fielders or one twice %d: got outright %.1f of 100, with rundowns %.1f'%(h.sum()+u,o,r,100*(o-r)/(h.sum()+u),100*o/(h.sum()+u)))
L=M[M.occ==7]; print('force: outs at home with three fielders or one twice %d of %d'%((L.hout&(L.rd3==1)).sum(),L.hout.sum()))
for n,d,k in (('MLB',M,30/29/3),('joined',J,30/28/4),('off',O,30/28/4)): a=d[d.occ==7]; b=d[d.occ<7]; print('%-7s a league-season: bases-loaded plays %.0f, outs at home on the force %.0f, on a runner not forced %.0f'%(n,len(a)*k,a.hout.sum()*k,b.hout.sum()*k))
b=J[(J.occ.isin((4,6)))&(J.ch==4)]; print('ours, throws home at a runner not forced, third alone; second and third: %d, out %.1f of 100'%(len(b),100*b.hout.mean()))
z=pd.read_pickle('/root/w/s639.pkl'); z=z[(z.occ==7)&(z.outs<2)&z.pos.isin((4,6))]; print('loaded, 0 or 1 out, short or second in: %.1f of %d, by year %s'%(100*(z['at']=='in').mean(),len(z),[float(round(100*(z[z.y==y]['at']=='in').mean(),1)) for y in (2024,2025,2026)]))
