# Does the lever play as the arithmetic says? Each factor of the exit speed, launch and place, played (balls in play, .s12 .s15 .s16) against sim15d.py's.   SCR=.. RULE=.. python3 match15d.py ARM-SEED FIT.json
from sim15d import *
a,f=sys.argv[1:3]; r=lambda e,w:np.fromfile(f'{S}/pit/{a}.{e}','<f4').reshape(-1,w); s=r('s12',24); q=r('s16',8); s15=r('s15',20)
n=len(s); isf=s[:,20]; hit=np.isfinite(isf)&(s[:,3]>50); ip=q[:,1]==0
R=json.load(open(os.environ['RULE'])); p=d0p(dict(P0)); p.update(json.load(open(f))); c=C.rows(); v=prep(c); o=play(v,p,R); w=o['fair']; line=1-o['line']
print('rows',n,'hit',hit.sum(),'s16',len(q),'in play by the chance',ip.sum(),'s15',len(s15))
t=v['t']; keep=1-np.minimum(.95,v['sq']*p['lk']*np.exp(np.array(p['ls'])[t])*(1-np.minimum(1,o['ev']*0+1))*1)
g=s[s15[:,0].astype(int)]

W=(~o['back'])*o['ch']; av=lambda x:np.average(x,weights=W)
def show(n,x,y): e=[10,25,50,75,90]; print('%-10s played %8.3f'%(n,x.mean()),np.percentile(x,e).round(3),'| told %8.3f'%av(y),wq(y,W,e).round(3))
print(np.nanmean(s15,0).round(3))
if 1:
    show('top',g[:,3],v['top']*p['tl']); show('bat',g[:,2],v['va']); show('sq',g[:,5],v['sq']); show('inside',g[:,6],v['ins']); show('time',g[:,12],np.ones(len(t))); show('loc',g[:,13],v['loc']*1.); show('dep',g[:,14],v['loc']); bar=1-np.minimum(.9,v['sq']*p['bl']*(abs(v['bar'])/10)**p['bp']*np.where(v['bar']>0,p['jam'],1)); show('bar',g[:,11],bar); show('off',g[:,10],(o['ev']-v['nev'])/(v['top']*p['tl']*bar*v['loc'])); show('barErr',g[:,8],c.tm.values)
z=q[ip]; show('x',z[:,2],o['x']); show('launch',z[:,3],np.clip(o['la'],-89,89)); show('attack',z[:,4],o['at']); show('depth',z[:,6],o['dep']); show('exit',s15[:,12],o['ev']); show('height',z[:,7],v['z']); show('pitch mph',s15[:,5],v['vb']/.915)
print('share in play of hit: played',round(ip.mean(),3),'told',round(W.mean(),3)); m=np.bincount(s15[:,1].astype(int),minlength=8)/len(s15); k=np.bincount(t,W)/W.sum(); print('types',m.round(3),k.round(3))
nb=g[:,7]; be=11.4479*g[:,6]+.0715*g[:,8]*0+nb; show('nBar',nb,v['bar']-11.4479*v['ins']-.0715*c.tm.values); show('barErr all',be,v['bar'])
of=1-(1-(o['ev']-v['nev'])/(v['top']*p['tl']*bar*v['loc'])); of=(o['ev']-v['nev'])/(v['top']*p['tl']*bar*v['loc']); tt=s15[:,1].astype(int); G=g[:len(tt)]
print('loss off centre by type, played then told; mean place',' '.join('%s %.3f %.3f (%.2f %.2f)'%(T[i],1-G[tt==i,10].mean(),1-np.average(of[t==i],weights=W[t==i]),z[tt==i,2].mean(),np.average(o['x'][t==i],weights=W[t==i])) for i in range(8)))
X=z[:,2]; print('by place, -1..1 by .25: played',[round(1-G[(X>=a)&(X<a+.25),10].mean(),3) for a in np.arange(-1,1,.25)],'told',[round(1-np.average(of[m],weights=W[m]),3) for a in np.arange(-1,1,.25) for m in[(o['x']>=a)&(o['x']<a+.25)]])
