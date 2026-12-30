# 7b2f18 (683): who touches first under other levers, on the same balls (rec18.js asked the game's own infieldStop): the pitcher's balls by kind, of 1,000 low balls, over MLB's; those met over 6 ft to the side; and who loses or gains them.   python3 -I -W ignore paper18.py ARM 'SETS'
import os,sys; H=os.path.dirname(os.path.abspath(sys.argv[0])); os.chdir(H); AV=sys.argv[1:]; exec(open('lib18.py').read())
S=json.loads(AV[1]); M=mlb18(); o,W,T,k=ours18(AV[0],len(S)); NM,NO=len(M),len(o); Q=json.load(open('/root/w/arms/%s.json'%AV[0]))['BALL.quick']; Q=dict(Q,**Q.get('by',{}).get('P',{}))
his=M[M.man==1]; mk=np.array([1000*(his.kind==i).sum()/NM for i in range(4)]); ws=lambda s,kd,w:100*(w*(kd<9)*(s>6)*(kd%2==0)).sum()/(w*(kd%2==0)).sum()
print('MLB'.ljust(18)+' '.join('%s %.1f'%(n,v) for n,v in zip(KN,mk))+' | all %.1f | flat ones over 6 ft to the side %.0f of 100'%(mk.sum(),ws(np.abs(his.side.values),his.kind.values,np.ones(len(his)))))
air=(o.who.values==0)&(W[:,0]==-2); print('played'.ljust(18)+' '.join('%s %.1f'%(n,1000*o.pw[o.kind==i].sum()/NO) for i,n in enumerate(KN)))
for j,L in enumerate(S):
    h=np.minimum(Q['most'],Q['at1']*np.exp(-Q['fall']*(T[:,j]-1)))*Q['past']; w=np.where(W[:,j]==0,1-h*(1-k),0)+air; v=np.array([1000*w[o.kind==i].sum()/NO for i in range(4)])
    d=[1000*((W[:,j]==m).sum()-(W[:,0]==m).sum())/NO for m in range(1,6)]+[1000*((W[:,j]==-1).sum()-(W[:,0]==-1).sum())/NO]
    print(str(L).ljust(18)+' '.join('%s %.1f x%.2f'%(n,a,a/b) for n,a,b in zip(('hard','hchop','soft','schop'),v,mk))+' | all %.1f | wide %.0f | C %+.1f 1B %+.1f 2B %+.1f 3B %+.1f SS %+.1f none %+.1f'%(v.sum(),ws(np.abs(o.side.values),o.kind.values,w),*d))
