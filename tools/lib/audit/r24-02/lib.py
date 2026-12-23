# Shared pieces of R2.4 step 2 (MLB half): loading, qualified pitcher-seasons, the bootstrap over pitchers, season sets.
import json, os, numpy as np, pandas as pd
T = ['FF','SI','FC','SL','ST','CU','CH','FS']
YEARS = [2021, 2022, 2023, 2024, 2025, 2026]
SETS = {'2021-22': [2021, 2022], '2023-26': [2023, 2024, 2025, 2026], '2021-23': [2021, 2022, 2023], '2024-26': [2024, 2025, 2026], '2021-26': YEARS, **{str(y): [y] for y in YEARS}}
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'out')
DRAWS = 400

def load(work, cols=None, years=YEARS):
    L = []
    for y in years:
        d = pd.read_pickle(f'{work}/p{y}.pkl')
        L.append(d if cols is None else d[cols])
    return pd.concat(L, ignore_index=True)

def qualified(d, least=300):
    """pitcher-seasons of 300+ pitches: a frame indexed (y, pitcher) with n, share of each type, role (0 starter, 1 reliever) and hand."""
    u = d.groupby(['y','pitcher','t']).size().unstack(fill_value=0).reindex(columns=range(8), fill_value=0)
    n = u.sum(axis=1); u = u[n >= least]; n = n[u.index]
    g = d.groupby(['y','pitcher'])
    q = pd.DataFrame(u.values / n.values[:, None], index=u.index, columns=T)
    q['n'] = n.values
    q['role'] = np.where(g.start.mean().reindex(u.index) >= 0.5, 0, 1)
    q['hand'] = g.hand.first().reindex(u.index)
    return q

class Boot:
    """400 draws of pitchers, the same for every number; a drawn pitcher brings every season he has."""
    def __init__(self, pitchers, seed=20261223):
        self.ids = np.sort(np.unique(np.asarray(pitchers)))
        rng = np.random.default_rng(seed); P = len(self.ids)
        W = rng.multinomial(P, np.full(P, 1 / P), size=DRAWS).astype(np.float64)
        self.W = np.vstack([np.ones(P), W])        # row 0 is the data itself

    def sums(self, pitcher, years, values, sel_years):
        """pitcher, years: one entry a unit; values: (units, k). Returns (1 + DRAWS, k): weighted sums over the season set."""
        m = np.isin(years, sel_years)
        M = np.zeros((len(self.ids), values.shape[1]))
        np.add.at(M, np.searchsorted(self.ids, pitcher[m]), values[m])
        return self.W @ M

def cell(est, n, scale=1, digits=3, **extra):
    """est: array of 1 + DRAWS values."""
    e = est[0] * scale; b = est[1:] * scale; b = b[np.isfinite(b)]
    r = lambda v: None if not np.isfinite(v) else round(float(v), digits)
    lo, hi = (np.percentile(b, [2.5, 97.5]) if len(b) else (np.nan, np.nan))
    return {'est': r(e), 'lo': r(lo), 'hi': r(hi), 'n': int(n), **extra}

def ratio(S, a, b):
    with np.errstate(all='ignore'):
        return S[:, a] / S[:, b]

def steady(samples, unit=None):
    """samples: dict set -> array of 1 + DRAWS. Sorts a number into steady / moving / step at 2023 (fork.md 11)."""
    a, b = samples['2021-23'], samples['2024-26']
    diff = a[0] - b[0]; se = np.nanstd(a[1:] - b[1:], ddof=1)
    if not np.isfinite(diff) or not np.isfinite(se): return {'class': 'too thin', 'diff': None, 'se': None}
    small = unit in ('use', 'in') and abs(diff) < 0.5
    out = {'diff_old_less_new': round(float(diff), 4), 'se': round(float(se), 4)}
    if abs(diff) <= 2 * se or small:
        out['class'] = 'steady'; return out
    steps = [samples[str(y + 1)][0] - samples[str(y)][0] for y in YEARS[:-1]]
    s = steps[1]; se_s = np.nanstd(samples['2023'][1:] - samples['2022'][1:], ddof=1)
    rule = samples['2023-26'][0] - samples['2021-22'][0]
    at = (np.isfinite(s) and abs(s) == np.nanmax(np.abs(steps)) and abs(s) > 2 * se_s and abs(s) >= 2 / 3 * abs(diff)
          and np.sign(s) == np.sign(rule) and abs(s) >= 2 / 3 * abs(rule))
    out['class'] = 'step at 2023' if at else 'moving'
    return out

def number(boot_fn, n_fn, unit=None, scale=1, digits=3):
    """boot_fn(years) -> array of 1 + DRAWS; n_fn(years) -> n. Returns every season set and the sorting."""
    S = {k: boot_fn(v) for k, v in SETS.items()}
    out = {k: cell(S[k], n_fn(SETS[k]), scale, digits) for k in SETS}
    out['sort'] = steady({k: S[k] * scale for k in SETS}, unit)
    return out

def save(name, obj, text):
    with open(f'{OUT}/{name}.json', 'w') as f: json.dump(obj, f, separators=(',', ':'))
    with open(f'{OUT}/{name}.txt', 'w') as f: f.write(text)
    print(text[:200])

def fmt(c, d=1):
    if c['est'] is None: return '-'
    return f"{c['est']:.{d}f} [{c['lo']:.{d}f}, {c['hi']:.{d}f}] n={c['n']}" + (' THIN' if c.get('thin') else '')
