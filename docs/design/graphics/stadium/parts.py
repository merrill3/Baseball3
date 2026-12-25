# Blender helpers for the park kit: materials with wear, merged boxes and beams, swept strips, copies with their own colors, people, trees.
import bpy, numpy as np, math
from mathutils import Vector
from plan import *
SC = None; HAZE = None; MATS = {}
def start(haze):
    global SC, HAZE; bpy.ops.wm.read_factory_settings(use_empty=True); SC = bpy.context.scene; HAZE = haze; MATS.clear(); return SC
def mat(n, col=(.5, .5, .5), rough=.8, em=0, emc=None, metal=0, img=None, emimg=None, spec=.3, var=0, cell=6, streak=0, bump=0, bcell=.6, attr=None, bsc=(1, 1, 1), haze=False, alpha=None, trans=0):
    """var: how blotchy, cell: size of the blotches in feet, streak: dark runs down a wall, attr: take the color from each copy"""
    if n in MATS: return MATS[n]
    m = bpy.data.materials.new(n); MATS[n] = m; m.use_nodes = True; t = m.node_tree; N = t.nodes; K = t.links.new; b = N['Principled BSDF']; I = b.inputs
    if isinstance(col, str): col = lin(col)
    I['Base Color'].default_value = (*col, 1); I['Roughness'].default_value = rough; I['Metallic'].default_value = metal; I['Specular IOR Level'].default_value = spec
    if trans: I['Transmission Weight'].default_value = trans
    c = None
    if img: q = N.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(img, check_existing=True); c = q.outputs['Color']; I['Alpha'].default_value = 1; al = q.outputs['Alpha']
    if attr and len(attr): q = N.new('ShaderNodeAttribute'); q.attribute_type = 'INSTANCER'; q.attribute_name = attr; c = q.outputs['Color']
    g = None
    if var or streak or bump: g = N.new('ShaderNodeNewGeometry')
    def mul(c, f, lo, hi):
        r = N.new('ShaderNodeMapRange'); r.inputs[3].default_value = lo; r.inputs[4].default_value = hi; K(f, r.inputs[0]); r.inputs[1].default_value = .3; r.inputs[2].default_value = .7
        x = N.new('ShaderNodeMix'); x.data_type = 'RGBA'; x.blend_type = 'MULTIPLY'; x.inputs[0].default_value = 1; (K(c, x.inputs[6]) if c else None)
        if c is None: x.inputs[6].default_value = (*col, 1)
        K(r.outputs[0], x.inputs[7]); return x.outputs[2]
    def ns(scale, det=4, sc=(1, 1, 1)):
        p = N.new('ShaderNodeMapping'); p.inputs['Scale'].default_value = sc; K(g.outputs['Position'], p.inputs[0]); z = N.new('ShaderNodeTexNoise'); z.inputs['Scale'].default_value = scale; z.inputs['Detail'].default_value = det; K(p.outputs[0], z.inputs['Vector']); return z.outputs[0]
    if var: c = mul(c, ns(1 / cell), 1 - var, 1 + var * .6)
    if streak: c = mul(c, ns(.55, 3, (1, 1, .05)), 1 - streak, 1.05)
    if bump: u = N.new('ShaderNodeBump'); u.inputs['Strength'].default_value = bump; u.inputs['Distance'].default_value = .15; K(ns(1 / bcell, 3, bsc), u.inputs['Height']); K(u.outputs[0], I['Normal'])
    if c: K(c, I['Base Color'])
    if alpha == 'img': K(al, I['Alpha'])
    elif alpha is not None: I['Alpha'].default_value = alpha
    if em:
        m.cycles.emission_sampling = 'AUTO' if n in ('warm', 'cool', 'boardm', 'suitewall', 'hatch') else 'NONE'                                 # the city's windows glow but aren't aimed at as lamps: that took most of a night picture's time
        I['Emission Strength'].default_value = em; I['Emission Color'].default_value = (*(emc or col), 1)
        if emimg: q = N.new('ShaderNodeTexImage'); q.image = bpy.data.images.load(emimg, check_existing=True); K(q.outputs['Color'], I['Emission Color'])
        elif img: K(c, I['Emission Color'])
    if haze and HAZE:
        o = N['Material Output']; d = N.new('ShaderNodeCameraData'); r = N.new('ShaderNodeMath'); r.operation = 'MULTIPLY'; r.inputs[1].default_value = -1 / HAZE['far']; K(d.outputs['View Distance'], r.inputs[0]); e = N.new('ShaderNodeMath'); e.operation = 'EXPONENT'; K(r.outputs[0], e.inputs[0])
        h = N.new('ShaderNodeEmission'); h.inputs[0].default_value = (*HAZE['col'], 1); h.inputs[1].default_value = HAZE.get('k', 1); x = N.new('ShaderNodeMixShader'); K(e.outputs[0], x.inputs[0]); K(h.outputs[0], x.inputs[1]); K(b.outputs[0], x.inputs[2]); K(x.outputs[0], o.inputs['Surface'])
    return m
