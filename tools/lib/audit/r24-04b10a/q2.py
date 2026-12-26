# Question 2: arm or aim. a: the slant by arm angle. b: what two pitches in a row share. c: the slant by count.   python3 q2.py MLB.pkl OURS.pkl
import sys; from base10a import *
M,O=[resid(pd.read_pickle(p),n=10) for p in sys.argv[1:3]]
f=lambda q:'%4.0f %.2f %.2f %.2f'%shape(q.ea,q.ez) if len(q)>700 else '      -       '
print('a. MLB by arm angle: long axis, along, across, r'); B=((-90,20),(20,30),(30,40),(40,50),(50,60),(60,95))
for t in T:
    m=M[M.t==t]; print(' ',t,' | '.join('%s n%d'%(f(q),len(q)/1000) for lo,hi in B for q in [m[m.arm_angle.between(lo,hi,inclusive='left')]]))
print('b. two in a row of one type in one plate appearance, both off their own means: spreads and r of the shared part, of the rest; share of variance shared, side and height')
def pairs(D,how):
    D=D.sort_values(['y','game_pk','at_bat_number','pitch_number']); D['s']=np.minimum(D.c%10,2); D['grp']=np.select([D.c==0,D.s==2,(D.c//10)>D.s],[0,3,1],2)
    # how 0: next pitch, same count group; 1: next pitch, the very same count (two-strike fouls); 2: the same type to the next batter of the same side, same count (the day's drift)
    if how<2:
        N=D.shift(-1); ok=(D.game_pk==N.game_pk)&(D.at_bat_number==N.at_bat_number)&(D.y==N.y)&(D.pitch_number+1==N.pitch_number)&(D.t==N.t)&((D.grp==N.grp) if how==0 else (D.c==N.c))
    else:
        D=D.sort_values(['y','game_pk','pitcher','t','same','c','at_bat_number','pitch_number']); N=D.shift(-1); ok=np.logical_and.reduce([D[k].values==N[k].values for k in ('y','game_pk','pitcher','t','same','c')])&(D.at_bat_number!=N.at_bat_number).values
    return D[ok].assign(fa=N.ea[ok],fz=N.ez[ok])
for how,name in ((0,'same count group'),(1,'two-strike fouls, same count'),(2,'next batter, same count (the day)')):
    print(' ',name); P=[pairs(D,how) for D in (M,O)]
    for t in T:
        o=[]
        for D,p in zip((M,O),P):
            q=p[p.t==t]; d=D[D.t==t]
            if len(q)<1500: o.append('-'); continue
            aa,zz,az=(q.ea*q.fa).mean(),(q.ez*q.fz).mean(),((q.ea*q.fz+q.ez*q.fa)/2).mean(); w=lambda c:(c[0]*c[0]).mean()
            VA,VZ,X=((q.ea**2+q.fa**2)/2).mean(),((q.ez**2+q.fz**2)/2).mean(),((q.ea*q.ez+q.fa*q.fz)/2).mean(); e=1/np.sqrt(len(q)); rs=az/np.sqrt(aa*zz) if aa>0 and zz>0 else np.nan
            o.append('shared %.3f %.3f cov %+.3f(%.3f) r %+.2f | rest %.2f %.2f cov %+.3f r %+.2f | n%d'%(aa/VA,zz/VZ,az,e*np.sqrt(VA*VZ),rs,np.sqrt(VA-aa),np.sqrt(VZ-zz),X-az,(X-az)/np.sqrt((VA-aa)*(VZ-zz)),len(q)))
        print('   ',t,'MLB',o[0],'\n         ours',o[1])
print('c. by count, MLB: long axis, along, across, r; then ours r')
for t in T: print(' ',t,' | '.join('%d-%d %s (%s)'%(c//10,c%10,f(M[(M.t==t)&(M.c==c)]),f(O[(O.t==t)&(O.c==c)])[-5:]) for c in (0,30,20,10,1,2,12,32)))
