# 7b2g4e (749) part 1 (and 4): the ridge by pitch side, each against its own best depth.   python3 -I -B -W ignore part1.py
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib749 import *
d,o,_=load(); K={}; g=lambda v,s:' '.join('   na     ' if np.isnan(a) else '%5.1f (%.1f)'%(a,b) for a,b in zip(v,s)); yr=lambda Y:'; '.join(' '.join('na' if np.isnan(x) else '%.1f'%x for x in r) for r in Y)
for y,yn in (('h','HARD SHARE, points'),('lo','SPEED LOST, points')):
    for fo in (0,1):
        print('\n=== %s, %s: best depth; loss 12 deeper, 6 deeper, 6 farther, 12 farther'%(yn,'FAIR ONLY' if fo else 'ALL TOUCHED'))
        for s in (2,1,0):
            for n,q in (('MLB',d),('ours',o)): q=q[(q.side==s)&(q.fair|(fo==0))]; v,e,Y,R=ridge(q,y,n=='MLB'); K[n,y,fo,s]=(v,e,Y); c=R.curve(y); print('%-8s%-5s'%(SN[s],n),g(v,e),'| years',yr(Y)); print('      steps from 12, best step 0:',T(c-(c.max() if y=='h' else c.min()),'%+.1f'),'| thinnest %d'%R.n.min())
pd.to_pickle(K,W+'/k749.pkl')
print('\n=== all touched less fair only (what the fair-only view hides)')
for y in ('h','lo'):
    for s in (2,1,0):
        for n in ('MLB','ours'): a,b=K[n,y,0,s],K[n,y,1,s]; print('%-3s%-8s%-5s'%(y,SN[s],n),T(a[0]-b[0],'%+6.1f'),'| by year',yr(a[2]-b[2]))
print('\n=== part 4: the shift of the best depth, inside less outside, all touched (fair only)')
for y in ('h','lo'):
    for n,q in (('MLB',d),('ours',o)):
        r=[]
        for fo in (0,1): a,b=K[n,y,fo,2],K[n,y,fo,0]; f=q.fair|(fo==0); w=q.ins[f&(q.side==2)].mean()-q.ins[f&(q.side==0)].mean(); x=a[0][0]-b[0][0]; r.append('%.1f (%.1f) inches, %.1f a foot, years %s'%(x,np.hypot(a[1][0],b[1][0]),x/w,T(a[2][:,0]-b[2][:,0])))
        print(y,n,' | fair only '.join(r))
A=json.loads(subprocess.check_output(['node','-e',"process.env.LEVERS=require('fs').readFileSync('%s','utf8');const{loadCore}=require('/root/w/rpt/tools/lib/load');process.chdir('/root/w/rpt');const B=loadCore();require('/root/w/rpt/tools/lib/audit/r24arch/tweak.js')(B);console.log(JSON.stringify(B.tune.SWING.along))"%(HE+'/../r24-07b2pt1/arms/joined3.json')])); json.dump(A,open(W+'/along749.json','w'))
x=np.arange(20,55,.1); h=A['hand']; L=h['size']*(np.clip(h['from']-x,0,None)/10)**h['pow']+A['lose']/(1+np.exp(-(x-A['end'][0])/A['end'][1])); print('our kindest place along the bat %.1f inches (loss %.1f of 100, sq 1); foot/per = %.1f inches of depth for a foot inside'%(x[L.argmin()],100*L.min(),A['foot']/A['per']),{k:A[k] for k in ('at','per','foot','up','sd','end','lose','hand')})