def mesh(n, V, F, m, uv=None, mi=None, smooth_=False, link=True):
    me = bpy.data.meshes.new(n); V = np.asarray(V, 'f4').reshape(-1, 3); arr = isinstance(F, np.ndarray)
    if arr:
        k = F.shape[1]; me.vertices.add(len(V)); me.vertices.foreach_set('co', V.ravel()); me.loops.add(F.size); me.loops.foreach_set('vertex_index', F.ravel().astype('i4')); me.polygons.add(len(F)); me.polygons.foreach_set('loop_start', np.arange(len(F), dtype='i4') * k)
    else: me.from_pydata(V.tolist(), [], F)
    for x in (m if isinstance(m, list) else [m]): me.materials.append(x)
    me.update(calc_edges=True)
    if uv is not None: me.uv_layers.new().data.foreach_set('uv', np.asarray(uv, 'f4').ravel())
    if mi is not None: me.polygons.foreach_set('material_index', np.asarray(mi, 'i4'))
    me.polygons.foreach_set('use_smooth', np.full(len(me.polygons), smooth_)); o = bpy.data.objects.new(n, me)
    if link: SC.collection.objects.link(o)
    return o
CUBE = np.array([[x, y, z] for z in (0, 1) for x, y in ((-.5, -.5), (.5, -.5), (.5, .5), (-.5, .5))]); CF = np.array([(0, 3, 2, 1), (4, 5, 6, 7), (0, 1, 5, 4), (1, 2, 6, 5), (2, 3, 7, 6), (3, 0, 4, 7)])
class Heap:
    """boxes and beams, piled up by material and made into one object each at the end"""
    def __init__(s): s.b = {}; s.m = {}
    def box(s, m, x, y, z, a, b, h, r=0): c, d = math.cos(r), math.sin(r); s.m[m.name] = m; P = CUBE * (a, b, h); s.b.setdefault(m.name, []).append(np.c_[P[:, 0] * c - P[:, 1] * d + x, P[:, 0] * d + P[:, 1] * c + y, P[:, 2] + z])
    def beam(s, m, p, q, w=.5, h=None):
        p, q = np.asarray(p, float), np.asarray(q, float); a = q - p; L = np.linalg.norm(a)
        if L < 1e-6: return
        a /= L; up = np.array((0, 0, 1.)) if abs(a[2]) < .98 else np.array((1., 0, 0)); u = np.cross(a, up); u /= np.linalg.norm(u); v = np.cross(u, a); h = h or w; s.m[m.name] = m
        s.b.setdefault(m.name, []).append(np.array([p + a * L * z + u * w * x + v * h * y for x, y, z in CUBE]))
    def strip(s, m, P, w=.3, h=None):
        for a, b in zip(P[:-1], P[1:]): s.beam(m, a, b, w, h)
    def flush(s, tag='heap'):
        for k, L in s.b.items(): V = np.concatenate(L); n = len(L); mesh(tag + '.' + k, V, (CF[None] + 8 * np.arange(n)[:, None, None]).reshape(-1, 4), s.m[k])
        s.b = {}
def sweep(n, line, ts, prof, m, mi=None, hide=None, uvk=1.0, smooth_=False):
    """a cross-section (feet behind the line, height) carried along the line; hide(i, j) leaves faces out"""
    ts = np.asarray(ts); prof = np.asarray(prof, float); P, N = line.pn(ts); T, K = len(ts), len(prof)
    V = np.concatenate([P[:, None] + N[:, None] * prof[None, :, :1], np.broadcast_to(prof[None, :, 1:], (T, K, 1))], -1).reshape(-1, 3); i, j = np.meshgrid(np.arange(T - 1), np.arange(K - 1), indexing='ij'); i, j = i.ravel(), j.ravel()
    if hide is not None: k = ~np.array([hide(a, b) for a, b in zip(i, j)]); i, j = i[k], j[k]
    F = np.c_[i * K + j, (i + 1) * K + j, (i + 1) * K + j + 1, i * K + j + 1]; s = ts * line.L; w = np.r_[0, np.cumsum(np.hypot(*np.diff(prof, axis=0).T))]
    uv = np.stack([np.stack([s[i], w[j]], -1), np.stack([s[i + 1], w[j]], -1), np.stack([s[i + 1], w[j + 1]], -1), np.stack([s[i], w[j + 1]], -1)], 1) * uvk
    return mesh(n, V, F, m, uv=uv, mi=None if mi is None else np.asarray(mi)[j], smooth_=smooth_)
