# The painted pictures the park wears: field, giant wall, signs, boards, building fronts. numpy and PIL only; world feet in, png out.
import numpy as np, math, os
from PIL import Image, ImageDraw, ImageFont
from scipy.ndimage import map_coordinates, gaussian_filter
from plan import *
FD = '/usr/share/fonts/'
FONT = dict(black=FD + 'opentype/inter/InterDisplay-Black.otf', bold=FD + 'opentype/inter/Inter-Bold.otf', semi=FD + 'opentype/inter/Inter-SemiBold.otf', serif=FD + 'truetype/crosextra/Caladea-Bold.ttf', mono=FD + 'truetype/dejavu/DejaVuSansMono-Bold.ttf')
def font(n, s): return ImageFont.truetype(FONT[n], int(s))
def noise(x, y, cell, seed, order=1):
    g = np.random.default_rng(seed).random((257, 257)).astype('f4'); g[-1] = g[0]; g[:, -1] = g[:, 0]; return map_coordinates(g, [np.mod(y / cell, 256), np.mod(x / cell, 256)], order=order, mode='nearest').astype('f4')
def fbm(x, y, cell, seed, n=4): return sum(noise(x + 37 * i, y - 91 * i, cell / 2**i, seed + i) * .5**(i + 1) for i in range(n)) / (1 - .5**n)
def mixc(im, col, a): im += (np.asarray(col, 'f4') - im) * np.clip(a, 0, 1)[..., None]
def field(pl, x0, y0, w, h, px, out, holes=()):
    """the ground inside the park at px pixels a foot; the same place always gets the same color, so patches at different px agree"""
    R = RULES; xx, yy = np.meshgrid(x0 + (np.arange(int(w * px), dtype='f4') + .5) / px, y0 + h - (np.arange(int(h * px), dtype='f4') + .5) / px)
    r = np.hypot(xx, yy); sp = np.degrees(np.arctan2(xx, yy)); fair = np.abs(sp) <= 45; fd = np.interp(sp, np.linspace(-45, 45, 1801), pl.fence(np.linspace(-45, 45, 1801))).astype('f4')
    u, v = (xx + yy) * R2, (yy - xx) * R2   # u runs up the first-base line, v up the third-base line
    wob = (fbm(xx, yy, 9, 21, 3) - .5) * 1.1 ; soft = lambda d, k=.28: np.clip(.5 - d / (2 * k), 0, 1)   # soft(d): 1 where d<0, with a ragged edge
    # grass: mown bands two ways, each pass leaning the blades to or from you
    mw = pl.c['mow']; a = math.radians(mw['angle']); W = mw['width']; p, q = xx * math.cos(a) + yy * math.sin(a), yy * math.cos(a) - xx * math.sin(a)
    wv = (noise(xx, yy, 60, 5) - .5) * 1.2; tri = lambda t, s=.03: np.clip((np.abs(((t / W) % 2) - 1) - .5) / s, -1, 1)
    b1, b2 = tri(p + wv), tri(q + wv); band = .62 * b1 + .38 * b2; dep = np.hypot(xx, yy - R['rubber']); inn = (dep < 96) & (u > -4) & (v > -4)
    band = np.where(inn, .85 * np.clip(np.sin((u - v) * math.pi / 9) * 6, -1, 1) * .8, band)
    im = np.empty((*xx.shape, 3), 'f4'); im[:] = (64, 95, 42); im *= (1 + .16 * band)[..., None]
    pat = fbm(xx, yy, 38, 11); fine = fbm(xx, yy, 1.7, 15, 3); im *= (.86 + .26 * pat + .30 * (fine - .5))[..., None]
    mixc(im, (104, 112, 54), np.clip((fbm(xx, yy, 17, 31, 5) - .64) * 2.6, 0, .34))                                         # dry patches
    for cx, cy, rr, k in ((pol(-26, 285) + (8, .34)), (pol(1, 322) + (7, .32)), (pol(24, 290) + (8, .34))): mixc(im, (126, 112, 62), k * np.exp(-((xx - cx)**2 + (yy - cy)**2) / rr**2) * (.5 + fbm(xx, yy, 3, 77)))   # where the outfielders stand
    # dirt
    arc = soft(dep - R['grass'] - wob * .5, .2) * soft(-(u + 3), .2) * soft(-(v + 3), .2); sq = soft(-(u - 3.2 + .25 * wob)) * soft(u - 86.6 - .25 * wob) * soft(-(v - 3.2 + .25 * wob)) * soft(v - 86.6 - .25 * wob)
    for bx, by in ((90, 0), (0, 90), (90, 90)): sq *= 1 - soft(np.hypot(u - bx, v - by) - R['cut'] - .3 * wob)
    d = arc * (1 - sq) * np.where((u < 60) & (v < 60), soft(np.minimum(u, v) - 3.2, .2), 1)
    d = np.maximum(d, soft(np.hypot(xx, yy - .7) - R['circle'] - .25 * wob)); d = np.maximum(d, soft(np.hypot(xx, yy - R['mound_c']) - R['mound_r'] - .25 * wob)); hole = np.zeros(xx.shape, bool)
    P, N = pl.front.P, pl.front.N; from scipy.spatial import cKDTree
    st = 4 if px > 6 else 2; g = cKDTree(P); ds, ii = g.query(np.c_[xx[::st, ::st].ravel(), yy[::st, ::st].ravel()]); e = np.c_[xx[::st, ::st].ravel(), yy[::st, ::st].ravel()] - P[ii]; ds = ds * np.sign((e * N[ii]).sum(1)); sd = ds.reshape(xx[::st, ::st].shape)
    from scipy.ndimage import zoom; sd = zoom(sd, st, order=1)[:xx.shape[0], :xx.shape[1]].astype('f4'); sd = np.pad(sd, ((0, xx.shape[0] - sd.shape[0]), (0, xx.shape[1] - sd.shape[1])), 'edge')   # feet behind the seats' front line (minus: in front)
    fl = Line(np.vstack([pl.fence_xy(pl.F[:, 0])]), .5).P; fdist = zoom(cKDTree(fl).query(np.c_[xx[::st, ::st].ravel(), yy[::st, ::st].ravel()])[0].reshape(xx[::st, ::st].shape), st, order=1)[:xx.shape[0], :xx.shape[1]].astype('f4'); fdist = np.pad(fdist, ((0, xx.shape[0] - fdist.shape[0]), (0, xx.shape[1] - fdist.shape[1])), 'edge')
    behind = np.clip(-(yy + 4) / 24, 0, 1) * np.clip(1 - np.abs(xx) / 90, 0, 1)
    tr = np.maximum(soft(fdist - 15 - .4 * wob, .25), soft(-(sd + 12 + 8 * behind - wob), .25) * ~fair)
    near = np.minimum(np.abs(u - 90), 0) ; tw = np.maximum(tr, 0)
    dn = fbm(xx, yy, 5, 41, 5); df = fbm(xx, yy, .55, 45, 2); dc = np.array((152, 106, 74), 'f4') * (.80 + .34 * dn + .22 * (df - .5))[..., None]; tc = np.array((142, 96, 70), 'f4') * (.84 + .26 * dn + .30 * (df - .5))[..., None]
    drag = np.sin(dep * 2.6 + 3 * noise(xx, yy, 20, 3)) * .5 + .5; dc *= (1 - .07 * drag * (dep > 14))[..., None]                                       # the rake's arcs
    wet = np.clip((fbm(xx, yy, 24, 51) - .42) * 2.2, 0, 1); dc *= (1 - .17 * wet)[..., None]
    for bx, by in ((90, 0), (0, 90), (90, 90), (0, 0)): f = np.exp(-(np.hypot(u - bx, v - by) / 5.5)**2) * (.4 + noise(xx, yy, .9, 61)); mixc(dc, (178, 128, 92), .55 * f)       # scuffed light by feet
    for t in (u, v): mixc(dc, (172, 122, 86), .35 * np.exp(-((np.where(t is u, v, u) + .6) / 1.1)**2) * (t > 6) * (t < 86) * (.3 + noise(xx, yy, 1.3, 63)))
    mixc(im, (0, 0, 0), 0 * d); im += (tc - im) * tw[..., None]; im += (dc - im) * d[..., None]
    ed = 4 * d * (1 - d); im *= (1 - .22 * ed)[..., None]
    for X in (0,): mixc(im, (104, 62, 40), .5 * np.exp(-((xx - .3)**2 + (yy - 55.6)**2) / 1.1) + .35 * np.exp(-((xx + 3)**2 + (yy + .6)**2) / 2.2) + .35 * np.exp(-((xx - 3)**2 + (yy + .6)**2) / 2.2))   # holes dug by feet
    # chalk and paint
    ch = np.zeros(xx.shape, 'f4'); lw = 2 / 12
    def seg(m, k=1.): np.maximum(ch, np.clip(m, 0, 1) * k, out=ch)
    bar = lambda t, c, hw: np.clip((hw - np.abs(t - c)) * px + .5, 0, 1)
    for s_, o in ((u, v), (v, u)): seg(bar(o, -lw + .0, lw) * (s_ > 1.9 + 3) * (r < fd) * np.where((s_ > 89) & (s_ < 90.2), 0, 1), .96)                                      # foul lines: fair edge on the 90-ft square
    for sx in (-1, 1):
        cx = sx * (8.5 / 12 + .5 + 2); bx, by = np.abs(xx - cx), np.abs(yy - 8.5 / 12); seg(np.maximum(bar(bx, 2 - lw, lw) * (by < 3), bar(by, 3 - lw, lw) * (bx < 2)), .93)
        seg(bar(xx, sx * (43 / 24 - lw), lw) * (yy < -2.3) * (yy > -8), .85); C = np.hypot(xx - sx * 37, yy + 14); seg(bar(C, 2.5, .1), .0)
    seg(bar(yy, -8 + lw, lw) * (np.abs(xx) < 43 / 24), .85); seg(bar(v, -3 - lw, lw) * (u > 45) * (u < 90) + bar(u, 45, lw) * (v < 0) * (v > -3.3), .9)
    for s_, o in ((u, v), (v, u)): seg(np.maximum(bar(o, -15, lw) * (np.abs(s_ - 80) < 10), np.maximum(bar(s_, 70, lw), bar(s_, 90, lw)) * (o < -15) * (o > -23)), .8)
    wear = .42 + .75 * fbm(xx, yy, .8, 71, 3); inb = (np.abs(xx) < 6.4) & (np.abs(yy - .7) < 4); ch *= np.where(inb, np.clip(wear * 1.05, .25, 1), np.clip(wear + .25, 0, 1)); mixc(im, (236, 232, 222), ch)
    for sx, cl in ((-1, pl.c['colors'][0]), (1, pl.c['visitors']['colors'][0])):
        C = np.hypot(xx - sx * 37, yy + 14) ; mixc(im, (64, 92, 48), soft(C - 3.2) * .0); mixc(im, np.array(rgb(cl)) * 255, soft(C - 2.5, .06) * .9)
    al = np.ones(xx.shape, 'f4'); al[(sd > 1.2) & ~fair] = 0
    for poly in holes: al[np.asarray(inside(poly, xx, yy))] = 0
    al[fair & (r > fd + .3)] = 0; A, B = pl.fence_xy([-45.0, -30.0]) if not pl.c.get('elevator') else pl.giant(); n = np.array([-(B - A)[1], (B - A)[0]]); al[~fair & (xx < 0) & ((xx - A[0]) * n[0] + (yy - A[1]) * n[1] > 0)] = 0; al[~fair & (xx > 0) & (u > pl.F[-1, 1] + .3)] = 0
    Image.fromarray(np.dstack([np.clip(im, 0, 255), al * 255]).astype('u1')).save(out); return out
