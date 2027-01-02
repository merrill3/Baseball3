import subprocess,shutil,os,re,sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/436410762147/scratchpad/v751/code'; L=S+'/lite'
B,G='js/core/ball.js','js/core/game.js'
O='(off.runners[0] ? 1 : 0) + (off.runners[1] ? 2 : 0) + (off.runners[2] ? 4 : 0)'
WH='while (k < list.length - 1 && u >= s) s += list[++k][0];'
SITE="if (st && !(B3.tune.STEAL.handed && g.handed && g.handed.early && lead.from === 0) && g.outs < 3 && !g.walkoff && g.rng.chance(st))"
M=[
 ('m01 who is on: first and second bits swapped',B,O,'(off.runners[0] ? 2 : 0) + (off.runners[1] ? 1 : 0) + (off.runners[2] ? 4 : 0)'),
 ('m02 draw biased: first ending gets .02 less',B,'u >= s) s +=','u >= s - 0.02) s +='),
 ('m03 runners from the first ending, batter from the drawn one',B,'ends: list[k].slice(2)','ends: list[0].slice(2)'),
 ('m04 batter from the next ending in the list',B,'batter: list[k][1]','batter: list[Math.min(k + 1, list.length - 1)][1]'),
 ('m05 the draw scaled by .9 (tail of each list cut)',B,'const u = g.rng.next();\n    let k = 0, s = list[0][0];','const u = g.rng.next() * 0.9;\n    let k = 0, s = list[0][0];'),
 ('m06 the last ending of a list never drawn',B,'while (k < list.length - 1 && u >= s)','while (k < list.length - 2 && u >= s)'),
 ('m07 two out, nobody on reads the under-two table',B,'W[g.outs === 2 ? 1 : 0]','W[g.outs === 2 && (off.runners[0] || off.runners[1] || off.runners[2]) ? 1 : 0]'),
 ('m08 dropped ball: the runner on third keeps the old rule',B,'if (L) to = L.ends[i];\n      runners[i] = to; last = to; taken[to] = true;','if (L && i < 2) to = L.ends[i];\n      runners[i] = to; last = to; taken[to] = true;'),
 ('m09 dropped ball: the right fielder reads the infield table',B,"[outfield ? 'dropOut' : 'dropIn']","[outfield && fd.pos !== 'RF' ? 'dropOut' : 'dropIn']"),
 ('m10 dropped ball: the batter capped at second under the lever',B,'if (L) bTo = L.batter; else while','if (L) bTo = Math.min(L.batter, 2); else while'),
 ('m11 errorPlay: the table can only add to the old rule, never hold a runner',B,'if (L) to = L.ends[i];\n      runners[i] = to; last = to;\n','if (L && L.ends[i] > to) to = L.ends[i];\n      runners[i] = to; last = to;\n'),
 ('m12 errorPlay: the batter never to third or home under the lever',B,'let bTo = L ? L.batter :','let bTo = L ? Math.min(L.batter, 2) :'),
 ('m13 errorPlay: with two out the lever is not read',B,'const W = kind && T().ERR.bases, L','const W = kind && g.outs < 2 && T().ERR.bases, L'),
 ('m14 misplay site: with two out the lever is not read',B,'if (bad && E.bases && E.bases.fumble)','if (bad && g.outs < 2 && E.bases && E.bases.fumble)'),
 ('m15 misplay site: only runs are taken from the table',B,'for (let i = 0; i < 3; i++) runners[i] = r.ends[i]; } }','for (let i = 0; i < 3; i++) if (r.ends[i] === 4) runners[i] = 4; } }'),
 ('m16 steal p: a steal of third reads the second-with-third-taken chance',G,'SE.p[lead.from === 1 ? 2 :','SE.p[lead.from === 1 ? 1 :'),
 ('m17 steal p: the chance 20% low under the lever',G,'g.rng.chance(st)) { if (SE)','g.rng.chance(SE ? st * 0.8 : st)) { if (SE)'),
 ('m18 steal p: a chance of 0 falls back to stealThrow',G,': g.bases[2] ? 1 : 0] : B3.tune.ERR.stealThrow;',': g.bases[2] ? 1 : 0] || B3.tune.ERR.stealThrow : B3.tune.ERR.stealThrow;'),
 ('m19 stealAway: bases drawn before the fielder (order of draws)',G,"pos = who[pick(who.map((p) => by[p]))], sc = { sc: [] };\n    let n = k === 2 ? 1 : b[2] ? pick(W.third) : 1 + pick(W.alone);","sc = { sc: [] };\n    let n = k === 2 ? 1 : b[2] ? pick(W.third) : 1 + pick(W.alone);\n    const pos = who[pick(who.map((p) => by[p]))];"),
 ('m20 stealAway: a trailing runner on first makes the third table apply',G,'b[2] ? pick(W.third) : 1 + pick(W.alone)','b[2] || b[0] ? pick(W.third) : 1 + pick(W.alone)'),
 ('m21 stealAway: pick biased 10% to the early entries',G,'s += list[i]; if (u < s) return i;','s += list[i] * 1.1; if (u < s) return i;'),
 ('m22 stealAway: the bases after are written before the runner moves',G,"    if (n) {\n      b[k] = null;\n      if (k + n >= 3) scoreRun(g, sc, runner); else b[k + n] = runner;\n    }\n    ev.to = b.map((r) => (r ? r.id : null));","    ev.to = b.map((r) => (r ? r.id : null));\n    if (n) {\n      b[k] = null;\n      if (k + n >= 3) scoreRun(g, sc, runner); else b[k + n] = runner;\n    }"),
 ('m23 stealAway: the run of the thrown-at runner left off the event',G,'if (k + n >= 3) scoreRun(g, sc, runner); else b[k + n] = runner;','if (k + n >= 3) scoreRun(g, { sc: [] }, runner); else b[k + n] = runner;'),
 ('m24 stealAway: with third taken the fielder comes from the steal-of-third map',G,'by = W.who[k - 1]','by = W.who[k === 1 && b[2] ? 1 : k - 1]'),
 ('m25 steal site: the handed-early bar moved to steals of third',G,'g.handed.early && lead.from === 0)','g.handed.early && lead.from === 1)'),
 ('m26 steal site: an error can follow the winning run',G,'g.outs < 3 && !g.walkoff && g.rng.chance(st)','g.outs < 3 && g.rng.chance(st)'),
 ('m27 stealAway: the third-taken draw for bases is taken after the run scores on a winning run too (n kept, event n zeroed only)',G,'if (g.walkoff) ev.n = n = 0;','if (g.walkoff) { ev.n = 0; n = Math.min(n, 1); }'),
 ('m28 lostOutEnds: two out read from off.outs (undefined there?)',B,'W[g.outs === 2 ? 1 : 0]','W[g.outs >= 2 ? 1 : 0]'),
]
Y8=open(L+'/tools/lib/audit/r24-07b2y3d3/arms/y8.json').read()
TW='tools/lib/audit/r24arch/tweak.js'
def cks(D,lev):
    env=dict(os.environ)
    if lev: env['LEVERS']=lev; env['B3_TWEAK']=TW
    r=subprocess.run(['node','tools/gametest.js','1000','7'],cwd=D,capture_output=True,text=True,env=env)
    out=r.stdout+r.stderr; m=re.search(r'checksum ([0-9a-f]{8})',out)
    ok='all checks passed' in out
    return (m.group(1) if m else 'none')+('' if ok else ' CHECKS FAIL/THREW')