def pathbox(H, m, line, t0, t1, d, z, w, h, step=8):
    n = max(1, int((t1 - t0) * line.L / step)); P = line.at(np.linspace(t0, t1, n + 1), np.full(n + 1, float(d)))
    for a, b in zip(P[:-1], P[1:]): e = b - a; L = np.hypot(*e); H.box(m, *(a + b) / 2, z, L + .02, w, h, math.atan2(e[1], e[0]))
# --- copies: a cloud of points, each showing one of a set of shapes with its own turn, size and colors
def copies(n, shapes, P, rot, scale=None, idx=None, **cols):
    P = np.asarray(P, 'f4').reshape(-1, 3); k = len(P)
    if not k: return
    me = bpy.data.meshes.new(n); me.vertices.add(k); me.vertices.foreach_set('co', P.ravel()); A = me.attributes; a = A.new('rot', 'FLOAT_VECTOR', 'POINT'); R = np.zeros((k, 3), 'f4'); R[:, 2] = rot; a.data.foreach_set('vector', R.ravel())
    a = A.new('siz', 'FLOAT_VECTOR', 'POINT'); s = np.ones((k, 3), 'f4') if scale is None else np.broadcast_to((np.full((k, 1), scale, 'f4') if np.ndim(scale) == 0 else np.asarray(scale, 'f4').reshape(k, -1)), (k, 3)).copy(); a.data.foreach_set('vector', s.ravel()); a = A.new('idx', 'INT', 'POINT'); a.data.foreach_set('value', (np.zeros(k) if idx is None else idx).astype('i4'))
    for c, v in cols.items(): a = A.new(c, 'FLOAT_COLOR', 'POINT'); a.data.foreach_set('color', np.c_[v, np.ones(k)].astype('f4').ravel())
    co = bpy.data.collections.new(n + '_set')
    for i, o in enumerate(shapes): o.name = f'{n}_{i:03d}'; co.objects.link(o)
    g = bpy.data.node_groups.new(n, 'GeometryNodeTree'); g.interface.new_socket('Geometry', in_out='INPUT', socket_type='NodeSocketGeometry'); g.interface.new_socket('Geometry', in_out='OUTPUT', socket_type='NodeSocketGeometry'); N = g.nodes; K = g.links.new
    gi, go, ip, ci = N.new('NodeGroupInput'), N.new('NodeGroupOutput'), N.new('GeometryNodeInstanceOnPoints'), N.new('GeometryNodeCollectionInfo'); ci.inputs['Collection'].default_value = co; ci.inputs['Separate Children'].default_value = True; ci.inputs['Reset Children'].default_value = True; ip.inputs['Pick Instance'].default_value = True
    def at(name, ty): q = N.new('GeometryNodeInputNamedAttribute'); q.data_type = ty; q.inputs[0].default_value = name; return q.outputs[0]
    K(gi.outputs[0], ip.inputs['Points']); K(ci.outputs[0], ip.inputs['Instance']); K(at('idx', 'INT'), ip.inputs['Instance Index']); K(at('rot', 'FLOAT_VECTOR'), ip.inputs['Rotation']); K(at('siz', 'FLOAT_VECTOR'), ip.inputs['Scale']); K(ip.outputs[0], go.inputs[0])
    o = bpy.data.objects.new(n, me); SC.collection.objects.link(o); o.modifiers.new('g', 'NODES').node_group = g; return o