def inside(poly, x, y):
    m = np.ones(x.shape, bool); P = np.asarray(poly, float); s = np.sign(np.cross(np.r_[P[1] - P[0], 0], np.r_[P[2] - P[1], 0])[2])
    for a, b in zip(P, np.roll(P, -1, 0)): m &= s * ((b[0] - a[0]) * (y - a[1]) - (b[1] - a[1]) * (x - a[0])) >= 0
    return m
def concrete(w, h, px, seed, base=(176, 168, 152), joint=(12, 4), dark=1.0):
    """old poured concrete: board joints, patches, water stains running down, rust"""
    W, H = int(w * px), int(h * px); x, y = np.meshgrid((np.arange(W, dtype='f4') + .5) / px, h - (np.arange(H, dtype='f4') + .5) / px); im = np.empty((H, W, 3), 'f4'); im[:] = base; g = np.random.default_rng(seed)
    im *= (.80 + .34 * fbm(x, y, 22, seed, 5) + .12 * (fbm(x, y, 1.2, seed + 9, 3) - .5))[..., None]
    lift = g.uniform(-.035, .035, 200)[(y / joint[1]).astype(int) % 200]; im *= (1 + lift)[..., None]
    im *= (1 - .16 * np.exp(-((y % joint[1]) / .10)**2))[..., None]; im *= (1 - .06 * np.exp(-((x % joint[0]) / .10)**2))[..., None]
    st = np.clip((fbm(x, y / 14, 3.2, seed + 3, 4) - .52) * 3.4, 0, 1); fall = np.clip((y / h)**1.3 + .15, 0, 1); mixc(im, (74, 68, 60), dark * .62 * st * fall)
    st2 = np.clip((fbm(x + 400, y / 18, 1.5, seed + 5, 3) - .6) * 4, 0, 1); mixc(im, (212, 206, 192), .35 * st2)
    for i in range(int(w * h / 520)):                                                                                       # patches of newer mortar
        a, b, pw, ph = g.uniform(0, w), g.uniform(0, h), g.uniform(2, 11), g.uniform(1.5, 7); m = (np.abs(x - a) < pw / 2) & (np.abs(y - b) < ph / 2); im[m] = im[m] * .55 + np.array(g.choice([[190, 184, 170], [150, 144, 132], [168, 156, 136]]), 'f4') * .45
    for i in range(int(w / 7)):                                                                                             # rust from old anchors
        a, b, L = g.uniform(0, w), g.uniform(h * .15, h), g.uniform(5, 26); k = np.exp(-((x - a - .12 * np.sin(y)) / .28)**2) * (y < b) * np.clip(1 - (b - y) / L, 0, 1); mixc(im, (128, 72, 38), .7 * k)
    return im, x, y
