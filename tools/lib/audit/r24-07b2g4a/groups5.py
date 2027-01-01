# 7b2g4a (728), part 5: 692a's four groups on 692's own ruler (../r24-07b2f23/part3.py: infielders' balls at tracked places scaled to the full count by man, result, speed and side).   python3 -I -W ignore groups5.py   (after ../r24-07b2f/join.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib728 import *
def mm(f):
    d=pd.read_csv(f,encoding='utf-8-sig',low_memory=False,usecols='launch_angle launch_speed hit_location des home_team game_year events stand hc_x hc_y game_pk at_bat_number'.split()); d=d[d.launch_angle.notna()&d.launch_speed.notna()&(d.launch_angle<10)&~d.des.fillna('').str.lower().str.contains('bunt')&(d.home_team!='COL')]
    return pd.DataFrame(dict(ev=d.launch_speed,la=d.launch_angle,man=d.hit_location.fillna(0).astype(int),y=d.game_year,hit=d.events.isin(['single','double','triple']),err=d.events=='field_error',L=(d.stand=='L')*1,g=np.degrees(np.arctan2(d.hc_x-126,205-d.hc_y))))
with Pool(4) as P: m=pd.concat(P.map(mm,sorted(glob.glob(W+'/bip/bip-*.csv'))),ignore_index=True)
j=pd.read_pickle(W+'/j.pkl'); j=j[(j.launch_angle<10)&((j.hit==0)|(j.hit_location==j.pos))].copy(); R=np.random.default_rng(1); G=15.
L=[]
for s in SEEDS:
    f=W+'/s728/joined-%d.f32'%s; a=np.fromfile(f,'f4').reshape(-1,31); q=np.fromfile(f+'.q','f4').reshape(-1,40)[:,:15].astype(float); assert len(a)==len(q) and np.allclose(a[:,0],q[:,0])
    d=pd.DataFrame(q,columns='ev la L px qcode who6 past6 inf mx my mt ox oy ot side'.split()); d['y']=s; L.append(d)
o=pd.concat(L,ignore_index=True); X=np.where(o.inf>=0,o.mx,o.ox); Z=np.where(o.inf>=0,o.my,o.oy); X=np.where(o.who6>=6,o.ox,X); Z=np.where(o.who6>=6,o.oy,Z); o['g']=np.where((X==0)&(Z==0),np.degrees(np.arcsin(np.clip(o.side/55,-1,1))),np.degrees(np.arctan2(X,Z)))
print('low balls a year: MLB',[len(q) for _,q in m.groupby('y')],'ours',[len(q) for _,q in o.groupby('y')]); B=np.array([-90,-40,-30,-20,-10,0,10,20,30,40,90])
def mh(d,y,lo,hi,Lf):
    h=np.zeros(len(B)-1); inf=d.man.between(3,6); h+=np.histogram(d.g[~inf],B)[0]
    for (p,a,b),q in d[inf].groupby(['man','hit','err']):
        t=j[(j.pos==p)&(j.hit==a*1)&(j.err==b*1)&(j.launch_speed>=lo)&(j.launch_speed<hi)&(j.stand==('L' if Lf else 'R'))]; t=t[t.y==y] if (t.y==y).sum()>=30 else t
        if len(t)<5: h+=np.histogram(q.g,B)[0]; continue
        e=R.uniform(-.5,.5,(2,20,len(t)))*G; gg=np.degrees(np.arctan2(t.tx.values+e[0],t.ty.values+e[1])); h+=np.histogram(gg,B)[0]/gg.size*len(q)
    return 1000*h/len(d)
for Lf,nm in ((0,'right'),(1,'left')):
    for lo,hi in ((85,130),(85,95),(95,130),(75,95),(0,75)):
        c=lambda d:d[(d.ev>=lo)&(d.ev<hi)&(d.L==Lf)]; M,O=c(m),c(o); a=np.array([mh(q,y,lo,hi,Lf) for y,q in M.groupby('y')]); b=np.array([1000*np.histogram(q.g,B)[0]/len(q) for _,q in O.groupby('y')]); s=-1 if not Lf else 1
        if Lf==0: a,b=a[:,::-1],b[:,::-1]
        # now strips run from the other way to pull for both sides
        print('%s %d to %d: MLB'%(nm,lo,hi),' '.join('%.0f'%v for v in a.mean(0)),'| ours',' '.join('%.0f'%v for v in b.mean(0)))
        for i,w in ((slice(4,6),'middle 20'),([0,1,8,9],'past 30'),(slice(7,10),'pull past 20'),(slice(0,3),'other past 20')):
            A,D=a[:,i].sum(1),b[:,i].sum(1); e=np.hypot(max(A.std(ddof=1)/3**.5,np.sqrt(A.mean()*(1000-A.mean())/len(M))),max(D.std(ddof=1)/2,np.sqrt(D.mean()*(1000-D.mean())/len(O)))); print('     %-13s MLB %.0f ours %.0f, %+.0f (%.0f), times %.2f (%.2f)'%(w,A.mean(),D.mean(),D.mean()-A.mean(),e,D.mean()/A.mean(),e/A.mean()))
