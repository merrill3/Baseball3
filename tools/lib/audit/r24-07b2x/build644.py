# 7b2x: a scratch copy of the game that writes down every ball caught in the air (draws nothing, changes nothing).   python3 build644.py REPO COPY
import sys,shutil,os
R,C=sys.argv[1:3]
os.makedirs(C,exist_ok=True); shutil.copytree(R+'/js',C+'/js',dirs_exist_ok=True); shutil.copytree(R+'/tools',C+'/tools',dirs_exist_ok=True,ignore=shutil.ignore_patterns('out'))
for f in ('index.html','package.json'):
    if os.path.exists(R+'/'+f): shutil.copy(R+'/'+f,C)
p=C+'/js/core/ball.js'; t=open(p).read()
def put(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a); t=t.replace(a,b)
# every runner: the numbers a race back to the bag needs, whether or not the game runs one
put("""      const froze = !rn.going && bb === 'line' && !OUTF[fd.pos];
""","""      const froze = !rn.going && bb === 'line' && !OUTF[fd.pos];
      const note = B3.note644 ? { b: i + 1, id: rn.id, going: rn.going ? 1 : 0, froze: froze ? 1 : 0, s0: rn.s0, v0: rn.v0, v: rn.run.speed, read: rn.run.read, outs: outs,
        fr: free.pos, ft: free.t, fd: dist(free.at, base(rn.from)), xf: D[free.pos].xfer, arm: D[free.pos].arm, fv: D[free.pos].speed } : null;
      if (note) { const c0 = cover(D, rn.from, [fd.pos, free.pos]); note.cv = c0.t; note.cp = c0.fd.pos; note.th = throwTime(note.fd, note.arm); note.back0 = backTime(rn, rn.s0, rn.v0); B3.note644.r.push(note); }
""")
put("""      back[i] = tBack;
""","""      back[i] = tBack;
      if (note) { note.tOff = tOff; note.sAt = sAt; note.tBack = tBack; }
""")
put("""        const self = tSelf < tThrow, tBall = self ? tSelf : tThrow, by = self ? thrower.pos : cv.fd.pos;
""","""        const self = tSelf < tThrow, tBall = self ? tSelf : tThrow, by = self ? thrower.pos : cv.fd.pos;
        if (note) { note.tBall = tBall; note.self = self ? 1 : 0; }
""")
put("""          runners[i] = 0;
          outs++;
          const sOut""","""          runners[i] = 0;
          if (note) note.out = 1;
          outs++;
          const sOut""")
put("""    const code = bb === 'popup' ? 'PO' : bb === 'line' || bb === 'ground' ? 'LO' : 'FO';
""","""    const code = bb === 'popup' ? 'PO' : bb === 'line' || bb === 'ground' ? 'LO' : 'FO';
    if (B3.note644) Object.assign(B3.note644, { tc: tc, at: at, fd: fd.pos, m: best.margin, h: p[3], land: path.land ? path.land.t : null });
""")
open(p,'w').write(t)
