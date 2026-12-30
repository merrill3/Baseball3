# 7b2f20 (688): the catcher's and pitcher's flat chance of a misplay under 60 mph, on paper at a push.   python3 -I -W ignore men20.py sets.json INDEX [ARM]
# A hit or error if the seconds lost (exponential, his mean) and the close play's luck pass his margin at first held clean; his hands taken as average. MLB: his own balls under 60 mph, by year.
import os,sys; sys.path.insert(0,os.path.dirname(os.path.abspath(sys.argv[0]))); i=int(sys.argv[2]); argv=sys.argv; sys.argv=[argv[0],argv[1],(argv[3:4] or ['t3e'])[0]]
from fit20 import *
SD=float(os.environ.get('SD','.07')); U=(np.arange(40)+.5)/40; P20=pd.read_pickle('/root/w/mlb20.pkl')
f=lambda m:1/(1+np.exp(np.clip(m/SD,-50,50)))
for j,nm,mean,man in ((1,'C',1.329,2),(0,'P',2.1,1)):
    k=(R[:,0]<60)&(R[:,4+5*i]==j); m=R[k,7+5*i]; ev=R[k,0]; cl=f(m); lo=np.mean([f(m+mean*np.log(1-u)) for u in U],axis=0)
    at,name=(.1098,'infielders') if j else (.868,'his own'); p0=np.minimum(.9,at*np.exp(.327*(ev-90)/10)); d=P20[(P20.ev<60)&(P20.man==man)&(P20.la<=-36)]; he=d.hit|d.err; w=100*he.mean()
    a=P20[(P20.ev<60)&(P20.man==man)]; a_=100*(a.hit|a.err)
    print('%s n %d, margin s 10 50 90 %s | clean %.1f, always misplayed %.1f; today (%s) %.1f | MLB under -35: %.1f (%s), all launches %.1f (%s; n %d) | slow to match all-launch: %.3f, under -35: %.3f'%(nm,k.sum(),np.round(np.percentile(m,[10,50,90]),2),100*cl.mean(),100*lo.mean(),name,100*(cl+p0*(lo-cl)).mean(),w,' '.join('%.1f'%(100*he[d.y==y].mean()) for y in YRS),a_.mean(),' '.join('%.1f'%a_[a.y==y].mean() for y in YRS),len(a),(a_.mean()/100-cl.mean())/(lo.mean()-cl.mean()),(w/100-cl.mean())/(lo.mean()-cl.mean())))
