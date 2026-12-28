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
# the answer's own numbers, one at a time across a plausible range, on the whole
def W1(f): g=W(); f(g); return g
def sc(k,m): return lambda g:[s.update({k:round(s[k]*m,4)}) for s in g['S']]
A['k0']=W1(lambda g:g.update(k=0)); A['k5']=W1(lambda g:g.update(k=.5))       # x our topspin off the bat
A['c0']=W1(sc('c',0)); A['c2']=W1(sc('c',2)); A['c3']=W1(sc('c',3))           # the dent's loss
A['mu7']=W1(sc('mu',.7)); A['mu15']=W1(sc('mu',1.5))                          # friction
A['ex2']=W1(lambda g:[s.update(ex=.2) for s in g['S']])                       # how much the grip gives back
A['b0']=W1(sc('b',0)); A['b2']=W1(sc('b',2)); A['ad1']=W1(lambda g:[g['S'][i].update(a=1.5) for i in (0,2)]); A['ad6']=W1(lambda g:[g['S'][i].update(a=6.) for i in (0,2)])   # the roll: its slope; dirt's level
A['circ']=W1(lambda g:g['S'][0].update(e=[.33,0,.33]))                        # home plate's circle no livelier than grass
def two(*F): return W1(lambda g:[f(g) for f in F])
K=lambda v:lambda g:g.update(k=v); CI=lambda g:g['S'][0].update(e=[.33,0,.33])
A['c4']=W1(sc('c',4)); A['k5c2']=two(K(.5),sc('c',2)); A['k5c3']=two(K(.5),sc('c',3)); A['c3ci']=two(sc('c',3),CI); A['k5c3ci']=two(K(.5),sc('c',3),CI); A['mu15c3']=two(sc('mu',1.5),sc('c',3)); A['mu15k5c2']=two(sc('mu',1.5),K(.5),sc('c',2))
A['cap']=W1(lambda g:g.update(cap=3500)); A['capc3']=two(sc('c',3),lambda g:g.update(cap=3500)); A['capc3ci']=two(sc('c',3),CI,lambda g:g.update(cap=3500))   # topspin no more than the answer's own top, 3,500 rpm
# the fewest numbers: our own ground (one surface, our roll), spin carried, topspin's top, and a dent's loss
def M(cap,c,k=1): g=ours(); g.update(spin=1,cap=cap,k=k); [s.update(c=c) for s in g['S']]; return g
for n,a in dict(m1=(3500,0),m2=(3500,.2),m3=(3500,.4),m4=(2500,0),m5=(2500,.2),m6=(9000,.4),m7=(2500,.4),m8=(3000,.3)).items(): A[n]=M(*a)
A['g2']=two(sc('c',2),lambda g:g.update(cap=3500),lambda g:[s.update(e=[.33,0,.33]) for s in g['S']])   # the whole, dirt no livelier than grass, dent x2, topspin's top
UP=lambda g:[s.update(e=[.33,0,.33]) for s in g['S']]
A['h1']=two(sc('c',3),UP); A['h2']=two(sc('c',3),sc('mu',1.5),UP); A['h3']=two(sc('c',3),K(.75),UP); A['h4']=two(sc('c',2.5),K(.75),sc('mu',1.5),UP)   # the whole, dirt no livelier than grass, a bigger dent
def N(c,k): g=ours(); g.update(spin=1,k=k); [s.update(c=c) for s in g['S']]; return g
A['n1']=N(.1,1); A['n2']=N(.15,1); A['n3']=N(.1,.75); A['n4']=N(.2,1)   # ours, spin carried, a dent: two numbers
def R(g): [s.update(a=5.5,b=.05,air=1) for s in g['S'][:3]]; g['S'][3].update(a=6.5,b=.06); return g
A['n5']=R(N(.15,1)); A['n6']=R(N(.2,1)); A['n7']=R(N(.2,1.25))   # and the answer's roll
g=N(.15,1); [s.update(a=6.,b=0,air=1) for s in g['S']]; A['n8']=g   # one roll for every place: 6 ft/s2 (the ramp test's 5.5 to 6.5) and the air
if __name__=='__main__':
    json.dump(C1,open(H+'/arms/c1.json','w'))
    for n,g in A.items(): json.dump({**C1,'BALL.gp':g},open(H+'/arms/%s.json'%n,'w'))
    print(len(A),'arms')