def ghost(size, items, seed, wear=.55):
    """painted lettering, faded and flaked: items are (text, x, y, height, font, color) in pixels, anchor middle"""
    A = Image.new('RGBA', size, (0, 0, 0, 0)); d = ImageDraw.Draw(A)
    for t, x, y, s, f, c in items: d.text((x, y), t, font=font(f, s), fill=(*c, 255), anchor='mm')
    a = np.asarray(A).astype('f4'); return a
def giant(pl, out, px=14):
    """the elevator's field side, one sheet: the wall below, the silo skins above"""
    e = pl.c['elevator']; A, B = pl.giant(); L = np.hypot(*(B - A)) + e['past']; H = e['top']; wh = pl.W[:, 1].max(); im, x, y = concrete(L, H, px, pl.c['seed'] + 100)
    up = y > wh; im[up] *= np.array((1.03, 1.0, .95), 'f4'); im[~up] *= np.array((.93, .94, .95), 'f4')
    S = (im.shape[1], im.shape[0]); ns = int(round(L / e['silo'])); w = e['paint']; n0 = (ns - len(w)) / 2; mid = (wh + H) / 2 + 2
    for d in e.get('doors', []):                                                                                        # loading doors, bricked up long ago
        q = (np.abs(x - d * L) < 6.2) & (y < 23) & (y - 17 < np.sqrt(np.maximum(0, 1 - ((x - d * L) / 6.2)**2)) * 6); br = (np.mod(y, .62) < .1) | (np.mod(x + (np.floor(y / .62) % 2) * .7, 1.4) < .1); im[q] = im[q] * .35 + np.where(br[q][:, None], (150, 142, 128), (122, 76, 60)) * np.float32(.65) * (.8 + .4 * fbm(x, y, 3, 55)[q])[:, None]; ri = (np.abs(x - d * L) < 7.2) & (y < 24.5) & ~q & (y - 18 < np.sqrt(np.maximum(0, 1 - ((x - d * L) / 7.2)**2)) * 6.5); im[ri] *= .84
    a = ghost(S, [(ch, S[0] * (i + n0 + .5) / ns, S[1] - mid * px, int(27 * px), 'serif', (236, 230, 212)) for i, ch in enumerate(w)] + [(e['line2'], S[0] * .58, S[1] - (wh - 9) * px, int(6.6 * px), 'serif', (232, 226, 208)), (str(int(pl.F[0, 1])), (e['past'] + 11) * px, S[1] - 27.3 * px, int(6.5 * px), 'black', (242, 200, 60))], 3)
    bb = (np.abs(y - mid) < 19); mixc(im, (88, 52, 42), .55 * bb * np.clip(1.3 - 1.5 * fbm(x, y / 2, 7, 88, 5), 0, 1))   # the old painted band behind the letters
    fl = np.clip(2.1 - 2.3 * fbm(x, y / 3, 4, 91, 5), .3, .95); mixc(im, (0, 0, 0), 0 * fl); m = a[..., 3] / 255 * fl; im += (a[..., :3] - im) * (m * .85)[..., None]
    # ball marks and scuffs low on the wall; a repaired strip; the climb of the damp
    g = np.random.default_rng(5); 
    for i in range(420):
        cx, cy = g.uniform(e['past'], L), abs(g.normal(8, 13)) + 8; rr = g.uniform(.08, .16)
        if cy < wh: i0, j0 = int((H - cy) * px), int(cx * px); sl = np.s_[max(0, i0 - 5):i0 + 6, max(0, j0 - 5):j0 + 6]; mixc(im[sl], (70, 64, 58) if i % 3 else (214, 206, 190), np.exp(-((x[sl] - cx)**2 + (y[sl] - cy)**2) / rr**2) * .8)
    mixc(im, (70, 74, 60), .35 * np.exp(-np.maximum(y - 8, 0) / 4) * (y < 30) * (.4 + fbm(x, y, 5, 97)))
    Image.fromarray(np.clip(im, 0, 255).astype('u1')).save(out); return L, H
