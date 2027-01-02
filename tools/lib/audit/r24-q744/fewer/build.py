# builds an instrumented copy of the engine under ./copy : counters only, no draw added or removed
import os,shutil,sys
R='/home/user/Baseball3'; C=os.path.dirname(os.path.abspath(__file__))+'/copy'
if os.path.exists(C): shutil.rmtree(C)
os.makedirs(C+'/tools/lib/audit/r24arch')
shutil.copytree(R+'/js',C+'/js'); shutil.copy(R+'/index.html',C+'/index.html')
for f in ('tools/gametest.js','tools/lib/load.js','tools/lib/testteams.js','tools/lib/gamecheck.js','tools/lib/audit/r24arch/tweak.js'): shutil.copy(R+'/'+f,C+'/'+f)
f=C+'/js/core/ball.js'; t=open(f).read()
def rep(a,b):
    global t
    assert t.count(a)==1,(t.count(a),a[:60]); t=t.replace(a,b)
# helper
rep("  function wildAt(E, fd, P0, d, hard) {", "  function CH(g, k, p) { const r = g.rng.chance(p), q = B3.C744 || (B3.C744 = {}), z = q[k] || (q[k] = [0, 0, 0]); z[0]++; z[1] += Math.min(1, Math.max(0, p)); if (r) z[2]++; return r; }\n  function CN(k) { const q = B3.C744 || (B3.C744 = {}), z = q[k] || (q[k] = [0, 0, 0]); z[0]++; }\n  function wildAt(E, fd, P0, d, hard) {")
# drop
rep("if (DR ? g.rng.chance((OUTF[fd.pos] ? DR.out[run] * (DR.outBall ? DR.outBall[bb][run] : 1) : DR.inf[bb]) * fd.hands) : !hard && g.rng.chance(E.fly * fd.hands)) {",
    "if (DR ? CH(g, OUTF[fd.pos] ? 'dropOut' : 'dropIn', (OUTF[fd.pos] ? DR.out[run] * (DR.outBall ? DR.outBall[bb][run] : 1) : DR.inf[bb]) * fd.hands) : !hard && g.rng.chance(E.fly * fd.hands)) {")
# ground ball entered
rep("    if (T().BALL.nil) g.rng.next();\n", "    if (T().BALL.nil) g.rng.next();\n    CN('gb'); CN('gb.on' + (off.runners[0] ? 1 : 0) + (g.outs < 2 ? 'u2' : 'o2'));\n")
# misplay draw
a="if (M && (stop.lost || g.rng.chance(Math.min(0.9, (BY ? BY.at * Math.exp(BY.v * (c.ev - 90) / 10 + BY.h * X9[BY.x]) : SL !== undefined && c.ev < 60 ? SL : MY.at * Math.exp((F4 ? F4.ev : M.ev) * (c.ev - 90) / 10)) * fd.hands * (stop.dive ? E.hard : 1))))) lost ="
rep(a, a.replace("g.rng.chance(","CH(g, 'misplay', "))
# fumble error at the end
a="bad = lost > 0 && clean > 0 && g.rng.chance(MY.err === undefined ? M.err : typeof MY.err === 'object' ? 1 / (1 + Math.exp(-(MY.err.at + MY.err.v * (c.ev - 90) / 10))) : MY.err);"
rep(a, "if (lost > 0) CN('fumble.lostSafe'); "+a.replace("g.rng.chance(","CH(g, 'fumble', "))
# wild
a="if (!carries(choice.b) && !FE && g.rng.chance(wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1)))) {"
rep(a, "if (lost > 0) CN('lost'); if (lost > 0 && clean > 0) CN('lostClean'); if (FE) CN('feedElig'); if (!carries(choice.b) && !FE && CH(g, 'wild', wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1))) | 0 * CH744(g, 'wild@' + choice.b, wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1)))) {")
# noOut draw
a="const noOut = !!(firstOut && flat && !twoOut && choice.b === 2 && choice.force && !carries(2) && g.rng.chance(flat));"
rep(a, "if (FE && firstOut) CN('feedInTime'); "+a.replace("g.rng.chance(flat)","CH(g, 'noOut', flat)"))
# catch
a="if (g.rng.chance((typeof K === 'number' ? K : K[cv.pos]) * cv.hands)) {"
rep(a, a.replace("g.rng.chance(","(CN('catch@' + choice.b), 1) && CH(g, 'catch', "))
# feed
a="if (noOut && FE && g.rng.chance(FE[0])) {"
rep(a, "if (noOut && FE) { const q = B3.C744, z = q.feedExp || (q.feedExp = [0, 0, 0]); z[0]++; } if (noOut && FE && CH(g, 'feed', FE[0])) {")
# the whole chain's expected feed errors: flat * FE[0] on each feed in time
rep("if (FE && firstOut) CN('feedInTime'); ", "if (FE && firstOut) { CN('feedInTime'); const q = B3.C744, z = q.feedChain || (q.feedChain = [0, 0, 0]); z[0]++; z[1] += flat * FE[0]; } ")
# wild by base without a second draw: drop the placeholder and count apart
rep(" | 0 * CH744(g, 'wild@' + choice.b, wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1)))", "")
a="if (!carries(choice.b) && !FE && CH(g, 'wild',"
rep(a, "if (!carries(choice.b) && !FE) { const q = B3.C744, z = q['wild@' + choice.b] || (q['wild@' + choice.b] = [0, 0, 0]); z[0]++; z[1] += wildAt(E, fd, P0, throwD, (stop.dive ? E.hard : 1)); } "+a)
open(f,'w').write(t); print('ok')
