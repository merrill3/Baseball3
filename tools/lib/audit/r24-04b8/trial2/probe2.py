# On top of r24-04b4/probe.py: every swing also leaves what its miss rested on (B3.swg, 8 numbers a swing; hook2.js writes them beside the season). No random number is drawn, so the season is the same.   python3 probe2.py COPY
import sys
p = sys.argv[1] + '/js/core/pitch.js'; j = open(p).read(); a = '    if (Math.abs(tm) > S.missMs || Math.abs(off) > radius) return out; // whiff\n'; assert j.count(a) == 1
sh = 'short' if 'const short = two' in j else '(two ? S.twoStrike[0] : 1)'
open(p, 'w').write(j.replace(a, "    (B3.swg = B3.swg || []).push(['FF', 'SI', 'FC', 'SL', 'ST', 'CU', 'CH', 'FS'].indexOf(pitch.type), g.strikes, e.mean, e.sd, " + sh + " * Math.max(0.5, 1 + S.effort * z), Math.abs(tm) > S.missMs ? 0 : radius, Math.abs(tm) > S.missMs || Math.abs(off) > radius ? 1 : 0, off);\n" + a))
