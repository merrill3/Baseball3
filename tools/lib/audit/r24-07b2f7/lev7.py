# 7b2f7 (624): MLB's low balls through our field on the measured starts, of 1,000: through, outs of 100, infield hits, by single year, by direction reading (M put right, W as written); by speed and hand. Error of through about .4.   run.py lev7.py ARM ..
import sys,numpy as np,pandas as pd
q=pd.read_pickle('/root/w/q.pkl'); yy=q.y.values; q['th']=(q.pos>=7)*1.; q['ih']=((q.hit==1)&(q.pos<7))*1.; ev=q.ev.values; R=q.R.values.astype(bool); K=[('2024',yy==2024),('2025',yy==2025),('2026',yy==2026)]; SP=((0,70),(70,85),(85,95),(95,140))
print('MLB     ',' | '.join('%s %.1f; %.1f; %.1f'%(n,1000*q.th[k].mean(),100*q.out[k].mean(),1000*q.ih[k].mean()) for n,k in K),'| through by speed 0 70 85 95:',' '.join('%.0f'%(1000*q.th[(ev>=a)&(ev<b)].mean()) for a,b in SP),'| R L',' '.join('%.0f'%(1000*q.th[R==h].mean()) for h in (True,False)),'| outs by 1B 2B 3B SS',' '.join('%.0f'%(1000*(q.out&(q.pos==p)).mean()) for p in (3,4,5,6)))
for a in sys.argv[1:]:
    for z in 'MW':
        o=np.fromfile('/root/w/t/%s-%s.f32'%(a,z),'f4').reshape(-1,28); o=o[o[:,15]==0]; i=o[:,0].astype(int); w=o[:,2]; t=(w>=6)&(w<=8); h=(o[:,18]>0)&(o[:,1]!=7); u=(o[:,18]==0)
        print('%-4s %s  '%(a,z),' | '.join('%s %.1f; %.1f; %.1f'%(n,1000*t[k[i]].mean(),100*u[k[i]].mean(),1000*(h&~t)[k[i]].mean()) for n,k in K),'| through by speed:',' '.join('%.0f'%(1000*t[(ev[i]>=x)&(ev[i]<y)].mean()) for x,y in SP),'| R L',' '.join('%.0f'%(1000*t[R[i]==s].mean()) for s in (True,False)),'| outs by',' '.join('%.0f'%(1000*(u&(w==p)).mean()) for p in (2,3,4,5)))