# --- shapes with rounded parts
class Clay:
    def __init__(s): s.V = []; s.F = []; s.K = []; s.n = 0
    def add(s, V, F, k): s.V.append(np.asarray(V, float)); s.F += [tuple(np.asarray(f) + s.n) for f in F]; s.K += [k] * len(F); s.n += len(V)
    def lathe(s, p, q, R, k, n=8, flat=1.0, side=None):
        """a limb from p to q whose half-widths are R = [(0..1, r), ...]"""
        p, q = np.asarray(p, float), np.asarray(q, float); a = q - p; a /= np.linalg.norm(a) + 1e-9; ref = np.asarray(side, float) if side is not None else (np.array((1., 0, 0)) if abs(a[0]) < .8 else np.array((0, 1., 0))); v = np.cross(a, ref); v /= np.linalg.norm(v); u = np.cross(v, a); V = []; t = np.arange(n) * 2 * math.pi / n
        for f, r in R: V.append(p + (q - p) * f + r * (np.cos(t)[:, None] * u + flat * np.sin(t)[:, None] * v))
        m = len(R); F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(m - 1) for j in range(n)] + [tuple(range(n))[::-1], tuple(range((m - 1) * n, m * n))]; s.add(np.concatenate(V), F, k)
    def limb(s, p, q, r0, r1, k, n=8): s.lathe(p, q, [(-.04 , r0 * .45), (.0, r0 * .85), (.15, r0), (.85, r1), (1., r1 * .85), (1.04, r1 * .45)], k, n)
    def ball(s, c, r, k, n=10, m=6):
        r = np.broadcast_to(r, 3); a = np.linspace(-math.pi / 2, math.pi / 2, m + 1)[1:-1]; t = np.arange(n) * 2 * math.pi / n; V = [np.c_[np.cos(x) * np.cos(t) * r[0], np.cos(x) * np.sin(t) * r[1], np.full(n, np.sin(x) * r[2])] + c for x in a]; V = np.concatenate(V + [np.array([[c[0], c[1], c[2] - r[2]], [c[0], c[1], c[2] + r[2]]])]); q = len(a)
        F = [(i * n + j, i * n + (j + 1) % n, (i + 1) * n + (j + 1) % n, (i + 1) * n + j) for i in range(q - 1) for j in range(n)] + [(q * n, (j + 1) % n, j) for j in range(n)] + [(q * n + 1, (q - 1) * n + j, (q - 1) * n + (j + 1) % n) for j in range(n)]; s.add(V, F, k)
    def box(s, c, d, k, r=0): x = CUBE * d; s.add(np.c_[x[:, 0] * math.cos(r) - x[:, 1] * math.sin(r), x[:, 0] * math.sin(r) + x[:, 1] * math.cos(r), x[:, 2]] + c, CF, k)
    def fine(s, n, mats, seed, cap, voxel=.042):
        """the same figure as cloth and skin: each part is fused into one skin, smoothed, then creased (clothes) or tufted (hair)"""
        V, K = np.concatenate(s.V), np.array(s.K); OV, OF, OK_ = [], [], []; q = 0; from scipy.ndimage import map_coordinates; L = np.random.default_rng(seed).random((32, 32, 32)); L2 = lambda P, c: map_coordinates(L, (np.mod(P / c + 7.3, 31)).T, order=1)
        for k in sorted(set(s.K)):
            F = [f for f, a in zip(s.F, s.K) if a == k]; u = np.unique(np.concatenate([np.array(f) for f in F])); m_ = {a: i for i, a in enumerate(u)}; v = V[u]; f = [tuple(m_[a] for a in x) for x in F]
            if k in (0, 1, 2) or (k == 3 and not cap):
                o = mesh('tmp', v, f, []); r = o.modifiers.new('r', 'REMESH'); r.mode = 'VOXEL'; r.voxel_size = voxel if k else .026; w = o.modifiers.new('s', 'SMOOTH'); w.iterations = 5 if k else 2; w.factor = .5; dg = bpy.context.evaluated_depsgraph_get(); e = o.evaluated_get(dg).to_mesh(); v = np.empty(len(e.vertices) * 3, 'f4'); e.vertices.foreach_get('co', v); v = v.reshape(-1, 3); nn = np.empty(len(v) * 3, 'f4'); e.vertices.foreach_get('normal', nn); nn = nn.reshape(-1, 3); f = [tuple(p.vertices) for p in e.polygons]; bpy.data.objects.remove(o)
                if k in (1, 2): a = 1 - np.abs(L2(v * (1, 1, 1.7), .42) * 2 - 1); b = 1 - np.abs(L2(v * (1.4, 1, 1) + 3, .21) * 2 - 1); v = v + nn * ((a**3 * .085 + b**2 * .009) - .022)[:, None]
                if k == 3: v = v + nn * ((L2(v * (1, 1, .35), .055) - .4) * .032)[:, None]
            OV.append(v); OF += [tuple(np.array(x) + q) for x in f]; OK_ += [k] * len(f); q += len(v)
        return mesh(n, np.concatenate(OV), OF, mats, mi=OK_, smooth_=True, link=False)
    def done(s, n, mats): return mesh(n, np.concatenate(s.V), s.F, mats, mi=s.K, smooth_=True, link=False)
def hand(c, el, ha, i):
    """a wrist, a flat palm, four fingers and a thumb, open or half closed"""
    a = ha - el; a /= np.linalg.norm(a); r = np.cross(a, (0, 1, 0)) if abs(a[1]) < .9 else np.array((1., 0, 0)); r /= np.linalg.norm(r); f = np.cross(r, a); p = ha + a * .02; c.lathe(p, p + a * .30, [(0, .075), (.3, .13), (.8, .15), (1, .12)], 0, 10, .38, r); g = p + a * .27; bend = .12 + .3 * ((ha[0] * 37 + ha[2] * 11) % 1)
    for k, L in zip((-.105, -.035, .035, .105), (.21, .26, .25, .19)): q = g + r * k; m = q + a * L * .5 + f * bend * .05; c.limb(q, m, .038, .034, 0, 6); c.limb(m, m + a * L * .5 * (1 - bend * .6) + f * L * bend, .034, .027, 0, 6)
    s = 1 if i == 0 else -1; q = p + a * .08 + r * .11 * s; c.limb(q, q + a * .14 + r * .10 * s + f * .03, .042, .032, 0, 6)
