# 4b15e's trial lever on 4b15d's copy (after lever15d.py), off until set (state.md 511).   python3 lever15e.py COPY
#   SWING.hit.close: true: the miss of a ball hit is measured square to the way ball and bat close on each other (as Savant's), inches, + under: a bell with middle -c1 x (the swing's steady miss + aim by type) and spread s, cut at R; the collision's angle is asin(miss / R) + the closing path's own fall. .s16's third number is then this miss over R.
#   keep: [b0, bw, p]: a ball hit b inches under stays in front with chance 1 / (1 + |(b - b0) / bw|^p); the lines apart. Off with it: c0, skew, mu, fu, fo, w, hv.
import sys
C=sys.argv[1]; p=f'{C}/js/core/pitch.js'; j=open(p).read()
def ed(a,b,n=1):
    global j; assert j.count(a)==n,(j.count(a),a[:90]); j=j.replace(a,b)
ed("c = Math.sqrt(1 - x * x), bx =","tilt = H.close ? x : Math.asin(x), c = Math.cos(tilt), bx =")
i=j.index("  function collide("); k=j.index("  // Where a ball that is hit is met",i); f=j[i:k]
f=f.replace("bz * x,","bz * n,").replace("-bx * x + bz * c","-bx * n + bz * c").replace("az * x,","az * n,").replace("-ax * x + az * c","-ax * n + az * c").replace("vt * x,","vt * n,").replace("vn * x +","vn * n +").replace("c = Math.cos(tilt),","c = Math.cos(tilt), n = Math.sin(tilt),"); j=j[:i]+f+j[k:]
ed("  // Where a ball that is hit is met","""  // 4b15e: how far the way ball and bat close on each other falls, radians.
  function closing(vb, va, down, up) { const D = Math.PI / 180; return Math.atan2(vb * Math.sin(down * D) + va * Math.sin(up * D), vb * Math.cos(down * D) + va * Math.cos(up * D)); }
  // Where a ball that is hit is met""")
ed("m = -H.c0 + H.c1 *","m = (H.close ? 0 : -H.c0) + H.c1 *")
ed("const foul = HT ? !r.chance(xh > 0","const foul = HT ? !r.chance(HT.close ? 1 / (1 + Math.pow(Math.abs((xh * HT.R - HT.keep[0]) / HT.keep[1]), HT.keep[2])) : xh > 0")
ed("    const hh = HT ? collide(HT, xh,","    const f0 = HT && HT.close ? closing(0.915 * pitch.speed, bat, -pitch.vaa, upH) : 0;\n    const hh = HT ? collide(HT, HT.close ? Math.asin(xh) + f0 : xh,")
ed("h0 = HT ? collide(HT, 0,","h0 = HT ? collide(HT, f0,")
ed("return clamp(-(m + sH * zq * (H.skew && zq > 0 ? 1 + H.skew : 1)) / H.R, -0.99, 0.99);","return clamp(-(m + sH * zq * (H.skew && zq > 0 ? 1 + H.skew : 1)) / H.R, H.close ? -0.9995 : -0.99, H.close ? 0.9995 : 0.99);")
open(p,'w').write(j)
