# 7b2r6: does the true start name the turn's miss? Our own hbf flies, the outfielder's true start (sx sy) in place of the rule's spot; flies alone, then with the hits.   python3 -W ignore truth.py > out/truth.txt
import joint; from joint import *
S=[591,592,593,594,595,596,597,598]; D='/root/w/r632'
def true_(d,sx,sy):   # flygeo's own lines with his true start
    q=flygeo(d); gx,gy=q.x-sx,q.y_-sy; bx=np.where(q.to==3,BS[3][0],0); by=np.where(q.to==3,BS[3][1],0); hx,hy=bx-q.x,by-q.y_; a=np.degrees(np.arccos(np.clip((gx*hx+gy*hy)/np.maximum(1e-6,np.hypot(gx,gy)*np.hypot(hx,hy)),-1,1))); q['ramp']=np.clip((a-30)/90,0,1); return q
def raw(arm):
    d=both.ours(arm,S,D); d=d[d.kind.isin(['f3h','f2t'])&(d.outs<2)&(d.spare==d.pos)].copy(); d['x']=d.px; d['y_']=d.py; d['ab']=d.seed*1000000+d.play; d['y']=d.seed; d['pos']=d.pos.astype(int); return d.reset_index(drop=True)
def one(a):
    arm,w=a; d=raw(arm); f=flygeo(d[FC]) if w=='rule' else true_(d[FC],d.sx.values,d.sy.values); X=HT[arm]
    return arm,w,solve(J(f,X)),(f.ramp.mean(),f.ramp.std())
if __name__=='__main__':
    HT={a:ourhit(a,S,D) for a in ('hbf','cF')}
    d=raw('hbf'); q=flygeo(d[FC]); t=true_(d[FC],d.sx.values,d.sy.values); g=np.where(d.occ==0,0,np.where(d.occ==1,1,2)); z=[SPOT[i]['L' if l else 'R'][int(p)] for i,l,p in zip(g,d.L,d.pos)]; r_=np.array([v[0] for v in z]); b=np.radians([v[1] for v in z]); print('true start less the rule\'s spot, ft: across %+.1f (sd %.1f), deep %+.1f (sd %.1f)'%((d.sx-r_*np.sin(b)).mean(),(d.sx-r_*np.sin(b)).std(),(d.sy-r_*np.cos(b)).mean(),(d.sy-r_*np.cos(b)).std()))
    k=d.sx.notna(); print('share of the turn, rule against true: slope of true on rule %.3f, of rule on true %.3f; means %.3f %.3f; hits: toss start'%(np.polyfit(q.ramp,t.ramp,1)[0],np.polyfit(t.ramp,q.ramp,1)[0],q.ramp.mean(),t.ramp.mean()))
    with Pool(2) as p: R=p.map(one,[('hbf','true'),('cF','true')],1)
    for arm,w,(p,l,e,C),m in R: print(arm,w,fmt(p,e,FREE))