def plainconc(out, w=96, h=48, px=16, seed=1, base=(172, 164, 148)):
    im, _, _ = concrete(w, h, px, seed, base); Image.fromarray(np.clip(im, 0, 255).astype('u1')).save(out)
def sign(text, w, h, bg, fg, out, px=22, f='black', sub=None, worn=.5, seed=0):
    im = Image.new('RGB', (int(w * px), int(h * px)), tuple(int(c * 255) for c in rgb(bg))); d = ImageDraw.Draw(im); s = h * px * (.62 if not sub else .5)
    while d.textlength(text, font=font(f, s)) > w * px * .88: s *= .95
    c = tuple(int(q * 255) for q in rgb(fg)); d.text((w * px / 2, h * px * (.5 if not sub else .42)), text, font=font(f, s), fill=c, anchor='mm')
    if sub: d.text((w * px / 2, h * px * .8), sub, font=font('semi', h * px * .16), fill=c, anchor='mm')
    a = np.asarray(im).astype('f4'); x, y = np.meshgrid(np.arange(a.shape[1]) / px, np.arange(a.shape[0]) / px); a *= (.9 + .2 * fbm(x + seed * 31, y, 6, 5 + seed))[..., None]; mixc(a, (60, 56, 50), worn * np.clip(fbm(x + seed * 17, y / 7, 1.8, 9 + seed) - .52, 0, 1) * 1.8); Image.fromarray(np.clip(a, 0, 255).astype('u1')).save(out)
