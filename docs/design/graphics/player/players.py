# Invented players: each is a recipe of dials over the plain one. look: body.py's LOOK; swing and pitch: motion.py's SWING_STYLE and PITCH_STYLE.
WHO.update(
 slugger=dict(look=dict(height=77,build=1.5,belly=1.2,legs=.8,skin=(.115,.052,.030),beard=.7,number='44',bat=(.035,.03,.03)),swing=dict(crouch=1,feet=37,angle=2,depth=34,tilt=35,hands=-2,bat=4,onehand=1,batspeed=76,settle=.4,hold=.12,high=2,back=3,gather=1.6,sep=.65,shift=1,bar=18,girth=1.8,sink=2.5,attack=15),pitch=dict(slot=22)),
 sparkplug=dict(bats='L',look=dict(height=69,build=-.3,skin=(.55,.33,.23),hair=(.23,.075,.025),hairlen=1.,beard=.25,highsocks=1,number='3'),swing=dict(crouch=6,feet=32,angle=32,depth=27,tilt=29,hands=0,bat=4,fold=-6,batspeed=67,settle=1.5,hold=-.05,high=-4,gather=.8,sep=.25,bar=-8,attack=6),pitch=dict(slot=-30,kick=-3)),
 kicker=dict(look=dict(height=75,build=-.6,skin=(.27,.125,.070),hairlen=.6,sleeves=1,number='21',bat=(.60,.12,.05)),swing=dict(crouch=-1.2,feet=20,angle=14,depth=31,hands=3,bat=-16,wrap=5,kick=8,onehand=1,batspeed=73,settle=1.2,hold=.05,high=4,back=2.5,gather=1.3,sep=.5,shift=.5,dip=1),pitch=dict(slot=12,kick=6)))

def from_engine(p):                            # any player of the game's own engine becomes a recipe. p holds what the engine already knows: id; bats 'L' or 'R' (the side for this pitcher); throws;
    import random,zlib,params as PR                         # batSpeed (mph, ratings.js bat.batSpeed); swingPath (bat.swingPath, SDs from Level); armAngle (degrees, tune.js releaseOf); height (inches, when there is one)
    r=random.Random(zlib.crc32(str(p['id']).encode())); g=lambda m,sd,a,b:min(b,max(a,r.gauss(m,sd))); u=r.random                    # what the engine does not hold (stance, build, looks) comes from the id: the same for life
    h=p.get('height') or round(g(73.5,2.2,67,79)); skin=r.choice([(.55,.33,.23),(.48,.27,.18),(.40,.205,.125),(.27,.125,.070),(.17,.075,.045),(.115,.052,.030)])
    o=dict(bats=p.get('bats','R'),throws=p.get('throws','R'),
     look=dict(height=h,build=g(.15,.6,-.8,1.6),belly=max(0,g(-.3,.7,-2,1.3)),legs=g(.1,.4,-.5,1),skin=skin,hair=r.choice([(.012,.009,.008),(.012,.009,.008),(.05,.025,.012),(.16,.08,.03)]),hairlen=g(.4,.35,.1,1.1),beard=r.choice([0,0,.25,.5,.8]),highsocks=int(u()<.25),sleeves=int(u()<.3),number=str(r.randint(1,59)),bat=r.choice([(.62,.38,.17),(.035,.03,.03),(.60,.12,.05),(.30,.15,.06)])),
     swing={**PR.draw(r,p.get('swingPath',0)),**{k:p[k] for k in('depth','pull') if k in p},'attack':10.2+3.3*p.get('swingPath',0),'batspeed':p.get('batSpeed',71.7)},
     pitch=dict(slot=p.get('armAngle',38.8)-38.8,kick=g(0,4,-4,7)))
    o['swing']['girth']=max(0,.8*o['look']['build']+.5*max(0,o['look']['belly'])); import guard; o['asked']=o['swing']; o['swing'],o['gave'],_=guard.hold(o['swing']); return o            # inches of extra trunk, so the back elbow stays clear of a bigger chest
