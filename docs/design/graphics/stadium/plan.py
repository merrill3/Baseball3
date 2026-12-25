# A park's plan in feet: home plate's back tip at 0,0; center field +y; right field +x; spray in degrees from center, + toward right.
# Everything comes from parks/shapes.json (fence, walls) and stadium/parks/ID.json (choices). No Blender here.
import json, math, os, numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); R2 = math.sqrt(.5)
RULES = dict(base=90.0, second=127 + 3.375 / 12, rubber=60.5, mound_c=59.0, mound_r=9.0, mound_h=10 / 12, grass=95.0, circle=13.0, cut=13.0, base_w=1.5)
def rgb(h): return tuple(int(h[i:i + 2], 16) / 255 for i in (1, 3, 5))
def lin(h):
    c = np.array(rgb(h) if isinstance(h, str) else h); return tuple(np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4))
def pol(s, r): return (r * math.sin(math.radians(s)), r * math.cos(math.radians(s)))
def smooth(P, step=1.0, k=60):
    """a smooth line through the points (centripetal enough for our spacing), one point every `step` feet"""
    P = np.asarray(P, float); Q = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(Q) - 2):
        a, b, c, d = Q[i - 1:i + 3]; L = np.linalg.norm(c - b); m1 = (c - a) * L / (np.linalg.norm(c - b) + np.linalg.norm(b - a)); m2 = (d - b) * L / (np.linalg.norm(d - c) + np.linalg.norm(c - b))
        t = np.linspace(0, 1, k, endpoint=False)[:, None]; out.append((2 * t**3 - 3 * t**2 + 1) * b + (t**3 - 2 * t**2 + t) * m1 + (-2 * t**3 + 3 * t**2) * c + (t**3 - t**2) * m2)
    return resample(np.vstack(out + [P[-1:]]), step)
def resample(P, step):
    P = np.asarray(P, float); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(P, axis=0), axis=1))]; n = max(2, int(round(s[-1] / step)) + 1); t = np.linspace(0, s[-1], n)
    return np.c_[np.interp(t, s, P[:, 0]), np.interp(t, s, P[:, 1])]
class Line:
    """a line on the ground with outward normals: at(t, d) is the point t (0..1) along it and d feet behind it"""
    def __init__(self, P, step=1.0, flip=False, blur=9):
        self.P = resample(P, step); T = np.gradient(self.P, axis=0); T /= np.linalg.norm(T, axis=1)[:, None]; N = np.c_[-T[:, 1], T[:, 0]] * (-1 if flip else 1)
        if blur > 1:
            k = np.ones(blur) / blur; N = np.c_[[np.convolve(np.pad(N[:, i], blur // 2, 'edge'), k, 'valid') for i in (0, 1)]].T; N /= np.linalg.norm(N, axis=1)[:, None]
        self.N = N; self.s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(self.P, axis=0), axis=1))]; self.L = self.s[-1]
    def pn(self, t):
        q = np.asarray(t) * self.L; P = np.stack([np.interp(q, self.s, self.P[:, i]) for i in (0, 1)], -1); N = np.stack([np.interp(q, self.s, self.N[:, i]) for i in (0, 1)], -1); return P, N / np.linalg.norm(N, axis=-1, keepdims=True)
    def at(self, t, d): P, N = self.pn(t); return P + N * np.asarray(d)[..., None] if np.ndim(d) else P + N * d
class Plan:
    def __init__(self, pid):
        S = json.load(open(HERE + '/../parks/shapes.json'))['parks']; self.shape = S[pid] if isinstance(S, dict) else [p for p in S if p['id'] == pid][0]
        self.c = json.load(open(f'{HERE}/parks/{pid}.json')); self.id = pid; f = self.c['front']; c = R2
        L = [(-s * c - d * c, s * c - d * c) for s, d in f['left']] + [tuple(p) for p in f['back']] + [(s * c + d * c, s * c - d * c) for s, d in f['right']]
        self.front = Line(smooth(L), flip=True); self.F = np.array(self.shape['fence'], float); W = self.shape['wall']; self.W = np.array(W if isinstance(W, list) else [[-45, W], [45, W]], float)
    def fence(self, s):
        """feet to the fence along a spray angle: straight walls between the data's points"""
        s = np.asarray(s, float); i = np.clip(np.searchsorted(self.F[:, 0], s, 'right') - 1, 0, len(self.F) - 2); a, b = self.F[i], self.F[i + 1]
        pa = np.stack(pol_a(a[..., 0], a[..., 1]), -1); pb = np.stack(pol_a(b[..., 0], b[..., 1]), -1); u = np.stack(pol_a(s, 1.0), -1); e = pb - pa
        return (pa[..., 0] * e[..., 1] - pa[..., 1] * e[..., 0]) / (u[..., 0] * e[..., 1] - u[..., 1] * e[..., 0])
    def wall(self, s): return np.interp(s, self.W[:, 0], self.W[:, 1])
    def fence_xy(self, s): return np.stack(pol_a(np.asarray(s, float), self.fence(s)), -1)
    def giant(self):
        """the tallest stretch: from its pole end A to its corner B"""
        k = self.W[:, 1] >= self.W[:, 1].max() - .01; s0, s1 = self.W[k, 0].min(), self.W[k, 0].max()
        i = np.argmax(np.abs(np.diff(self.F[:, 1]))); s1 = self.F[i, 0] if abs(self.F[i, 0] - s1) < 1.5 else s1
        return np.array(pol(s0, self.F[0, 1])), np.array(pol(s1, float(self.F[i, 1])))
def pol_a(s, r): a = np.radians(s); return r * np.sin(a), r * np.cos(a)
