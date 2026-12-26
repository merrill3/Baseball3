# 1) The same ball off a fast and a slow bat: where does MLB give the fast one less, ours not? 2) Low balls (0 to 8 degrees) again. (state.md 530a)   python3 -I sameball.py HE.pkl NAME=DIR,DIR
import pandas as pd,numpy as np,sys,os,glob; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from multiprocessing import Pool; import homeedge as H
def prep(D,o):
    ev=D.ev.astype(str); con=D.pa&~(D.k|ev.str.startswith(('walk','hit_by','catcher','sac_bunt')))&D.launch_speed.notna()&D.launch_angle.notna(); D['u']=D.batter.astype(str)+'|'+(D.src.astype(str) if o else D.y.astype(str)); s=D[D.swing.eq(1)&(D.bat_speed>50)]; b=s.groupby('u').bat_speed.agg(['mean','size']); b=b[b['size']>=150]['mean']; R=D[con&D.u.isin(b.index)].copy(); e=R.ev.astype(str)
    R['b']=R.u.map(b).astype(float); R['b']-=R.b.mean(); R['h']=100.*e.isin(['single','double','triple','home_run']); R['xb']=100.*e.isin(['double','triple']); R['hr']=100.*e.eq('home_run'); R['s']=100.*e.eq('single'); R['w']=1000.*R.w.astype(float); R['E']=R.launch_speed.astype(float); R['L']=R.launch_angle.astype(float)
    x=R.hc_x.astype(float)-125.42; y=198.27-R.hc_y.astype(float); R['sp']=np.degrees(np.arctan2(x,y))*np.where(R.stand.eq('R'),1,-1)
    if o: m=R.groupby('stand').spray.mean(); R['sp']=R.spray*(1 if m['L']<0 and m['R']<0 else np.where(R.stand.eq('R'),1,-1)); print('ours, mean direction by side',m.round(1).to_dict())
    return R
KIND=[('grounders, under 0',-90,0),('low, 0 to 8',0,8),('liners, 8 to 16',8,16),('16 to 25',16,25),('flies, 25 to 45',25,45),('pop-ups',45,90)]
def slope(R):
    k=[(R.E//4).astype(int),(R.L//4).astype(int),pd.cut(R.sp,[-181,-25,-10,10,25,181],labels=False).fillna(9)]; out=[]
    for v in ('w','h','s','xb','hr'): R['r_'+v]=R[v]-R.groupby(k)[v].transform('mean')
    R['br']=R.b-R.groupby(k).b.transform('mean')
    for l,a,z in KIND+[('all',-91,91)]:
        r=R[(R.L>=a)&(R.L<z)]; g=lambda v:((r.br*r['r_'+v]).sum()/(r.br**2).sum(), ((r.br*r['r_'+v])**2).sum()**.5/(r.br**2).sum()); out.append('%s (%.0f%%): '%(l,100*len(r)/len(R))+' '.join('%s %+.2f±%.2f'%(n,*g(v)) for v,n in (('w','wOBA pts'),('h','hits'),('s','singles'),('xb','2B3B'),('hr','HR'))))
    return out
def low(R):
    r=R[R.L.between(0,8,inclusive='left')]; c=pd.cut(r.E,[0,70,80,88,95,102,125]); d=pd.cut(r.sp,[-181,-30,-15,0,15,30,181]); a=pd.cut(r.L,[-.1,2,4,6,8],right=False)
    f=lambda g:' '.join('%.0f (%.0f%%)'%(x.h.mean(),100*len(x)/len(r)) for _,x in r.groupby(g,observed=True)); return 'hits %.1f, extra bases %.1f, %.2f%% of balls | by mph <70 80 88 95 102: %s | by angle 0 2 4 6: %s | pulled to opposite <-30 -15 0 15 30: %s'%(r.h.mean(),r.xb.mean(),100*len(r)/len(R),f(c),f(a),f(d))
if __name__=='__main__':
    A=[('MLB',prep(pd.read_pickle(sys.argv[1]),0))]
    for a in sys.argv[2:]:
        n,x=a.split('=')
        with Pool(4) as p: A.append((n,prep(pd.concat(p.map(H.one,[f for d in x.split(',') for f in sorted(glob.glob(d+'/pitches-*'))]),ignore_index=True),1)))
    print('A mph of usual bat speed, on the same ball (4 mph, 4 degrees, 5 directions):')
    for n,R in A: print(n,len(R)); [print('   '+l) for l in slope(R)]
    print('Direction against bat speed: hitters\' slowest to fastest fifth, balls of 95+ mph at 20 to 45 degrees; share pulled past 20 degrees, middle, opposite past 20; homers; and at 8 to 20')
    for n,R in A:
        q=pd.qcut(R.b,5,labels=False)
        for l,a,z in (('hard flies',20,45),('hard liners',8,20)): r=R[(R.E>=95)&R.L.between(a,z)]; print('  ',n,l,' | '.join('%.0f %.0f %.0f, HR %.1f, w %.0f, mph %.1f'%(100*(g.sp<-20).mean(),100*g.sp.between(-20,20).mean(),100*(g.sp>20).mean(),g.hr.mean(),g.w.mean(),g.E.mean()) for _,g in r.groupby(q.reindex(r.index))))
    m=A[0][1]; k=lambda R:[(R.E//4).astype(int),(R.L//2).astype(int)]
    for n,R in A: print('low balls',n,low(R))
    q=m[m.L.between(0,8,inclusive='left')]; t=q.groupby([(q.E//4),(q.L//2)]).h.mean()
    for n,R in A[1:]: r=R[R.L.between(0,8,inclusive='left')]; print('  %s: hits %.1f; the same speeds and angles with MLB\'s hits %.1f'%(n,r.h.mean(),r.set_index([(r.E//4),(r.L//2)]).index.map(t).to_series().mean()))
