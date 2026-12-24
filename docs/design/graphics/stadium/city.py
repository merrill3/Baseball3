# What stands around the park. The harbor kind: a quay behind the elevator, a basin, old stone houses across it, towers and a wooded hill.
# E(a, n) is the elevator's own grid: a feet along the giant wall, n feet behind it.
import math, numpy as np
from plan import *
def around(pl, parts, X):
    return (harbor if pl.c['around']['kind'] == 'harbor' else rail)(pl, parts, X)
def harbor(pl, parts, X):
    c = pl.c; H, bld, E, D, EL, ang, mat, mesh, N, g, night = (X[k] for k in ('H', 'bld', 'E', 'D', 'EL', 'ang', 'mat', 'mesh', 'N', 'g', 'night')); STEEL, RUST, GALV, CONC, OLD, WOOD, BRICK, CORN = (X[k] for k in ('STEEL', 'RUST', 'GALV', 'CONC', 'OLD', 'WOOD', 'BRICK', 'CORN')); f = X['front']; m_haze = dict(haze=True)
    q0, q1 = D + 62, D + 560; a1 = 830                                                               # the basin: from the quay to the far bank, ending in the east
    WAT = mat('water', (.012, .035, .045) if not night else (.006, .011, .018), .10, spec=.5, bump=.55, bcell=5, haze=True); quad = lambda n, P, z, m: mesh(n, [(*p, z) for p in P], [tuple(range(len(P)))], m)
    PAV = mat('paving', (.15, .14, .128), .92, var=.35, cell=26, bump=.15, haze=True); GRASS = mat('verge', (.055, .10, .028), .95, var=.4, cell=16, haze=True); GRIT = mat('grit')
    quad('land0', [E(-9000, -3000), E(9000, -3000), E(9000, q0), E(-9000, q0)], -.62, mat('asphalt')); quad('water', [E(-9000, q0), E(a1, q0), E(a1, q1), E(-9000, q1)], -9, WAT); quad('river', [E(-9000, q1), E(-1500, q1), E(-1500, 5200), E(-9000, 5200)], -9, WAT)
    quad('land1', [E(-1500, q1), E(16000, q1), E(16000, 16000), E(-1500, 16000)], -.7, PAV); quad('land2', [E(a1, q0), E(16000, q0), E(16000, q1), E(a1, q1)], -.7, PAV)
    for p, q in ((E(-9000, q0), E(a1, q0)), (E(a1, q0), E(a1, q1)), (E(-1500, q1), E(a1, q1))): H.beam(OLD, (*p, -5), (*q, -5), 3, 10)
    for a in np.arange(-600, a1, 38): H.box(RUST, *E(a, q0 - 4), -.6, 1.6, 1.6, 2.4); (H.box(WOOD, *E(a + 12, q0 + 1.8), -9, 1.6, 1.0, 9, ang))
    quad('yard', [E(EL + 6, 34), E(a1 - 40, 34), E(a1 - 40, q0 - 24), E(-500, q0 - 24), E(-500, D + 8), E(EL + 6, D + 8)], -.5, GRIT)
    for n in (D + 14, D + 30, 60 + 0 * D):                                                            # rails and sleepers
        a0 = EL + 25 if n < D else -480
        for s in (-2.35, 2.35): H.beam(RUST, (*E(a0, n + s), .1), (*E(a1 - 60, n + s), .1), .25, .5)
        for a in np.arange(a0, a1 - 60, 2.6): H.box(WOOD, *E(a, n), -.45, .8, 8.6, .35, ang)
    CC = [mat('car%d' % i, col, .7, var=.35, cell=5, streak=.3) for i, col in enumerate(((.23, .075, .05), (.09, .13, .17), (.28, .20, .09), (.12, .14, .10), (.32, .31, .29)))]
    def wagon(a, n, k, hop):
        C = CC[k]
        if hop: H.box(C, *E(a, n), 4, 46, 9.6, 11, ang); H.box(STEEL, *E(a, n), 15, 44, 4, .8, ang); [H.box(C, *E(a + s, n), 2, 9, 7, 3, ang) for s in (-14, 0, 14)]; [H.box(C, *E(a + s, n), 4, .5, 10.4, 11, ang) for s in np.arange(-22, 23, 5.5)]
        else: H.box(C, *E(a, n), 3.6, 42, 9.4, 10.6, ang); H.box(STEEL, *E(a, n), 14.2, 42.6, 9.8, .5, ang); H.box(RUST, *E(a + 2, n - 4.85), 4, 8, .3, 9.4, ang); [H.box(C, *E(a + s, n), 3.6, .3, 9.9, 10.6, ang) for s in np.arange(-21, 22, 4.2)]
        for s in (-15, 15): H.box(STEEL, *E(a + s, n), .3, 8, 7, 2.6, ang)
    for i, a in enumerate((EL + 60, EL + 108, EL + 156, EL + 330, EL + 378)): wagon(a, D + 14, i % 5, i % 3 == 0)
    for i, a in enumerate((EL + 210, EL + 260, EL + 420, EL + 468, EL + 516)): wagon(a, D + 30, (i + 2) % 5, i % 2 == 0)
    # a lake boat tied up at the quay, a tug, a travelling crane
    def ship(a, n, L, B, hull, house):
        t = np.linspace(-1, 1, 25); w = B / 2 * np.clip(1 - np.abs(t)**7, 0, 1)**.6 * np.where(t > .8, 1 - (t - .8) * 3.2, 1); w = np.maximum(w, .4); V = [(*E(a + x * L / 2, n + s * q), z) for x, q in zip(t, w) for s, z in ((-1, -10), (-1, 9), (1, 9), (1, -10))]; F = [(4 * i + j, 4 * i + j + 1, 4 * i + j + 5, 4 * i + j + 4) for i in range(24) for j in range(3)] + [(0, 1, 2, 3), (96, 99, 98, 97)]; mesh('hull', V, F, mat('hull' + str(int(a)), hull, .55, var=.25, cell=8, streak=.35)); W = mat('shipwhite', (.62, .62, .58), .6, var=.15, cell=6, streak=.2); H.strip(W, [(*E(a + x * L / 2, n + q), 9.5) for x, q in zip(t, w)], .5, 1.6); H.strip(W, [(*E(a + x * L / 2, n - q), 9.5) for x, q in zip(t, w)], .5, 1.6)
        for i in range(int(L * .55 / 22)): H.box(RUST, *E(a - L * .16 + i * 22, n), 9, 16, B * .62, 2.2, ang)
        x = -L * .39
        for k, (l, b, h) in enumerate(((52, .8, 11), (44, .72, 10), (32, .85, 9))): bld(*E(a + x, n), 9 + sum((11, 10, 9)[:k]), l, B * b, h, ang, 'white', 7, 10)
        fu = parts.Clay(); p = E(a + x - 12, n); fu.lathe((*p, 38), (*p, 58), [(0, 6), (.55, 5.7), (.551, 5.9), (.75, 5.8), (.751, 5.5), (1, 5.2)], 0, 20); fu.lathe((*p, 49.2), (*p, 53), [(0, 5.95), (1, 5.85)], 1, 20); fo = fu.done('funnel', [mat('funnel%d' % house, lin(c['visitors']['colors'][0]) if house else (.25, .045, .035), .6, var=.2), W]); parts.SC.collection.objects.link(fo); H.beam(STEEL, (*E(a + x + 8, n), 39), (*E(a + x + 8, n), 66), .8); H.beam(STEEL, (*E(a + L * .38, n), 9), (*E(a + L * .38, n), 44), .8)
    ship(EL * .5 + 210, q0 + 36, 430, 56, (.16, .035, .028), False); ship(-420, q0 + 330, 300, 46, (.02, .045, .08), True); ship(-560, q0 + 34, 380, 52, (.03, .05, .035), False); ship(EL + 470, q0 + 24, 76, 24, (.05, .10, .07), True)
    def crane(a, n, h, turn):
        for sa in (-13, 13):
            for sn in (-11, 11): H.beam(YC, (*E(a + sa, n + sn), 0), (*E(a + sa * .6, n + sn * .6), h * .55), 2.2)
            H.beam(YC, (*E(a + sa, n - 11), 8), (*E(a + sa, n + 11), 8), 2)
        for sn in (-1, 1): H.beam(YC, (*E(a - 13, n + sn * 9), 22), (*E(a + 13, n + sn * 9), h * .5), .8); H.beam(YC, (*E(a + 13, n + sn * 9), 22), (*E(a - 13, n + sn * 9), h * .5), .8)
        H.box(YC, *E(a, n), h * .55, 24, 18, 14, ang + turn); d = np.array([math.cos(ang + turn), math.sin(ang + turn)]); s = np.array([-d[1], d[0]]); b = E(a, n); tip = b + d * h * .95; T = h * 1.42
        for k in (-3, 3): H.beam(YC, (*(b + s * k), h * .62), (*(tip + s * k * .3), T), .9); H.beam(YC, (*(b + s * k), h * .62 + 7), (*(tip + s * k * .3), T + 1), .7)
        for i in range(14): p, q = b + (tip - b) * i / 14, b + (tip - b) * (i + 1) / 14; z0, z1 = h * .62 + (T - h * .62) * i / 14, h * .62 + (T - h * .62) * (i + 1) / 14; H.beam(YC, (*(p + s * 2), z0 + (7 if i % 2 else 0) * (1 - i / 14)), (*(q + s * 2), z1 + (0 if i % 2 else 7) * (1 - i / 14)), .5)
        H.beam(STEEL, (*(b - d * 6), h * .55 + 30), (*tip, T), .3); H.beam(YC, (*(b - d * 6), h * .55 + 12), (*(b - d * 6), h * .55 + 32), 1.5); H.beam(STEEL, (*tip, T), (*tip, h * .4), .22)
    YC = mat('cranep', (.10, .19, .26), .6, metal=.2, var=.3, cell=6, streak=.2, haze=True); crane(EL + 330, q0 - 14, 92, 1.9); crane(EL + 560, q0 - 14, 92, 2.5); crane(-150, q0 - 14, 104, 2.2); crane(-330, q0 - 14, 104, 1.2)
    # sheds on the near quay, then the old stone fronts across the water, street behind street
    ex = X['ex']; brow = []
    def block(a, n, w, d, h, s, r=0, cw=10, ch=12, style=0):
        x, y = E(a, n); bld(x, y, -.7, w, d, h, ang + r, s, cw, ch)
        if style: H.box(CORN, x, y, h - .7, w + 2.4, d + 2.4, 2.2, ang + r)
        if style == 2: P = [(x + (dx * (w / 2 - k) * math.cos(ang + r) - dy * (d / 2 - k) * math.sin(ang + r)), y + dx * (w / 2 - k) * math.sin(ang + r) + dy * (d / 2 - k) * math.cos(ang + r), z) for k, z in ((0, h + 1.5), (7, h + 15)) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; mesh('mansard', P, [(0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7), (4, 5, 6, 7)], mat('slate%d' % g.integers(3), [(.085, .09, .10), (.12, .22, .19), (.10, .075, .07)][g.integers(3)], .7, var=.3, cell=4, haze=True)); h += 14
        for _ in range(int(g.integers(1, 5))): u, v = g.uniform(-.35, .35) * w, g.uniform(-.35, .35) * d; z = g.uniform(3, 10); H.box([X['RF'], CORN, X['RF']][g.integers(3)], x + u * math.cos(ang) - v * math.sin(ang), y + u * math.sin(ang) + v * math.cos(ang), h - .7, g.uniform(5, 16), g.uniform(5, 14), z, ang)
    a = -1400
    while a < 1500:                                                                                   # the old port front
        w = g.uniform(38, 92); block(a + w / 2, q1 + 75 + g.uniform(-3, 3), w, 74, g.uniform(42, 78), g.choice(['stone', 'stone', 'brick', 'brown', 'stone']), 0, 9, 12.5, int(g.choice([1, 2, 1, 2]))); a += w + (0 if g.random() < .72 else 34)
    for row, (n, hl, hh, wd) in enumerate(((190, 60, 130, 90), (330, 70, 170, 100), (480, 80, 230, 105), (680, 90, 300, 115), (930, 100, 380, 125), (1250, 110, 430, 130), (1650, 90, 380, 140), (2150, 70, 260, 150), (2800, 50, 180, 170))):
        a = -1500 - row * 100; t = c['around']['towers']
        while a < 3200 + row * 320:
            w = g.uniform(.6, 1.2) * wd; d = g.uniform(.6, 1.1) * wd; pk = math.exp(-((a - t['at']) / t['spread'])**2); h = (hl + (hh - hl) * g.random()**1.8 * (1.1 * pk + .12)) * (.66 + .24 * pk); s = g.choice(['brick', 'stone', 'brown', 'conc', 'white'] if h < 130 else ['conc', 'glass', 'dark', 'white', 'green', 'brown', 'glass', 'conc']); block(a + w / 2, q1 + n + g.uniform(-14, 14), w, d, h, s, g.normal(0, .02), g.uniform(9, 12), 12, int(g.random() < .4) if h < 120 else 0)
            if h > 200 and g.random() < .6: block(a + w / 2, q1 + n, w * .7, d * .7, h * g.uniform(1.1, 1.22), s, 0, 10, 12); (H.beam(STEEL, (*E(a + w / 2, q1 + n), h * 1.2), (*E(a + w / 2, q1 + n), h * 1.2 + g.uniform(40, 110)), 2.5) if g.random() < .5 else None)
            a += w + g.uniform(4, 40)
    for a, n, w, h, s in ((300, 900, 118, 560, 'dark'), (520, 1120, 126, 640, 'glass'), (760, 860, 104, 480, 'white'), (980, 1180, 130, 590, 'conc'), (1230, 900, 112, 520, 'green'), (1480, 1250, 124, 560, 'glass'), (120, 1300, 120, 430, 'brown'), (1790, 1050, 116, 440, 'dark')): h *= .80; block(a, q1 + n, w, w * .8, h * .82, s, .05, 10.5, 12.5); block(a, q1 + n, w * .74, w * .6, h * .95, s, .05, 10.5, 12.5); block(a, q1 + n, w * .42, w * .36, h, s, .05)
    for i in range(7): w = g.uniform(70, 120); block(a1 + 90 + g.uniform(-10, 10), q0 - 40 - i * 118 + 200, 84, 96, g.uniform(44, 100), g.choice(['brick', 'brown', 'stone', 'brick']), 0, 10, 12, 1)
    for x in (430, 560, 690, 850, 1030): 
        for y in np.arange(-420, 520, 112): bld(x + g.uniform(-8, 8), y, -.7, g.uniform(74, 100), g.uniform(78, 98), g.uniform(38, 84 + (x - 430) * .12), 0, g.choice(['brick', 'brown', 'stone', 'brick', 'conc']), 10, 12)
    for x in (-560, -700): 
        for y in np.arange(-460, -60, 120): bld(x, y, -.7, 90, 90, g.uniform(26, 48), 0, g.choice(['brick', 'conc']), 12, 13)
    for row in range(16):                                                                             # the low town behind home and down the left side
        y = -430 - row * 170 - row * row * 6; x = -900 - row * 160 
        while x < 900 + row * 160: w = g.uniform(60, 130); bld(x, y + g.uniform(-15, 15), -.7, w, g.uniform(60, 100), g.uniform(24, 62) * (1 + (g.random() < .06) * 1.6), 0, g.choice(['brick', 'brown', 'stone', 'conc', 'brick', 'white']), 10, 12); x += w + g.uniform(8, 60)
    # outside the gates: tents, tables, people coming and going
    TN = [mat('tent%d' % i, col, .8, var=.1, haze=True) for i, col in enumerate((lin('#F3F1E6'), lin('#1B2F6E'), (.45, .06, .05), (.75, .5, .12)))]; W_ = []
    for x, y, k in [(300 + g.uniform(-14, 18), y, i) for i, y in enumerate(np.arange(330, 470, 19))] + [(x, 520 + g.uniform(-9, 9), i) for i, x in enumerate(np.arange(60, 250, 21))]:
        if g.random() < .85: z = 9; mesh('tent', [(x - 6, y - 6, z), (x + 6, y - 6, z), (x + 6, y + 6, z), (x - 6, y + 6, z), (x, y, z + 5)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], TN[int(g.integers(4))]); [H.beam(GALV, (x + a * 5.7, y + b * 5.7, -.5), (x + a * 5.7, y + b * 5.7, z), .2) for a in (-1, 1) for b in (-1, 1)]; H.box(WOOD, x, y - 3, 1.8, 8, 2.4, .25)
        if night: X['spot']((x, y, 8.6), (x, y, 0), 2500, 150, .5, (1, .74, .42))
    for _ in range(420): W_.append((g.uniform(40, 345), g.uniform(478, 640) if g.random() < .7 else g.uniform(330, 480)))
    W_ = np.array([p for p in W_ if np.hypot(*p) > float(pl.fence(min(44.9, math.degrees(math.atan2(p[0], p[1]))))) + 62]); k = len(W_); col = np.array([lin('#1B2F6E'), (.6, .6, .57), (.05, .05, .06), (.35, .05, .04), (.12, .2, .32), (.5, .42, .3)]); st = X['fans'][23:]; import bpy
    cp = [bpy.data.objects.new(f'walk{i}', o.data) for i, o in enumerate(st[:1] + st[2:3])]; X['copies']('walkers', cp, np.c_[W_, np.full(k, -.55)], g.uniform(0, 6.28, k), 1, g.integers(0, 2, k), skin=np.tile((.5, .32, .22), (k, 1)) * g.uniform(.4, 1.3, (k, 1)), shirt=col[g.integers(0, 6, k)], pants=col[g.integers(0, 6, k)] * .5, hair=np.tile((.05, .035, .025), (k, 1)))
    gl = parts.Clay(); gl.lathe((0, -.5, 0), (0, .6, .05), [(0, .04), (.5, .2), (1, .05)], 0, 6); gl.add([(0, .3, .05), (0, -.15, .05), (1.1, .15, .5), (2.4, -.35, .25), (-1.1, .15, .5), (-2.4, -.35, .25)], [(0, 2, 1), (2, 3, 1), (0, 1, 4), (4, 1, 5)], 1); gu = gl.done('gull', [mat('gullb', (.8, .8, .8), .8), mat('gullw', (.55, .57, .6), .8)]); G = np.array([(*E(g.uniform(-60, 420), g.uniform(20, 260)), g.uniform(60, 230)) for _ in range(26)]); X['copies']('gulls', [gu], G, g.uniform(0, 6.28, 26), 1.3)
    for s, (V, U) in X['BV'].items(): mesh('bld_' + s, np.array(V), np.arange(len(V) * 4).reshape(-1, 4), X['RF'] if s == '_roof' else f(s), uv=np.array(U))
    # the wooded hill behind the towers, and the far bank
    hl = c['around']['hill']; (hx, hy), hw, hh = hl['at'], hl['w'], hl['h']; nx, ny = 240, 60; u, v = np.meshgrid(np.linspace(-1, 1, nx), np.linspace(-1, 1, ny)); from paint import fbm; q = fbm(u * 60 + 100, v * 26 + 50, 15, 5, 5); z = hh * np.exp(-(u * 1.7)**2) * np.exp(-(v * 1.5)**2) * (.72 + .55 * q) * (1 + .16 * np.sin(u * 5 + 1)) + 14 * (fbm(u * 900, v * 260, 7, 3, 2) - .5) - 30
    P = np.stack([hx + u * hw, hy + v * hw * .32, z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(ny - 1), np.arange(nx - 1), indexing='ij'); i, j = i.ravel(), j.ravel(); mesh('hill', P, np.c_[i * nx + j, i * nx + j + 1, (i + 1) * nx + j + 1, (i + 1) * nx + j], mat('wood_hill', (.035, .062, .022), .95, var=.6, cell=75, bump=1.0, bcell=16, haze=True), smooth_=True)
    cr = []                                                                                          # treetops: lumpy crowns, thousands of them, on the side we see
    for t_ in range(5): gg = np.random.default_rng(t_ + 40); k_ = parts.Clay(); [k_.ball(gg.normal(0, .42, 3) * (1, 1, .5), np.array((1, 1, .8)) * gg.uniform(.5, .8), 0, 8, 5) for _ in range(6)]; cr.append(k_.done(f'crown{t_}', [mat('crown', (.04, .07, .025), .95, attr='leaf', haze=True)]))
    ht = np.random.default_rng(77); nt = 75000; gu, gv = ht.random(nt) * nx, ht.random(nt) * ny * .62; iu, iv = np.minimum(gu.astype(int), nx - 2), np.minimum(gv.astype(int), ny - 2); fu, fv = gu - iu, gv - iv; Gd = P.reshape(ny, nx, 3); fu = fu.clip(0, 1); fv = fv.clip(0, 1)
    Q = Gd[iv, iu] * ((1 - fu) * (1 - fv))[:, None] + Gd[iv, iu + 1] * (fu * (1 - fv))[:, None] + Gd[iv + 1, iu] * ((1 - fu) * fv)[:, None] + Gd[iv + 1, iu + 1] * (fu * fv)[:, None]; Q = Q[Q[:, 2] > 35]; nq = len(Q); sz_ = ht.uniform(12, 27, nq); lf = np.array([(.030, .058, .020), (.042, .072, .024), (.055, .080, .028), (.024, .046, .022)])[ht.integers(0, 4, nq)] * ht.uniform(.7, 1.3, (nq, 1))
    parts.copies('crowns', cr, Q + (0, 0, 8), ht.random(nq) * 6.28, sz_, ht.integers(0, 5, nq), leaf=lf)
    if night:                                                                                        # houses and a road up the hill
        for _ in range(800): i_ = int(ht.integers(ny // 4, ny // 2)) * nx + int(nx * np.clip(ht.normal(.5, .17), .05, .95)); p = P[i_]; (H.box(mat('hill light', (1, .75, .45), .4, em=6, emc=(1, .66, .34)), p[0], p[1], p[2] + 42, 7, 7, 6) if 90 < p[2] < hh * .1 + hh * .7 * ht.random()**1.5 else None)
    mesh('farhills', [(x, 13000 + 900 * math.sin(x / 5000), 0 if k == 0 else 330 + 260 * float(fbm(np.array([x / 100.]), np.array([3.]), 40, 8)[0])) for x in np.arange(-26000, 26001, 400) for k in (0, 1)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(130)], mat('far', (.05, .08, .06), .95, haze=True), smooth_=True)
    # trees, lamp posts, cars, people outside
    LEAF = [mat('leaf%d' % i, col, .75, var=.35, cell=3, spec=.2, haze=True) for i, col in enumerate(((.055, .115, .022), (.075, .125, .025), (.04, .09, .025)))]; BK = mat('bark', (.09, .065, .045), .95); T = [parts.tree(f't{i}', 30 + i, LEAF[i % 3], BK, 30 + 4 * i, 10 + 1.6 * i, 2000) for i in range(5)]; TP = []
    for a in np.arange(-1300, 1300, 34): TP += [(*E(a + g.uniform(-5, 5), q1 + 18), -.7)] if g.random() < .8 else []
    for a in np.arange(EL + 40, a1, 27): TP += [(*E(a + g.uniform(-7, 7), D + 48 + g.uniform(-3, 3)), -.6)] if g.random() < .62 else []
    for y in np.arange(-350, 560, 31): TP += [(382 + g.uniform(-5, 5), y, -.6)] if g.random() < .75 else []
    for _ in range(170):
        x, y = g.uniform(330, 1100), g.uniform(-300, 700); TP.append((x, y, -.6))
    for _ in range(220): x, y = g.uniform(-.8, .8), g.uniform(330, 3200); TP.append((*E(x * 3000 + 700, q1 + y), -.7))
    TP = np.array(TP); X['copies']('trees', T, TP, g.uniform(0, 6.28, len(TP)), g.uniform(.75, 1.25, len(TP)), g.integers(0, 5, len(TP)))
    GLOW = mat('streetlamp', (1, .75, .45), .4, em=N(.02, 26), emc=(1, .62, .28)); LMP = [(*E(a, q0 - 16), 22) for a in np.arange(-560, a1, 62)] + [(*E(a, q1 + 9), 20) for a in np.arange(-1480, a1 + 500, 58)] + [(368, y, 24) for y in np.arange(-380, 560, 70)] + [(*E(a1 + 24, n), 22) for n in np.arange(q0, q1, 60)]
    for x, y, z in LMP: H.beam(STEEL, (x, y, -.6), (x, y, z), .45); H.box(GLOW, x, y, z, 1.7, 1.7, 1.2)
    if night: [X['spot']((x, y, z - .2), (x, y, 0), 9000, 140, .8, (1, .62, .3)) for x, y, z in LMP[2:22:2]]
    CR = [mat('auto%d' % i, col, .3, spec=.6) for i, col in enumerate(((.5, .5, .5), (.03, .03, .035), (.3, .03, .03), (.05, .09, .2), (.62, .62, .6), (.10, .11, .12)))]; GLS = mat('autoglass', (.02, .025, .03), .1, spec=.8); HL = mat('headl', (1, .95, .85), .3, em=N(.3, 14), emc=(1, .92, .78)); TL = mat('taill', (.5, .02, .01), .4, em=N(.1, 6), emc=(1, .05, .02))
    def car(x, y, r, on=False):
        C = CR[g.integers(6)]; c_, s_ = math.cos(r), math.sin(r); H.box(C, x, y, .2, 15, 6, 2.4, r); H.box(GLS, x - .5 * c_, y - .5 * s_, 2.6, 8, 5.3, 1.6, r); H.box(C, x - .6 * c_, y - .6 * s_, 4.1, 6.4, 5.1, .2, r)
        if on: [H.box(HL if k > 0 else TL, x + k * 7.6 * c_ - e * 2.2 * s_, y + k * 7.6 * s_ + e * 2.2 * c_, 1.3, .3, 1.0, .6, r) for k in (-1, 1) for e in (-1, 1)]
    for a in np.arange(EL + 60, a1 - 40, 9.5):
        if g.random() < .7: car(*E(a, q0 - 30), ang + math.pi / 2)
    for y in np.arange(-400, 560, 26):
        if g.random() < .7: car(395, y, math.pi / 2)
        if g.random() < .4: car(352 + 60, y + 9, -math.pi / 2, True)
    for i, x in enumerate(np.arange(330, 356, 24)): pass
    for x0, y0, nx, ny in ((300, -330, 4, 26), (-420, -330, 5, 28), (420, 560, 14, 9)):                  # parking lots
        for i in range(nx):
            for j in range(ny):
                if g.random() < .82: car(x0 + i * 25 + (4 if i % 2 else 0), y0 + j * 9.2, g.choice([0, math.pi]) + g.normal(0, .02))
    for a in np.arange(-1300, a1, 32): (car(*E(a, q1 + 26), ang + (math.pi if g.random() < .5 else 0), True) if g.random() < .6 else None)
    H.flush('city')
def rail(pl, parts, X):
    """the plain kind: a railroad close behind the fence between two spray angles, then blocks of brick, towers and low hills"""
    c = pl.c; H, bld, mat, mesh, g, night, N = (X[k] for k in ('H', 'bld', 'mat', 'mesh', 'g', 'night', 'N')); STEEL, RUST, WOOD, GALV = (X[k] for k in ('STEEL', 'RUST', 'WOOD', 'GALV')); a = c['around']; mesh('land', [(-9000, 0, -.62), (9000, 0, -.62), (9000, 16000, -.62), (-9000, 16000, -.62)], [(0, 1, 2, 3)], mat('paving', (.15, .14, .128), .92, var=.35, cell=26, bump=.15, haze=True))
    p, q = pl.fence_xy(np.array(a['rail'], float)); d = (q - p) / np.hypot(*(q - p)); n = np.array([-d[1], d[0]]); r = math.atan2(d[1], d[0]); T = lambda s, o: p + d * s + n * o; P = [T(-2600, 8), T(2600, 8), T(2600, 74), T(-2600, 74)]; mesh('ballast', [(*x, -.45) for x in P], [(0, 1, 2, 3)], mat('ballast', (.17, .15, .13), .95, var=.4, cell=5, bump=.6, haze=True))
    for o in (18, 33, 50):
        for s in (-2.35, 2.35): H.beam(RUST, (*T(-2600, o + s), .1), (*T(2600, o + s), .1), .25, .5)
        for s in np.arange(-900, 1100, 2.6): H.box(WOOD, *T(s, o), -.45, .8, 8.6, .35, r)
    for i, s in enumerate(np.arange(-330, 420, 47)):                                                  # a freight train going by
        C = mat('wag%d' % (i % 5), ((.23, .075, .05), (.09, .13, .17), (.28, .20, .09), (.12, .14, .10), (.32, .31, .29))[i % 5], .7, var=.35, cell=5, streak=.3); H.box(C, *T(s, 33), 3.6, 43, 9.4, 11, r); H.box(STEEL, *T(s, 33), 14.6, 43.6, 9.8, .5, r); [H.box(C, *T(s + e, 33), 3.6, .3, 9.9, 11, r) for e in np.arange(-21, 22, 4.2)]; [H.box(STEEL, *T(s + e, 33), .3, 8, 7, 3.2, r) for e in (-15, 15)]
    t = a['towers']
    for row in range(17):
        y = 620 + row * 150 + row * row * 9; x = -1500 - row * 160
        while x < 1500 + row * 160:
            w = g.uniform(60, 125); pk = math.exp(-((x - t['at']) / t['spread'])**2); h = (g.uniform(30, 80) + t['h'] * .55 * pk * g.random()**2.2 * min(1, row / 4)); s = g.choice(['brick', 'brown', 'brick', 'conc', 'stone'] if h < 120 else ['conc', 'glass', 'dark', 'white', 'green']); X0 = np.array((x + w / 2, y)); o = (X0 - p) @ n
            if o > 120: bld(*X0, -.7, w, g.uniform(60, 110), h, g.normal(0, .02), s, 10, 12)
            x += w + g.uniform(6, 60)
    for x in (430, 560, 690, -520, -650, -790):
        for y in np.arange(-460, 420, 116):
            if ((np.array((x, y)) - p) @ n) < -90 or ((np.array((x, y)) - p) @ n) > 130: bld(x, y, -.7, 92, 90, g.uniform(30, 80), 0, g.choice(['brick', 'brown', 'stone', 'brick', 'conc']), 10, 12)
    for s, (V, U) in X['BV'].items(): mesh('bld_' + s, np.array(V), np.arange(len(V) * 4).reshape(-1, 4), X['RF'] if s == '_roof' else X['front'](s), uv=np.array(U))
    from paint import fbm; hl = a['hill']; nx = 200; u = np.linspace(-1, 1, nx); z = hl['h'] * (.5 + fbm(u * 60 + 90, u * 0 + 4, 14, 6)); mesh('hills', [(hl['at'][0] + v * hl['w'] * 2, hl['at'][1], q_) for v, zz in zip(u, z) for q_ in (0, zz)], [(2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1) for i in range(nx - 1)], mat('wood_hill', (.035, .062, .022), .95, var=.6, cell=75, haze=True), smooth_=True)
    LEAF = [mat('leaf%d' % i, col, .75, var=.35, cell=3, spec=.2, haze=True) for i, col in enumerate(((.055, .115, .022), (.075, .125, .025), (.04, .09, .025)))]; BK = mat('bark', (.09, .065, .045), .95); TR = [parts.tree(f't{i}', 30 + i, LEAF[i % 3], BK, 34 + 4 * i, 12 + 1.6 * i, 2000) for i in range(5)]; TP = np.array([(*T(s + g.uniform(-8, 8), 92 + g.uniform(-8, 14)), -.6) for s in np.arange(-900, 1000, 24)] + [(g.uniform(-1600, 1800), g.uniform(700, 3000), -.6) for _ in range(260)]); X['copies']('trees', TR, TP, g.uniform(0, 6.28, len(TP)), g.uniform(.75, 1.25, len(TP)), g.integers(0, 5, len(TP)))
    GLOW = mat('streetlamp', (1, .75, .45), .4, em=N(.02, 26), emc=(1, .62, .28))
    for s in np.arange(-900, 1000, 60): x, y = T(s, 80); H.beam(STEEL, (x, y, -.6), (x, y, 22), .45); H.box(GLOW, x, y, 22, 1.7, 1.7, 1.2)
    H.flush('city')
