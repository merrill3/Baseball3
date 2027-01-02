import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
d=load(); n=len(d['y']); print('rows',n,'high',int(d['high'].sum()))
r=d['route']
for k in range(1,8):
    m=r==k; print('route',k,'n',int(m.sum()),'share %.3f'%m.mean(),'gs nan share %.3f'%np.isnan(d['gs'][m]).mean() if m.sum() else '', 'ne==0 %.3f'%(d['ne'][m]==0).mean() if m.sum() else '','p nan %.3f'%np.isnan(d['p'][m]).mean() if m.sum() else '', 'la<10 share %.3f'%(d['la'][m]<10).mean() if m.sum() else '')
P=physics(d)
ok=r>=3
g=np.abs(np.round(np.maximum(20,P['ev']),1)-d['ev'])[ok]; print('on-field balls: my ev vs recorded ev: max gap %.4f, 99.99th %.4f, share>0.06: %.6f'%(g.max(),np.percentile(g,99.99),(g>0.06).mean()))
gl=r<3
g2=np.abs(np.round(np.maximum(20,P['mev']),1)-d['ev'])[gl]; print('glanced/backward: my met.ev vs recorded: max gap %.4f share>0.06 %.6f'%(g2.max(),(g2>.06).mean()))
# end from spot
e=1/(1+np.exp(-(d['spot']-A['end'][0])/A['end'][1])); print('end from spot max gap %.6f'%np.abs(e-d['end']).max())
# la check for on-field
gla=np.abs(np.round(np.clip(P['mla'],-80,89),1)-d['la'])[ok]; print('on-field: my launch vs recorded: max %.4f share>.06 %.6f'%(gla.max(),(gla>.06).mean()))
print('cap .9 hits lossBar:',int((P['hand']+P['tip']>.9).sum()),' lossOff .95 cap:',int((P['lossOff']>=.95).sum()))
print('glanced: |met la|>=90 share among route1 %.4f route2 %.4f'%((np.abs(P['mla'][r==1])>=90).mean(),(np.abs(P['mla'][r==2])>=90).mean()))
print('sq mean %.4f sd %.4f; sqh mean %.4f'%(P['sq'].mean(),P['sq'].std(),d['sqh'].mean()))
np.save(S+'/P_ev.npy',P['ev'])
