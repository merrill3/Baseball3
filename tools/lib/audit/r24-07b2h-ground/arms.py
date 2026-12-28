# 7b2h (553): the arms, each arms/c1.json (551a) with BALL.gp.   python3 -I arms.py   (writes arms/NAME.json; BASE is what each stands on)
import json,os,copy
H=os.path.dirname(os.path.abspath(__file__)); C1=json.load(open(H+'/../r24-07b2r3/arms/c1.json')); os.makedirs(H+'/arms',exist_ok=True)
OFF=[-5314,-158,138.8,53.9]   # spin.py: rpm of topspin off our bat by launch, climb, exit speed
Z=lambda e,mu,ex,c,a,b,air=1:dict(e=e,mu=mu,ex=ex,c=c,a=a,b=b,air=air)
# ours, said in the same words: one surface; .33 up; friction 1.07, no dent; 17 (the air in it) to 125 ft, then 10 and the air
def ours(): s=lambda a,air:Z([.33,0,.33],1.07,0,0,a,0,air); return dict(spin=0,k=1,off=OFF,at=[13,125,125],S=[s(17,0),s(17,0),s(17,0),s(10,1)])
# the answer's, as given
def whole(): return dict(spin=1,k=1,off=OFF,at=[13,100,150],S=[Z([.5,0,.5],.45,.05,.04,3.0,.015),Z([.43,.0015,.30],.65,0,.12,5.5,.05),Z([.5,0,.5],.45,.05,.04,3.0,.015),Z([.39,.0015,.28],.70,0,.14,6.5,.06)])
def mix(b,**k):
    g=b
    for x,v in k.items():
        if x in('spin','k','at'): g[x]=v
    return g
A={}; O=ours; W=whole
A['same']=O()                                   # must play as the base does
g=O(); g['spin']=1; A['spin']=g                  # spin carried, nothing else
# zones, nothing else: our own losses kept as a whole (feet-weighted, 13 to 137 ft), split dirt from grass as the answer splits them (mu .69, roll .55)
g=O(); g['at']=[13,100,150]; q=17*137/(87+.55*50); m=1.07*137/(87+.69*50)
for i,(f,h) in enumerate(((.55,.69),(1,1),(.55,.69))): g['S'][i].update(a=round(q*f,2),mu=round(m*h,3))
A['zones']=g
g=O(); [s.update(a=5.5,b=.05,air=1) for s in g['S'][:3]]; g['S'][3].update(a=6.5,b=.06); A['roll']=g   # the roll by speed, one infield
g=O(); g['at']=[13,100,125,150]; g['S'].insert(3,copy.deepcopy(g['S'][3])); [g['S'][i].update(e=[.5,0,.5]) for i in (0,2,3)]; A['up']=g   # dirt gives back .50 (its circle and skin), nothing else
A['whole']=W()
# the whole less one part
g=W(); g['spin']=0; A['w-spin']=g
g=W(); g['S'][0]=copy.deepcopy(g['S'][1]); g['S'][2]=copy.deepcopy(g['S'][1]); A['w-zones']=g
g=W(); [s.update(a=17,b=0,air=0) for s in g['S'][:3]]; g['S'][3].update(a=10,b=0); A['w-roll']=g
g=W(); [s.update(e=[.33,0,.33]) for s in g['S']]; A['w-up']=g
if __name__=='__main__':
    json.dump(C1,open(H+'/arms/c1.json','w'))
    for n,g in A.items(): json.dump({**C1,'BALL.gp':g},open(H+'/arms/%s.json'%n,'w'))
    print(len(A),'arms')