def banner(pl, out, px=16):
    """a long cloth banner: the club's name reading down it"""
    c = pl.c['colors']; W, H = 17 * px, 60 * px; im = Image.new('RGB', (W, H), tuple(int(q * 255) for q in rgb(c[0]))); d = ImageDraw.Draw(im); f = tuple(int(q * 255) for q in rgb(c[1])); d.rectangle((W * .06, H * .015, W * .94, H * .985), outline=f, width=5); t = pl.c['club'].upper()
    for i, q in enumerate(t): d.text((W / 2, H * (.5 + (i - (len(t) - 1) / 2) * .19)), q, font=font('serif', W * .78), fill=f, anchor='mm')
    a = np.asarray(im).astype('f4'); y, x = np.mgrid[0:H, 0:W].astype('f4') / px; a *= (.86 + .24 * fbm(x, y / 3, 5, 77))[..., None]; Image.fromarray(np.clip(a, 0, 255).astype('u1')).save(out)
def padwall(out, L, h, bg, items, px=16):
    """the low padded fence laid flat: panels with seams, scuffs, distance marks and signs. items: (feet along, 'mark'|'sign', text, bg, fg, width)"""
    W, H = int(L * px), int(h * px); im = Image.new('RGB', (W, H), tuple(int(c * 255) for c in rgb(bg))); d = ImageDraw.Draw(im)
    for at, k, t, b, f, w in items:
        if k == 'sign':
            d.rectangle(((at - w / 2) * px, H * .10, (at + w / 2) * px, H * .97), fill=tuple(int(c * 255) for c in rgb(b))); s = H * .5
            while d.textlength(t, font=font('black', s)) > w * px * .88: s *= .95
            d.text((at * px, H * .54), t, font=font('black', s), fill=tuple(int(c * 255) for c in rgb(f)), anchor='mm')
        else: d.text((at * px, H * .5), t, font=font('black', min(H * .42, 3.4 * px)), fill=tuple(int(c * 255) for c in rgb(f)), anchor='mm')
    a = np.asarray(im).astype('f4'); x, y = np.meshgrid(np.arange(W, dtype='f4') / px, h - np.arange(H, dtype='f4') / px); a *= (.88 + .2 * fbm(x, y, 7, 13))[..., None]
    a *= (1 - .38 * np.exp(-((x % 8) / .07)**2))[..., None]; a *= (1 + .10 * np.sin((x % 8) / 8 * math.pi))[..., None]; mixc(a, (120, 82, 58), .55 * np.exp(-y / .9) * (.4 + fbm(x, y, 2, 19))); mixc(a, (30, 28, 28), .5 * np.clip(fbm(x, y / 5, 1.2, 23) - .6, 0, 1) * 2)
    Image.fromarray(np.clip(a, 0, 255).astype('u1')).save(out)