def one(x):
    i,(name,f,a,b)=x; D=S+'/mut/%d'%i; shutil.rmtree(D,ignore_errors=True); shutil.copytree(L,D)
    s=open(D+'/'+f).read()
    if s.count(a)!=1: shutil.rmtree(D); return '?? %s: pattern found %d times'%(name,s.count(a))
    open(D+'/'+f,'w').write(s.replace(a,b))
    r=subprocess.run(['node','tools/test.js','afteranerror'],cwd=D,capture_output=True,text=True)
    out=r.stdout+r.stderr
    oks=len(re.findall(r'^ok ',out,re.M)); thrown='TypeError' in out or 'ReferenceError' in out
    fails=[re.sub(r'^\S+\s+afteranerror: ','',l)[:38] for l in out.split('\n') if re.match(r'^(FAIL|not ok|fail|x )',l)]
    line='%-95s %s (ok %d of 8%s)'%(name,'CAUGHT' if r.returncode else 'NOT CAUGHT',oks,', threw' if thrown else '')
    if MODE=='full' or not r.returncode:
        line+='  | off %s (7aa3cff8), y8 %s (3465cbbb)'%(cks(D,None),cks(D,Y8))
    shutil.rmtree(D)
    return line
if __name__=='__main__':
    MODE=sys.argv[1]; sel=sys.argv[2:]
    MM=[m for m in M if not sel or m[0][:3] in sel]
    with ThreadPoolExecutor(4) as p:
        for line in p.map(one,enumerate(MM)): print(line,flush=True)
