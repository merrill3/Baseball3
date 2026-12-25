# 4b15e's second trial lever (after lever15e.py), off until set (state.md 511).   python3 lever15f.py COPY
#   SWING.dir.tilt: [degrees at 2.25 ft, degrees a foot higher, spread]: the bat's tilt by the pitch's height (15 to 45). The ball turns by tan(tilt) x u in place of `turn`, and the tilt's own spread widens the ball's.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
def ed(a,b):
    global j; assert j.count(a)==1,(j.count(a),a[:90]); j=j.replace(a,b)
ed("kept = clamp(1 - ev / hh.ev, 0, 0.7), mid = DR.A - DR.turn * q","kept = clamp(1 - ev / hh.ev, 0, 0.7), tl = DR.tilt ? clamp(DR.tilt[0] - DR.tilt[1] * (pitch.z - 2.25), 15, 45) * Math.PI / 180 : 0, mid = DR.A - (DR.tilt ? Math.tan(tl) : DR.turn) * q")
ed("(DR.sd + DR.wide * q * q / 1000) * (1 + DR.soft * kept * kept))","(DR.sd + DR.wide * q * q / 1000) * (1 + DR.soft * kept * kept), DR.tilt ? DR.tilt[2] * Math.PI / 180 / Math.pow(Math.cos(tl), 2) * q : 0)")
open(p,'w').write(j)