def person(name, mats, hip, neck, head, sh, el, ha, kn, an, toe, cap=True, hair=0, build=1.0, prop=None, belt=False, sock=False, glove=None, mask=False, n=8, fine=0, look=0, nod=0, sleeve=False, style='', hood=False):
    """mats: skin, shirt, pants, hair-or-cap, shoes, other. Joints in feet, facing +y; two-sided ones are [left, right]"""
    c = Clay(); hip, neck, head = map(np.asarray, (hip, neck, head)); sh = np.asarray(sh); sx = sh[1] - sh[0]; w = np.linalg.norm(sx) / 2; sd = sx / np.linalg.norm(sx); b = build
    c.lathe(hip - (neck - hip) * .06, neck, [(0, .30 * b), (.06, .50 * b), (.25, .53 * b), (.5, .54 * b), (.72, w * .98), (.88, w * .92), (.96, w * .55), (1.02, .2)], 1, n + 2, .62, sd)
    for i in (0, 1):
        if fine: c.limb(neck - (0, 0, .10), sh[i] + (0, 0, .03), .17 * b, .185 * b, 1, n)                      # from the neck to the shoulder, so shoulders slope
        c.ball(sh[i], (.20 if fine else .235) * b, 1, n, 5); c.limb(sh[i], el[i], .21 * b, .165 * b, 1, n); c.limb(np.asarray(sh[i]) * .2 + np.asarray(el[i]) * .8, np.asarray(el[i]) + (np.asarray(ha[i]) - np.asarray(el[i])) * (.93 if sleeve else 1), .17 if sleeve else .135, .125 if sleeve else .10, 1 if sleeve else 0, n); (hand(c, np.asarray(el[i], float), np.asarray(ha[i], float), i) if fine else c.ball(np.asarray(ha[i]) + (np.asarray(ha[i]) - np.asarray(el[i])) * .08, (.15, .15, .17), 0, 7, 5))
        h = hip + sd * (.27 if i else -.27) * b; c.limb(h, kn[i], .34 * b, .235 * b, 2, n); c.limb(kn[i], np.asarray(kn[i]) * (.45 if sock else 0) + np.asarray(an[i]) * (.55 if sock else 1), .225 * b, .16, 2, n); (c.limb(np.asarray(kn[i]) * .5 + np.asarray(an[i]) * .5, an[i], .17, .13, 3, n) if sock else None)
        t = np.asarray(toe[i]); a = np.asarray(an[i]); d = t - a; d[2] = 0; d /= np.linalg.norm(d) + 1e-9; c.limb(a - d * .22 + (0, 0, -.16), a + d * .62 + (0, 0, -.18), .16, .13, 4, n)
    if belt: c.lathe(hip + (neck - hip) * .015, hip + (neck - hip) * .075, [(0, .53 * b), (1, .53 * b)], 4, n + 2, .64, sd)
    if fine: c.lathe(neck - (0, .0, .10), neck + (0, .03, .03), [(0, .27 * min(b, 1.1)), (.6, .235), (1, .205)], 1, 12)                       # a collar
    if hood: c.ball(neck + (0, -.24, -.02), (.33, .20, .24), 1, 12, 7)
    c.limb(neck - (0, 0, .1), head - (0, 0, .2), .16, .15, 0, n); hv = len(c.V); c.ball(head, (.255, .31, .37), 0, 10, 8); f = np.array((0, 1., 0)); c.ball(head + (0, .33, -.05), (.045, .07, .07), 0, 5, 4)
    if fine:                                                                       # ears, nose, jaw; a cap with a bent brim, a button and seams
        [c.ball(head + (e * .255, -.02, -.02), (.035, .07, .10), 0, 7, 5) for e in (-1, 1)]; c.ball(head + (0, .10, -.20), (.19, .20, .17), 0, 10, 6)
        [(c.ball(head + (e * .105, .262, .035), (.030, .030, .024), 4, 8, 5), c.limb(head + (e * .055, .285, .10), head + (e * .155, .262, .105), .013, .010, 6 if len(mats) > 6 else 3, 6)) for e in (-1, 1)]; c.limb(head + (-.06, .285, -.185), head + (.06, .285, -.185), .012, .012, 4, 6)   # eyes, brows, a mouth
    if cap and fine:
        kc = 7 if len(mats) > 7 else 3; o_ = head + (0, -.02, .13)
        for q in (0, 1, 2): t_ = q * math.pi / 3 + math.pi / 2; A_ = [o_ + np.array((math.cos(t_) * math.cos(a) * .287, math.sin(t_) * math.cos(a) * .345, math.sin(a) * .285)) for a in np.linspace(.1, math.pi - .1, 13)]; [c.limb(p, r_, .009, .009, kc, 5) for p, r_ in zip(A_[:-1], A_[1:])]
        c.ball(o_, (.287, .345, .285), kc, 22, 14); c.ball(head + (0, -.02, .415), (.03, .03, .02), kc, 6, 4); g_ = [(x * .235, .30 + r * .36 * (1 - .28 * x * x) - .10 * x * x, .13 - .055 * x * x - r * .06) for r in (0, .5, 1) for x in np.linspace(-1, 1, 9)]; F_ = [(i * 9 + j, i * 9 + j + 1, i * 9 + j + 10, i * 9 + j + 9) for i in (0, 1) for j in range(8)]; c.add([head + p for p in g_], F_, kc); c.add([head + p - (0, 0, .022) for p in g_], [f_[::-1] for f_ in F_], kc); c.ball(head + (0, -.10, -.10), (.262, .27, .20), 6, 12, 7) if len(mats) > 6 else None
    elif style and not cap and fine:                                                                # other heads of hair
        if style != 'bald': c.ball(head + (0, -.07, .10), {'curly': (.37, .40, .42), 'crop': (.272, .315, .315)}.get(style, (.285, .33, .335)), 3, 18, 10)
        else: c.ball(head + (0, -.10, -.06), (.275, .28, .17), 3, 16, 8)
        if style == 'bun': c.ball(head + (0, -.30, .34), (.17, .17, .16), 3, 12, 7)
        if style == 'pony': c.lathe(head + (0, -.36, .20), head + (.03, -.50, -.62), [(0, .07), (.12, .13), (.6, .11), (1, .04)], 3, 9)
        if style == 'bob': c.lathe(head + (0, -.10, .10), head + (0, -.10, -.36), [(0, .29), (.7, .33), (1, .28)], 3, 16, .95)
        if style == 'long': c.lathe(head + (0, -.16, .06), head + (0, -.25, -.95), [(0, .28), (.5, .30), (.85, .26), (1, .16)], 3, 14, .55)
        if style == 'toque': c.lathe(head + (0, -.03, .07), head + (0, -.03, .20), [(0, .33), (.5, .35), (1, .33)], 3, 18, 1.05); c.ball(head + (0, -.06, .53), (.11, .11, .11), 3, 10, 6)
    elif cap: c.ball(head + (0, -.03, .12), (.285, .345, .31), 3, 10, 6); c.box(head + (0, .38, .10), (.42, .40, .05), 3)
    else: c.ball(head + (0, -.07, .10), (.29, .33, .34), 3, 10, 6); (c.lathe(head + (0, -.18, .05), head + (0, -.24, -.75 * hair), [(0, .27), (.6, .27), (1, .18)], 3, 8, .55) if hair else None)
    if look or nod:
        cl, sl, cn, sn = math.cos(look), math.sin(look), math.cos(nod), math.sin(nod)
        for i_ in range(hv, len(c.V)): q = c.V[i_] - head; q = np.c_[q[:, 0], q[:, 1] * cn + q[:, 2] * sn, -q[:, 1] * sn + q[:, 2] * cn]; c.V[i_] = np.c_[q[:, 0] * cl - q[:, 1] * sl, q[:, 0] * sl + q[:, 1] * cl, q[:, 2]] + head
    if mask: c.ball(head + (0, .12, 0), (.33, .33, .4), 5, 10, 7)
    if glove is not None: g = np.asarray(ha[glove]); c.ball(g + (0, .1, .05), (.36, .2, .42), 5, 8, 6)
    if prop: prop(c)
    return c.fine(name, mats, fine, cap) if fine else c.done(name, mats)
