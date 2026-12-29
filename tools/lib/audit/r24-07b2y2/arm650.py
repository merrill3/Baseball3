# 7b2y2: arms/err.json, hbfw2 with ERR.grounder from the fit (/root/w/r650/fit.json).   python3 -I arm650.py
# wild.hit is 0: an infielder's error on a hit is step 7b2y3's, and the game's own rule check (gametest) refuses it; its measured size is .0431.
import json,os,math; H=os.path.dirname(os.path.abspath(__file__)); f=json.load(open('/root/w/r650/fit.json')); r=lambda x,n=4:round(float(x),n); F,U,A=f['F'],f['U'],f['after']; lo=lambda p:math.log(p/(1-p))
P=['1B','2B','3B','SS']; at={'P':F['const']+F['P'],'C':lo(f['C']),'1B':F['const']+F['1B'],'2B':F['const'],'3B':F['const']+F['3B'],'SS':F['const']+F['SS']}
def tab(k):
    # fewer than 20 plays in a cell: the kind's own, forced and free together; fewer still: a throw to first's
    a=A[k]; o={'bat':a['bat'],'on1':[a['on1']]*2}; dr=lambda s:[0.]+s[1:]
    for i in (2,3): p=a['on%dall'%i] or A['T1']['on%dall'%i]; o['on%d'%i]=[a['on%d'%i] or p,a['on%df'%i] or dr(p)]
    return o
G={'fumble':{'at':{k:r(v) for k,v in at.items()},'speed':r(F['speed']),'own':{'3B':r(F['speed3B']),'P':r(F['speedP'])},'on1':r(F['on1']),'from':60,'to':95},
 'wild':{'long':{'2B':r(U['const']),'3B':r(U['const']+U['3B']),'SS':r(U['const']+U['SS'])},'pow':r(U['pow']),'side':r(U['side']),'hurry':r(U['hurry']),'mid':4.447,'first':{'P':.0131,'C':.0165,'1B':.0093},'second':{'P':.0666,'C':.0148,'1B':.0433,'2B':.0099,'3B':.0087,'SS':.0086},'third':r(f['to3'][0]),'home':r(f['to4'][0]),'hit':0,'bat':.43},
 'miss':{'first':{'P':.0115,'1B':.0011,'2B':.0095},'second':{'2B':.0042,'SS':.0053},'third':r(f['to3'][1]),'home':r(f['to4'][1])},
 'choice':{'by':{'P':.35,'C':.5,'1B':.44,'2B':.81,'3B':.73,'SS':.88},'two':.24},
 'after':{**{n:tab(k) for n,k in (('F','F'),('T1P','T1 P'),('T1','T1'),('T2','T2'),('C1','C1'),('C2','C2'))},'bat':{p:A['T1 bat '+p] for p in ['C']+P}}}
a=json.load(open(H+'/../r24-07b2w/arms/hbfw2.json')); a['ERR.grounder']=G; json.dump(a,open(H+'/arms/err.json','w')); print(json.dumps(G,indent=None))
