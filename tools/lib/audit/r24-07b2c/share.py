# 7b2c: what a turn costs, on MLB's own swings: the share of a square hit's speed a ball keeps by how far it left the line bat and ball close on, top to bottom, beside each collision's own.   python3 share.py OURS.f32 ..
from replay import *
VZ=np.array([16,8,8,1,0,-10,6,2.]); VAA=np.array([-5.0,-6.1,-6.4,-7.6,-7.7,-9.6,-7.4,-7.7])
def swings(y=(2024,2025)):
    m=mlb(y); m=m[m.fair&m.la.notna()&m.ev.notna()&m.aa.between(-15,30)&m.bat_speed.between(60,90)&m.release_speed.notna()&m.t.isin(T)].copy(); t=m.t.map({k:i for i,k in enumerate(T)}).values; m['fall']=np.where(m.vaa.notna(),-m.vaa,-VAA[t]) if 'vaa' in m else -VAA[t]; m['spin']=1.25*VZ[t]; m['t']=t; return m
def add(d,up=0): vb=.915*d.release_speed; d['line']=closing(vb,d.bat_speed,d.fall,d.aa+up)/R0; d['s']=d.ev/(1.2242*d.bat_speed+.2018*d.release_speed); return d
B=[-90,-65,-55,-45,-35,-25,-15,-5,5,15,25,35,45,55,65,90]; QQ=[.05,.2,.5,.8,.95,.98]
if __name__=='__main__':
    m=add(swings()); o=ours(*sys.argv[1:]); o=o[o.r==2]; o=add(o); print('line: MLB %.1f, ours %.1f'%(m.line.mean(),o.line.mean()))
    V=[('today',G0),('qs by the whole',dict(G0,whole=1)),('grip .35 no cap',dict(G0,grip=.35,fric=9)),('both',dict(G0,whole=1,grip=.35,fric=9)),('no cap only',dict(G0,fric=9))]
    x=np.linspace(-2.699,2.699,1200); cur={}
    for n,C in V: l,e=collide(np.arcsin(x/2.7)+closing(82.,72.,6.4,8.),82.,72.,6.4,8.,9.,C); _,e0=collide(closing(82.,72.,6.4,8.),82.,72.,6.4,8.,9.,C); cur[n]=(l-closing(82.,72.,6.4,8.)/R0,e/e0)
    print('off the line    share MLB, ours | MLB 5 20 50 80 95 98 % | ours | the bare collision: '+', '.join(cur))
    for a,b in zip(B,B[1:]):
        q=m[(m.la-m.line).between(a,b)]; p=o[(o.la-o.line).between(a,b)]; c=(a+b)/2
        print('%4d to %3d  %5.1f %5.1f | %s | %s | %s'%(a,b,100*len(q)/len(m),100*len(p)/len(o),' '.join('%.2f'%v for v in q.s.quantile(QQ)),' '.join('%.2f'%v for v in p.s.quantile(QQ)),' '.join('%.2f'%np.interp(c,*[z[np.argsort(cur[n][0])] for z in cur[n]]) for n in cur)))
    print('MLB, median and 95 %, by where along the swing it was met (inches out front: under 22, 22 to 38, over 38), and by bat speed under and over 71'); m['dep']=m.intercept_ball_minus_batter_pos_y_inches
    for a,b in zip(B,B[1:]): q=m[(m.la-m.line).between(a,b)]; print('%4d to %3d | '%(a,b)+' | '.join('%4.0f%% %.2f %.2f'%(100*k.mean(),q.s[k].median(),q.s[k].quantile(.95)) for k in (q.dep<22,q.dep.between(22,38),q.dep>38,q.bat_speed<71,q.bat_speed>=71)))