CAPS = {}                                                                          # which of the fans wear a cap
SIT, NFAN = 34, 42                                                                 # fans 0..33 sit, 34..41 stand
POSE = ['lap', 'lean', 'clap', 'phone', 'drink', 'eat', 'talk', 'fold', 'back', 'chin', 'knees', 'tub', 'talk2', 'lap2', 'point', 'up', 'low']
def fanpick(g, k):
    """who sits where: mostly quiet people, few raised arms"""
    w = np.array([dict(lap=10, lean=11, clap=5, phone=6, drink=8, eat=6, talk=8, fold=9, back=6, chin=6, knees=8, tub=6, talk2=7, lap2=9, point=1.6, up=1.0, low=7)[POSE[i % 17]] for i in range(SIT)], float)
    return np.where(g.random(k) < .045, g.integers(SIT, NFAN, k), g.choice(SIT, k, p=w / w.sum()))
def crowdset(mats, seed, fine=False):
    """seated and standing fans, each built, dressed and posed differently"""
    g = np.random.default_rng(seed); S = []; j = lambda s=.06: g.normal(0, s); A = lambda *v: np.array(v, float)
    for i in range(NFAN):
        stand = i >= SIT; b = [.86, 1.0, 1.24, .94, 1.36, 1.08, .9, 1.16][(i * 3 + i // 8) % 8] * g.uniform(.96, 1.04); p = POSE[i % 17] if not stand else ['clap', 'fold', 'drink', 'talk', 'phone', 'up', 'hips', 'point'][i - SIT]; look, nod = j(.22), g.uniform(-.05, .15)
        H = 3.0 if stand else 1.62; ln = {'lean': .95, 'chin': .80, 'low': .62, 'back': -.30, 'phone': .28, 'knees': .30, 'eat': .30}.get(p, g.uniform(-.1, .25)) if not stand else g.uniform(-.05, .12); hip = A(j(.03), -.12, H); tl = g.uniform(1.55, 1.8); sway = {'talk': -.16, 'talk2': .18, 'back': .10}.get(p, j(.06)); up = math.sqrt(max(tl**2 - ln**2, 1)); nk = hip + (sway, ln, up); hd = nk + (sway * .3 + j(.03), .10 + max(ln, 0) * .12, .50); w = .60 * b**.7
        sh = [nk + (-w, 0, -.18), nk + (w, 0, -.18)]; wide = g.uniform(.24, .55); kn = [(-wide, 1.25, 1.75), (wide, 1.25 + j(.08), 1.75)]; an = [(-wide + j(), 1.2 + j(.2), .28), (wide + j(), 1.2 + j(.2), .28)]
        if stand: kn = [(-.26, .02, 1.62), (.26, .05, 1.62)]; an = [(-.32, -.08, .25), (.32, -.05, .25)]
        toe = [np.asarray(a) + (0, .5, 0) for a in an]; pr = None; F = hip + (0, 1.0, .35)
        el = [sh[0] + (-.14, .2, -.84), sh[1] + (.14, .2, -.84)]; ha = [A(-.22, .72, H + .42), A(.22, .72, H + .42)] if not stand else [el[0] + (.1, .55, -.55), el[1] + (-.1, .55, -.55)]                        # hands resting on the legs
        if p == 'lap2': ha = [A(-.10, .62, H + .40), A(.08, .70, H + .46)]; look = g.choice([-.45, .4])
        elif p in ('lean', 'low'): el = [A(-.42, 1.0, 2.12), A(.42, 1.0, 2.12)]; ha = [A(-.10, 1.55, 2.32), A(.10, 1.58, 2.28)]; nod = -.18                                                                          # elbows on the knees
        elif p == 'chin': el = [A(-.42, 1.02, 2.10), A(.40, .98, 2.10)]; ha = [hd + (-.12, .26, -.46), A(-.10, 1.35, 2.15)]; nod = -.08; look = .2
        elif p == 'knees': ha = [A(-wide, 1.18, 2.0), A(wide, 1.18, 2.0)]
        elif p == 'clap': el = [sh[0] + (-.18, .5, -.6), sh[1] + (.18, .5, -.6)]; ha = [A(-.07, el[0][1] + .55, el[0][2] + .55), A(.09, el[0][1] + .55, el[0][2] + .55)]
        elif p == 'phone': el = [sh[0] + (-.08, .3, -.82), sh[1] + (.08, .3, -.82)]; ha = [A(-.12, sh[0][1] + .95, el[0][2] + .1), A(.12, sh[0][1] + .95, el[0][2] + .1)]; h1 = ha[1]; pr = lambda c, h1=h1: c.box(h1 + (-.12, .08, .02), (.24, .05, .44), 5); nod = .55; look = j(.05)
        elif p == 'drink': el = [el[0], sh[1] + (.12, .5, -.58)]; ha = [ha[0], el[1] + (-.25, .42, .42)]; h1 = ha[1]; pr = lambda c, h1=h1: c.lathe(h1 + (0, .12, -.1), h1 + (0, .12, .32), [(0, .11), (1, .15)], 5, 10)
        elif p == 'eat': el = [sh[0] + (-.1, .45, -.62), el[1]]; ha = [hd + (-.05, .42, -.24), ha[1]]; h1 = ha[0]; pr = lambda c, h1=h1: c.limb(h1 + (-.05, .06, .10), h1 + (.30, .08, .12), .075, .075, 5, 8)
        elif p == 'tub': ha = [A(-.27, .85, H + .55), A(.12, .82, H + 1.0)]; pr = lambda c: c.lathe((0, .98, H + .32), (0, .98, H + .95), [(0, .24), (1, .33)], 5, 12)
        elif p in ('talk', 'talk2'): s_ = -1 if p == 'talk' else 1; look = -1.05 * s_; q = 0 if s_ < 0 else 1; el[q] = sh[q] + (s_ * .25, .4, -.6); ha[q] = el[q] + (s_ * .1, .55, .42)                                   # turned to the next seat, a hand out
        elif p == 'fold': el = [sh[0] + (-.15, .45, -.65), sh[1] + (.15, .45, -.65)]; ha = [el[0] + (.45, .35, .1), el[1] + (-.45, .4, .0)]
        elif p == 'back': el = [el[0], sh[1] + (.72, -.05, -.18)]; ha = [ha[0], el[1] + (.62, .12, -.38)]                                                                                                              # an arm over the next chair
        elif p == 'hips': el = [sh[0] + (-.42, -.18, -.78), sh[1] + (.42, -.18, -.78)]; ha = [A(-.42, .0, H + .22), A(.42, .0, H + .22)]
        elif p == 'point': el = [el[0], sh[1] + (.15, .55, .05)]; ha = [ha[0], el[1] + (.05, .75, .25)]
        elif p == 'up': el = [sh[0] + (-.35, .1, .62), sh[1] + (.35, .25, .50)]; ha = [el[0] + (.02, .1, .85), el[1] + (-.12, .3, .78)]
        st = ['', 'short', '', 'bun', '', 'long', 'crop', '', 'pony', '', 'bob', '', 'curly', 'bald', '', 'toque'][(i * 5 + 2) % 16]; cp = st == ''; CAPS[i] = cp or st == 'toque'; slv = (i * 7) % 5 < 2
        S.append(person(f'fan{i}', mats, hip, nk, hd, sh, el, ha, kn, an, toe, cap=cp, hair=(.95 if st == 'long' else .4 if st in ('bob', 'pony') else 0), build=b, prop=pr, n=14 if fine else 7, fine=seed + i + 1 if fine else 0, look=float(look), nod=float(nod), sleeve=slv, style=st, hood=fine and slv and i % 3 == 0))
    return S
def tree(name, seed, leaf, bark, h=34, r=13, n=2600):
    g = np.random.default_rng(seed); c = Clay(); c.lathe((0, 0, 0), (g.normal(0, .8), g.normal(0, .8), h * .55), [(0, h * .032), (.3, h * .022), (1, h * .01)], 0, 7); B = [(g.normal(0, r * .4), g.normal(0, r * .4), h * g.uniform(.45, .84), r * g.uniform(.36, .62)) for _ in range(11)] + [(0, 0, h * .7, r * .65)]
    for x, y, z, q in B[:7]: c.lathe((0, 0, h * .32), (x, y, z), [(0, h * .013), (1, h * .004)], 0, 5)
    V, F = np.concatenate(c.V), c.F; k = g.integers(0, len(B), n); B = np.array(B); d = g.normal(size=(n, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; P = B[k, :3] + d * (B[k, 3] * g.uniform(.72, 1.05, n))[:, None] * (1, 1, .78); u = g.normal(size=(n, 3)) + d * .1; u /= np.linalg.norm(u, axis=1)[:, None]; w = np.cross(u, d + g.normal(0, .5, (n, 3))); w /= np.linalg.norm(w, axis=1)[:, None]; s = g.uniform(.6, 1.25, n)[:, None] * r / 13
    Q = np.stack([P - u * s, P + w * s * .7, P + u * s, P - w * s * .7], 1).reshape(-1, 3); m = len(V); return mesh(name, np.concatenate([V, Q]), F + [tuple(range(m + 4 * i, m + 4 * i + 4)) for i in range(n)], [bark, leaf], mi=[0] * len(F) + [1] * n, link=False)
def spot(p, at, power, size=100, soft=3, col=(1, .95, .87), blend=.6):
    l = bpy.data.lights.new('spot', 'SPOT'); l.energy = power; l.spot_size = math.radians(size); l.spot_blend = blend; l.shadow_soft_size = soft; l.color = col; o = bpy.data.objects.new('spot', l); o.location = p; o.rotation_euler = (Vector(at) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); SC.collection.objects.link(o); return o
def area(p, at, power, sx, sy, col=(1, .8, .55)):
    l = bpy.data.lights.new('area', 'AREA'); l.energy = power; l.shape = 'RECTANGLE'; l.size = sx; l.size_y = sy; l.color = col; o = bpy.data.objects.new('area', l); o.location = p; o.rotation_euler = (Vector(at) - Vector(p)).to_track_quat('-Z', 'Y').to_euler(); SC.collection.objects.link(o); return o
