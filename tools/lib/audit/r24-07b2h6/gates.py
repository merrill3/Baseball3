# 606, 3: every gate of 512 to 545 that read our outs 5 ft up, replayed on MLB's own balls: as it was read (5 ft), at the ground, and at the ground with launch cut down and not rounded. today: js/ as it is (515's flight, 521's numbers); g: 537's mend (g4's ball).   python3 -W ignore gates.py
from lib6 import *
d=pd.read_pickle('/root/w/f.pkl'); d=d[(d.ev>=64)&(d.ev<114)&d.la.between(10,60)&d.dist.notna()&d.p.notna()&(d.p.abs()<=45)&~d.foul&(d.park!='COL')&(d.dist>60)].copy(); d['has']=d.aa.between(-30,50); m=d.aa.where(d.has).groupby([d.la//3,d.p//10,d.R]).transform('mean'); d['aa']=d.aa.where(d.has,m.fillna(9.)); d['elev']=806.; d['L']=(~d.R)*1.; d['la0']=d.la.astype(float); d['ev0']=d.ev; d=d.reset_index(drop=True); out=d.out.values
TOD={'BALL.low':None,'BALL.share':0,'BALL.dragSd':.055,'BALL.bend.sd':2.5,'BALL.drag':.001522}
F={}
for n,l in (('today',TOD),('g',{})):
    for e,s in (('nearest',0.),('down',.5)): w=draws(d,301); w['la']+=s; F[n,e]=fly(w,'gt',levers=l,parks=1)
R={(n,'5 ft, rounded (as read then)'):np.where(out,F[n,'nearest'].r5,F[n,'nearest'].r) for n in ('today','g')}; R.update({(n,'ground, rounded'):F[n,'nearest'].r.values for n in ('today','g')}); R.update({(n,'ground, cut down'):F[n,'down'].r.values for n in ('today','g')}); R.update({(n,'5 ft, cut down'):np.where(out,F[n,'down'].r5,F[n,'down'].r) for n in ('today','g')})
yr={'24':(d.y==2024).values,'25':(d.y==2025).values,'24-25':(d.y<2026).values,'26':(d.y==2026).values,'all':np.ones(len(d),bool)}; B=d.dist.values; av=lambda x:np.nanmean(np.clip(x,-90,90))
print('515: distance, 5-degree cells of launch 10 to 60, ours less MLB\'s, mean ft (gate 3)'); 
for (n,k),r in R.items(): print('  %-6s %-30s'%(n,k),' | '.join(y+' '+T([av((r-B)[yr[y]&(d.la0>=a).values&(d.la0<a+5).values]) for a in range(10,60,5)],'%+5.1f') for y in ('24','25','26','all')))
SIDE=((-46,-30),(-30,-15),(-15,15),(15,30),(30,46))
def at28(m,y):
    o=[]
    for a,b in SIDE: k=(m&(d.p>=a)&(d.p<b)&(d.ev0>=88)&(d.ev0<112)&(d.la0>=20)&(d.la0<40)).values&np.isfinite(y); x=d[k]; v=x.ev0-100; l=(x.la0-28)/10; X=np.column_stack([np.ones(len(x)),v,l,l*l,v*l,v*v,(x.p-(a+b)/2)/10]); o.append(np.linalg.lstsq(X,y[k],rcond=None)[0][0])
    return np.array(o)
print('512, 515: carry on five sides at 100 mph and 28 degrees, other line to pull line, less MLB\'s (gate 1, then 1.5)'); 
for (n,k),r in R.items(): print('  %-6s %-30s'%(n,k),' | '.join(y+' '+T(at28(yr[y],r)-at28(yr[y],B),'%+5.1f') for y in ('24','25','26','all')))
print('537: how far like balls land apart (half of 16th to 84th), 90 to 98 mph, launch 14 to 50 in fours, balls well short of a fence (MLB\'s written distance and ours)'); fen=np.interp(d.p.abs(),[0,12,25,38,45],[403,388,370,348,331]); yd=F['g','nearest'].r.values
def spr(y,m):
    o=[]
    for a in range(14,50,4): k=m&d.ev0.between(90,98).values&(d.la0>=a).values&(d.la0<a+4).values&(yd-fen<-30)&(d.p.abs()<40).values&np.isfinite(y); x=d[k]; l=x.la0-a-2; v=(x.ev0-94)/4; q=x.p/40; c=x.aa.clip(-10,30)/10; X=np.column_stack([np.ones(len(x)),l,v,l*v,l*l,v*v,q,q*q,q**3,x.L,x.L*q,c,q*l]); e=y[k]-X@np.linalg.lstsq(X,y[k],rcond=None)[0]; o.append((np.quantile(e,.84)-np.quantile(e,.16))/2)
    return np.array(o)
for y in ('24','25','26','all'):
    M=spr(B,yr[y]); print('  '+y,'MLB'.ljust(37),T(M)); 
    for (n,k),r in R.items(): s=spr(r,yr[y]); print('     %-6s %-34s'%(n,k),T(s),'  off %.1f'%np.sqrt(((s-M)**2).mean()))
LB=[10,14,18,22,26,30,35,41]; DB=np.arange(-45,46,10); yard=R['today','ground, rounded'][0:0]
print('545: carry to center by launch, less MLB\'s (gate 4); shape by direction, rms and worst (gate 5; 10 at 95 to 101, 6 at the others); width 10th to 90th')
from numpy import median as med
Y0=fly(d.assign(la=d.la0,ev=d.ev0,p=0.,aa=9+.12*(d.la0-20),spinZ=0.,cutZ=0.,dragZ=0.,airZ=0.),'yy',parks=1).r.values
for y in ('24','25','26','all'):
    for (n,k),r in R.items():
        if n=='today': continue
        O=[]
        for u,v,g in ((88,95,None),(95,101,None),(101,125,None),(95,101,True),(95,101,False),(101,125,False)):
            f=yr[y]&(d.ev0>=u).values&(d.ev0<v).values&(True if g is None else (d.R==g).values); C=np.full((7,9),np.nan); N=np.zeros((7,9)); Wd=[]
            for i in range(7):
                for j in range(9): 
                    q=f&(d.la0>=LB[i]).values&(d.la0<LB[i+1]).values&(d.p>=DB[j]).values&(d.p<DB[j]+10).values; N[i,j]=q.sum()
                    if q.sum()>=60: C[i,j]=np.nanmedian((r-Y0)[q])-np.nanmedian((B-Y0)[q])
                q=f&(d.la0>=LB[i]).values&(d.la0<LB[i+1]).values
            S=C-C[:,4:5]; S[:,4]=np.nan; O.append((np.sqrt(np.nanmean(S**2)),np.nanmax(np.abs(S)),C[:,4]))
        print('  %-6s %-32s center 95-101'%(y,k),T(O[1][2],'%+5.1f'),'| shape 88 %.1f, 95 %.1f (worst %.0f), 101 %.1f, right %.1f, left %.1f, left 101 up %.1f'%(O[0][0],O[1][0],O[1][1],O[2][0],O[3][0],O[4][0],O[5][0]))
r1=R['today','ground, rounded']; d['e0'],d['e1'],d['ec']=r1-B,R['today','5 ft, rounded (as read then)']-B,R['today','ground, cut down']-B; d['e2']=R['g','ground, rounded']-B; d.drop(columns=['elev']).to_pickle(TMP+'/gates.pkl')
