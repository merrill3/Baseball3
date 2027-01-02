# The squares' origin, checked against Savant's positioning pages (true averages in feet, on this machine in /root/w/pos), and where the first baseman holding a runner stands.
import json,glob,os,numpy as np,pandas as pd
r=[]
for f in glob.glob('/root/w/pos/p-*.json'):
    _,y,s,b,h=os.path.basename(f)[:-5].split('-')
    for x in json.load(open(f))['positionData'] or []: r.append((int(y),s,b,h,x['pos'],float(x['n']),float(x['avg_norm_start_pos_x']),float(x['avg_norm_start_pos_y'])))
p=pd.DataFrame(r,columns='y s b h pos n x yy'.split()); P={'1B':3,'2B':4,'3B':5,'SS':6}; p=p[p.pos.isin(P)].copy(); p['pos']=p.pos.map(P)
print('page rows',len(p),'| by runners code',p.groupby('b').n.sum().round().to_dict(),'| by last file code',p.groupby('h').n.sum().round().to_dict())
j=pd.read_pickle('/root/w/v756in/j_mine.pkl'); b=pd.read_pickle('/root/w/v756in/bip_mine.pkl')
j=j.merge(b[['game_pk','at_bat_number','occ','outs_when_up','home_team','inning','bat_score','fld_score','bunt']],on=['game_pk','at_bat_number']); j=j[(j.n==1)]
j['x']=j.sx+7; j['yy']=j.sy-7
print('\nA. NOBODY ON: tracked squares (centre = label +7, -7), mean x, y, beside the pages; difference tracked less page')
D=[]
for s in 'RL':
    for q in (3,4,5,6):
        k=p[(p.b=='0')&(p.s==s)&(p.pos==q)]; px,py=np.average(k.x,weights=k.n),np.average(k.yy,weights=k.n)
        t=j[(j.occ==0)&(j.stand==s)&(j.pos==q)]; tx,ty=t.x.mean(),t.yy.mean(); D.append((tx-px,ty-py,len(t)))
        print('  %s pos %d: tracked %6.1f %6.1f (%5d plays) | page %6.1f %6.1f | diff %5.1f %5.1f | depth %5.1f vs %5.1f, angle %5.1f vs %5.1f'%(s,q,tx,ty,len(t),px,py,tx-px,ty-py,np.hypot(tx,ty),np.hypot(px,py),np.degrees(np.arctan2(tx,ty)),np.degrees(np.arctan2(px,py))))
D=np.array(D); print('  mean difference over the 8: x %.1f, y %.1f ft (sd %.1f, %.1f)'%(D[:,0].mean(),D[:,1].mean(),D[:,0].std(ddof=1),D[:,1].std(ddof=1)))
print('\nB. FIRST BASEMAN, RUNNER ON FIRST ONLY (the engine: 89.3 ft 40.99 deg L, 87.8 ft 40.56 deg R). Angle: from the line home to second, toward first; the foul line is 45; the bag is at x 63.6, y 63.6, 90 ft')
for s in 'RL':
    k=p[(p.b=='1')&(p.s==s)&(p.pos==3)]; px,py=np.average(k.x,weights=k.n),np.average(k.yy,weights=k.n)
    print('  page, %s: x %.1f y %.1f | %.1f ft %.2f deg | weight %d'%(s,px,py,np.hypot(px,py),np.degrees(np.arctan2(px,py)),k.n.sum()))
    for nm,t in (('all outs',j[(j.occ==1)&(j.stand==s)&(j.pos==3)]),('under 2 out',j[(j.occ==1)&(j.stand==s)&(j.pos==3)&(j.outs_when_up<2)]),('two out',j[(j.occ==1)&(j.stand==s)&(j.pos==3)&(j.outs_when_up==2)])):
        c=t.groupby(['sx','sy']).size().sort_values(ascending=False); n=len(t); main=c.get((53.0,67.0),0)/n
        ang=np.degrees(np.arctan2(t.x,t.yy)); dep=np.hypot(t.x,t.yy)
        print('    tracked, %s, %s: %d plays | in the bag square (centre 60, 60: 84.9 ft, 45.0 deg) %.1f of 100 | other squares: %s'%(s,nm,n,100*main,{(int(a+7),int(bb-7)):round(100*v/n,1) for (a,bb),v in c.items() if (a,bb)!=(53.0,67.0) and v/n>=.01}))
        print('       square-centre angle: mean %.1f, deciles %s | depth mean %.1f'%(ang.mean(),' '.join('%.0f'%v for v in np.percentile(ang,[10,20,30,40,50,60,70,80,90])),dep.mean()))
        if nm=='all outs':
            o=t[~((t.sx==53)&(t.sy==67))]; ox,oy=o.x.mean(),o.yy.mean(); w=main
            hx,hy=(px-(1-w)*ox)/w,(py-(1-w)*oy)/w
            print('       if the page average is the same mix: those not in the bag square average x %.1f y %.1f; so the bag square\'s own mean would be x %.1f y %.1f = %.1f ft, %.1f deg'%(ox,oy,hx,hy,np.hypot(hx,hy),np.degrees(np.arctan2(hx,hy))))
print('\nC. The bag square spans x 52.5 to 67.5, y 52.5 to 67.5. Angles inside it: lowest %.1f (x 52.5, y 67.5), highest fair 45.0. Its fair half\'s centroid (57.5, 62.5): %.1f deg. The engine\'s spot (88.5 ft, 40.8 deg) is x %.1f y %.1f.'%(np.degrees(np.arctan2(52.5,67.5)),np.degrees(np.arctan2(57.5,62.5)),88.5*np.sin(np.radians(40.8)),88.5*np.cos(np.radians(40.8))))
print('\nD. FIRST BASEMAN with a runner on first AND third, under 2 out; and loaded')
for occ,nm in ((5,'first and third'),(7,'loaded'),(3,'first and second')):
    for s in 'RL':
        t=j[(j.occ==occ)&(j.stand==s)&(j.pos==3)&(j.outs_when_up<2)&(j.home_team!='COL')&(j.launch_angle<10)]; n=len(t)
        if not n: continue
        c=t.groupby(['sx','sy']).size().sort_values(ascending=False); ang=np.degrees(np.arctan2(t.x,t.yy))
        print('  %s %s: %d plays | bag square %.1f of 100 | others %s | centre-angle mean %.1f, deciles %s'%(nm,s,n,100*c.get((53.0,67.0),0)/n,{(int(a+7),int(bb-7)):round(100*v/n,1) for (a,bb),v in c.items() if (a,bb)!=(53.0,67.0) and v/n>=.02},ang.mean(),' '.join('%.0f'%v for v in np.percentile(ang,[10,20,30,40,50,60,70,80,90]))))