def board(pl, out, clock='20:41   14°C'):
    c = pl.c; W, H = 2080, 1000; v = c['visitors']; pr = tuple(int(q * 255) for q in rgb(c['colors'][0])); cr = tuple(int(q * 255) for q in rgb(c['colors'][1])); vc = tuple(int(q * 255) for q in rgb(v['colors'][0]))
    im = Image.new('RGB', (W, H), (7, 10, 24)); d = ImageDraw.Draw(im); T = lambda x, y, t, s, f=(255, 255, 255), n='bold', a='mm': d.text((x, y), t, font=font(n, s), fill=f, anchor=a); gy = (128, 142, 178); am = (255, 198, 84)
    d.rectangle((0, 0, W, 128), fill=pr); T(44, 66, c['park'].upper(), 62, cr, 'black', 'lm'); T(W - 44, 66, clock, 48, cr, 'semi', 'rm')
    X0 = 520; dx = 82
    for i in range(9): T(X0 + i * dx, 178, str(i + 1), 40, gy)
    for i, t in enumerate('RHE'): T(1312 + i * 92, 178, t, 40, am)
    for j, (nm, cl, ln, tt) in enumerate(((v['club'], vc, '0102001', (4, 9, 0)), (c['club'], pr, '200013', (6, 10, 1)))):
        y = 262 + j * 112; d.rectangle((30, y - 48, 1540, y + 48), fill=(16, 21, 42)); d.rectangle((30, y - 48, 46, y + 48), fill=cl if j == 0 else cr); T(70, y, nm.upper(), 58, n='black', a='lm')
        for i, q in enumerate(ln): T(X0 + i * dx, y, q, 58)
        for i, q in enumerate(tt): T(1312 + i * 92, y, str(q), 58, am)
    for x, t, n, on, co in ((70, 'B', 3, 2, (80, 220, 120)), (420, 'S', 2, 1, am), (690, 'O', 2, 1, (255, 84, 70))):
        T(x, 490, t, 60, gy, 'black', 'lm')
        for i in range(n): d.ellipse((x + 64 + i * 72, 462, x + 120 + i * 72, 518), fill=co if i < on else (34, 40, 62))
    T(1200, 490, '94', 92, (255, 255, 255), 'black'); T(1310, 500, 'MPH  SLIDER', 36, gy, 'semi', 'lm')
    d.rectangle((30, 560, 1540, 900), fill=(16, 21, 42)); T(64, 610, 'AT BAT', 34, am, 'bold', 'lm'); T(64, 690, '27   CENTER FIELD', 74, n='black', a='lm'); T(64, 780, '.284 AVG    19 HR    61 RBI', 54, (208, 214, 232), 'semi', 'lm'); T(64, 850, 'TODAY  1 FOR 2   ·   DOUBLE, 2ND INNING', 38, gy, 'semi', 'lm')
    d.rectangle((1570, 148, W - 30, 900), fill=(16, 21, 42)); T(1600, 190, v['club'].upper(), 40, am, 'black', 'lm')
    for i, (n, p) in enumerate((('8', 'SS'), ('27', 'CF'), ('44', '1B'), ('19', 'DH'), ('5', 'RF'), ('31', 'C'), ('12', '3B'), ('3', 'LF'), ('16', '2B'))): y = 256 + i * 70; (d.rectangle((1584, y - 33, W - 44, y + 33), fill=vc) if i == 1 else None); T(1624, y, str(i + 1), 40, gy, 'semi'); T(1770, y, n, 50, n='black'); T(1950, y, p, 44, am if i == 1 else (200, 208, 228), 'semi')
    d.rectangle((0, 920, W, H), fill=pr); T(W / 2, 962, 'PROCHAIN MATCH  ·  DEMAIN  19 H 05', 44, cr, 'black')
    a = np.asarray(im).astype('f4'); a[::5] *= .8; a[:, ::5] *= .8; Image.fromarray(a.astype('u1')).save(out)
