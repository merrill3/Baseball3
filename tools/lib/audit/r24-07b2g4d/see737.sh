#!/bin/sh
# 7b2g4d (737): on the scratch copy of see731.sh: what every touched ball went into the collision with (B3.see737), the game's own pitch log (B3.log737), and the collision's own lines lifted whole as a function (B3.coll737). No draw.   sh see737.sh /root/w/rpt
C=${1:-/root/w/rpt}; case "$(realpath -m $C)" in /root/w/*) ;; *) echo "scratch copies only"; exit 1;; esac
python3 - $C/js/core <<'P'
import sys; d=sys.argv[1]; p=d+'/pitch.js'; s=open(p).read(); assert 'see737' not in s
def put(a,b):
    global s; assert s.count(a)==1,(s.count(a),a); s=s.replace(a,b)
# the lines lifted: from vb to evOf, without the glanced block (which only returns)
i=s.index("    const vb = 0.915 * pitch.speed, fall"); j=s.index("    if (glanced || Math.abs(met.la) >= 90) {",i); k=s.index("    if (H.slip && x < 0) slip = ",j); e="    const ev = evOf(r.normal(0, S.evSd));\n"; l=s.index(e,k)+len(e)
body=s[i:j]+s[k:l]
body=body.replace("Math.log((1 - r.next()) * (1 - r.next()))","gs").replace("r.normal(0, S.evSd)","ne"); assert 'r.' not in [body[m.start():m.start()+2] for m in __import__('re').finditer(r'\br\.(next|normal|chance)',body)]
fn="  // lifted by see737.sh\n  B3.coll737 = function (pitch, hitter, w, bat, dv, climb, x, spot, end, gs, ne, H, A) {\n    const S = T().SWING;\n"+body+"    return { la: met.la, ev: ev, met: met.ev, square: square.ev, top: top, off: lossOff, bar: lossBar, slip: slip };\n  };\n  B3.place737 = place;\n"
# recorder lines
put("Math.log((1 - r.next()) * (1 - r.next()))","(gs737 = Math.log((1 - r.next()) * (1 - r.next())))")
put(e,"    const ev = evOf(ne737 = r.normal(0, S.evSd));\n")
row="""[w.bats === 'R' ? 1 : 0, 'FF SI FC SL ST CU CH FS'.split(' ').indexOf(pitch.type), pitch.speed, inside, pitch.z, pitch.vaa, pitch.vz, bat, dv, dv + over(0) - over(0) + (over(S.batSd * z - lost + W.late[i] * soft(tm - W.from[i]) + W.early[i] * soft(W.back[i] - tm + W.from[i])) - over(S.batSd * z - lost)), climb, meets, out0, out1, spot, end, x, off, mean, wide, reach, e.mean, near(w, pitch, 'aim'), hitter.launchK, hitter.contactSd, hand(w, pitch, 'over'), hand(w, pitch, 'meet'), sq / Math.exp(S.barrelSlip * (hitter.batSpeed - T().BAT.batSpeed)), hitter.batSpeed, %s, %s, %s, %s, J ? points : NaN, tm]"""
g="met.la < -90 ? -180 - met.la : met.la, -89, 89) * 10) / 10;\n"; n=s.index(g)+len(g)
s=s[:n]+"      if (B3.see737) B3.see737(glanced ? 1 : 2, "+row%('NaN','0','out.la','out.ev')+");\n"+s[n:]
a="    out.r = Math.abs(sp) > S.foulLine && la < 10 ? 'F' : 'X';\n"; put(a,a+"    if (B3.see737) B3.see737(out.r === 'F' ? 3 : 4, "+row%('gs737','ne737','la','ev')+");\n")
put("  function resolve(g, pitch, swing) {\n",fn+"  let gs737 = NaN, ne737 = 0;\n  function resolve(g, pitch, swing) {\n    gs737 = NaN;\n")
put("m = H.c1 * ((usual === undefined ? mean : usual) + near(w, pitch, 'aim'))","m = H.c1 * ((usual === undefined ? mean : usual) + (w.aim737 === undefined ? near(w, pitch, 'aim') : w.aim737))")
open(p,'w').write(s)
p=d+'/game.js'; s=open(p).read(); put("    emit(g, ev);\n    g.pitch = null;\n","    emit(g, ev); if (B3.log737) B3.log737(g, ev, a);\n    g.pitch = null;\n"); open(p,'w').write(s)
P
node --check $C/js/core/pitch.js && node --check $C/js/core/game.js && echo "$C has see737"
