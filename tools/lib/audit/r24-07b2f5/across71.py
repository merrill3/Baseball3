# 571, part 4d (my own candidate): does a long run across to a ball on the ground cost an outfielder time anywhere, not only at the lines? Two-out first to third on singles off the ground, by the feet he runs across the ball's path (+ toward the line, - toward center), away from the lines; then a cost sized there, told to the lines.   python3 -W ignore across71.py
from cand71 import *
q=pd.read_pickle('/root/w9/q-g4x.pkl'); q=q[(q.full==0)&(q.la<20)].copy(); q['m']=new(q); q['c']=np.where(q.who==8,np.abs(q.dirr-np.degrees(np.arctan2(q.sx,q.sy))),np.sign(q.sx)*(q.dirr-np.degrees(np.arctan2(q.sx,q.sy))))*np.pi/180*np.hypot(q.x,q.yy); q['_']=q.c*q.w; q['ac']=q.groupby('id')._.transform('sum')
def sv(z,ask,er):
    z=z.sort_values('id'); d=Data(z); n=d.n; t=100*d.t.mean(); f=lambda t0:None; out=[]
    for t0 in (t,min(99,t+100*np.sqrt(t/100*(1-t/100)/n))):
        a,b=-2.5,2.5
        for _ in range(14): c=(a+b)/2; a,b=(c,b) if d.rate(curves(c,.001,er,ask,0,.01))[0]<t0 else (a,c)
        out.append(a)
    return '%4d: %2.0f > %2.0f, %+.2f (%.2f)'%(n,t,d.rate(curves(0,.001,er,ask,0,.01))[0],out[0],out[1]-out[0])
Bn=((-90,-45),(-45,-25),(-25,0),(0,25),(25,45),(45,60),(60,120))
for l,a,b in (('under 10',-90,10),('10 to 20',10,20)):
    for y,ys in Y+(('all',A+B),):
        z=q[(q.kind=='s13')&(q.outs==2)&q.y.isin(ys)&(q.who!=8)&q.la.between(a,b,inclusive='left')&(q.p.abs()<38)]; print('1st to 3rd, corner men,',l,y,'| '+' | '.join('%d to %d ft %s'%(u,v,sv(z[z.ac.between(u,v,inclusive='left')],.45,.33)) for u,v in Bn if z[z.ac.between(u,v,inclusive='left')].id.nunique()>=25))
        z=q[(q.kind=='s13')&(q.outs==2)&q.y.isin(ys)&(q.who==8)&q.la.between(a,b,inclusive='left')]; print('   center man, either way,',l,y,'| '+' | '.join('%d to %d ft %s'%(u,v,sv(z[z.ac.between(u,v,inclusive='left')],.45,.33)) for u,v in ((0,20),(20,40),(40,60),(60,120)) if z[z.ac.between(u,v,inclusive='left')].id.nunique()>=25))
        z=q[(q.kind=='b2')&q.y.isin(ys)&(q.who!=8)&q.la.between(a,b,inclusive='left')]; print('   the batter to second, all places,',l,y,'| '+' | '.join('%d to %d ft %s'%(u,v,sv(z[z.ac.between(u,v,inclusive='left')],.121,.17)) for u,v in Bn if z[z.ac.between(u,v,inclusive='left')].id.nunique()>=25))
