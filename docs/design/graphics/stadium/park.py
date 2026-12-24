# One park, built and rendered.  python park.py MTL high day OUT.png --w=1920 --h=1080 --spp=48 [--grey] [--scale=...]
# Needs bpy (see log.md). Painted pictures are kept in --work (made once by paint_all).
import sys, os, math, time, numpy as np, json
from plan import *
import paint
RNG = np.random.default_rng
def holes(pl):
    """dugout floors are lower than the field: their outlines are cut from the painted ground"""
    out = []
    for side, (a, b) in pl.c['dugouts'].items(): t0, t1 = dug_t(pl, side, a), dug_t(pl, side, b); P = pl.front.at(np.array([t0, t1]), np.array([-9.0, -9])); Q = pl.front.at(np.array([t1, t0]), np.array([1.5, 1.5])); out.append(np.vstack([P, Q]))
    return out
def dug_t(pl, side, s):
    P = pl.front.P; k = np.arange(len(P)); m = P[:, 0] < 0 if side == 'left' else P[:, 0] > 0; q = np.where(m, np.abs((np.abs(P[:, 0]) + P[:, 1]) * R2 - s), 1e9); return k[np.argmin(q)] / (len(P) - 1)
def paint_all(pl, T, fine):
    from concurrent.futures import ProcessPoolExecutor; os.makedirs(T, exist_ok=True); J = []; H = holes(pl); q = 9 if fine else 5
    c_ = pl.c
    def need(f): return not os.path.exists(T + '/' + f)
    F = f'field{q}.png'
    if need(F): J.append((paint.field, (pl, -350, -90, 700, 560, q, f'{T}/{F}', H)))
    if need(f'near{q}.png'): J.append((paint.field, (pl, -34, -28, 68, 104, 26 if fine else 14, f'{T}/near{q}.png', H)))
    if pl.c.get('elevator') and need('giant.png'): J.append((paint.giant, (pl, T + '/giant.png', 14)))
    if need('board.png'): J.append((paint.board, (pl, T + '/board.png'))); J.append((paint.board, (pl, T + '/boardday.png', '14:41   22°C')))
    if need('conc.png'): J.append((paint.plainconc, (T + '/conc.png',)))
    for i, s in enumerate(paint.STY):
        if need(s + '_d.png'): J.append((paint.facade, (s, T + '/' + s, i)))
    if need('pad.png'): L, it = pads(pl); J.append((paint.padwall, (T + '/pad.png', L, padh(pl), pl.c.get('pad', '#101a3e'), it)))
    cw = pl.c['colors']
    for i, s in enumerate(pl.c['signs']):
        if need(f'sign{i}.png'): b, f = [('#7c2a22', '#f2e7cf'), ('#e8dcc0', '#26324a'), ('#1f4a43', '#f0e4c4'), ('#c79a3a', '#2a2018'), ('#2b2a30', '#e9d9b0'), ('#d9d2c2', '#7a2a24'), ('#5a2f45', '#f1e3cd'), ('#27506e', '#f2ead6')][i % 8]; J.append((paint.sign, (s, 40, 9, b, f, f'{T}/sign{i}.png', 22, ['black', 'serif'][i % 2], None, .5, i)))
    for n, t in (('dugl', pl.c['club'].upper()), ('dugr', pl.c['city'].upper())):
        if need(n + '.png'): J.append((paint.sign, (t, 60, 9, cw[0], cw[1], f'{T}/{n}.png', 20, 'black', None, .3, 3)))
    if need('park.png'): J.append((paint.sign, (pl.c['park'].upper(), 88, 6.5, '#10183a', cw[1], T + '/park.png', 20, 'serif', None, .2, 8)))
    if need('banner.png'): J.append((paint.banner, (pl, T + '/banner.png')))
    if need('ribbon.png'): J.append((paint.sign, (c_['cheer'] + '        ' + pl.c['signs'][0] + '        ' + pl.c['signs'][5] + '        ' + pl.c['signs'][3], 160, 2.6, '#0a1130', '#ffd27a', T + '/ribbon.png', 24, 'black', None, 0, 8)))
    if J:
        with ProcessPoolExecutor(4) as x: [f.result() for f in [x.submit(a, *b) for a, b in J]]
def fline(pl):
    """the low fence: corners of the data from the giant wall's corner to the right pole, with feet along"""
    if not pl.c.get('elevator'): s = np.array(sorted(set(pl.F[:, 0]) | set(pl.W[:, 0]))); P = pl.fence_xy(s); return s, P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
    A, B = pl.giant(); s = [math.degrees(math.atan2(B[0], B[1]))] + [a for a in pl.F[:, 0] if a > math.degrees(math.atan2(B[0], B[1])) + .01]; s = np.array(sorted(set(s) | {7.5, 8.5})); P = pl.fence_xy(s); P[0] = B; return s, P, np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]
def padh(pl): s, P, L = fline(pl); return 9 if pl.c.get('elevator') else float(np.interp(s, pl.W[:, 0], pl.W[:, 1]).max())
def pads(pl):
    s, P, L = fline(pl); at = lambda q: float(np.interp(q, s, L)); g = '#F3F1E6'; it = [(at(q) + (6 if q < -21 else 0), 'mark', str(int(round(float(pl.fence(q))))), None, '#F2C230', 0) for q in pl.c.get('marks', (-43, -24, 0, 24, 43))]
    S = pl.c['signs']; k = 0
    for q, w in pl.c.get('signs_at', ()): b, f = [('#7c2a22', '#f2e7cf'), ('#e8dcc0', '#26324a'), ('#1f4a43', '#f0e4c4'), ('#c79a3a', '#2a2018'), ('#2b2a30', '#e9d9b0'), ('#d9d2c2', '#7a2a24')][k]; it.append((at(q), 'sign', S[k], b, f, w)); k += 1
    return float(L[-1]), it
