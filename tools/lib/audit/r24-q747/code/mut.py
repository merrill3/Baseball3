import subprocess,shutil,os,re,sys
from concurrent.futures import ThreadPoolExecutor
S='/tmp/claude-0/s/436410762147/scratchpad/v747/code'; L=S+'/lite'
B,G,C='js/core/ball.js','js/core/game.js','tools/lib/gamecheck.js'
O='(off.runners[0] ? 1 : 0) + (off.runners[1] ? 2 : 0) + (off.runners[2] ? 4 : 0)'
WH='while (k < list.length - 1 && u >= s) s += list[++k][0];'
M=[
 ('00 base (no change)',B,None,None),
 ('01 u >= s to u > s',B,'u >= s) s +=','u > s) s +='),
 ('02 no last-entry fallback',B,'while (k < list.length - 1 && u >= s)','while (u >= s)'),
 ('03 cumulative starts at zero (first share skipped)',B,'let k = 0, s = list[0][0];\n    '+WH,'let k = 0, s = 0;\n    while (k < list.length - 1 && u >= s + list[k + 1][0]) s += list[++k][0];'),
 ('04 cumulative adds the previous share',B,'s += list[++k][0];','s += list[k++][0];'),
 ('05 one out read as two out',B,'W[g.outs === 2 ? 1 : 0]','W[g.outs >= 1 ? 1 : 0]'),
 ('06 out states swapped',B,'W[g.outs === 2 ? 1 : 0]','W[g.outs === 2 ? 0 : 1]'),
 ('07 third ignored in who is on',B,O,O.replace('? 4 : 0)','? 0 : 0)')),
 ('08 second and third bits swapped',B,O,'(off.runners[0] ? 1 : 0) + (off.runners[1] ? 4 : 0) + (off.runners[2] ? 2 : 0)'),
 ('09 batter from the wrong column',B,'batter: list[k][1]','batter: list[k][2]'),
 ('10 slice(2) to slice(1)',B,'list[k].slice(2)','list[k].slice(1)'),
 ('11 ends reversed',B,'list[k].slice(2)','list[k].slice(2).reverse()'),
 ('12 dropped ball: runners keep the old rule',B,'if (L) to = L.ends[i];\n      runners[i] = to; last = to; taken[to] = true;','runners[i] = to; last = to; taken[to] = true;'),
 ('13 dropped ball: batter keeps the old rule',B,'if (L) bTo = L.batter; else while','while'),
 ('14 errorPlay: runners keep the old rule',B,'if (L) to = L.ends[i];\n      runners[i] = to; last = to;\n','runners[i] = to; last = to;\n'),
 ('15 errorPlay: batter always first with the lever',B,'let bTo = L ? L.batter :','let bTo = L ? 1 :'),
 ('16 errorPlay: batter capped behind the last runner with the lever',B,'if (!L && (single || bTo >= last)) bTo = 1;','if (single || bTo >= last) bTo = 1;'),
 ('17 misplay site: batter not set',B,'batterTo = r.batter; for (let i = 0; i < 3; i++) runners[i] = r.ends[i];','for (let i = 0; i < 3; i++) runners[i] = r.ends[i];'),
 ('18 misplay site: runner on third not set',B,'batterTo = r.batter; for (let i = 0; i < 3; i++) runners[i] = r.ends[i];','batterTo = r.batter; for (let i = 0; i < 2; i++) runners[i] = r.ends[i];'),
 ('19 misplay site: lever also rewrites infield hits',B,'if (bad && E.bases && E.bases.fumble)','if (E.bases && E.bases.fumble)'),
 ('20 site 998 fumble reads catch',B,"bb, 1, false, 'fumble');","bb, 1, false, 'catch');"),
 ('21 site 1122 wild reads catch',B,"bb, 1, false, 'wild');","bb, 1, false, 'catch');"),
 ('22 site 1145 catch reads fumble',B,"bb, 1, false, 'catch');","bb, 1, false, 'fumble');"),
 ('23 misplay site reads catch table',B,'const r = lostOutEnds(g, E.bases.fumble, off);','const r = lostOutEnds(g, E.bases.catch, off);'),
 ('24 infield drop reads fumble',B,"[outfield ? 'dropOut' : 'dropIn']","[outfield ? 'dropOut' : 'fumble']"),
 ('25 outfield drop reads wild',B,"[outfield ? 'dropOut' : 'dropIn']","[outfield ? 'wild' : 'dropIn']"),
 ('26 lever on: outfield drop still draws the .35',B,'const bExtra = !L && outfield && g.rng.chance(0.35) ? 2 : 1;','const bExtra = outfield && g.rng.chance(0.35) && !L ? 2 : 1;'),
 ('27 lostOutEnds draws twice',B,'const u = g.rng.next();\n    let k = 0, s = list[0][0];','const u = (g.rng.next(), g.rng.next());\n    let k = 0, s = list[0][0];'),
 ('28 null: errorPlay .25 to .30',B,'g.rng.chance(0.25) ? 2 : 1','g.rng.chance(0.30) ? 2 : 1'),
 ('29 null: outfield drop .35 to .5',B,'g.rng.chance(0.35) ? 2 : 1','g.rng.chance(0.5) ? 2 : 1'),
 ('30 null: outfield drop moves runners one base not two',B,'(outfield && i >= 1 ? 2 : 1)','(outfield && i >= 1 ? 1 : 1)'),
 ('31 null: dropped ball batter never held behind a runner',B,'while (bTo > 1 && (taken[bTo] || bTo >= last)) bTo--;','while (false) bTo--;'),
 ('40 steal p: third empty and taken swapped',G,'g.bases[2] ? 1 : 0] : B3','g.bases[2] ? 0 : 1] : B3'),
 ('41 steal p: base test inverted',G,'SE.p[lead.from === 1 ? 2','SE.p[lead.from === 0 ? 2'),
 ('42 stealAway: k < 1 to k < 2',G,'if (k < 1) return;','if (k < 2) return;'),
 ('43 stealAway: who always second\'s',G,'by = W.who[k - 1]','by = W.who[0]'),
 ('44 stealAway: who k - 1 to k',G,'by = W.who[k - 1]','by = W.who[k]'),
 ('45 stealAway: who shares ignored, first key (draw kept)',G,'pos = who[pick(who.map((p) => by[p]))]','pos = who[pick(who.map((p) => by[p])) * 0]'),
 ('46 stealAway: who is the last key (draw kept)',G,'pos = who[pick(who.map((p) => by[p]))]','pos = who[pick(who.map((p) => by[p])) * 0 + who.length - 1]'),
 ('47 stealAway: alone without the 1 +',G,': 1 + pick(W.alone);',': pick(W.alone);'),
 ('48 stealAway: third and alone swapped',G,'b[2] ? pick(W.third) : 1 + pick(W.alone)','b[2] ? 1 + pick(W.alone) : pick(W.third)'),
 ('49 stealAway: steal of third takes 2',G,'let n = k === 2 ? 1 :','let n = k === 2 ? 2 :'),
 ('50 stealAway: runner on third scores for any k',G,'if (k === 1 && b[2]) { scoreRun','if (b[2]) { scoreRun'),
 ('51 stealAway: walk-off, event n not zeroed',G,'if (g.walkoff) ev.n = n = 0;','if (g.walkoff) n = 0;'),
 ('52 stealAway: walk-off, runner still moves',G,'if (g.walkoff) ev.n = n = 0;','if (g.walkoff) ev.n = 0;'),
 ('53 stealAway: k + n >= 3 to > 3',G,'if (k + n >= 3) scoreRun(g, sc, runner);','if (k + n > 3) scoreRun(g, sc, runner);'),
 ('54 stealAway: charged id always the catcher, pos kept',G,"c: pos === 'P' ? f.pitcher : f.byPos[pos], pos: pos","c: f.byPos.C, pos: pos"),
 ('55 stealAway: pick ignores the draw (u fixed high, draw kept)',G,'const pick = (list) => { const u = g.rng.next();','const pick = (list) => { const u = g.rng.next() * 0 + 0.999;'),
 ('56 stealAway: pick ignores the draw (u fixed low, draw kept)',G,'const pick = (list) => { const u = g.rng.next();','const pick = (list) => { const u = g.rng.next() * 0;'),
 ('57 stealAway: pick loop from 1',G,'let s = 0; for (let i = 0; i < list.length - 1; i++) { s += list[i]; if (u < s) return i; } return list.length - 1; };\n    const f = fld(g), by','let s = 0; for (let i = 1; i < list.length - 1; i++) { s += list[i]; if (u < s) return i; } return list.length - 1; };\n    const f = fld(g), by'),
 ('58 stealAway: the old runner stays on its base too',G,'if (n) {\n      b[k] = null;','if (n) {\n'),
 ('59 stealAway: runner on third scores but stays on third',G,'scoreRun(g, sc, b[2]); b[2] = null; if (g.walkoff)','scoreRun(g, sc, b[2]); if (g.walkoff)'),
 ('60 steal site: handed-early steals now can err',G,'g.handed.early && lead.from === 0) && g.outs < 3 && !g.walkoff && g.rng.chance(st)','g.handed.early && lead.from === 0 && !SE) && g.outs < 3 && !g.walkoff && g.rng.chance(st)'),
 ('61 steal site: lever on uses stealError (old bases)',G,'if (SE) stealAway(g, SE, lead.runner); else stealError(g, lead.runner);','stealError(g, lead.runner);'),
 ('62 stealAway: the charge of the pitcher reads byPos (no P branch)',G,"c: pos === 'P' ? f.pitcher : f.byPos[pos], pos: pos","c: f.byPos[pos], pos: pos"),
 ('63 box: a steal error of the pitcher goes on the line of the catcher','js/core/box.js',"else if (e.e === 'sbe') rows[who(e.pos || 'C')].E++;","else if (e.e === 'sbe') rows[who(e.pos === 'P' ? 'C' : e.pos || 'C')].E++;"),
 ('64 box text: the runner from third left out when the thrown-at runner stays','js/core/box.js',"'; ' + on3 + ' on the throwing error'","' on the throwing error'"),
 ('65 stealAway: two bases alone never score (runner put on third)',G,'if (k + n >= 3) scoreRun(g, sc, runner); else b[k + n] = runner;','if (k + n >= 3 && k === 2) scoreRun(g, sc, runner); else b[Math.min(2, k + n)] = runner;'),
 ('66 steal site: chance index read before the runners move (third taken seen as first-and-third only)',G,"SE.p[lead.from === 1 ? 2 : g.bases[2] ? 1 : 0]","SE.p[lead.from === 1 ? 2 : g.bases[2] && !g.bases[0] ? 1 : 0]"),
 ('67 a drop kind left out reads the wild table',B,"const W = T().ERR.bases && T().ERR.bases[outfield ? 'dropOut' : 'dropIn'], L","const W = T().ERR.bases && (T().ERR.bases[outfield ? 'dropOut' : 'dropIn'] || T().ERR.bases.wild), L"),
 ('68 misplay site: fumble left out reads the wild table',B,"if (bad && E.bases && E.bases.fumble) { const r = lostOutEnds(g, E.bases.fumble, off);","if (bad && E.bases && (E.bases.fumble || E.bases.wild)) { const r = lostOutEnds(g, E.bases.fumble || E.bases.wild, off);"),
 ('69 errorPlay: a kind left out reads the fumble table',B,"L = W && W[kind] ? lostOutEnds(g, W[kind], off) : null;","L = W && (W[kind] || W.fumble) ? lostOutEnds(g, W[kind] || W.fumble, off) : null;"),
 ('70 gamecheck: position list accepts any',C,"if (own && ['C', 'P', '2B', '3B', 'SS'].indexOf(e.pos) < 0)","if (false)"),
 ('71 gamecheck: charged fielder not checked with the lever',C,"if (own ? e.c !== (e.pos === 'P' ? pitcher[ft] : g.teams[ft].byPos[e.pos]) : e.c","if (own ? false : e.c"),
 ('72 gamecheck: n range not checked',C,"if (!(e.n >= 0 && e.n <= 3 - at && e.n <= 2) || (!e.n && !on3))","if (false)"),
]
def one(x):
    i,(name,f,a,b)=x; D=S+'/mut/%d'%i; shutil.rmtree(D,ignore_errors=True); shutil.copytree(L,D)
    if a:
        s=open(D+'/'+f).read()
        if s.count(a)!=1: shutil.rmtree(D); return '?? %s: pattern found %d times'%(name,s.count(a))
        open(D+'/'+f,'w').write(s.replace(a,b))
    r=subprocess.run(['node','tools/test.js','afteranerror'],cwd=D,capture_output=True,text=True); shutil.rmtree(D)
    out=r.stdout+r.stderr
    oks=len(re.findall(r'^ok ',out,re.M)); thrown='TypeError' in out or 'ReferenceError' in out
    return '%-66s %s (tests ok %d of 5%s)'%(name,'CAUGHT' if r.returncode else 'NOT CAUGHT',oks,', threw' if thrown else '')
if __name__=='__main__':
    sel=sys.argv[1:] 
    MM=[m for m in M if not sel or m[0][:2] in sel]
    with ThreadPoolExecutor(2) as p:
        for line in p.map(one,enumerate(MM)): print(line,flush=True)
