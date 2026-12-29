# 7b2h9: toss66.js for every low ball with each batter's own speed (SPEED=file), lever check of ../r24-07b2h8/mk8.py, and 18 more numbers a row: seconds, x, y of the first point P C 1B 2B 3B SS could have it (-1: couldn't).   python3 -I mk9.py toss66.js OUT.js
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
const CAN = ['P', 'C', '1B', '2B', '3B', 'SS'], canOf = () => { const c = (B3.see66 || {}).can || {}; return CAN.flatMap((z) => c[z] ? c[z].slice(0, 3) : [-1, 0, 0]); };
const G = [gameAt""")
r("W = 28","W = 46"); 
r("g = G[L]; let s","g = G[L]; if (process.env.MAXLA && la > +process.env.MAXLA) continue; let s")
r("B3.see66 = {}; const run = g.teams[g.half].lineup;","B3.see66 = {}; const run = g.teams[g.half].lineup; { const bt = g.teams[g.half]; bt.inp[run[bt.spot]].run.speed = process.env.FLAT ? +process.env.FLAT : SP && SP[i] > 0 ? SP[i] : T.RUN.speed; B3.see66.v = bt.inp[run[bt.spot]].run.speed; B3.see66.L = !!L; }")
r("0, 0, 0, 0, ...Array(8).fill(0)]","0, 0, 0, 0, ...Array(8).fill(0), ...Array(18).fill(-1)]")
r("F[z][0].slice(1, 3))]);","F[z][0].slice(1, 3)), ...canOf()]);")
s=s.replace("if (P.length !== 28)","if (SP && SP.length !== n) throw new Error('speeds'); if (P.length !== 28)",1)
open(sys.argv[2],'w').write(s)