def build(pl, T, night, fine=False, view='high'):
    import bpy, parts; from parts import mat, mesh, sweep, copies, Heap, pathbox, spot, area
    c = pl.c; g = RNG(c['seed']); q = 9 if fine else 5; HZ = dict(far=11000, col=(.52, .64, .80), k=.62) if not night else dict(far=8200, col=(.115, .062, .105), k=.55)
    sc = parts.start(HZ); H = Heap(); pr, cr = lin(c['colors'][0]), lin(c['colors'][1]); e_ = c.get('elevator'); FR = pl.front
    N = lambda d, n: n if night else d
    CONC = mat('concrete', (.40, .385, .355), .9, var=.22, cell=9, streak=.22, bump=.25); OLD = mat('oldconc', (.33, .31, .275), .92, var=.28, cell=7, streak=.32, bump=.35); STEEL = mat('steel', (.055, .085, .11), .5, metal=.4, var=.25, cell=3); GALV = mat('galv', (.42, .44, .46), .42, metal=.75, var=.15, cell=4)
    ROOF = mat('roof', (.27, .30, .31), .5, metal=.45, var=.25, cell=14, streak=.0); BRICK = mat('brickw', (.30, .125, .08), .9, var=.3, cell=5, streak=.25); DARK = mat('dark', (.02, .022, .028), .9); PRIM = mat('prim', pr, .6, var=.18, cell=6); CREAM = mat('cream', cr, .7, var=.12, cell=5); YEL = mat('yellow', (.85, .55, .03), .55, var=.15, cell=4)
    GLASS = mat('glass', (.05, .08, .10), .06, spec=.8, alpha=.38); WARM = mat('warm', (1, .72, .42), .5, em=N(1.2, 5), emc=(1, .72, .42)); COOL = mat('cool', (.9, .95, 1), .5, em=N(1, 7), emc=(.9, .95, 1)); ASPH = mat('asphalt', (.075, .075, .078), .85, var=.35, cell=22, bump=.1, haze=True); WOOD = mat('wood', (.28, .17, .09), .75, var=.3, cell=2); WHITE = mat('white', (.82, .81, .77), .6, var=.08, cell=2)
    GRN = mat('batgreen', (.012, .040, .028), .85, var=.2, cell=5); RUST = mat('rust', (.22, .10, .05), .9, var=.45, cell=3); GREY = mat('grit', (.21, .185, .15), .95, var=.35, cell=9, bump=.3)
    # --- ground: the painted field, the finer patch at home and the mound
    X0, Y0, FW, FH = -350, -90, 700, 560
    def turf(n, img, a, b, w, h, z, fn=None, st=2.0, cut=None):
        nx, ny = int(w / st), int(h / st); x, y = np.meshgrid(np.linspace(a, a + w, nx + 1), np.linspace(b, b + h, ny + 1)); Z = np.full(x.shape, z) if fn is None else fn(x, y) + z; V = np.stack([x, y, Z], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(ny), np.arange(nx), indexing='ij'); i, j = i.ravel(), j.ravel(); w1 = nx + 1
        F = np.c_[i * w1 + j, i * w1 + j + 1, (i + 1) * w1 + j + 1, (i + 1) * w1 + j]
        if cut is not None: cx, cy = V[F].mean(1)[:, 0], V[F].mean(1)[:, 1]; F = F[~cut(cx, cy)]
        uv = (V[F][:, :, :2] - (a, b)) / (w, h); return mesh(n, V, F, mat('m_' + n, (1, 1, 1), .95, img=f'{T}/{img}', spec=.12, var=.22, cell=.42, bump=.9, bcell=.16, alpha='img'), uv=uv, smooth_=True)
    M = RULES
    def mound(x, y):
        dy = y - M['rubber']; r = np.hypot(x, y - M['mound_c']); top = M['mound_h']; front = np.clip(top - np.maximum(0, (M['rubber'] - .5) - y) / 12.0, 0, top); edge = np.clip((M['mound_r'] - r) / 2.6, 0, 1); edge = edge * edge * (3 - 2 * edge); return np.where(r < M['mound_r'], np.minimum(front, top) * edge, 0)
    turf('field', f'field{q}.png', X0, Y0, FW, FH, 0, st=10, cut=lambda x, y: (np.abs(x) < 30) & (y > -20) & (y < 70))
    near = lambda x, y: mound(x, y); nx = (-34, -28, 68, 104); turf('near', f'near{q}.png', *nx, .012, fn=near, st=.5)
    def dig(b, a): u, v = b, a; return ((u - v) * R2, (u + v) * R2)
    for bx, by in ((90 - .75, .75), (.75, 90 - .75), (90.0, 90.0)): x, y = dig(bx, by); H.box(WHITE, x, y, 0.0, 1.5, 1.5, .26, math.pi / 4)
    mesh('plate', [(0, 0, .03), (8.5 / 12, 8.5 / 12, .03), (8.5 / 12, 17 / 12, .03), (-8.5 / 12, 17 / 12, .03), (-8.5 / 12, 8.5 / 12, .03)], [(0, 1, 2, 3, 4)], WHITE); H.box(WHITE, 0, M['rubber'] + .25, M['mound_h'] - .05, 2, .5, .09)
    mesh('base', [(-9000, -3000, -.55), (9000, -3000, -.55), (9000, 0, -.55), (-9000, 0, -.55)], [(0, 1, 2, 3)], ASPH)
    # --- buildings by the box, and the ground grid of whatever stands behind left field
    if e_: A, B = pl.giant(); past = e_['past']
    else: A, B = pl.fence_xy(-45.0), pl.fence_xy(c['around'].get('grid', -20.0)); past = 0                             # no giant wall: the grid just follows the left side of the fence
    ex = (B - A) / np.hypot(*(B - A)); en = np.array([-ex[1], ex[0]]); ang = math.atan2(ex[1], ex[0]); A0 = A - ex * past; EL = float(np.hypot(*(B - A0))); wh = float(pl.W[:, 1].max()) if e_ else 0; D = e_['depth'] if e_ else 0; E = lambda a, n: A0 + ex * a + en * n   # E(a, n): a feet along it from its far end, n feet behind the wall
    def front(s, em=1.0): return mat('f_' + s, (1, 1, 1), .75 if paint.STY[s][7] != 'glass' else .22, img=f'{T}/{s}_d.png', emimg=f'{T}/{s}_n.png', em=N(0, 3.2 * em) or .0001, haze=True, spec=.35)
    RF_ = mat('rooftop', (.17, .165, .16), .95, var=.4, cell=20, haze=True); CORN = mat('cornice', (.42, .39, .33), .85, var=.2, haze=True); BV = {}
    def bld(x, y, z, a, b, h, r, s, cw=10.0, ch=11.5, off=None):
        """a building; its fronts take a different piece of the picture each time"""
        o = off or (int(g.integers(48)) / 48, int(g.integers(48)) / 48); co, si = math.cos(r), math.sin(r); P = [(x + dx * a / 2 * co - dy * b / 2 * si, y + dx * a / 2 * si + dy * b / 2 * co) for dx, dy in ((-1, -1), (1, -1), (1, 1), (-1, 1))]; L = BV.setdefault(s, ([], [])); T_ = BV.setdefault('_roof', ([], []))
        for i in range(4): p, q_ = P[i], P[(i + 1) % 4]; U = max(1, round((a, b)[i % 2] / cw)) / 48; W = max(1, round(h / ch)) / 48; L[0].append([(*p, z), (*q_, z), (*q_, z + h), (*p, z + h)]); L[1].append([(o[0], o[1]), (o[0] + U, o[1]), (o[0] + U, o[1] + W), (o[0], o[1] + W)])
        T_[0].append([(*p, z + h) for p in P]); T_[1].append([(0, 0), (1, 0), (1, 1), (0, 1)])
    if e_:                                                                                                                                      # --- the giant wall and the elevator
        GI = mat('giant', (1, 1, 1), .93, img=T + '/giant.png', spec=.15, bump=.25, bcell=1.2); PC = mat('silo', (1, 1, 1), .93, img=T + '/conc.png', spec=.15); top = e_['top']
        quad = lambda n, p, q_, z0, z1, m, uv: mesh(n, [(*p, z0), (*q_, z0), (*q_, z1), (*p, z1)], [(0, 1, 2, 3)], m, uv=uv)
        quad('giantwall', E(0, .35), E(EL, .35), 0, wh, GI, [(0, 0), (1, 0), (1, wh / top), (0, wh / top)]); D = e_['depth']
        for n, p, q_, L in (('ga', E(EL, .35), E(EL, D), D), ('gb', E(EL, D), E(0, D), EL), ('gc', E(0, D), E(0, .35), D)): quad(n, p, q_, 0, wh, PC, [(0, 0), (L / 96, 0), (L / 96, wh / 48), (0, wh / 48)])
        mesh('ledge', [(*E(0, 0), wh), (*E(EL, 0), wh), (*E(EL, D), wh), (*E(0, D), wh)], [(0, 1, 2, 3)], OLD); H.box(YEL, *E(EL / 2, .25), wh - .45, EL, .5, .45, ang)
        k = int(EL / 8); 
        for i in range(k): w = EL / k; H.box(mat('padblue', tuple(np.array(pr) * .5), .7, var=.2, cell=5) if (i % 7) else mat('prim2', tuple(np.array(pr) * .72 + .004), .7, var=.2), *E((i + .5) * w, .16), 0.0, w - .08, .32, 8.0, ang)
        H.box(YEL, *E(EL / 2, .16), 8.0, EL, .34, .16, ang)
        ns = int(round(EL / e_['silo'])); R = EL / ns / 2; rows = int((D - 4) // (2 * R))
        for r in range(rows):
            for i in range(ns):
                th = np.linspace(-math.pi, math.pi, 41); a = (2 * i + 1) * R + R * .995 * np.sin(th); n = 4 + R * (2 * r + 1) - R * .995 * np.cos(th); P = np.array([E(x, y) for x, y in zip(a, n)]); V = [(*p, z) for p in P for z in (wh, top)]; F = np.array([(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(40)])
                u = a / EL if r == 0 else (th / (2 * math.pi) * 80 + i * 31 + r * 17) / 96; vz = (wh / top, 1.0) if r == 0 else (0, (top - wh) / 48); fr = (np.abs(th) < math.pi / 2 + .2); uv = [((u[j], vz[0]), (u[j + 1], vz[0]), (u[j + 1], vz[1]), (u[j], vz[1])) for j in range(40)]; mesh(f'silo{r}{i}', V, F, GI if r == 0 else PC, uv=uv, smooth_=True)
        H.box(OLD, *E(EL / 2, D / 2), wh, EL - R * 2, D - R * 2 - 6, top - wh - 1, ang); H.box(OLD, *E(EL / 2, D / 2 + 1.5), top, EL + 2, D - 3, 3, ang)
        hz, tz = e_['house'], e_['tower']; bld(*E(EL * .56, D * .40), top + 3, EL * .88, 42, hz - top - 3, ang, 'mill', 6.5, 10.5); H.box(OLD, *E(EL * .56, D * .40), hz, EL * .88 + 2, 44, 1.6, ang)
        bld(*E(26, D * .5), top + 3, 46, 58, tz - top - 3, ang, 'mill', 9, 13); H.box(OLD, *E(26, D * .5), tz, 48, 60, 2.2, ang); H.box(OLD, *E(26, D * .62), tz + 2, 18, 16, 14, ang); H.box(RUST, *E(EL * .80, D * .42), hz + 1.6, 14, 10, 9, ang); H.box(GALV, *E(EL * .62, D * .42), hz + 1.6, 9, 9, 6, ang)
        for i in range(14): a = EL * .14 + i * EL * .062; H.box(RUST, *E(a, D * .40 - 21.3), top + 9 + 0 * i, 1.0, .5, 14, ang)
        H.beam(STEEL, (*E(26, D * .5), tz), (*E(26, D * .5), tz + 46), .7); st = E(EL * .985, 2.4)                                               # flagpole
        for i in range(int((top - wh) / 1.2)): H.box(RUST, *E(EL - 3, 3.2), wh + i * 1.2, 1.5, .12, .10, ang)                                       # ladder with its two rails
        for s in (-.75, .75): H.beam(RUST, (*E(EL - 3 + s, 3.2), wh), (*E(EL - 3 + s, 3.2), top + 6), .12)
        for a in np.arange(3, EL, 7.0): H.beam(GALV, (*E(a, 1.2), wh), (*E(a, 1.2), wh + 3.6), .14)
        for z in (1.8, 3.5): H.beam(GALV, (*E(0, 1.2), wh + z), (*E(EL, 1.2), wh + z), .10)
        for i, a in enumerate((EL * .30, EL * .47, EL * .83)): H.beam(RUST, (*E(a, 3.6 + (0 if i else 1)), wh), (*E(a, 3.6 + (0 if i else 1)), top), .7); H.box(GALV, *E(a + 5, 2.2), wh, 3.2, 2.2, 3.5, ang)     # downpipes, vents
        n0 = 4 + R * 3; b0, b1 = E(EL + .9, n0 - 8.5), E(EL + .9, n0 + 8.5); mesh('banner', [(*b0, wh + 14), (*b1, wh + 14), (*b1, top - 8), (*b0, top - 8)], [(0, 1, 2, 3)], mat('bannerm', (1, 1, 1), .85, img=T + '/banner.png', bump=.4, bcell=6), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); H.beam(STEEL, (*b0, top - 7.8), (*b1, top - 7.8), .5); H.beam(STEEL, (*b0, wh + 13.8), (*b1, wh + 13.8), .5)
        n0, z, k = D - 19, 0.0, 0                                                                                                                   # the iron stair up the end wall
        while z < top - 12: w0, w1 = (n0, n0 + 15) if k % 2 == 0 else (n0 + 15, n0); [H.beam(RUST, (*E(EL + o_, w0), z), (*E(EL + o_, w1), z + 11), .22, .9) for o_ in (1.0, 3.6)]; [H.beam(RUST, (*E(EL + o_, w0), z + 3.2), (*E(EL + o_, w1), z + 14.2), .12) for o_ in (1.0, 3.6)]; H.box(RUST, *E(EL + 2.3, w1 + (2 if k % 2 == 0 else -2)), z + 10.8, 3.4, 4.4, .25, ang); [H.box(RUST, *E(EL + 2.3, w0 + (w1 - w0) * q_ / 12), z + 11 * q_ / 12, 2.6, .8, .1, ang) for q_ in range(12)]; z += 11; k += 1
        for o_, w_ in ((3.9, n0 - 4), (3.9, n0 + 19), (.6, n0 - 4), (.6, n0 + 19)): H.beam(RUST, (*E(EL + o_, w_), 0), (*E(EL + o_, w_), top - 2), .4)
        p0, p1 = E(26, D * .8), E(-30, D + 95); H.beam(RUST, (*p0, tz - 22), (*p1, 60), 9, 10); H.beam(STEEL, (*p1, 0), (*p1, 62), 3); H.beam(STEEL, (*E(-34, D + 70), 0), (*p1, 60), 1.5)                       # the leg that fed the ships
    # --- the low fence
    s, P, L = fline(pl); h = np.interp(s, pl.W[:, 0], pl.W[:, 1]); ph_ = padh(pl); (h.__setitem__(slice(None), np.where(s < -23.4, 9, h)) if e_ else None); tot = L[-1]; V = []; F = []; uv = []; PAD = mat('padwall', (1, 1, 1), .65, img=T + '/pad.png', spec=.25)
    for i in range(len(s)): V += [(*P[i], 0), (*P[i], h[i])]
    for i in range(len(s) - 1): F.append((2 * i, 2 * i + 2, 2 * i + 3, 2 * i + 1)); uv.append([(L[i] / tot, 0), (L[i + 1] / tot, 0), (L[i + 1] / tot, h[i + 1] / ph_), (L[i] / tot, h[i] / ph_)])
    mesh('fence', V, F, PAD, uv=uv); Np = []
    for i in range(len(s) - 1): a, b = P[i], P[i + 1]; o = np.array([-(b - a)[1], (b - a)[0]]); o /= np.hypot(*o); H.beam(YEL, (*(a + o * .18), h[i] - .13), (*(b + o * .18), h[i + 1] - .13), .36, .26); H.beam(CONC, (*(a + o * .55), h[i] / 2 - .3), (*(b + o * .55), h[i + 1] / 2 - .3), .6, (h[i] + h[i + 1]) / 2 - .5)
    PO = mat('pole', (.95, .62, .04), .45, em=N(0, .25) or .0001, emc=(1, .65, .05))
    for sx, ph in ((-45, wh + 38 if e_ else 58), (45, 58)):                                                                                                    # foul poles with their screens
        x, y = pol(sx, float(pl.fence(sx))); r = math.radians(sx); H.beam(PO, (x, y, 0), (x, y, ph), .55); u = np.array([-math.copysign(R2, sx), R2]) * 0 + np.array([-math.sin(r) * 0, 0]); f = np.array([math.copysign(1, -sx) * R2, R2]) * 2.2; z0 = 10 if sx > 0 or not e_ else wh + 1
        H.beam(PO, (x + f[0], y + f[1], z0), (x + f[0], y + f[1], ph - 1), .16); [H.beam(PO, (x, y, z), (x + f[0], y + f[1], z), .10) for z in np.arange(z0, ph, 1.6)]
    # --- seats
    SHOW = []; SEATS = []; RAIL = GALV; NOSE = mat('nose', (.62, .60, .55), .8, var=.1); SLAB = {}
    def deck(cf, line, t0, t1):
        Dk = CONC if not cf.get('steel') else OLD; n, tr, z0, d0 = cf['rows'], cf['tread'], cf['z0'], cf['d0']; rise = np.linspace(*cf['rise'], n); zt = z0 + np.r_[0, np.cumsum(rise[:-1])]; Lf = (t1 - t0) * line.L; ns = max(1, int(round(Lf / cf['aisle']))); cuts = np.linspace(t0, t1, ns + 1); hw = 1.75 / line.L; vw = 3.6 / line.L; vm = cf['vom']; pv = {}
        cuts[1:-1] += g.uniform(-.09, .09, ns - 1) * (t1 - t0) / ns; ts = [t0, t1] + list(np.linspace(t0, t1, max(3, int(Lf / 5)))); mids = []
        for i in range(ns):
            mid = (cuts[i] + cuts[i + 1]) / 2
            if vm and i % 2 == (cf.get('name') == 'lower'): mids.append(mid); ts += [mid - vw, mid + vw]
        ts = np.unique(np.round(ts, 6)); prof = []; 
        if cf['z0'] < 12 and line is FR: prof += [(0, 0), (0, z0 + .4), (.35, z0 + .4), (.35, z0)]
        else: prof += [(-1.0, z0 - 3.2), (-1.0, z0 + 2.6), (-.45, z0 + 2.6), (-.45, z0)]
        base = len(prof) - 1
        for i in range(n): prof += [(d0 * 0 + i * tr + (0 if i else -.4), zt[i])] if i else []; prof += [((i + 1) * tr, zt[i])]
        prof = np.array(prof, float); prof[:, 0] += d0
        def hide(i, j):
            if not vm: return False
            d = (prof[j, 0] + prof[j + 1, 0]) / 2 - d0; tm = (ts[i] + ts[i + 1]) / 2; return vm[0] * tr <= d < vm[1] * tr and any(abs(tm - m) < vw for m in mids)
        sweep('deck_' + cf['name'], line, ts, prof, [Dk, PRIM if line is FR and z0 < 12 else Dk], mi=[1 if j < base else 0 for j in range(len(prof) - 1)], hide=hide)
        zb = zt[-1]; dE = d0 + n * tr
        if z0 > 12: sweep('soffit_' + cf['name'], line, ts, [(d0 - 1, z0 - 3.2), (d0 + 3, z0 - 4), (dE + 2, zb - 5), (dE + 2, zb + 4.5), (dE, zb + 4.5), (dE, zb)], Dk)
        else: sweep('back_' + cf['name'], line, ts, [(dE, zb), (dE, zb + (3.4 if line is not FR else 0)), (dE + .6, zb + (3.4 if line is not FR else 0)), (dE + .6, -1)], Dk)
        for t in (t0, t1):                                                                                                                       # closed ends
            pts = [line.at(t, float(x)) for x, _ in prof[base:]]; zz = [z for _, z in prof[base:]]; low = [(z0 - 4 + (zb - 5 - z0 + 4) * i / (len(pts) - 1)) if z0 > 12 else -1 for i in range(len(pts))]; V = [(*p, z + .9) for p, z in zip(pts, zz)] + [(*p, z) for p, z in zip(pts, low)]; m = len(pts); mesh('end', V, [(i, i + 1, m + i + 1, m + i) for i in range(m - 1)], Dk)
            for i in range(0, n - 1, 1): p, q_ = line.at(t, d0 + i * tr + .3), line.at(t, d0 + (i + 1) * tr + .3); H.beam(RAIL, (*p, zt[i] + 3.4), (*q_, zt[i + 1] + 3.4), .13); (H.beam(RAIL, (*p, zt[i]), (*p, zt[i] + 3.4), .11) if i % 2 == 0 else None)
        for m in mids:                                                                                                                           # tunnels
            r0, r1 = vm; za, zc = zt[r0] - .02, zt[r1 - 1]; a0, a1 = d0 + r0 * tr, d0 + r1 * tr
            for sg in (-1, 1): p, q_ = line.at(m + sg * vw, a0), line.at(m + sg * vw, a1 + 1); H.beam(Dk, (*p, (za + zc + 3) / 2 - .5), (*q_, (za + zc + 3) / 2 - .5), .5, zc + 3 - za + 1)
            p, q_ = line.at(m - vw, a1 + .3), line.at(m + vw, a1 + .3); H.beam(Dk, (*p, zc + 1.6), (*q_, zc + 1.6), .5, 3.4); p2, q2 = line.at(m - vw, a1 + 16), line.at(m + vw, a1 + 16); mesh('tun', [(*line.at(m - vw, a0 - .1), za), (*line.at(m + vw, a0 - .1), za), (*q2, za), (*p2, za), (*q2, za + 9), (*p2, za + 9)], [(0, 1, 2, 3), (3, 2, 4, 5)], [Dk, mat('tunwall', (.45, .36, .26), .9, em=N(.12, .8), emc=(1, .74, .45))], mi=[0, 1])
        for i in range(1, ns):                                                                                                                   # aisles: half steps, a rail up the middle
            t = cuts[i]
            for r in range(n):
                p, nn = line.pn(t); o = p + nn * (d0 + r * tr + .55); a = math.atan2(-nn[0], nn[1]); H.box(Dk, *o, zt[r], 3.2, 1.1, (rise[r] / 2) if r else .3, a); H.box(NOSE, *(p + nn * (d0 + (r + 1) * tr - .1)), zt[r] - .0, 3.2, .22, .03, a) if r < n - 1 else None
            if z0 > 12 or cf['name'] != 'lower':
                for r in range(1, n - 3, 4): p, q_ = line.at(t, d0 + r * tr), line.at(t, d0 + (r + 2.4) * tr); z1 = zt[min(n - 1, r + 2)]; H.beam(RAIL, (*p, zt[r] + 2.9), (*q_, z1 + 3.2), .12); H.beam(RAIL, (*p, zt[r]), (*p, zt[r] + 2.9), .12); H.beam(RAIL, (*q_, z1), (*q_, z1 + 3.2), .12)
        for i in range(ns):
            a, b = cuts[i] + hw * (i > 0), cuts[i + 1] - hw * (i < ns - 1); tt = np.linspace(a, b, 60)
            for r in range(n):
                P = line.at(tt, np.full(60, d0 + r * tr + 1.75)); w = np.r_[0, np.cumsum(np.hypot(*np.diff(P, axis=0).T))]; m = int(w[-1] / 1.75); s_ = (np.arange(m) + .5) * w[-1] / max(m, 1); t = np.interp(s_, w, tt); pp, nn = line.pn(t)
                if vm and vm[0] - 1 <= r < vm[1] + 1: k_ = np.array([all(abs(x - y) > vw + .9 / line.L for y in mids) for x in t], bool) if len(t) else np.zeros(0, bool); pp, nn, t = pp[k_], nn[k_], t[k_]
                if len(t): SEATS.append(np.c_[pp + nn * (d0 + r * tr + 1.75), np.full(len(t), zt[r]), np.arctan2(-nn[:, 0], nn[:, 1]) + math.pi, np.full(len(t), cf['fill']), np.tile(lin(cf['seat']), (len(t), 1)), np.full(len(t), r / n), t])
        return dict(z=zb, d=dE, cuts=cuts, zt=zt, tr=tr, d0=d0, n=n)
    info = {}
    for cf in c['decks']: info[cf['name']] = deck(cf, FR, cf['from'], cf['to'])
    OF = []
    for cf in c['outfield']:
        a, b = cf['spray']; s_ = np.linspace(a, b, 80); ln = Line(pl.fence_xy(s_), 1.0, flip=False, blur=25); ln.N = ln.N if np.dot(ln.N[len(ln.N) // 2], ln.P[len(ln.P) // 2]) > 0 else -ln.N; info[cf['name']] = deck(cf, ln, 0, 1); OF.append((cf, ln))
    # beams and posts under the decks that hang
    def bents(cf, ln, step, m, foot=0):
        I = info[cf['name']]; t0, t1 = (cf.get('from', 0), cf.get('to', 1)); n = int((t1 - t0) * ln.L / step); d0, d1 = I['d0'], I['d']; z0, z1 = cf['z0'] - 4, I['z'] - 5
        for t in np.linspace(t0 + .004, t1 - .004, n + 1):
            P = lambda d: ln.at(t, float(d)); w = 1.1 if cf.get('steel') else 2.4; H.beam(m, (*P(d0), z0 - 1), (*P(d1), z1 - 1.5), w, 3 if not cf.get('steel') else 2); fr = d0 + (d1 - d0) * .42; zf = z0 + (z1 - z0) * .42; H.beam(m, (*P(fr), 0), (*P(fr), zf), w); H.beam(m, (*P(d1), 0), (*P(d1), z1), w)
            if cf.get('steel'): H.beam(m, (*P(fr), zf - 12), (*P(d0 + 5), z0 - 1), .8); H.beam(m, (*P(fr), zf - 12), (*P(d1 - 8), z1 - 5), .8)
    for cf in c['decks']:
        if cf['z0'] > 12: bents(cf, FR, 24, STEEL if cf.get('steel') else CONC)
    for cf, ln in OF:
        if cf['z0'] > 12: bents(cf, ln, 24, STEEL)
    # suites, press box, concourse
    su = c['suites']; tt = np.linspace(su['from'], su['to'], 90); z0, z1 = su['z']; d = su['d']; sweep('suitefloor', FR, tt, [(d + 14, z0), (d, z0), (d, z0 - 1.6), (d + 14, z0 - 1.6)], CREAM); sweep('suiteback', FR, tt, [(d + 13, z0), (d + 13, z1 + 4)], mat('suitewall', (.55, .40, .26), .8, em=N(.10, 1.1), emc=(1, .70, .42), var=.35, cell=9)); sweep('suiteglass', FR, tt, [(d + .4, z0 + .2), (d + .4, z1)], GLASS); sweep('suitelid', FR, tt, [(d - .6, z1), (d - .6, z1 + 2.6), (d + 14, z1 + 2.6)], CREAM)
    for t in np.linspace(su['from'], su['to'], 75): p = FR.at(t, d + .3); H.beam(STEEL, (*p, z0), (*p, z1), .28)
    for t in np.linspace(su['from'], su['to'], 26): p, q_ = FR.at(t, d + .8), FR.at(t, d + 13); H.beam(CREAM, (*p, (z0 + z1) / 2), (*q_, (z0 + z1) / 2), .5, z1 - z0)
    pathbox(H, WARM, FR, su['from'], su['to'], d + 7, z1 - .4, 1.0, .15, 9)
    ps = c['press']; tt = np.linspace(ps['from'], ps['to'], 40); z0, z1 = ps['z']; z0, z1 = 72.5, 81; d = ps['d']; sweep('press', FR, tt, [(d + 12, z0 - 3), (d, z0 - 3), (d, z0 + 2.4)], STEEL); sweep('pressback', FR, tt, [(d + 11, z0), (d + 11, z1)], mat('pressw', (.4, .4, .42), .8, em=N(.08, .7), emc=(.8, .88, 1), var=.3, cell=6)); sweep('pressglass', FR, tt, [(d, z0 + 2.4), (d - 1.4, z1)], GLASS)
    for t in np.linspace(ps['from'], ps['to'], 22): p, q_ = FR.at(t, d), FR.at(t, d - 1.4); H.beam(STEEL, (*p, z0 + 2.4), (*q_, z1), .22)
    dl = info['lower']['d']; zl = info['lower']['z']
    for a, b in ((0, su['from']), (su['to'], 1)): tt = np.linspace(a, b, 40); sweep('conc_floor', FR, tt, [(dl, zl), (dl + 22, zl)], CONC); sweep('conc_back', FR, tt, [(dl + 22, -1), (dl + 22, zl + 11), (dl + 23, zl + 11), (dl + 23, -1)], BRICK); pathbox(H, WARM, FR, a, b, dl + 18, zl + 9.5, .6, .2, 14)
    for t in np.arange(.01, su['from'], .018): p, q_ = FR.at(t, dl + 21.4), FR.at(t + .012, dl + 21.4); H.beam(mat('stand%d' % (int(t * 1000) % 3), [(.35, .06, .05), (.05, .12, .3), (.55, .36, .08)][int(t * 1000) % 3], .7), (*p, zl + 7.6), (*q_, zl + 7.6), .5, 1.8); H.beam(mat('hatch', (.9, .65, .4), .6, em=N(.25, 2.4), emc=(1, .72, .42)), (*p, zl + 4.6), (*q_, zl + 4.6), .3, 3)
    fa = [cf for cf in c['decks'] if cf['z0'] > 12]
    for cf in fa: I = info[cf['name']]; sweep('facade_' + cf['name'], FR, np.linspace(cf['from'], cf['to'], 60), [(I['d'] + 2.2, I['z'] + 4), (I['d'] + 2.2, -1)], BRICK if cf.get('steel') else CONC)
    RB = mat('ribbon', (.01, .012, .03), .5, img=T + '/ribbon.png', em=N(.9, 2.4)); 
    for cf in fa: tt = np.linspace(cf['from'] + .004, cf['to'] - .004, 80); o = sweep('rib', FR, tt, [(cf['d0'] - 1.06, cf['z0'] - 2.6), (cf['d0'] - 1.06, cf['z0'])], RB); uv = o.data.uv_layers[0].data; a = np.empty(len(uv) * 2, 'f4'); uv.foreach_get('uv', a); a = a.reshape(-1, 2) / (-160, 2.6); uv.foreach_set('uv', a.ravel())
    # the old roof
    for cf in c['decks']:
        ro = cf.get('roof')
        if not ro: continue
        a, b = cf['from'] - .004, cf['to'] + .004; tt = np.linspace(a, b, 130); f, k_, z, dr = cf['d0'] + ro['front'], cf['d0'] + ro['back'] + 4, ro['z'], ro['drop']; sweep('rooftop', FR, tt, [(f, z), (f, z + .8), (k_, z - dr + .8), (k_, z - dr), (f, z)], ROOF)
        ts = np.linspace(a, b, int((b - a) * FR.L / 4)); FA = PRIM
        for i in range(len(ts)): H.beam(mat('seam', (.21, .235, .245), .5, metal=.4), (*FR.at(ts[i], f), z + .95), (*FR.at(ts[i], k_), z - dr + .95), .14, .3)
        tp = np.linspace(a + .005, b - .005, int((b - a) * FR.L / ro['posts'])); I = info[cf['name']]
        for i, t in enumerate(tp):
            pd = cf['d0'] + 7.6 * cf['tread']; p = FR.at(t, pd); H.beam(STEEL, (*p, I['zt'][7]), (*p, z - 3), .75); zz = lambda d: z - dr * (d - f) / (k_ - f); H.beam(STEEL, (*FR.at(t, f), z - .8), (*FR.at(t, k_), z - dr - .8), .6, .8); H.beam(STEEL, (*FR.at(t, f + 1), z - 4), (*FR.at(t, k_), z - dr - 6), .5); ds = np.linspace(f + 1, k_, 8)
            for j in range(7): lo = lambda d: z - 4 - (dr + 2) * (d - f - 1) / (k_ - f - 1); H.beam(STEEL, (*FR.at(t, ds[j]), lo(ds[j]) if j % 2 else zz(ds[j]) - .8), (*FR.at(t, ds[j + 1]), zz(ds[j + 1]) - .8 if j % 2 else lo(ds[j + 1])), .28)
            if i % 2 == 0: H.beam(GALV, (*FR.at(t, f + .5), z), (*FR.at(t, f + .5), z + 11), .22); SHOW.append((*FR.at(t, f + .5), z + 11, i))
        pathbox(H, FA, FR, a, b, f - .1, z - 1.6, .35, 2.9, 5); pathbox(H, STEEL, FR, a, b, f + .8, z - 4.3, .5, .5, 5)
        for i in range(len(ts) - 1): p, q_ = FR.at(ts[i], f + .8), FR.at(ts[i + 1], f + .8); H.beam(STEEL, (*p, z - 4 if i % 2 else z - 1.4), (*q_, z - 1.4 if i % 2 else z - 4), .2)
    # flags on the roof edge
    fc = [pr, cr, lin(c['visitors']['colors'][0]), (.35, .05, .05), pr, (.6, .4, .06)]
    for i, (x, y, z, k_) in enumerate(SHOW):
        n = 9; w = np.linspace(0, 5.2, n); a = .5 + .25 * math.sin(i * 2.1); V = [(x + t_ * math.cos(a) + .28 * math.sin(t_ * 1.7 + i) * math.sin(a), y + t_ * math.sin(a) - .28 * math.sin(t_ * 1.7 + i) * math.cos(a), z - (0 if e else 3) - t_ * .13) for t_ in w for e in (0, 1)]; fl_ = mesh('flag', V, [(2 * j, 2 * j + 2, 2 * j + 3, 2 * j + 1) for j in range(n - 1)], mat('flag%d' % (i % 6), fc[i % 6], .8), smooth_=True); fl_.visible_shadow = night   # by day a flag's shadow looks like a stain on the grass
    # --- dugouts
    PL = []                                                                                                                                     # people in uniform: x, y, z, turn, shape, home?
    for side, (a, b) in c['dugouts'].items():
        t0, t1 = dug_t(pl, side, a), dug_t(pl, side, b); lo, hi = min(t0, t1), max(t0, t1); tt = np.linspace(lo, hi, 12); home = side == 'left'; sweep('dugfloor', FR, tt, [(-9.0, 0), (-9.0, -2.6), (1.4, -2.6)], CONC); sweep('dugback', FR, tt, [(1.3, -2.6), (1.3, 4)], mat('dugb', (.09, .13, .26) if home else (.10, .12, .12), .8, var=.15)); sweep('dugroof', FR, tt, [(-9, 4.4), (-9, 5.1), (1.4, 5.1)], CONC); sweep('dugceil', FR, tt, [(-8.8, 4.4), (1.4, 4.4)], CONC)
        DT = mat('dugtop' + side, (1, 1, 1), .7, img=T + ('/dugl.png' if home else '/dugr.png')); o = sweep('dugpaint', FR, tt, [(-8.7, 5.16), (1.0, 5.16)], DT); uv = o.data.uv_layers[0].data; f = np.empty(len(uv) * 2, 'f4'); uv.foreach_get('uv', f); f = f.reshape(-1, 2); f = (f - f.min(0)) / np.ptp(f, axis=0); f[:, 0] = 1 - f[:, 0]; uv.foreach_set('uv', f.ravel())
        for t in (lo, hi): p, q_ = FR.at(t, -9.0), FR.at(t, 1.4); H.beam(CONC, (*p, .9), (*q_, .9), .6, 7.2)
        pathbox(H, WOOD, FR, lo, hi, -.4, -1.3, 1.6, .25); pathbox(H, WOOD, FR, lo, hi, .7, -.4, .2, 1.4); pathbox(H, COOL, FR, lo + .003, hi - .003, -3, 4.2, .4, .12, 9)
        for t in np.linspace(lo, hi, 9): H.beam(STEEL, (*FR.at(t, -8.7), -2.6), (*FR.at(t, -8.7), 4.4 if int(t * 1e4) % 2 else 3.2), .22)
        for z in (.6, 1.9, 3.2): p = FR.at(tt, np.full(12, -8.75)); H.strip(GALV, [(*x, z) for x in p], .11)
        for t in np.linspace(lo + .004, hi - .004, 21):
            if g.random() < .82: rail = g.random() < .45; p, n_ = FR.pn(t + g.uniform(-.002, .002)); q_ = p + n_ * (-7.9 if rail else -.6); PL.append((*q_, -2.6 if rail else -2.65, math.atan2(n_[0], -n_[1]) + g.normal(0, .25), 'lean' if rail else 'sit', home))
    tp = [FR.at(t, -3.2) for t in (dug_t(pl, 'right', 175), dug_t(pl, 'right', 222))]; cy_ = parts.Clay(); cy_.lathe((*tp[0], 2.1), (*tp[1], 2.1), [(0, 2.0), (1, 2.0)], 0, 18); cy_.lathe((*tp[0], 2.1), (*(tp[0] * 1.02 - tp[1] * .02), 2.1), [(0, 1.0), (1, 1.0)], 1, 12); o = cy_.done('tarp', [mat('tarp', (.50, .52, .53), .55, var=.2, cell=3, bump=.6, bcell=1.5), WOOD]); sc.collection.objects.link(o)       # the rolled-up rain cover
    for side in ('left', 'right'):                                                                                                              # camera wells: a rail, people with long lenses
        for s0 in (124, 131): p, n_ = FR.pn(dug_t(pl, side, s0)); q_ = p - n_ * 3; PL.append((*q_, 0, math.atan2(n_[0], -n_[1]) + .5, 'stand', 2)); H.beam(DARK, (*(q_ - n_ * .4), 4.4), (*(q_ - n_ * 2.2), 4.5), .4); H.beam(DARK, (*(q_ - n_ * .9), 0), (*(q_ - n_ * .9), 4.3), .15)
        p0, p1 = [FR.at(dug_t(pl, side, s0), -7) for s0 in (118, 137)]; H.strip(PRIM, [(*p0, 1.7), (*p1, 1.7)], .3, 3.4)
    # --- the net behind home: posts, cables and a faint veil
    a, b = dug_t(pl, 'left', 120), dug_t(pl, 'right', 122); NT = mat('net', (.03, .03, .035), .9, alpha=.075); tt = np.linspace(a, b, 70); sweep('net', FR, tt, [(-.3, 3.5), (-.3, 30)], NT)
    for t in np.r_[np.linspace(a, .385, 3), np.linspace(.565, b, 3)]: H.beam(STEEL, (*FR.at(t, -.2), 0), (*FR.at(t, .8), 31), .3)
    for z in (30.2,): H.strip(STEEL, [(*FR.at(t, -.3), z) for t in tt], .06)
    # --- batter's eye, bullpens, scoreboard, clock
    ey = c['eye']; a, b = ey['spray']; s_ = np.linspace(a, b, 6); P0, P1 = pl.fence_xy(s_), pl.fence_xy(s_) + np.array([0, ey['back']]); H.strip(GRN, [(*p, ey['h'] / 2) for p in P1], 1.2, ey['h'])
    mesh('eyelawn', [(*p, 0 + 3) for p in P0 + (0, 1.2)] + [(*p, 9) for p in P1], [(i, i + 1, 6 + i + 1, 6 + i) for i in range(5)], mat('ivy', (.018, .05, .018), .9, var=.5, cell=1.5, bump=1.0, bcell=.8)); [H.beam(GRN, (*p0, 4), (*p1, 6), .8, 9) for p0, p1 in ((P0[0], P1[0]), (P0[-1], P1[-1]))]
    for p in P1[::1]: H.beam(STEEL, (*(p + (0, 12)), 0), (*(p + (0, 1)), ey['h'] - 4), .8)
    if c.get('bullpens'):
        bp = c['bullpens']; s_ = np.array(bp['spray'], float); Q0, Q1 = pl.fence_xy(s_); o = np.array([-(Q1 - Q0)[1], (Q1 - Q0)[0]]); LB = np.hypot(*o); o /= LB; be = (Q1 - Q0) / LB; Bp = lambda a, n: Q0 + be * a + o * n; dp = bp['depth']; ba = math.atan2(be[1], be[0]); H.box(mat('penturf', (.045, .10, .025), .95, var=.35, cell=5, bump=.4), *Bp(LB / 2, dp / 2 + 1), -.5, LB, dp, .5, ba); PD = mat('pendirt', (.30, .155, .085), .95, var=.25, cell=3, bump=.4)
        for i, n in enumerate((8, 15, 24, 31)): H.box(PD, *Bp(LB / 2, n), 0, 74, 4.6, .05, ba); H.box(PD, *Bp(LB / 2 - 32, n), 0, 9, 5, .5, ba); H.box(WHITE, *Bp(LB / 2 + 28.5, n), .02, 1.4, 1.4, .06, ba)
        for n in (19.5, dp + 1): H.beam(GALV, (*Bp(0, n), 8), (*Bp(LB, n), 8), .14); mesh('penfence', [(*Bp(0, n), 0), (*Bp(LB, n), 0), (*Bp(LB, n), 8), (*Bp(0, n), 8)], [(0, 1, 2, 3)], mat('mesh', (.25, .27, .28), .6, alpha=.3)); [H.beam(GALV, (*Bp(a, n), 0), (*Bp(a, n), 8), .16) for a in np.arange(0, LB, 10)]
        for i, n in enumerate((3.5, dp - 2)): H.box(WOOD, *Bp(LB * .3, n), 1.3, 40, 1.4, .2, ba); H.box(PRIM if not i else GRN, *Bp(LB * .3, n + (0 if i else 0)), 7.6, 44, 6, .3, ba); [PL.append((*Bp(LB * .3 + a, n), -.1, ba + (0 if not i else math.pi), 'sit', not i)) for a in np.arange(-16, 17, 4.5) if g.random() < .8]
        PL += [(*Bp(LB / 2 - 32, 8), .5, ba - math.pi / 2, 'pitch', True), (*Bp(LB / 2 + 31, 8), 0, ba + math.pi / 2, 'catch', True), (*Bp(LB / 2 - 36, 12), 0, ba - 1.2, 'stand', True)]
    bo = c['board']; bc = pl.fence_xy(float(bo['spray'])) * (1 + bo['back'] / float(pl.fence(bo['spray']))); f = -bc / np.hypot(*bc) + np.array([-.05, 0]); f /= np.hypot(*f); r = np.array([-f[1], f[0]]); ra = math.atan2(r[1], r[0]); w, hh, z = bo['w'], bo['h'], bo['z']; p, q_ = bc - r * w / 2, bc + r * w / 2
    mesh('board', [(*(p + f * 2.6), z), (*(q_ + f * 2.6), z), (*(q_ + f * 2.6), z + hh), (*(p + f * 2.6), z + hh)], [(0, 1, 2, 3)], mat('boardm', (0, 0, 0), .4, img=T + ('/board.png' if night else '/boardday.png'), em=N(1.5, 2.2)), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); H.box(STEEL, *bc, z - 1.5, w + 3, 5, hh + 3, ra)
    q8 = lambda k_: bc + r * w * k_; mesh('parksign', [(*(q8(-.42) + f * 2.7), z + hh + 2.4), (*(q8(.42) + f * 2.7), z + hh + 2.4), (*(q8(.42) + f * 2.7), z + hh + 8.9), (*(q8(-.42) + f * 2.7), z + hh + 8.9)], [(0, 1, 2, 3)], mat('parkm', (1, 1, 1), .6, img=T + '/park.png', em=N(.02, 1.6)), uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); [H.beam(STEEL, (*(q8(k_) + f * 2), z + hh), (*(q8(k_) + f * 2), z + hh + 9), .4) for k_ in np.linspace(-.42, .42, 7)]
    for j in range(3): k_ = -.33 + j * .33; m = mat(f'signm{j}', (1, 1, 1), .6, img=f'{T}/sign{5 + j}.png', em=N(.02, .9)); a_, b_ = q8(k_ - .155), q8(k_ + .155); mesh('ad', [(*(a_ + f * 2.5), z - 10.5), (*(b_ + f * 2.5), z - 10.5), (*(b_ + f * 2.5), z - 3), (*(a_ + f * 2.5), z - 3)], [(0, 1, 2, 3)], m, uv=[(0, 0), (1, 0), (1, 1), (0, 1)]); H.beam(STEEL, (*(a_ + f * 2), z - 6.7), (*(b_ + f * 2), z - 6.7), .6, 8.2)
    for k_ in np.linspace(-.44, .44, 5):
        for d in (0, -14): H.beam(STEEL, (*(q8(k_) + f * d), 0), (*(q8(k_) + f * d), z + (hh if d == 0 else 8)), 1.5)
        for zz in np.arange(4, z - 6, 14): H.beam(STEEL, (*q8(k_), zz), (*(q8(k_) - f * 14), zz + 14), .6)
    for zz in np.arange(6, z - 12, 14): H.beam(STEEL, (*q8(-.44), zz), (*q8(.44), zz), .8); [H.beam(STEEL, (*q8(-.44 + i * .22), zz), (*q8(-.22 + i * .22), zz + 14), .4) for i in range(4)]
    if c.get('clock'):
        ck = c['clock']; p = pl.fence_xy(float(ck['spray'])) * (1 + ck['back'] / 400); f2 = -p / np.hypot(*p); H.box(BRICK, *p, 0, 11, 11, 46, 0); H.box(CORN, *p, 46, 13, 13, 1.6, 0); H.box(BRICK, *p, 47, 10, 10, 13, 0); H.box(CORN, *p, 60, 12.5, 12.5, 1.4, 0); mesh('spire', [(p[0] - 6, p[1] - 6, 61), (p[0] + 6, p[1] - 6, 61), (p[0] + 6, p[1] + 6, 61), (p[0] - 6, p[1] + 6, 61), (*p, 76)], [(0, 1, 4), (1, 2, 4), (2, 3, 4), (3, 0, 4)], mat('copper', (.13, .28, .23), .7, var=.3, cell=3))   # the old customs clock
        th = np.linspace(0, 2 * math.pi, 41)[:-1]; mesh('dial', [(p[0] + 4 * math.cos(t), p[1] - 5.08, 53.5 + 4 * math.sin(t)) for t in th], [tuple(range(40))], mat('dial', (.85, .82, .7), .5, em=N(.05, 1.8), emc=(1, .86, .6))); [H.beam(DARK, (p[0], p[1] - 5.2, 53.5), (p[0] + l * math.sin(a), p[1] - 5.2, 53.5 + l * math.cos(a)), .28) for l, a in ((2.3, 4.55), (3.4, 4.3))]
    # --- lights
    LAMP = mat('lamp', (.42, .45, .48) if not night else (.9, .92, .95), .2, em=N(.0001, 60), emc=(1, .96, .88)); CAN = mat('can', (.32, .33, .35), .5, metal=.5); LP = []
    for l in c['lights']:
        if l['on'] == 'elevator': p = E(EL * l['s'], 6)
        elif l['on'] == 'roof': p = FR.at(l['t'], c['decks'][1]['d0'] + 17.0)
        else: p = np.array(l['p'], float)
        z = l['z']; n = np.array([0, 150.]) - p; n /= np.hypot(*n); r = np.array([-n[1], n[0]]); W, K = l['w'], l['h']; px, pz = 4.6, 4.4
        if l['on'] == 'ground':                                                                                                                  # lattice mast
            for sx, sy in ((-1, -1), (1, -1), (1, 1), (-1, 1)): a = p + r * sx * 5 + n * sy * 4 - n * 6; b = p + r * sx * 3 + n * sy * 2 - n * 3; H.beam(STEEL, (*a, 0), (*b, z + K * pz), .7)
            zs = np.linspace(0, z, 13)
            for i in range(12): f0, f1 = 1 - zs[i] / (z * 2.4), 1 - zs[i + 1] / (z * 2.4); [H.beam(STEEL, (*(p + r * s1 * 5 * f0 + n * (s2 * 4 * f0 - 5)), zs[i]), (*(p + r * s3 * 5 * f1 + n * (s4 * 4 * f1 - 5)), zs[i + 1]), .32) for s1, s2, s3, s4 in ((-1, 1, 1, 1), (1, 1, -1, 1), (-1, -1, -1, 1), (1, -1, 1, 1))]
        else: [H.beam(STEEL, (*(p + r * s1 * W * 1.6 - n * 4), z - 8), (*(p + r * s1 * W * 1.6), z + K * pz), .6) for s1 in (-1, -.33, .33, 1)]
        for j in range(K):
            H.beam(STEEL, (*(p - r * W * px / 2), z + 1.8 + j * pz), (*(p + r * W * px / 2), z + 1.8 + j * pz), .35); 
            for i in range(W): LP.append((*(p + r * (i - (W - 1) / 2) * px + n * 1.3), z + 2 + j * pz, math.atan2(n[1], n[0]), l['on'] == 'roof'))
        for i in np.linspace(-.5, .5, 5): H.beam(STEEL, (*(p + r * W * px * i), z), (*(p + r * W * px * i), z + K * pz), .3)
        H.beam(GALV, (*(p - r * W * px / 2 - n * 2), z - .4), (*(p + r * W * px / 2 - n * 2), z - .4), 2.6, .2)
        if night:
            for k_, tg in ((-.25, (-70, 170, 0)), (.25, (60, 60, 0))): spot((*(p + r * W * px * k_ + n * 5), z + K * pz / 2 + 1), tg, 8.5e5 * W * K / 40, 92, 4, (1, .955, .87))
    cl = parts.Clay(); cl.lathe((-.7, 0, 0), (.55, 0, -.42), [(0, .5), (.15, 1.0), (1, 1.75)], 0, 14); q_ = np.array((.56, 0, -.425)); cl.lathe(q_, q_ + (.06, 0, -.02), [(0, 1.62), (1, 1.62)], 1, 14); lo = cl.done('lampcan', [CAN, LAMP]); LP = np.array(LP); u = LP[:, 4] > 0; copies('lamps', [lo], LP[~u, :3], LP[~u, 3]); o = copies('rooflamps', [bpy.data.objects.new('rl', lo.data)], LP[u, :3], LP[u, 3])
    if o and not night: o.visible_shadow = False                                                                                               # by day their round shadows in front of home plate only confuse
    H.flush('steel')
    # --- fans and seats
    S = np.concatenate(SEATS); n = len(S); warm = S[:, 4] - .10 * (S[:, 8] > .8); grp = np.sin(S[:, 9] * 900 + S[:, 8] * 31) * .5 + .5; cam = np.array(c['views'][view]['loc'], float); far = np.linalg.norm(S[:, :3] + (0, 0, 3) - cam, axis=1); ahead = np.array(c['views'][view]['at']) - cam; ahead /= np.linalg.norm(ahead); there = (g.random(n) < warm * (.90 + .13 * grp)) & ((far > 9.5) | ((S[:, :3] - cam) @ ahead < -2)); ad = g.random(n)
    seat = parts.Clay(); seat.box((0, -.42, .95), (1.55, .16, 1.75), 0); seat.box((0, .22, 1.35), (1.5, 1.35, .16), 0); [seat.box((x, .1, .1), (.1, 1.1, 1.8), 1) for x in (-.83,)]; so = seat.done('seat', [mat('seatc', (1, 1, 1), .5, attr='tint'), STEEL]); fade = np.clip(1 + g.normal(0, .08, (n, 1)) + .10 * grp[:, None], .7, 1.4); copies('seats', [so], S[:, :3], S[:, 3], tint=np.clip(S[:, 5:8] * fade + .012, 0, 1))
    MT = [mat('skin', (1, 1, 1), .6, attr='skin'), mat('shirt', (1, 1, 1), .85, attr='shirt'), mat('pants', (1, 1, 1), .85, attr='pants'), mat('hair', (1, 1, 1), .75, attr='hair'), mat('shoes', (.06, .055, .055), .7), mat('prop', (.72, .66, .56), .4)]
    fans = parts.crowdset(MT, c['seed']); Z = S[there]; k = len(Z); sk = np.array([(.62, .40, .29), (.70, .47, .35), (.48, .29, .19), (.30, .165, .10), (.13, .07, .045), (.56, .36, .24), (.66, .45, .36)]); hr = np.array([(.02, .015, .012), (.05, .03, .018), (.12, .065, .03), (.19, .115, .048), (.26, .245, .23), (.015, .015, .02)])
    pal = np.array([pr, pr, np.array(pr) * 1.7 + .01, cr, cr, (.78, .78, .77), (.60, .60, .60), (.028, .03, .035), (.09, .095, .11), (.22, .23, .25), (.38, .045, .04), (.055, .12, .30), (.10, .22, .13), (.55, .38, .10), (.30, .16, .09), (.20, .34, .50), (.45, .18, .20), (.62, .55, .42)]); pw = np.array([15, 9, 6, 5, 3, 5, 5, 9, 7, 6, 4, 6, 4, 3, 4, 5, 3, 4.]); pw /= pw.sum()
    pan = np.array([(.03, .045, .09), (.05, .07, .14), (.02, .02, .024), (.30, .25, .17), (.12, .12, .13), (.08, .10, .06)]); idx = np.where(g.random(k) < .055, g.integers(23, 30, k), np.array([0, 1, 7, 8, 9, 15, 16, 17, 4, 12, 20, 5, 13, 2, 10, 18, 21, 6, 3, 0, 1, 7, 9, 15, 16, 17, 4, 12])[g.integers(0, 28, k)]); cap_ = np.array([parts.CAPS[i] for i in range(30)])[idx]; hair = np.where(cap_[:, None], np.array([pr, pr, pr, cr, (.03, .03, .035), (.3, .04, .04), (.2, .2, .2)])[g.integers(0, 7, k)], hr[g.integers(0, 6, k)]); sz = g.normal(1, .055, k) * np.where(g.random(k) < .07, .74, 1); jit = g.normal(0, .07, (k, 2)); hx = np.arctan2(-(Z[:, 0]), (90 - Z[:, 1])) ; turn = (hx - Z[:, 3] + math.pi) % (2 * math.pi) - math.pi
    shade = np.clip(g.normal(1, .16, (k, 1)), .5, 1.5); P = Z[:, :3].copy(); P[:, :2] += jit; RT = Z[:, 3] + np.clip(turn, -.7, .7) * .55 + g.normal(0, .22, k); CL = dict(skin=np.clip(sk[g.integers(0, 7, k)] * g.normal(1, .12, (k, 1)), .02, .9), shirt=np.clip(pal[g.choice(len(pal), k, p=pw)] * shade, 0, .9), pants=pan[g.integers(0, 6, k)] * shade, hair=hair)
    cl_ = far[there] < 75; copies('fans', fans, P[~cl_], RT[~cl_], sz[~cl_], idx[~cl_], **{q: v[~cl_] for q, v in CL.items()})
    if cl_.any():                                                                                                                               # the ones near the camera get creases, ears and hair
        MF = [mat('skinf', (1, 1, 1), .5, attr='skin', spec=.35), mat('shirtf', (1, 1, 1), .9, attr='shirt', var=.18, cell=.5, bump=.12, bcell=.03), mat('pantsf', (1, 1, 1), .9, attr='pants', var=.15, cell=.5, bump=.12, bcell=.03), mat('hairf', (1, 1, 1), .8, attr='hair', bump=.3, bcell=.03, bsc=(1, 1, .10)), MT[4], MT[5], mat('napehair', (.035, .022, .014), .8, bump=.4, bcell=.03), mat('capf', (1, 1, 1), .85, attr='hair', bump=.05, bcell=.02)]; copies('closefans', parts.crowdset(MF, c['seed'], True), P[cl_], RT[cl_], sz[cl_], idx[cl_], **{q: v[cl_] for q, v in CL.items()})
    if night: ph = Z[g.random(k) < .010]; d_ = np.c_[-np.sin(ph[:, 3]), np.cos(ph[:, 3])]; HP = Heap(); GL = mat('phoneglow', (.8, .9, 1), .4, em=5, emc=(.75, .87, 1)); [HP.box(GL, x + a * 1.0, y + b * 1.0, z + 2.75, .24, .06, .42, r_) for (x, y, z, r_), (a, b) in zip(ph[:, :4], d_)]; HP.flush('ph')
    print('seats', n, 'fans', k, flush=True)
    # vendors and people on the stairs
    # --- players
    players(pl, parts, mat, copies, PL, pr, cr)
    import city; city.around(pl, parts, dict(H=Heap(), bld=bld, BV=BV, front=front, E=E, EL=EL, D=D, ex=ex, en=en, ang=ang, mat=mat, mesh=mesh, copies=copies, N=N, night=night, g=g, T=T, MT=MT, fans=fans, RF=RF_, CORN=CORN, STEEL=STEEL, RUST=RUST, GALV=GALV, WARM=WARM, CONC=CONC, OLD=OLD, WOOD=WOOD, BRICK=BRICK, HZ=HZ, spot=spot))
    sky(pl, bpy, sc, night)
    if night: 
        for t in np.linspace(.27, .65, 7): p = FR.at(t, 30); area((*p, 38.5), (*FR.at(t, 20), 0), 5500, 60, 8)
    return sc
def players(pl, parts, mat, copies, PL, pr, cr):
    v = pl.c['visitors']; hm = dict(shirt=(.80, .79, .74), pants=(.80, .79, .74), hair=pr); aw = dict(shirt=(.33, .345, .35), pants=(.33, .345, .35), hair=lin(v['colors'][0])); um = dict(shirt=(.10, .13, .19), pants=(.12, .12, .13), hair=(.02, .02, .025)); LE = (.20, .095, .04)
    def shapes(k, col):
        g_ = lambda n, c_, r=.8: mat(f'{k}_{n}', c_, r); M = [g_('skin', (.45, .27, .18) if k != 'ump' else (.6, .4, .3), .6), g_('shirt', col['shirt']), g_('pants', col['pants']), g_('cap', col['hair'], .7), g_('shoe', (.02, .02, .025) if k != 'home' else tuple(np.array(pr) * .5), .5), g_('glove', LE, .6), g_('bat', (.42, .24, .10), .4)]; A = np.array; S = {}
        def P(n, hip, nk, hd, el, ha, kn, an, **o):
            (o.pop('glove', None) if k != 'home' or n == 'stand' else None); sh = o.pop('sh', None) or [A(nk) + (-.62, 0, -.2), A(nk) + (.62, 0, -.2)]; S[n] = parts.person(f'{k}_{n}', M, hip, nk, hd, sh, [A(e) for e in el], [A(e) for e in ha], kn, an, [A(a) + (d, .5, 0) for a, d in zip(an, (-.15, .15))], belt=True, sock=k != 'ump', n=14, fine=7 + len(S), **o)
        P('stand', (0, 0, 3.1), (0, .05, 4.95), (0, .13, 5.45), [(-.85, -.1, 3.95), (.85, -.1, 3.95)], [(-.72, .3, 3.25), (.72, .3, 3.25)], [(-.3, .06, 1.65), (.3, .06, 1.65)], [(-.42, -.05, .28), (.42, -.05, .28)], glove=0)
        P('ready', (0, -.55, 2.25), (0, .65, 3.55), (0, 1.0, 3.95), [(-.75, .85, 2.7), (.75, .85, 2.7)], [(-.45, 1.5, 2.1), (.45, 1.5, 2.1)], [(-.75, .35, 1.6), (.75, .35, 1.6)], [(-1.0, -.1, .28), (1.0, -.1, .28)], glove=0)
        P('sit', (0, -.05, 1.85), (0, .35, 3.6), (0, .5, 4.1), [(-.75, .5, 2.8), (.75, .5, 2.8)], [(-.35, 1.2, 2.3), (.35, 1.2, 2.3)], [(-.45, 1.3, 1.85), (.45, 1.3, 1.85)], [(-.45, 1.3, .28), (.45, 1.3, .28)])
        P('lean', (0, -.25, 3.05), (0, .55, 4.75), (0, .82, 5.2), [(-.85, .9, 4.0), (.85, .9, 4.0)], [(-.3, 1.25, 4.05), (.3, 1.25, 4.05)], [(-.3, -.1, 1.65), (.3, .1, 1.65)], [(-.35, -.3, .28), (.35, -.1, .28)])
        P('catch', (0, -.35, 1.35), (0, .15, 3.0), (0, .35, 3.45), [(-.75, .75, 2.4), (.7, .2, 2.0)], [(-.35, 1.6, 2.35), (.6, .4, 1.3)], [(-.95, .75, 1.55), (.95, .75, 1.55)], [(-.75, .05, .28), (.75, .05, .28)], glove=0, mask=True)
        P('pitch', (0, .2, 2.9), (.05, .65, 4.65), (.05, .95, 5.12), [(-.9, 1.4, 4.2), (1.15, .2, 4.95)], [(-.75, 2.2, 4.3), (1.45, -.25, 5.75)], [(-.35, 2.0, 1.95), (.3, -.8, 1.55)], [(-.4, 3.1, .35), (.35, -2.2, .4)], glove=0)
        P('ump', (0, -.6, 2.7), (0, .15, 4.25), (0, .5, 4.6), [(-.8, .45, 3.3), (.8, .45, 3.3)], [(-.5, .95, 2.8), (.5, .95, 2.8)], [(-.55, .05, 1.65), (.55, .05, 1.65)], [(-.8, -.2, .28), (.8, -.2, .28)], mask=k == 'ump')
        a, b = A((.75, -.45, 4.55)), A((.95, -.05, 6.9)); bat = lambda c_: c_.lathe(a, b + (b - a) * .10, [(0, .06), (.05, .045), (.35, .05), (.7, .10), (.95, .11), (1, .08)], 6, 9)
        P('bat', (0, 0, 2.95), (.05, .28, 4.65), (-.12, .36, 5.12), [(-.25, .62, 4.15), (1.25, -.25, 4.35)], [(.68, -.35, 4.5), (.78, -.5, 4.72)], [(-.75, .4, 1.65), (.8, .35, 1.65)], [(-1.1, .05, .28), (1.05, .0, .28)], sh=[A((-.55, .45, 4.45)), A((.62, .05, 4.5))], prop=bat)
        return S
    X = PL + [(0, RULES['rubber'] - .2, RULES['mound_h'], math.pi, 'pitch', 1), (.2, -4.3, 0, 0, 'catch', 1), (.55, -7.6, 0, 0, 'ump', 2), (3.1, .55, 0, math.pi / 2, 'bat', 0)]
    for x, y, h in ((56, 88, 1), (30, 131, 1), (-34, 128, 1), (-61, 82, 1), (-118, 243, 1), (12, 318, 1), (104, 262, 1)): X.append((x, y, 0, math.atan2(x, -y) , 'ready', h))
    X += [(70.5, 95, 0, math.atan2(70, -80), 'ready', 2), (-72, 97, 0, math.atan2(-70, -80), 'ready', 2), (38, 150, 0, math.atan2(30, -130), 'ready', 2), (75, 52, 0, 1.4, 'stand', 0), (-76, 54, 0, -1.4, 'stand', 0), (37, -14, 0, .6, 'bat', 0), (61.5, 66, 0, 2.6, 'ready', 0)]
    SH = {1: shapes('home', hm), 0: shapes('away', aw), 2: shapes('ump', um)}
    for t in SH:
        ns_ = list(SH[t]); R = [(x, y, z, a, ns_.index(p)) for x, y, z, a, p, h in X if int(h) == t]
        if R: R = np.array(R, float); copies(f'team{t}', [SH[t][n] for n in ns_], R[:, :3], R[:, 3], 1.0 + RNG(4 + t).normal(0, .03, len(R)), R[:, 4])
def sky(pl, bpy, sc, night):
    w = bpy.data.worlds.new('w'); sc.world = w; w.use_nodes = True; t = w.node_tree; N = t.nodes; K = t.links.new; bg = N['Background']; tc = N.new('ShaderNodeTexCoord'); sp = N.new('ShaderNodeSeparateXYZ'); K(tc.outputs['Generated'], sp.inputs[0]); s = pl.c['sun']; az, el = math.radians(s['az']), math.radians(s['el'])
    ma = lambda op, a, b=None: (lambda n: ([K(v, n.inputs[i]) if hasattr(v, 'links') else setattr(n.inputs[i], 'default_value', v) for i, v in enumerate((a, b)) if v is not None], n.outputs[0])[1])((lambda n: (setattr(n, 'operation', op), n)[1])(N.new('ShaderNodeMath')))
    def ramp(f, E): r = N.new('ShaderNodeValToRGB'); K(f, r.inputs[0]); e = r.color_ramp.elements; e[0].position, e[0].color = E[0][0], (*E[0][1], 1); e[1].position, e[1].color = E[-1][0], (*E[-1][1], 1); [setattr(e.new(p), 'color', (*c, 1)) for p, c in E[1:-1]]; return r.outputs[0]
    if night: base = ramp(sp.outputs['Z'], [(0, (.62, .21, .11)), (.05, (.42, .125, .13)), (.13, (.17, .065, .155)), (.27, (.024, .024, .085)), (1, (.004, .006, .022))])
    else: base = ramp(sp.outputs['Z'], [(0, (.60, .74, .90)), (.06, (.42, .63, .92)), (.22, (.17, .40, .84)), (.6, (.07, .20, .56)), (1, (.045, .14, .46))])
    z = ma('ADD', ma('MAXIMUM', sp.outputs['Z'], 0.0), .10); cx, cy = ma('DIVIDE', sp.outputs['X'], z), ma('DIVIDE', sp.outputs['Y'], z); cb = N.new('ShaderNodeCombineXYZ'); K(cx, cb.inputs[0]); K(cy, cb.inputs[1])
    def cloud(off, sc_, det=9): m = N.new('ShaderNodeMapping'); m.inputs['Location'].default_value = off; K(cb.outputs[0], m.inputs[0]); n = N.new('ShaderNodeTexNoise'); n.inputs['Scale'].default_value = sc_; n.inputs['Detail'].default_value = det; n.inputs['Roughness'].default_value = .56; n.inputs['Distortion'].default_value = .25; K(m.outputs[0], n.inputs['Vector']); return n.outputs[0]
    a = cloud((3.1, 1.7, 0), .55); b = cloud((3.1 + .10 * math.sin(az), 1.7 - .12 , 0), .55); cov = ramp(a, [(.0, (0, 0, 0)), (.50, (0, 0, 0)), (.57, (.8,) * 3), (.66, (1,) * 3)]); lit = ramp(ma('ADD', ma('SUBTRACT', a, b), .5), [(.42, (.52, .58, .68) if not night else (.040, .026, .055)), (.56, (1.25, 1.23, 1.18) if not night else (.21, .085, .105))])
    f = ma('MULTIPLY', ma('MULTIPLY', cov, ramp(sp.outputs['Z'], [(0, (.25,) * 3), (.05, (.8,) * 3), (1, (1,) * 3)])), .92 if not night else .75); x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; K(f, x.inputs[0]); K(base, x.inputs[6]); K(lit, x.inputs[7]); K(x.outputs[2], bg.inputs[0]); bg.inputs[1].default_value = .95 if not night else 1.0
    if not night:
        from mathutils import Vector; l = bpy.data.lights.new('sun', 'SUN'); l.energy = 4.6; l.angle = math.radians(.7); l.color = (1, .945, .85); o = bpy.data.objects.new('sun', l); d = Vector((math.sin(az) * math.cos(el), math.cos(az) * math.cos(el), math.sin(el))); o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); sc.collection.objects.link(o)
def camera(pl, sc, view, tall=False):
    import bpy; from mathutils import Vector; v = dict(pl.c['views'][view]); v.update(v.get('phone', {}) if tall else {}); c = bpy.data.cameras.new('c'); o = bpy.data.objects.new('c', c); sc.collection.objects.link(o); sc.camera = o; c.clip_end = 60000; c.clip_start = .3; o.location = v['loc']; o.rotation_euler = (Vector(v['at']) - Vector(v['loc'])).to_track_quat('-Z', 'Y').to_euler(); c.lens = v['lens']; c.sensor_fit = 'HORIZONTAL'; return v
def render(sc, out, w, h, spp, night, thr=4, grey=False):
    import bpy; sc.render.engine = 'CYCLES'; cy = sc.cycles; cy.device = 'CPU'; cy.samples = spp; cy.use_adaptive_sampling = True; cy.adaptive_threshold = .02 if not night else .035; cy.use_denoising = True; cy.max_bounces = 5; cy.diffuse_bounces = 3 if not night else 2; cy.glossy_bounces = 3; cy.transparent_max_bounces = 12; cy.sample_clamp_indirect = 5; cy.caustics_reflective = cy.caustics_refractive = False; sc.render.threads_mode = 'FIXED'; sc.render.threads = thr
    if grey: m = bpy.data.materials.new('clay'); m.use_nodes = True; m.node_tree.nodes['Principled BSDF'].inputs['Base Color'].default_value = (.5, .5, .5, 1); sc.view_layers[0].material_override = m
    sc.render.resolution_x, sc.render.resolution_y, sc.render.resolution_percentage = w, h, 100; sc.view_settings.view_transform = 'AgX'; sc.view_settings.look = 'AgX - Medium High Contrast'; sc.view_settings.exposure = .15 if night else .45; sc.render.image_settings.file_format = 'PNG'; sc.render.filepath = out; bpy.ops.render.render(write_still=True)
def finish(out, night):
    """what a lens adds: glow round the lamps, a little darkening at the corners, fine grain"""
    from PIL import Image; from scipy.ndimage import gaussian_filter as gf; im = np.asarray(Image.open(out).convert('RGB')).astype('f4') / 255; H, W = im.shape[:2]; k = W / 1920
    if night: b = np.clip(im.min(-1, keepdims=True) - .93, 0, .07) / .07 * im; hot = sum(np.stack([gf(b[..., i], s * k) for i in range(3)], -1) * a for s, a in ((3, .16), (14, .36), (60, .62))); im = 1 - (1 - im) * (1 - np.clip(hot, 0, 1) * .8)
    y, x = np.mgrid[0:H, 0:W]; r = ((x / W - .5)**2 + (y / H - .5)**2); im *= (1 - .28 * r)[..., None]; g_ = im.mean(-1, keepdims=True); im = g_ + (im - g_) * (1.10 if night else 1.14); im = im * (1.02, 1.0, .975) if not night else im; im += RNG(1).normal(0, .006, (H, W, 1)); Image.fromarray((np.clip(im, 0, 1) * 255).astype('u1')).save(out)
if __name__ == '__main__':
    a = [x for x in sys.argv[1:] if not x.startswith('--')]; o = dict((x[2:].split('=') + ['1'])[:2] for x in sys.argv[1:] if x.startswith('--')); pid, view, when, out = a[:4]; W, H, spp = int(o.get('w', 960)), int(o.get('h', 540)), int(o.get('spp', 24)); T = o.get('work', os.path.dirname(os.path.abspath(out)) + '/work_' + pid); fine = 'fine' in o; pl = Plan(pid); t = time.time(); night = when == 'night'
    paint_all(pl, T, fine); print('paint %.0f s' % (time.time() - t), flush=True); t = time.time(); sc = build(pl, T, night, fine, view); camera(pl, sc, view, H > W); print('build %.0f s' % (time.time() - t), flush=True); t = time.time(); render(sc, os.path.abspath(out), W, H, spp, night, int(o.get('threads', 4)), 'grey' in o); finish(out, night) if 'grey' not in o else None; print('render %.0f s' % (time.time() - t), flush=True)
