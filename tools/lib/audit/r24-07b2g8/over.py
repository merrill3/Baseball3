# 7b2g8 parts 1 to 3: the balls over a hung bat's ceiling, on MLB alone, each year.   python -W ignore over.py
import numpy as np,pandas as pd; T=lambda v,f='%.1f':' '.join(f%x for x in np.asarray(v,float).ravel()); Q=[.05,.1,.25,.5,.75,.9,.95]
s=pd.read_pickle('/root/w/sw.pkl'); s=s[(s.bat_speed>=50)&(s.r>=2)&(s.home_team!='XXX')&s[['z','ins','ad','aa','front','v','swing_path_tilt']].notna().all(axis=1)].copy(); s['h']=s.swing_path_tilt; N=s.groupby('yr').size(); s['all']=1; D=s[s.launch_angle.notna()&s.launch_speed.notna()].copy(); D['u']=D.launch_angle-D.aa; D['ex']=D.u-(90-D.h); D['vb']=.915*D.v; Y=(2024,2025,2026)
D['g']=np.where(D.ex>5,2,np.where((D.u>30)&(D.ex<-5),1,0)); D['cell']=np.digitize(D.z,[2.2,2.7,3.2])*20+np.digitize(D.h,[27,32,37])*5+np.digitize(D.ad,[-4,4,12,20])
def weigh(d):   # the others weighed to the over balls' height, hang and direction
    a=d[d.g==2].groupby('cell').size(); b=d[d.g==1].groupby('cell').size(); w=np.where(d.g==2,1.,d.cell.map(a/b).fillna(0)); return w
def wq(v,w,q=Q): i=np.argsort(v); c=(np.cumsum(w[i])-.5*w[i])/w.sum(); return np.interp(q,c,v[i])
def reg(d,w,cols): X=np.column_stack([np.ones(len(d))]+[d[c]-d[c].mean() for c in cols]); sw=np.sqrt(w); y=d.launch_speed.values; b,*_=np.linalg.lstsq(X*sw[:,None],y*sw,rcond=None); e=(y-X@b)*w; C=np.linalg.inv((X*w[:,None]).T@X); V=C@((X*e[:,None]).T@(X*e[:,None]))@C; return b[1:],np.sqrt(np.diag(V))[1:],1-np.average((y-X@b)**2,weights=w)/np.average((y-np.average(y,weights=w))**2,weights=w)
print('### 1. whose speed'); D['u2']=(D.u-55)**2
for y in Y:
    d=D[D.yr==y]; w=weigh(d); o=[]
    for n,k,ww,ct in (('over',d.g==2,w,['ex']),('others, same cells',d.g==1,w,['ex','u2']),('fair flies 20 to 40',(d.r==3)&d.launch_angle.between(20,40)&(d.u<30),np.ones(len(d)),['u','u2'])):
        k=k.values; b,se,r2=reg(d[k],ww[k],['vb','bat_speed']+ct); o.append('%s: pitch %+.2f (%.2f) bat %+.2f (%.2f) r2 %.2f'%(n,b[0],se[0],b[1],se[1],r2))
    print(y,'n over %d'%(d.g==2).sum(),'|',' | '.join(o))
for y in Y:
    d=D[D.yr==y]; w=weigh(d); print(y,'speed 5 to 95: over',T(wq(d.launch_speed.values[d.g==2],w[d.g==2]),'%.0f'),'| others',T(wq(d.launch_speed.values[d.g==1],w[d.g==1]),'%.0f'),'| over, less the pitch at the plate',T((d.launch_speed-d.vb)[d.g==2].quantile(Q),'%.0f'),'| others',T(wq((d.launch_speed-d.vb).values[d.g==1],w[d.g==1]),'%.0f'))
d=D[D.g==2]; print('over, speed 10 50 90 by how far past (5, 10, 15, 20 up):',' / '.join(T(d.launch_speed[(d.ex>a)&(d.ex<=a+5)].quantile([.1,.5,.9]),'%.0f') for a in (5,10,15,20)),'| by pitch at the plate to 74, 79, 84, 88, past:',T([d.launch_speed[np.digitize(d.vb,[74,79,84,88])==i].median() for i in range(5)]),'| by bat to 64 68 72 76 past',T([d.launch_speed[np.digitize(d.bat_speed,[64,68,72,76])==i].median() for i in range(5)]))
print('### 2. read or filled in')
for y in Y:
    d=D[D.yr==y]; e=(d.launch_speed*10).round().astype(int); p=pd.crosstab(e,d.launch_angle.astype(int)); p=p.reindex(range(150,1250),fill_value=0).reindex(columns=range(-89,91),fill_value=0).values.astype(float); c=lambda a:np.pad(a,((6,6),(1,1))); sm=np.zeros_like(p); P=c(p)
    for i in range(-6,7):
        for j in range(-1,2):
            if (i,j)!=(0,0): sm+=P[6+i:6+i+p.shape[0],1+j:1+j+p.shape[1]]
    sm/=38.; hot=(p>=8)&(p>5*(sm+.5)); I=np.argwhere(hot); hotset={(i+150,j-89) for i,j in I}; h=np.array([(a,b) in hotset for a,b in zip(e,d.launch_angle.astype(int))]); top=sorted(((p[i,j],(i+150)/10,j-89,sm[i,j]) for i,j in I),reverse=True)[:4]
    print(y,'in pairs repeated 5 times past their neighbors, of 100: over %.2f, others %.2f, all touched %.2f; the most repeated'%(100*h[d.g==2].mean(),100*h[d.g==1].mean(),100*h.mean()),[(int(a),b,int(c_),round(m,1)) for a,b,c_,m in top],'| most repeated among over',(lambda q:(q.index[0],int(q.iloc[0]),int(q.iloc[1])))(d[d.g==2].groupby(['launch_speed','launch_angle']).size().sort_values(ascending=False)),'| launch at 5s and 10s: over %.1f others %.1f'%(100*(d.launch_angle[d.g==2]%5==0).mean(),100*(d.launch_angle[d.g==1]%5==0).mean()))
