# 7b2f42 (711): doubled off of 100 catches with a man on, by launch band, in all and by the runner's base.   python3 -I -W ignore read42.py ARM ..
import sys, numpy as np
B=(('10 to 25',10,25),('under 10',-99,10),('25 up',25,99))
for a in sys.argv[1:]:
    D=[];n=[];bip=0;G=0
    for s in (631,632,633,634):
        f='/root/w/s42/%s-%d.f32'%(a,s); d=np.fromfile(f+'.q','f4').reshape(-1,6); g,b=map(int,open(f+'.n').read().split()); G+=g;bip+=b; D.append(d[np.isin(d[:,1],(0,2,3,4,5))])
    print('%s: balls in play a game %.1f (games %d)'%(a,bip/G,G))
    for bn,l,h in B:
        out=[]
        for k,lab in ((0,'all'),(1,'man on 1'),(2,'on 2'),(3,'on 3')):
            q=[]
            for d in D:
                z=d[(d[:,0]>=l)&(d[:,0]<h)]
                if k: z=z[(z[:,2].astype(int)&(1<<(k-1)))>0]; q.append(z[:,2+k]>0)
                else: q.append(z[:,3:6].sum(1)>0)
            all_=np.concatenate(q); p=all_.mean(); v=[x.mean() for x in q]
            e=100*max(np.sqrt(p*(1-p)/len(all_)),np.std(v,ddof=1)/2)
            out.append('%s %.1f (%s) %.1f n %d'%(lab,100*p,' '.join('%.0f'%(100*x) for x in v),e,len(all_)))
        print('  %-8s %s'%(bn,' | '.join(out)))
