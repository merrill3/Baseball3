# 7b2h8: toss66.js for chops alone (launch as written under -30, 30 to 95 mph; every ball keeps its own number and draws), with each batter's own speed if SPEED=file.   python3 -I mk8.py toss66.js OUT.js
#   A lever whose last name isn't in the copy's js/core stops the run; so does a word of BALL.way, or of its men, not in ball.js.
import sys
s=open(sys.argv[1]).read()
def r(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
r("const G = [gameAt","""const SP = process.env.SPEED ? new Float32Array(new Uint8Array(fs.readFileSync(process.env.SPEED)).buffer) : null;
{ const dir = path.resolve(copy, 'js/core'), txt = fs.readdirSync(dir).map((f) => fs.readFileSync(path.join(dir, f), 'utf8')).join(''), bj = fs.readFileSync(path.join(dir, 'ball.js'), 'utf8'), W8 = J['BALL.way'] || {}, bad = [];
  for (const k in J) if (!new RegExp('\\\\b' + k.split('.').pop() + '\\\\b').test(txt)) bad.push(k);
  for (const k in W8) if (!new RegExp('way\\\\.' + k + '\\\\b|wy\\\\.' + k + '\\\\b|W\\\\.' + k + '\\\\b').test(bj)) bad.push('way.' + k);
  for (const m of Object.values(W8.man || {})) for (const k in m) if (!new RegExp('M8\\\\.' + k + '\\\\b').test(bj)) bad.push('man.' + k);
  if (bad.length) throw new Error('no such lever: ' + bad); }
const G = [gameAt""")
r("g = G[L]; let s","g = G[L]; if (la > -30.499 || ev < 30 || ev >= 95) continue; let s")
r("B3.see66 = {}; const run = g.teams[g.half].lineup;","B3.see66 = {}; const run = g.teams[g.half].lineup; { const bt = g.teams[g.half]; bt.inp[run[bt.spot]].run.speed = SP && SP[i] > 0 ? SP[i] : T.RUN.speed; }")
s=s.replace("if (P.length !== 28)","if (SP && SP.length !== n) throw new Error('speeds'); if (P.length !== 28)",1)
open(sys.argv[2],'w').write(s)
