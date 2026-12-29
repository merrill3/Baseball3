# 7b2q7 part 4: the arms, from hbfw.json and the sizes read from MLB (habit642.json, look642s.pkl). Nothing fitted to our outs.   python3 -I -W ignore arm642.py > out/arms.txt
import json,os,sys; H=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,H+'/../r24-07b2q6'); from lib641 import *
W=json.load(open(H+'/../r24-07b2w/arms/hbfw.json')); h=json.load(open('/root/w/habit642.json')); Q=pd.read_pickle('/root/w/look642s.pkl'); X=load('hbfw'); X=X[(X.occ==2)&(X.code!=4)]
u=np.log(X.judge/.14)/np.log(.8); s=u.std(); print('our Baserunning over the plays, steps: mean %+.2f sd %.2f; with speed r %.2f; speed mean %.2f sd %.2f (MLB 27.6, 1.31)'%(u.mean(),s,np.corrcoef(u,X.v)[0,1],X.v.mean(),X.v.std()))
own=(h['own']**2-h['br']**2)**.5
def arm(n,l,ow):
    t=Q[l]; L=1-t[11:17]; r=lambda x:round(float(x),3); S=dict(KI=h['KI'],I=h['I'],KP=h['KP'],P=h['P'],v=h['v'],br=r(h['br']/s),own=r(ow),look={'P':r(L[0]),'C':r(L[0]),'1B':r(L[1]),'2B':r(L[2]),'3B':r(L[3]),'SS':r(L[5])},hole=r(L[4]),cut=-15,ask=r(t[0]),sd=r(t[1]) if t[1]>.03 else 0); json.dump({**W,'BALL.second2':S},open(H+'/arms/%s.json'%n,'w')); print(n,json.dumps(S))
arm('second2','.12, spread read',own); arm('second2s','.12, spread read',0); arm('second2a','.04, spread read',own); arm('second2n','.12, no spread',own)
