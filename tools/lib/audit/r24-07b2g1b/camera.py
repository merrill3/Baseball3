# 7b2g1c: how much of the bat's scatter in direction and climb, at one place, is the camera's? The ball knows: a real degree turns the ball, a misread one doesn't. Inside one hitter: how far the ball goes with a degree the place told, and with a degree it didn't. The bench (no camera error) is read beside it.   python3 -W ignore camera.py POINT
from door import *
def look(D,l):
    o=[]
    for c,y,w in (('ad','p',(D.la.between(-5,25))),('aa','la',D.la.between(-90,91))):
        d=D[w&(D.ev>=88)&D[[c,y,'front']].notna().all(axis=1)&(D.ad.abs()<60)]; d=d[d.groupby('id').front.transform('size')>=30]; g=d.id.values; f=lambda x:x-pd.Series(np.asarray(x,float)).groupby(g).transform('mean').values
        X=[f(x) for x in (d.ins,d.z,d.ins*(d.gap>4),d.z*(d.gap>4),d.gap,(d.v-88)*d.front)]; F,A,Y=f(d.front),f(d[c]),f(d[y]); r=lambda v,xs:v-np.column_stack(xs)@np.linalg.lstsq(np.column_stack(xs),v,rcond=None)[0]
        fa,ff,fy=r(A,X),r(F,X),r(Y,X); ba,by=ff@fa/(ff@ff),ff@fy/(ff@ff); ra,ry=fa-ba*ff,fy-by*ff; own=ra@ry/(ra@ra); tol=by/ba; s=np.sqrt(ra@ra/len(ra)); rel=own/tol; o.append((ba,tol,own,rel,s,s*np.sqrt(max(0,1-rel))*np.sign(1-rel),len(d)))
    for n,x in zip(('direction','climb'),o): print('  %-14s %-9s a inch %.2f | the ball turns, a degree told by the place %.2f, a degree beside it %.2f: share real %.2f | scatter beside the place %.2f, camera %.2f, real %.2f | n %d'%((l,n)+x[:5]+(x[5],x[4]*np.sqrt(max(0,min(1,x[3]))),x[6])))
if __name__=='__main__':
    for Y in ((2024,2025),(2026,)):
        d=mlb(Y); d=d[d.c==2].copy(); d['id']=d.batter*2+d.R; d['la']=d.launch_angle; d['ev']=d.launch_speed; look(d,'MLB %s'%(str(Y[0])[2:] if len(Y)==1 else '24-25'))
    d=swings(500000,seed=51); write(d)
    for nm in ['base']+sys.argv[1:]: e=told(d,run({} if nm=='base' else setup(json.load(open('out/door-%s.json'%nm))),'cam')); e=e[e.c==2].copy(); e['id']=e.hid*2+e.R; e['p']=e.land; look(e,nm)