STY = {  # wall, trim, window (day), share of the cell that is window (w, h), lit share at night, warm share, kind
 'brick': ((132, 74, 56), (168, 150, 126), (52, 62, 72), .42, .56, .26, .9, 'punched'), 'stone': ((150, 143, 130), (176, 168, 152), (48, 58, 68), .40, .58, .30, .92, 'punched'), 'brown': ((112, 84, 66), (146, 122, 98), (50, 58, 66), .44, .52, .24, .9, 'punched'),
 'conc': ((168, 164, 154), (150, 146, 138), (66, 82, 96), .66, .50, .30, .6, 'band'), 'white': ((196, 192, 184), (176, 172, 166), (78, 98, 116), .60, .56, .30, .65, 'punched'), 'mill': ((150, 143, 128), (120, 114, 102), (44, 50, 54), .30, .34, .42, .95, 'punched'), 'glass': ((86, 108, 126), (120, 138, 150), (98, 128, 152), .90, .84, .34, .5, 'glass'), 'dark': ((58, 64, 72), (76, 82, 90), (60, 78, 94), .88, .80, .30, .5, 'glass'), 'green': ((104, 124, 120), (130, 148, 142), (92, 124, 126), .88, .74, .3, .6, 'glass'),
 # the same with other window rhythms: the list is how wide each window in a run is (0 is bare wall); the last number is how often a floor gets a heavy ledge
 'brick2': ((146, 88, 66), (186, 176, 156), (46, 56, 66), .50, .62, .26, .9, 'punched', (1, 1, 0, 1, 1, .5), 3), 'brick3': ((104, 56, 46), (150, 132, 112), (50, 58, 66), .36, .66, .24, .9, 'punched', (1, .9, 1, 0), 4), 'stone2': ((164, 154, 136), (188, 178, 158), (50, 60, 70), .34, .74, .3, .92, 'punched', (1, 1, 1.35, 1, 1), 2),
 'stone3': ((128, 124, 116), (160, 154, 142), (44, 54, 62), .56, .60, .3, .9, 'punched', (1, .55, .55, 1, 0), 5), 'cream': ((186, 172, 142), (206, 196, 172), (58, 68, 76), .44, .60, .28, .9, 'punched', (1, 1, .6, 0, .6), 4), 'brown2': ((128, 92, 68), (160, 134, 104), (44, 52, 60), .78, .62, .26, .85, 'punched', (1, 1, 1, .3), 6),
 'conc2': ((150, 146, 136), (132, 128, 120), (58, 74, 88), .98, .46, .3, .6, 'band', (1,), 0), 'conc3': ((176, 168, 152), (150, 142, 128), (60, 76, 90), .52, .86, .3, .6, 'band', (1, 1, 1, 0), 9), 'white2': ((206, 202, 192), (184, 180, 172), (74, 92, 108), .80, .52, .28, .65, 'punched', (1, 1, .45, .45), 8), 'glass2': ((120, 126, 128), (140, 146, 148), (104, 126, 142), .82, .72, .32, .5, 'glass', (1, 1, 1, .35), 10),
 'shop': ((74, 58, 46), (196, 182, 150), (92, 96, 92), .80, .66, .85, .95, 'punched', (1, 1, .4), 0)}
