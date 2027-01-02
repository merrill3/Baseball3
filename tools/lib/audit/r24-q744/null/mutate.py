import subprocess, shutil, os
R='/home/user/Baseball3'; C=os.path.dirname(os.path.abspath(__file__))+'/copy'
M=[
 ('base (no change)','js/core/ball.js','',''),
 ('drop rows swapped (outfield reads dropIn)','js/core/ball.js',"[outfield ? 'dropOut' : 'dropIn']","[outfield ? 'dropIn' : 'dropOut']"),
 ('wild throw reads the fumble row','js/core/ball.js',"bb, 1, false, 'wild');","bb, 1, false, 'fumble');"),
 ('missed catch reads the wild row','js/core/ball.js',"bb, 1, false, 'catch');","bb, 1, false, 'wild');"),
 ('missed catch ignores the lever','js/core/ball.js',"bb, 1, false, 'catch');","bb, 1, false);"),
 ('fumble (998) ignores the lever','js/core/ball.js',"bb, 1, false, 'fumble');","bb, 1, false);"),
 ('the misplay error (1220) ignores the lever','js/core/ball.js',"if (bad && E.bases && E.bases.fumble) {","if (false) {"),
 ('the misplay error (1220) reads the wild row','js/core/ball.js',"lostOutEnds(g, E.bases.fumble, off); batterTo","lostOutEnds(g, E.bases.wild, off); batterTo"),
 ('infield drop ignores the lever','js/core/ball.js',"const W = T().ERR.bases && T().ERR.bases[outfield ? 'dropOut' : 'dropIn'],","const W = outfield && T().ERR.bases && T().ERR.bases.dropOut,"),
 ('forced always false','js/core/ball.js',"w[(forced ? 2 : 0) + (g.outs === 2 ? 1 : 0)]","w[(false ? 2 : 0) + (g.outs === 2 ? 1 : 0)]"),
 ('forced always true','js/core/ball.js',"w[(forced ? 2 : 0) + (g.outs === 2 ? 1 : 0)]","w[(true ? 2 : 0) + (g.outs === 2 ? 1 : 0)]"),
 ('forced never cleared','js/core/ball.js',"if (!off.runners[i]) { forced = false; continue; }","if (!off.runners[i]) { continue; }"),
 ('two out never seen','js/core/ball.js',"(g.outs === 2 ? 1 : 0)]","(g.outs === 3 ? 1 : 0)]"),
 ('batter-past row swapped','js/core/ball.js',"W.run[i][bat > 1 ? 1 : 0]","W.run[i][bat > 1 ? 0 : 1]"),
 ('no push','js/core/ball.js',"ends[i] = behind = Math.min(4, Math.max(i + 1 + pickShare(g, row, 0), behind < 4 ? behind + 1 : 4));","ends[i] = behind = Math.min(4, i + 1 + pickShare(g, row, 0));"),
 ('runner share off by one base','js/core/ball.js',"Math.max(i + 1 + pickShare(g, row, 0), behind","Math.max(i + 2 + pickShare(g, row, 0), behind"),
 ('null: batter to second 0.30 not 0.25 (errorPlay)','js/core/ball.js',"g.rng.chance(0.25) ? 2 : 1;","g.rng.chance(0.30) ? 2 : 1;"),
 ('null: outfield drop, batter 0.5 not 0.35','js/core/ball.js',"!L && outfield && g.rng.chance(0.35)","!L && outfield && g.rng.chance(0.5)"),
 ('null: lever off draws one more number in errorPlay','js/core/ball.js',"let bTo = L ? L.batter : g.rng.chance(0.25) ? 2 : 1;","let bTo = L ? L.batter : (g.rng.next(), g.rng.chance(0.25)) ? 2 : 1;"),
 ('steal: always the catcher','js/core/game.js',"pos = who[pick(who.map((p) => W.who[p]))], sc","pos = (pick(who.map((p) => W.who[p])), 'C'), sc"),
 ('steal: box always charges the catcher line','js/core/box.js',"rows[who(e.pos || 'C')].E++;","rows[who('C')].E++;"),
 ('steal: box errors list always the catcher','js/core/box.js',"if (e.e === 'sbe') { def.E++; def.errors.push(e.c); }","if (e.e === 'sbe') { def.E++; def.errors.push(g.teams[1 - e.h].byPos.C); }"),
 ('steal: runner never stays (third: n at least 1)','js/core/game.js',"b[2] ? pick(W.third) : 1 + pick(W.alone)","b[2] ? Math.max(1, pick(W.third)) : 1 + pick(W.alone)"),
 ('steal: runner on third does not score','js/core/game.js',"if (k === 1 && b[2]) { scoreRun(g, sc, b[2]); b[2] = null;","if (false) { scoreRun(g, sc, b[2]); b[2] = null;"),
 ('steal: walk-off run does not stop the runner','js/core/game.js',"if (g.walkoff) ev.n = n = 0; }","}"),
 ('steal: lever p ignored (uses stealThrow)','js/core/game.js',"st = SE ? SE.p : B3.tune.ERR.stealThrow;","st = B3.tune.ERR.stealThrow;"),
 ('steal: text says third when the runner scores','js/core/box.js',"(end >= 3 ? ' and scores' : ' and takes ' + BASE[end + 1])","(' and takes ' + BASE[Math.min(3, end + 1)])"),
 ('steal: text names the wrong base (one short)','js/core/box.js',"' and takes ' + BASE[end + 1]) + ' on the throwing error'","' and takes ' + BASE[end]) + ' on the throwing error'"),
 ('steal: text leaves out the runner from third','js/core/box.js',"+ ' on the throwing error' + (on3 ? '; ' + on3 : '')","+ ' on the throwing error'"),
]
for name,f,a,b in M:
    for x in ('js/core/ball.js','js/core/game.js','js/core/box.js'): shutil.copy(R+'/'+x, C+'/'+x)
    if a:
        s=open(C+'/'+f).read()
        if s.count(a)!=1: print('?? %-55s pattern found %d times'%(name,s.count(a))); continue
        open(C+'/'+f,'w').write(s.replace(a,b))
    r=subprocess.run(['node','tools/test.js','afteranerror'],cwd=C,capture_output=True,text=True)
    fails=[l[6:70] for l in r.stdout.splitlines() if l.startswith('FAIL') or l.startswith('fail')]
    last=r.stdout.strip().splitlines()[-1] if r.stdout.strip() else r.stderr[-200:]
    print('%-58s %s %s'%(name, 'CAUGHT' if r.returncode else 'NOT CAUGHT', last if r.returncode else ''), flush=True)
for x in ('js/core/ball.js','js/core/game.js','js/core/box.js'): shutil.copy(R+'/'+x, C+'/'+x)
