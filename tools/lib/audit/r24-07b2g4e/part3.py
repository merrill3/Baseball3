# 7b2g4e (749) part 3: our place along the bat, from the run.   python3 -I -B -W ignore part3.py (after part1.py)
import sys,os; sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from lib749 import *
_,o,_=load(); A=json.load(open(W+'/along749.json')); J=json.load(open(HE+'/../r24-07b2pt1/arms/joined3.json')); B=json.loads(subprocess.check_output(['node','-e',"process.chdir('/root/w/rpt');const B=require('/root/w/rpt/tools/lib/load').loadCore();process.env.LEVERS=require('fs').readFileSync('%s','utf8');require('/root/w/rpt/tools/lib/audit/r24arch/tweak.js')(B);console.log(JSON.stringify([B.tune.SWING.barrelSlip,B.tune.BAT.batSpeed]))"%(HE+'/../r24-07b2pt1/arms/joined3.json')]))
sq=o.sqh*np.exp(B[0]*(o.hz-B[1])); o['tip']=100*sq*A['lose']*o.end; o['hand']=100*sq*A['hand']['size']*(np.clip(A['hand']['from']-o.spot,0,None)/10)**A['hand']['pow']; print('place model check: end from spot, gap most %.5f; mean sq %.3f; loss past the .9 cap: %d balls'%(np.abs(o.end-1/(1+np.exp(-(o.spot-A['end'][0])/A['end'][1]))).max(),sq.mean(),(o.tip+o['hand']>90).sum()))
o['dp']=A['per']*(o.out0-30); o['sd_']=-A['foot']*o.ins; o['ht']=-A['up']*(o.z-2.4); o['dr']=o.spot-A['at']-o.dp-o.sd_-o.ht; print('the draw, over along.sd: mean %.3f sd %.3f'%((o.dr/A['sd']).mean(),(o.dr/A['sd']).std()))
e=lambda q,f:np.std([f(x) for _,x in q.groupby('y')],ddof=1)/2
def show(q):
    for j in list(range(6))+['all']:
        x=q if j=='all' else q[q.b==j]
        if len(x)<30: print('   band',j,'THIN',len(x)); continue
        v=x.spot.var(); c=[100*np.cov(x[k],x.spot)[0,1]/v for k in ('dp','sd_','ht','dr')]; s=x.spot
        print('   %-4s n %6d%s place %.1f (%.2f) sd %.1f (%.2f) | %s | past 43 %.1f (%.1f) 46 %.1f (%.1f) | tip %.1f (%.2f) 50th %.1f 90th %.1f | hands %.1f (%.2f) 50th %.1f 90th %.1f | spread: depth side height draw %s'%(j if j=='all' else j+1,len(x),' THIN in a season' if x.groupby('y').size().min()<30 else '',s.mean(),e(x,lambda a:a.spot.mean()),s.std(),e(x,lambda a:a.spot.std()),T(np.percentile(s,[10,50,90])),100*(s>43).mean(),e(x,lambda a:100*(a.spot>43).mean()),100*(s>46).mean(),e(x,lambda a:100*(a.spot>46).mean()),x.tip.mean(),e(x,lambda a:a.tip.mean()),*np.percentile(x.tip,[50,90]),x['hand'].mean(),e(x,lambda a:a['hand'].mean()),*np.percentile(x['hand'],[50,90]),T(c,'%.0f')))
for fo in (1,0):
    q=o[o.fair&(o.la<10)] if fo else o; print('\n=== %s'%('FAIR, UNDER 10' if fo else 'ALL TOUCHED')); show(q)
    for s in (2,1,0): print('  --',SN[s]); show(q[q.side==s])