def facade(style, out, seed, cell=22, n=48):
    """a building front n windows wide and n floors high: day color and night light, as two pictures"""
    w0, tr, wi, fw, fh, lit, warm, kind = STY[style][:8]; rh, led = (STY[style] + ((1,), 0))[8:10] if len(STY[style]) > 8 else ((1,), 0); g = np.random.default_rng(seed); S = n * cell; y, x = np.mgrid[0:S, 0:S].astype('f4'); cx, cy = (x % cell) / cell, (y % cell) / cell; i, j = (x // cell).astype(int), (y // cell).astype(int)
    im = np.empty((S, S, 3), 'f4'); im[:] = w0; im *= (.86 + .28 * fbm(x, y, cell * 5, seed) + .1 * (fbm(x, y, 2, seed + 3, 2) - .5))[..., None]
    if len(rh) > 1: fw = (np.array([rh[q % len(rh)] for q in range(n)], 'f4') * fw)[j]; fw = np.minimum(fw, .97)
    if led: q_ = (i % led == 0) & (cy < .16); im[q_] = im[q_] * .4 + np.array(tr, 'f4') * .72
    if len(rh) > 1 and kind == 'punched': dr = np.repeat(np.repeat(np.clip(g.normal(1, .07, (n // 4, n // 6)), .8, 1.2), 4 * cell, 0), 6 * cell, 1)[:S, :S]; im *= dr[..., None]          # patches of newer and older wall
    win = (np.abs(cx - .5) < fw / 2) & (np.abs(cy - .5) < fh / 2); trim = (np.abs(cx - .5) < fw / 2 + .07) & (np.abs(cy - .52) < fh / 2 + .09) & ~win & (np.asarray(fw) > .02)
    if kind == 'punched': im[trim] = im[trim] * .3 + np.array(tr, 'f4') * .7; im[(cy > .94)] *= .9
    else: im[cy > .9] *= .82
    b = g.uniform(.55, 1.5, (n, n)) if kind != 'glass' else g.uniform(.82, 1.18, (n, n)); sky = np.array((150, 182, 210), 'f4'); k = np.clip(.25 + .5 * fbm(x, y * .6, cell * 9, seed + 7, 3) - .1, 0, 1) if kind == 'glass' else (g.random((n, n)) < .25)[j, i] * .35
    wc = np.array(wi, 'f4') * b[j, i][..., None]; wc = wc + (sky - wc) * (k * .7)[..., None]; bl = (g.random((n, n)) < .3)[j, i] & (cy < .5) & (kind == 'punched'); wc[bl] = wc[bl] * .4 + np.array((190, 180, 160), 'f4') * .6; im[win] = wc[win]
    mul = (np.abs(cx - .5) < .025) & win; im[mul] *= .55; im[win & (cy < .5 - fh / 2 + .07)] *= .6
    em = np.zeros_like(im); fl = g.random(n) < (.10 if kind != 'punched' else .02); sg = np.cumsum(g.random((n, n)) < (.62 if kind == 'punched' else .28), axis=1); lv = g.random((n, n + 1)); pick = lambda A: np.take_along_axis(A, sg, 1)   # rooms of a few windows share one lamp
    on = pick(lv) < np.where(fl[:, None], .9, lit * .80 * g.uniform(.4, 1.6, (n, 1))); hue = np.where(pick(g.random((n, n + 1)))[..., None] < warm, np.array((255, 176, 96)), np.array((206, 222, 240))) * (pick(g.uniform(.12, 1, (n, n + 1)))[..., None]**1.8) * g.uniform(.8, 1, (n, n, 1)) * on[..., None]
    em[win] = (hue[j, i] * (1.08 - .5 * cy[..., None]))[win]; em[mul] *= .4; Image.fromarray(np.clip(im, 0, 255).astype('u1')).save(out + '_d.png'); Image.fromarray(np.clip(em, 0, 255).astype('u1')).save(out + '_n.png')
if __name__ == '__main__':
    import sys, time; T = sys.argv[2]; os.makedirs(T, exist_ok=True); p = Plan(sys.argv[1]); t = time.time()
    field(p, -350, -90, 700, 560, 4, T + '/f4.png'); print(time.time() - t); field(p, -30, -20, 60, 90, 14, T + '/f14.png'); print(giant(p, T + '/giant.png', 10)); board(p, T + '/board.png'); [facade(s, T + '/' + s, i) for i, s in enumerate(STY)]; print(time.time() - t)
