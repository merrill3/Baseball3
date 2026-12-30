# 7b2f21 (690), part 3: hard balls over the infield by 5 degrees, right-handers; low balls short had.   python3 -I -W ignore part3.py
import glob,numpy as np,pandas as pd
S=(631,632,633,634); Y=(2024,2025,2026); E=np.arange(-45,50,5)
def rows(k,n,cols): return pd.concat([pd.DataFrame(np.fromfile('/root/w/s21/t5-%d.f32.%s'%(s,k),'f4').reshape(-1,n)[:,:len(cols)].astype(float),columns=cols).assign(y=s) for s in S],ignore_index=True)
C='launch_angle launch_speed hit_location des home_team game_year events hc_x hc_y stand game_pk at_bat_number'.split(); L=[]
for f in sorted(glob.glob('/root/w/bip/bip-*.csv')):
    d=pd.read_csv(f,encoding='utf-8-sig',usecols=C); d=d[~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')&(d.events!='home_run')&(d.launch_angle<17)&d.launch_speed.notna()].drop_duplicates(['game_pk','at_bat_number'])
    x,z=(d.hc_x-126)*2.375,(205-d.hc_y)*2.375; L.append(pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,L=(d.stand=='L')*1,man=d.hit_location.fillna(0).astype(int),g=np.degrees(np.arctan2(x,z)),r=np.hypot(x,z),y=d.game_year)))
m=pd.concat(L,ignore_index=True); m=m[m.g.notna()]
o=rows('b',12,'ev la L code who x yy side sx sy g150 k'.split()); o=o[o.code!=11]; o['man']=o.who+1; o['g']=np.degrees(np.arctan2(o.x,o.yy)); o['r']=np.hypot(o.x,o.yy); o['g55']=np.degrees(np.arcsin(o.side/55))
print('ours with no place: %d of %d'%((o.r==0).sum(),len(o))); o.loc[o.r==0,'g']=o.g150
def by(d,c='g'): return np.array([[1000*((d[c]>=a)&(d[c]<a+5)&(d.y==y)).sum()/max(1,(d.y==y).sum()) for y in sorted(d.y.unique())] for a in range(-45,45,5)])
def show(nm,M,O,c='g',full=False):
    A,B=by(M),by(O,c); print('%s: MLB %d, ours %d; infield had %.1f, %.1f of 100'%(nm,len(M),len(O),100*M.man.between(1,6).mean(),100*O.man.between(1,6).mean()))
    for i,a in enumerate(range(-45,45,5)):
        if not full and not -25<=a<15: continue
        p,q=A[i].mean(),B[i].mean(); e1=max(np.sqrt(p*1000/len(M)),A[i].std(ddof=1)/3**.5); e2=max(np.sqrt(q*1000/len(O)),B[i].std(ddof=1)/2)
        print('  %4d %4d  %6.1f (%s)  %6.1f (%s)  x%.2f (%.2f)  %+.1f (%.1f)%s'%(a,a+5,p,' '.join('%.0f'%v for v in A[i]),q,' '.join('%.0f'%v for v in B[i]),q/p,q/p*np.hypot(e1/p,e2/q),q-p,np.hypot(e1,e2),' <' if a==-10 else ''))
if __name__=='__main__':
    f=lambda d,a=10,b=16.001,L=0:d[(d.la>=a)&(d.la<b)&(d.ev>=95)&(d.L==L)]
    show('ALL 10-16, 95 up, right',f(m),f(o),full=True); show('outfield had, right',f(m)[f(m).man>=7],f(o)[f(o).man>=7])
    def one(nm,M,O,c='g'): A,B=by(M)[7],by(O,c)[7]; p,q=A.mean(),B.mean(); print('  strip -10 to -5, %-22s %.1f, %.1f x%.2f (%.2f)  | -10 to +10: %.0f, %.0f'%(nm,p,q,q/p,q/p*np.sqrt(1000/p/len(M)+1000/q/len(O)),by(M)[7:11].sum(0).mean(),by(O,c)[7:11].sum(0).mean()))
    one('line at 55 ft',f(m),f(o),'g55'); one('direction at 150 ft',f(m),f(o),'g150'); one('launch 10 to 13',f(m,10,13),f(o,10,13)); one('launch 13 to 16',f(m,13),f(o,13)); one('left-handers',f(m,L=1),f(o,L=1))
