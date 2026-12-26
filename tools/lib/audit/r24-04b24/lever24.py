# Puts the levers of 4b24 into a copy of js/ (state.md 520). All off by default: the copy then plays js/ ball for ball, only its glanced fouls also carry a launch angle.   python3 lever24.py COPY
import sys
C=sys.argv[1]+'/js/core/'
def sub(f,a,b):
    t=open(C+f).read(); assert t.count(a)==1,(f,t.count(a),a[:60]); open(C+f,'w').write(t.replace(a,b))
# 1. The recorder: a foul back or away gets the launch angle the collision gave it, turned over when the ball goes on backward.
sub('pitch.js',"out.ev = Math.round(Math.max(20, evOf(0)) * 10) / 10; return out; }","out.ev = Math.round(Math.max(20, evOf(0)) * 10) / 10; out.la = Math.round(clamp(met.la > 90 ? 180 - met.la : met.la < -90 ? -180 - met.la : met.la, -89, 89) * 10) / 10; return out; }")
sub('game.js',"else if (out.ev !== undefined) ev.ev = out.ev;","else if (out.ev !== undefined) { ev.ev = out.ev; if (out.la !== undefined) ev.la = out.la; }")
# 2. Contact draws in the edge: past draw.from inches off centre, the way to the bat's rim is squeezed by (this hitter's own Contact spread / the average's)^edge.pow; the middle is left alone.
sub('pitch.js',"    return clamp(-(m + s * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9))) / H.R, -0.9995, 0.9995);",
"""    let v = m + s * L.qnorm(clamp(A + q * (Z - A), 1e-9, 1 - 1e-9));
    const D = H.draw;
    if (D && Math.abs(v) > D.from) {
      const k = Math.pow(w.b.bat.contactSd / T().BAT.contactSd / D.mid, D.pow), t = Math.min(1, (Math.abs(v) - D.from) / (H.R - D.from));
      v = (v < 0 ? -1 : 1) * (D.from + (H.R - D.from) * k * t / (1 + (k - 1) * t));
    }
    return clamp(-v / H.R, -0.9995, 0.9995);""")
sub('tune.js',"      keep: [-0.0317, 1.4315, 3.908],","      keep: [-0.0317, 1.4315, 3.908],\n      draw: null, // { from, pow, mid }")
# 3. Bat speed past the hitter's own usual pays less and less (MLB's bat tracking: hard24.py): the exit speed counts the swing's mph less hard.rate of what is past hard.from, easing in over hard.soft mph.
sub('pitch.js',"    const top = H.top * along * (S.collision * pitch.speed * S.plateShare + (1 + S.collision) * bat);",
"""    const Y = S.hard, paid = Y ? bat - Y.rate * Y.soft * Math.log(1 + Math.exp((dv - Y.from) / Y.soft)) : bat;
    const top = H.top * along * (S.collision * pitch.speed * S.plateShare + (1 + S.collision) * paid);""")
sub('tune.js',"    evSd: 0.5, ","    hard: null, // { from, soft, rate }\n    evSd: 0.5, ")
