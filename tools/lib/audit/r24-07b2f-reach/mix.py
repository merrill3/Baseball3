# 7b2f (543): why our own low balls get through our field oftener than MLB's do through the same field: which part of the balls' mix (launch, speed, direction) carries it. MLB's balls weighted to our seasons' shares, one thing at a time.   python3 -W ignore mix.py ARM
from lib43 import *
n=sys.argv[1]; o=toss(n); m=real(); a=season(n,(104,105,106,107)); q=pd.read_pickle('/root/w/q.pkl'); o['q']=o.q0
ES=[0,60,70,80,85,90,94,98,102,106,140]; LS=[-91,-40,-25,-15,-10,-6,-3,0,2,4,6,8,10]; k=lambda d,c:{'e':np.digitize(d.ev,ES),'l':np.digitize(d.la,LS),'p':B6(d.q)}[c]
def w(cs,R):
    A,O=S(a,R),S(o,R); f=lambda d:sum(k(d,c)*100**i for i,c in enumerate(cs)); x=pd.Series(f(A)).value_counts(normalize=True); y=pd.Series(f(O)).value_counts(normalize=True); return pd.Series(f(O)).map((x/y)).fillna(0).values
for R in (True,False):
    O=S(o,R); v=O.thru.values*1000.; M=S(m,R); print('%s: our field, MLB\'s balls %.0f; our balls %.0f; MLB\'s own %.0f'%('RL'[not R],v.mean(),1000*S(a,R).thru.mean(),1000*M.thru.mean()))
    f=lambda cs:np.average(v,weights=w(cs,R)); g=lambda cs:np.average(M.thru*1000.,weights=(lambda O:w2(cs,R))(0))
    print('   MLB\'s balls given our shares of: speed %.0f | launch %.0f | direction %.0f | speed and launch %.0f | speed and direction %.0f | launch and direction %.0f | all three %.0f'%tuple(f(c) for c in ('e','l','p','el','ep','lp','elp')))
    print('   launch from',s4(LS[:-1])); 
    for t,d in (('MLB',M),('ours',S(a,R))): print('   %-5s'%t,s4(1000*np.histogram(d.la,LS)[0]/len(d)),'| 95+ mph',s4(1000*np.histogram(d.la[d.ev>=95],LS)[0]/len(d)))
    print('   95+ mph by direction, of 1,000'); 
    for t,d in (('MLB',M),('ours',S(a,R))): e=d[d.ev>=95]; print('   %-5s'%t,s4(1000*np.bincount(B6(e.q),minlength=16)/len(d)))
