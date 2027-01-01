# part 3: homers of 100 fair at the same ball and the fences, as r24-07b2h7/fences.py, in a scratch copy with dragpower.patch.   H6=COPY/tools/lib/audit/r24-07b2h6 python -W ignore homers7a.py NAME..
import sys,os; sys.path.insert(0,os.environ['H6']); from lib6 import *; from parts import curve,use,half; ME=os.path.dirname(os.path.abspath(__file__)); assert 'powD' in open(os.environ['H6']+'/../../../../js/core/ball.js').read()
d=pd.read_pickle(TMP+'/pair.pkl'); d=d[d.la0>=14].reset_index(drop=True); tot={2024:123045,2025:123657,2026:123022}; f=d.f.clip(-45,45).values; sl=np.clip(((f+45)//7.5).astype(int),0,11); w=draws(d,41); m=d.y.isin((2024,2026)).values; M=half(curve(d.dist.values[m],f[m],d.hr.values[m]*1.)); T0=dict(m=1.472,bdrag=.571,at=10.51,k=.6417,by=0.,c=0.,drag=1.,lift=1.,powD=.125)
for n in sys.argv[1:]:
    q=dict(T0) if n=='today' else dict(T0,drag=.9424,lift=.9089,powD=.2814) if n=='steep' else json.load(open(ME+'/out/fit-%s.json'%n))['x']; L={'BALL.bend.m':q['m'],'BALL.bend.drag':q['bdrag'],'BALL.bend.at':q['at'],'BALL.bend.k':q['k'],'BALL.drag':.001524*q['drag'],'BALL.lift':.002626*q['lift'],'BALL.powD':q['powD'],'BALL.powL':.125}; x=w
    if q['by'] or q['c']:
        x=w.copy(); a0=w.aa; s=w.p
        for _ in range(3): x['aa']=a0+(q['by']*s-q['c'])/.5169; s=fly(x,'h7',levers=L,parks=1,seed=41).s0
        x['aa']=a0+(q['by']*s-q['c'])/.5169
    o=fly(x,'h7',levers=L,seed=41); miss=abs(o.dir-d.p).quantile(.999); C=curve(o.r.values,f,o.hr1.values); G=np.arange(-24,24.1,.5); add=[]
    for i in range(12): k=m&(sl==i); h=np.array([use(C,np.clip(o.r.values[k]-s_,0,469),f[k]).sum() for s_ in G]); h=h-np.interp(0,G,h)+o.hrs[k].sum(); add.append(np.interp(d.hr[k].sum(),h[::-1],G[::-1]))
    sm=np.convolve(np.r_[add[0],add,add[-1]],[.25,.5,.25],'valid'); ho=np.array(half(C)); e=ho+sm-np.array(M); DB=[-45,-30,-15,0,15,30,45.1]; H=100*(o.hrs-d.hr)
    print('%-9s homers of 100 fair, less MLB: 2024 %+.2f 2026 %+.2f 2025 %+.2f | fences that level them, less MLB\'s own, left line to right: mean %+.1f, worst %+.1f |'%(n,*[H[d.y==y].sum()/tot[y] for y in (2024,2026,2025)],e.mean(),e[np.argmax(abs(e))]),T(e,'%+4.0f'),'| aim off, 999th of 1000: %.2f'%miss,'| of 100 hard flies by side',T([H[m&(d.ev0>=95)&d.la0.between(20,40)&(d.p>=a)&(d.p<b)].mean() for a,b in zip(DB,DB[1:])],'%+5.1f'),flush=True)
