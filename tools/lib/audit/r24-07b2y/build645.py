# 7b2y: a scratch copy of the game that writes down every ball in play with what each error's chance read (draws nothing, changes nothing).   python3 build645.py REPO COPY
import sys,shutil,os
R,C=sys.argv[1:3]
os.makedirs(C,exist_ok=True); shutil.copytree(R+'/js',C+'/js',dirs_exist_ok=True); shutil.copytree(R+'/tools',C+'/tools',dirs_exist_ok=True,ignore=shutil.ignore_patterns('out'))
for f in ('index.html','package.json'):
    if os.path.exists(R+'/'+f): shutil.copy(R+'/'+f,C)
p=C+'/js/core/ball.js'; t=open(p).read()
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
N='if (B3.note645) Object.assign(B3.note645, '
put("""    // A fumble: everyone safe, a base each.
""","    "+N+"""{ k: 'g', pos: fd.pos, id: fd.id, hands: fd.hands, t: T0, p: P0, q: Q0, st: fd.at, dive: stop.dive ? 1 : 0, tb: tb, spd: bt.run.speed });
""")
put("""    const throwD = dist(P0, base(choice.b));
""","""    const throwD = dist(P0, base(choice.b));
    """+N+"""{ b: choice.b, d: throwD, car: carries(choice.b) ? 1 : 0, tball: choice.tBall, m: choice.margin, fo: choice.force ? 1 : 0, cv: cover(D, choice.b, [fd.pos]).fd.pos });
""")
put("""        // R2.3r2: the relay goes astray with chance""","        "+N+"""{ rl: piv.pos, rid: piv.id, rm: tb - t1b, rcar: carries(choice.b) ? 1 : 0, rcv: cv1.fd.pos });
        // R2.3r2: the relay goes astray with chance""")
put("""    // A dropped routine fly is an error: the batter reaches, runners move up.
""","    "+N+"""{ k: 'a', pos: fd.pos, id: fd.id, hands: fd.hands, t: tc, p: at, st: fd.at, m: best.margin, hard: hard ? 1 : 0, fair: inFair(at[0], at[1]) ? 1 : 0 });
""")
put("""    // An outfielder who charged in to field it throws sooner""","    "+N+"""{ k: 'h', pos: fd.pos, id: fd.id, hands: fd.hands, t: tp, p: pp, st: fd.at });
    // An outfielder who charged in to field it throws sooner""")
open(p,'w').write(t)
