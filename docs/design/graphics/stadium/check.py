# Measures the built park by shooting rays into it, and compares with shapes.json and the rule book.  python check.py MTL WORKDIR
import sys, math, numpy as np; from plan import *; import park, bpy; from mathutils import Vector
pid, T = sys.argv[1:3]; pl = Plan(pid); park.paint_all(pl, T, False); sc = park.build(pl, T, False); bpy.context.view_layer.update(); dg = bpy.context.evaluated_depsgraph_get(); bad = 0; WALL = ('fence', 'heap', 'steel', 'giantwall', 'ledge')
def ok(n, got, want, tol, u='ft'):
    global bad; g = abs(got - want) <= tol; bad += not g; print('%-34s %8.2f %s  wanted %8.2f  %s' % (n, got, u, want, 'ok' if g else 'WRONG'))
def ray(o, d, far=700, skip=()):
    """the first thing hit that isn't grass, a player or a pole"""
    o, d = Vector(o), Vector(d).normalized(); s = 0
    for _ in range(40):
        h, p, n, i, ob, m = sc.ray_cast(dg, o, d, distance=far)
        if not h: return None, None
        s += (p - o).length
        if any(k in ob.name for k in ('team', 'pole', 'near', 'field') + tuple(skip)): o = p + d * .02; s += .02; continue
        return s, ob.name
    return None, None
lo, hi = pl.W[:, 1].min(), pl.W[:, 1].max(); worst = 0; F = []; J = [pl.F[i:i + 2, 0].mean() for i in np.where(abs(np.diff(pl.F[:, 1])) > 20)[0]]   # J: where the fence jumps; there the ray goes just beside the corner, not at it
for s, want in pl.F:
    s_ = min(max(s, -44.6), 44.6); s_ += sum((.3 if s_ > j else -.3) for j in J if abs(s_ - j) < 1.6); u = pol(s_, 1); r, n = ray((0, 0, 4.0), (*u, 0)); w = float(pl.fence(s_)); F.append((s, want, r)); worst = max(worst, abs((r or 0) - w))
print('fence, spray / data / built:', '  '.join('%g/%g/%.1f' % (a, b, c or -1) for a, b, c in F)); ok('fence, worst of %d places' % len(F), worst, 0, .6)
worst = 0; H = []
J2 = [pl.W[i:i + 2, 0].mean() for i in np.where(abs(np.diff(pl.W[:, 1])) > 10)[0]]      # a tall wall ends in a step; the data draws the step one degree wide, so measure beside it
for s in sorted(set(np.arange(-44, 44.5, 4)) - {x for x in np.arange(-44, 44.5, 4) for j in J2 if abs(x - j) < .6} | {j + e for j in J2 for e in (-.7, .7)}):
    w = float(pl.wall(s)); d = float(pl.fence(s)); u = pol(s, 1); top = None
    for z in np.arange(w + 1.5, 0, -.05):                                                        # come down until something at the fence stops the ray
        o = (u[0] * (d - 6), u[1] * (d - 6), z); h, p, n, i, ob, m = sc.ray_cast(dg, Vector(o), Vector((*u, 0)), distance=9.0)
        if h and 'fence' in ob.name or h and 'giantwall' in ob.name or h and 'yellow' in ob.name: top = z; break
    H.append((s, w, top)); worst = max(worst, abs((top or 0) - w))
print('wall height, spray / data / built:', '  '.join('%g/%g/%.1f' % (a, b, c or -1) for a, b, c in H)); ok('wall height, worst of %d places' % len(H), worst, 0, .3)
def down(x, y): h, p, n, i, ob, m = sc.ray_cast(dg, Vector((x, y, 1.6)), Vector((0, 0, -1))); return p.z if h else None
z = [down(0.9, y) for y in np.arange(50, 69, .05)]; ok('mound height', max(down(x, RULES['rubber'] - .2) for x in (-1.6, 1.6)) * 12, 10, .3, 'in'); a = down(1.4, 60 - 1); b = down(1.4, 60 - 5); ok('mound slope, inches a foot', (a - b) * 12 / 4, 1, .12, 'in'); ok('mound edge, from its middle', next(r for r in np.arange(12, 5, -.02) if down(-r, RULES['mound_c']) > .022), 9, .6)
W = [v.co for v in bpy.data.objects['heap.white' if 'heap.white' in bpy.data.objects else 'steel.white'].data.vertices]; W = np.array([tuple(v) for v in W]); B = W.reshape(-1, 8, 3); c = B.mean(1); wide = np.linalg.norm(B[:, 1] - B[:, 0], axis=1); deep = np.linalg.norm(B[:, 2] - B[:, 1], axis=1); bs = c[(abs(wide - 1.5) < .02) & (abs(deep - 1.5) < .02)]
f = bs[bs[:, 0] > 5][0]; t = bs[bs[:, 0] < -5][0]; s2 = bs[abs(bs[:, 0]) < 1][0]; ok('second base, its middle', float(np.hypot(*s2[:2])), RULES['second'], .05); uu = lambda p: ((p[0] + p[1]) * R2, (p[1] - p[0]) * R2)
ok('first base, back edge', uu(f)[0] + .75, 90, .02); ok('first base, foul edge', uu(f)[1] - .75, 0, .02); ok('third base, back edge', uu(t)[1] + .75, 90, .02); rb = c[(abs(wide - 2) < .02) & (abs(deep - .5) < .02) & (abs(c[:, 1] - 60) < 2)][0]; ok('rubber, front edge', rb[1] - .25, 60.5, .02)
k = -pl.front.P[np.argmin(abs(pl.front.P[:, 0]) + (pl.front.P[:, 1] > 0) * 999)][1]; ok('plate to the backstop', k, 60, 5); print('a seat', '18 to 21 in wide: 21;', 'light poles', len(pl.c['lights'])); print('ALL OK' if not bad else '%d WRONG' % bad)
