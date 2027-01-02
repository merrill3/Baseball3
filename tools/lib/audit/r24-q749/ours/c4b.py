import sys; sys.path.insert(0,'/tmp/claude-0/s/436410762147/scratchpad/v749/ours'); from lib import *
from math import erf
d=load(); keep=d['high']==0; ED=np.arange(12,49,3); k=np.digitize(d['dep'],ED)-1; side=np.digitize(d['ins'],SC); C=A['climb']
past=A['over']*d['end']+C['fall']*np.maximum(0,d['out1']-C['from'])-C['rise']*np.clip(d['out1']-30,-20,20)
mid=-(H['c1']*(d['usual']+d['aim'])-H['broad'][1])   # the bell's middle without `past`, as inches under (+)
f=lambda v:' '.join('%.2f'%x for x in v)
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')):
    m=keep&(side==s)&(k>=0)&(k<12); g=lambda v:[v[m&(k==j)].mean() for j in range(12)]
    print(nm,'| x*R',f(g(d['x']*H['R'])),'\n    usual-miss part (inches under)',f(g(mid)),'\n    past (inches over)',f(g(past-d['over'])),'\n    pitch height ft',f(g(d['z'])),'| mph',' '.join('%.1f'%x for x in g(d['mph'])),'| fastball share',f(g((d['type']<=2)*1.)),'| timing ms',' '.join('%.0f'%x for x in g(d['tm'])))
# kindest mean place with the draw in
sq=.884; sp=np.linspace(0,80,1601)
loss=np.minimum(.9,sq*(A['hand']['size']*(np.maximum(0,A['hand']['from']-sp)/10)**A['hand']['pow']+A['lose']/(1+np.exp(-(sp-A['end'][0])/A['end'][1]))))
for sdv,lab in ((A['sd'],'draw alone 5.93'),(6.7,'draw and the side inside a third 6.7'),(8.3,'whole band 8.3')):
    ms=np.arange(25,46,.1); w=lambda m_:np.exp(-.5*((sp-m_)/sdv)**2)
    el=[(w(m_)*loss).sum()/w(m_).sum() for m_ in ms]; eh=[(w(m_)*(loss<=.095)).sum()/w(m_).sum() for m_ in ms]; eg=[(w(m_)*np.log(1-loss)).sum()/w(m_).sum() for m_ in ms]
    print('kindest mean place,',lab,': least mean loss at %.1f (loss %.1f of 100); most log speed kept at %.1f; most balls under 9.5 of 100 lost at %.1f'%(ms[int(np.argmin(el))],100*min(el),ms[int(np.argmax(eg))],ms[int(np.argmax(eh))]))
# depth where the mean place is the kindest, by side: line through the steps
for s,nm in ((2,'inside'),(1,'middle'),(0,'outside')):
    m=keep&(side==s)&(k>=0)&(k<12); c=np.polyfit(d['dep'][m],d['spot'][m],1); print(nm,'mean place = %.2f + %.3f x depth; equals 35.9 at depth %.1f ; at 35.3: %.1f'%(c[1],c[0],(35.9-c[1])/c[0],(35.3-c[1])/c[0]))
