# 7b2h8, part 3: where a chop first lands, from MLB's own records: the pitch's path to the place the bat met it (Savant's intercept point less the batter's usual place that season), its height there, the launch and speed.   python3 -I -W ignore land8.py   -> /root/w/land.pkl
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib8 import *
import glob
C='game_pk at_bat_number vx0 vy0 vz0 ax ay az plate_x plate_z intercept_ball_minus_batter_pos_y_inches release_pos_x release_pos_y release_pos_z'.split(); PL=17/12; R=.121
b=pd.concat([pd.read_csv(f,low_memory=False,usecols=C) for f in glob.glob('/root/w/bip/*.csv')]).drop_duplicates(['game_pk','at_bat_number']); b['ab']=b.game_pk*1000+b.at_bat_number
s=pd.concat([pd.read_csv('/root/w/st/stance%d.csv'%y,encoding='utf-8-sig').assign(y=y) for y in YS]); s=s.rename(columns=dict(id='batter')); s['R']=s.side.str[0]=='R' if 'side' in s else s.bat_side.str[0]=='R'
m=real(); m=m.merge(b.drop(columns=['game_pk','at_bat_number'],errors='ignore'),on='ab',how='left',suffixes=('','_b')); m=m.merge(s.groupby(['batter','y','R'])[['avg_batter_y_position']].mean().reset_index(),on=['batter','y','R'],how='left')
m['front']=(m.intercept_ball_minus_batter_pos_y_inches-m.avg_batter_y_position)/12   # feet in front of the plate's front edge
sol=lambda Y:(-m.vy0-np.sqrt(np.maximum(0,m.vy0**2-2*m.ay*(50-Y))))/m.ay
tr=sol(m.release_pos_y); at=lambda T,p,v,a:m[p]+m[v]*(T-tr)+.5*m[a]*(T*T-tr*tr)
T0=sol(PL); e=at(T0,'release_pos_z','vz0','az')-m.plate_z; print('height at the plate\'s front, my path less Savant\'s plate_z, ft, by year (middle, sd): '+' | '.join('%d %+.3f %.3f'%(y,e[m.y==y].median(),e[m.y==y].std()) for y in YS)); T1=sol(PL/2); e=at(T1,'release_pos_z','vz0','az')-m.plate_z; print('   at its middle: '+' | '.join('%d %+.3f %.3f'%(y,e[m.y==y].median(),e[m.y==y].std()) for y in YS))
T=sol(PL+m.front); m['z']=at(T,'release_pos_z','vz0','az'); m['x0']=at(T,'release_pos_x','vx0','ax')
g=32.17; w=m.ev*22/15; L=np.radians(m.la); c,s_=w*np.cos(L),-w*np.sin(L); h=m.z-R; m['bad']=(h<=0.05); h=h.clip(lower=.05); t=(-s_+np.sqrt(s_*s_+2*g*h))/g; d=c*t; q=np.radians(m.q); m['t0']=t; m['down']=s_+g*t; m['d']=d; m['ly']=m.front+d*np.cos(q); m['lx']=m.x0+d*np.sin(q)   # feet past the plate's front edge
def onplate(x,y): b=y+PL; return (y<=0)&(b>=0)&(np.abs(x)<=np.minimum(8.5/12,b))   # the back 8.5 in taper to a point
m['plate']=onplate(m.lx,m.ly); ok=m.z.notna()&m.front.notna()&(m.front.abs()<4); print('chops with a place: %d of %d; at or under the ground by the path (left out) %d'%(ok.sum(),len(m),(ok&m.bad).sum())); m=m[ok&~m.bad].copy(); m.to_pickle('/root/w/land.pkl')
B=(('band 30-50',(0,1)),('50-60',(2,)),('60-70',(3,)),('70-80',(4,)),('80-95',(5,)))
for lo in (-30,-45,-60):
    print('\nunder %d: contact height; feet in front of the plate; feet past the front edge where it lands (10 25 50 75 90); downward speed there, ft/s; on the plate of 100'%lo)
    for n,b in B: x=m[(m.la<lo)&m.band.isin(b)]; print('  %-10s %5d | %s | %s | %s | %s | %.1f'%(n,len(x),pc(x.z,'%4.1f'),pc(x.front,'%4.1f'),pc(x.ly,'%4.1f'),pc(x.down,'%4.0f'),100*x.plate.mean()))