sh=lambda k:100*k.groupby(D.yr).mean(); ov=D.g==2; print('of 100 with a launch, by year',T(sh(ov),'%.2f')); m=np.floor(D.gday/30.4)+1; print('no date, of 100: %.2f'%(100*D.gday.isna().mean())); t=pd.crosstab([D.yr],m,values=ov*100.,aggfunc='mean'); print('by month of the year\n',t.round(2).to_string())
x=D.assign(o=ov*100.).groupby(['home_team','yr']).o.agg(['mean','size']).unstack(); mm=x['mean']; n=x['size']; se2=(mm*(100-mm)/n).mean().mean(); print('parks: middle %.2f, lowest %.2f %s highest %.2f %s; year on year r %s; true spread %.2f'%(mm.mean(axis=1).median(),mm.mean(axis=1).min(),mm.mean(axis=1).idxmin(),mm.mean(axis=1).max(),mm.mean(axis=1).idxmax(),T([mm[2024].corr(mm[2025]),mm[2025].corr(mm[2026])],'%.2f'),np.sqrt(max(0,mm.var().mean()-se2))))
w=np.concatenate([weigh(D[D.yr==y]) for y in Y]); DD=pd.concat([D[D.yr==y] for y in Y])
for c in ('bat_speed','aa','front','h','ad','swing_length'): a=DD[c].values; ok=~np.isnan(a); print('  %-12s over %s | others %s'%(c,T(wq(a[ok&(DD.g==2)],w[ok&(DD.g==2)])),T(wq(a[ok&(DD.g==1)],w[ok&(DD.g==1)]))))
print('### 3. where: over, of 100 touched with a launch (2024 2025 2026) ; of 100 undercut past 30')
KG=dict(FF='1 four',SI='2 sink',FC='3 cut',SL='4 slide',ST='4 slide',CU='5 curve',KC='5 curve',CH='6 change',FS='6 change'); U=D.u>30
for n,k in (('height to 1.7 2.2 2.7 3.2 3.7',np.digitize(D.z,[1.7,2.2,2.7,3.2,3.7])),('side away to in',np.digitize(D.ins,[-.7,-.3,.1,.5])),('kind',D.pitch_type.map(KG)),('depth to 17 23 30 38 46',np.digitize(D.front,[17,23,30,38,46])),('points to -16 -8 -1 6 14 22',np.digitize(D.ad,[-16,-8,-1,6,14,22])),('hang to 24 28 32 36 40',np.digitize(D.h,[24,28,32,36,40])),('climb to 0 5 10 15',np.digitize(D.aa,[0,5,10,15])),('strikes',D.strikes),('left right',D.R*1),('pitch speed to 82 88 93 97',np.digitize(D.v,[82,88,93,97])),('foul fair',D.r)):
    k=pd.Series(k,index=D.index); a=(ov*100.).groupby([k,D.yr]).mean().unstack(); b=(ov[U]*100.).groupby(k[U]).mean(); print('  %-30s'%n,' / '.join(T(a.loc[i]) for i in a.index),' ; ',T(b.reindex(a.index)))
print('how far past: of 100 touched with a launch, more than -10 -5 0 5 10 15 20 30 past: '+' | '.join('%d '%y+T([100*(D.ex[D.yr==y]>a).mean() for a in (-10,-5,0,5,10,15,20,30)],'%.2f') for y in Y))
f=pd.cut(D.h,[0,24,28,32,36,40,90],labels=False); a=D.groupby(f).agg(h=('h','mean')); print('the turn at 90 95 97.5 99 99.7 of 100 by hang',T(a.h,'%.0f'),': '+' / '.join(T(D.u[f==i].quantile([.9,.95,.975,.99,.997]),'%.0f') for i in range(6)),'| falls a degree of hang',T([-np.polyfit(a.h,[D.u[f==i].quantile(q) for i in range(6)],1)[0] for q in (.9,.95,.975,.99,.997)],'%.2f'))
f2=pd.cut(D.h[U],[0,24,28,32,36,40,90],labels=False); print('  the same among undercut past 30 only: falls',T([-np.polyfit(a.h,[D.u[U][f2==i].quantile(q) for i in range(6)],1)[0] for q in (.5,.75,.9,.95,.99)],'%.2f'))
