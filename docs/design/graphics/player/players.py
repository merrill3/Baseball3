# Invented players: each is a recipe of dials over the plain one. look: body.py's LOOK; swing and pitch: motion.py's SWING_STYLE and PITCH_STYLE.
WHO.update(
 slugger=dict(look=dict(height=77,build=1.5,belly=1.2,legs=.8,skin=(.115,.052,.030),beard=.7,number='44',bat=(.035,.03,.03)),swing=dict(crouch=1,wide=4,hands=-2,bat=4,onehand=1,batspeed=76,back=7,gather=1.5,sep=.95,shift=3,stride=-2,sink=2.5,attack=15),pitch=dict(slot=22)),
 sparkplug=dict(bats='L',look=dict(height=69,build=-.3,skin=(.55,.33,.23),hair=(.23,.075,.025),hairlen=1.,beard=.25,highsocks=1,number='3'),swing=dict(crouch=6,wide=2,open=9,hands=-1,bat=14,batspeed=67,back=3,gather=1.2,sep=.8,shift=2.5,stride=-.3,attack=6),pitch=dict(slot=-30,kick=-3)),
 kicker=dict(look=dict(height=75,build=-.6,skin=(.27,.125,.070),hairlen=.6,sleeves=1,number='21',bat=(.60,.12,.05)),swing=dict(crouch=-1.2,wide=-5,hands=5,bat=-18,wrap=10,kick=8,onehand=1,batspeed=73,back=5,gather=1.6,sep=.9,shift=4,stride=1),pitch=dict(slot=12,kick=6)))

def from_engine(p):                            # any player of the game's own engine becomes a recipe. p holds what the engine already knows: id; bats 'L' or 'R' (the side for this pitcher); throws;
    import random,zlib                         # batSpeed (mph, ratings.js bat.batSpeed); swingPath (bat.swingPath, SDs from Level); armAngle (degrees, tune.js releaseOf); height (inches, when there is one)
    r=random.Random(zlib.crc32(str(p['id']).encode())); g=lambda m,sd,a,b:min(b,max(a,r.gauss(m,sd))); u=r.random                    # what the engine does not hold (stance, build, looks) comes from the id: the same for life
    h=p.get('height') or round(g(73.5,2.2,67,79)); up=g(0,8,-20,13); kick=max(0,g(1,4,-6,8)); skin=r.choice([(.55,.33,.23),(.48,.27,.18),(.40,.205,.125),(.27,.125,.070),(.17,.075,.045),(.115,.052,.030)])
    return dict(bats=p.get('bats','R'),throws=p.get('throws','R'),
     look=dict(height=h,build=g(.15,.6,-.8,1.6),belly=max(0,g(-.3,.7,-2,1.3)),legs=g(.1,.4,-.5,1),skin=skin,hair=r.choice([(.012,.009,.008),(.012,.009,.008),(.05,.025,.012),(.16,.08,.03)]),hairlen=g(.4,.35,.1,1.1),beard=r.choice([0,0,.25,.5,.8]),highsocks=int(u()<.25),sleeves=int(u()<.3),number=str(r.randint(1,59)),bat=r.choice([(.62,.38,.17),(.035,.03,.03),(.60,.12,.05),(.30,.15,.06)])),
     swing=dict(crouch=g(1,2,-1.2,6),wide=g(0,3,-5,4),open=max(0,g(1,4,-3,10)),hands=g(.6,1.9,-1,5),bat=up,wrap=g(2,5,-4,11),kick=kick,onehand=int(u()<.45),back=g(5,1.8,2,8.5),gather=g(1.6,.35,.9,2.3),sep=g(.85,.12,.55,1.),stride=g(1.3,1.4,-2,3.5),shift=g(3.5,.8,2,5),sink=max(0,g(.3,1.3,-2,3)),attack=10.2+3.3*p.get('swingPath',0),batspeed=p.get('batSpeed',71.7)),
     pitch=dict(slot=p.get('armAngle',38.8)-38.8,kick=g(0,4,-4,7)))