Z=(('on the plate',lambda x:x.plate),('behind or beside it, no plate',lambda x:~x.plate&(x.ly<=0)),('0 to 3 ft past',lambda x:(x.ly>0)&(x.ly<=3)),('3 to 8',lambda x:(x.ly>3)&(x.ly<=8)),('beyond 8',lambda x:x.ly>8))
def row(x): n=len(x); return 'n %4d hits %s (%.1f) | P C 1B 2B 3B SS %s | P feet %s | C feet %s | launch %.0f speed %.0f'%(n,'%4.1f'%(100*x.hit.mean()),100*np.sqrt(x.hit.mean()*(1-x.hit.mean())/max(n,1)),f0([100*(x.pos==k).mean() for k in range(1,7)]),pc(x.r_[x.pos==1]),pc(x.r_[x.pos==2]),x.la.median(),x.ev.median()) if n>=25 else 'n %d'%n
for lo,bs in ((-30,(0,1)),(-30,(2,3,4,5)),(-45,(0,1)),(-45,(2,)),(-45,(3,)),(-45,(4,5)),(-45,(3,4,5))):
    x=m[(m.la<lo)&m.band.isin(bs)]; print('\nunder %d, %d to %d mph'%(lo,E[bs[0]][0],E[bs[-1]][1])); [print('   %-30s %s'%(n,row(x[f(x)]))) for n,f in Z]
print('\nTHE PLATE AGAINST DIRT, 60 to 95 mph under -45, the same speed, angle, direction, batter\'s speed: hits of 100 more on the plate than 0 to 3 ft past it (error)')
def reg(x,y,extra=None):
    X=np.column_stack([np.ones(len(x)),x.k,x.ev-75,(x.ev-75)**2/100,x.la+55,(x.la+55)**2/100,x.q*np.where(x.R,-1,1)/10,(x.q/10)**2,x.v.fillna(27.5)-27.5,x.R*1.,(x.ev-75)*(x.la+55)/100]); b=np.linalg.lstsq(X,y,rcond=None)[0]; e=y-X@b; V=np.linalg.inv(X.T@X); return 100*b[1],100*np.sqrt((V@(X.T*(e*e).values@X)@V)[1,1])
for nm,lo,bs in (('60 to 95, under -45',-45,(3,4,5)),('70 to 95, under -45',-45,(4,5)),('50 to 95, under -45',-45,(2,3,4,5)),('30 to 60, under -45',-45,(0,1,2))):
    x=m[(m.la<lo)&m.band.isin(bs)&(m.plate|((m.ly>0)&(m.ly<=3)))].copy(); x['k']=x.plate*1.; r=[reg(x,x.hit*1.)]+[reg(x[x.y==y],x.hit[x.y==y]*1.) for y in YS]; i=[reg(x,(x.pos==p)*1.) for p in (2,1)]; o=x[x.pos==1]; ft=reg(o,o.r_/100)
    u=m[(m.la<lo)&m.band.isin(bs)&~m.plate&(m.ly>0)&(m.ly<=3)].copy(); u['k']=(u.ly<=1)*1.; pl=reg(u,u.hit*1.)
    print('   %-22s n %d, %d on it: all %+.1f (%.1f); by year %s | the catcher has it %+.1f (%.1f), the pitcher %+.1f (%.1f), his feet %+.1f (%.1f) | for scale, dirt 0 to 1 ft against 1 to 3: %+.1f (%.1f)'%(nm,len(x),x.k.sum(),*r[0],'  '.join('%+.1f (%.1f)'%a for a in r[1:]),*i[0],*i[1],*ft,*pl))
print('\nHITS by where it lands, 60 to 95 mph under -45, half feet past the front edge:'); x=m[(m.la<-45)&m.band.isin((3,4,5))]; k=np.floor(x.ly*2)/2
for a,h in x.groupby(k): 
    if len(h)>=40: print('   %+.1f: n %4d hits %4.1f (%.1f) launch %.0f speed %.0f'%(a,len(h),100*h.hit.mean(),100*h.hit.std()/np.sqrt(len(h)),h.la.median(),h.ev.median()))
