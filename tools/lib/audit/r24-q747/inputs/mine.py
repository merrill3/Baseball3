# Reviewer's OWN parse of Retrosheet event files (independent of the session's retro.py / lib645.parse).
#   python3 -I -B mine.py SEASONS_DIR OUT.pkl      Counts only are ever printed.
import sys, os, re, glob, pickle, collections

ADV = re.compile(r'^([B123])([-X])([123H])((?:\(.*\))?)$')

def split_head(head):
    """basic event and modifiers; a slash inside brackets does not cut"""
    parts = []; cur = ''; depth = 0
    for ch in head:
        if ch == '(': depth += 1
        elif ch == ')': depth -= 1
        if ch == '/' and depth == 0: parts.append(cur); cur = ''
        else: cur += ch
    parts.append(cur)
    return parts[0], parts[1:]

def groups(s): return re.findall(r'\(([^()]*)\)', s)

def is_err(g): return re.search(r'E\d', g) is not None
def is_putout(g): return re.fullmatch(r'\d+(?:/.*)?', g) is not None   # fielders only: a real putout

def running(ev, end):
    """stolen bases, caught stealing, pickoffs inside a basic event (may be several, ';')"""
    for e in ev.split(';'):
        m = re.match(r'^(SB|CS|POCS)([23H])(.*)$', e)
        if m:
            kind, b, rest = m.groups(); to = 4 if b == 'H' else int(b); frm = to - 1
            if kind == 'SB': end[frm] = to
            else: end[frm] = to if any(is_err(g) for g in groups(rest)) else 0
            continue
        m = re.match(r'^PO([123])(.*)$', e)
        if m:
            if not any(is_err(g) for g in groups(m.group(2))): end[int(m.group(1))] = 0
            continue
        if re.match(r'^(WP|PB|BK|DI|OA|NP|FLE\d|E\d)', e): continue
        raise ValueError('run:' + e[:4])

def one_play(ev, occ):
    """ends {start base: 0 out, 1..4}, batter end (None: still batting; 0 out; 1..4)"""
    ev = re.sub(r'[!?#]', '', ev)
    head, _, av = ev.partition('.')
    basic, mods = split_head(head)
    end = {b: b for b in occ}; bat = None
    if re.match(r'^(SB|CS|PO|WP|PB|BK|DI|OA|NP|FLE)', basic): running(basic, end)
    elif basic.startswith('K'):
        a, _, x = basic.partition('+'); bat = 0
        if x: running(x, end)
    elif re.match(r'^(IW|I|W)(\+|$)', basic):
        bat = 1; x = basic.partition('+')[2]
        if x: running(x, end)
    elif re.match(r'^(HP|C)$', basic): bat = 1
    elif re.match(r'^(HR|H)\d*$', basic):
        bat = 4
        for b in end: end[b] = 4
    elif re.match(r'^S\d*$', basic): bat = 1
    elif re.match(r'^(DGR|D)\d*$', basic): bat = 2
    elif re.match(r'^T\d*$', basic): bat = 3
    elif re.match(r'^FC\d?$', basic): bat = 1
    elif re.match(r'^\d*E\d$', basic): bat = 1
    elif re.match(r'^\d', basic):
        # fielded out(s): segments of fielders, each maybe closed by (runner)
        segs = re.findall(r'(\d+(?:E\d)?)(?:\(([B123])\))?', basic)
        bat = 1
        for f, w in segs:
            if w == 'B': bat = 0
            elif w and 'E' not in f: end[int(w)] = 0
        lastf, lastw = segs[-1]
        if not lastw and 'E' not in lastf: bat = 0
    else: raise ValueError('basic:' + basic[:4])
    explicit = set()
    for a in filter(None, av.split(';')):
        m = ADV.match(a)
        if not m: raise ValueError('adv')
        who, kind, to, rest = m.groups(); to = 4 if to == 'H' else int(to); gs = groups(rest)
        out = kind == 'X' and not (any(is_err(g) for g in gs) and not any(is_putout(g) for g in gs))
        if who == 'B': bat = 0 if out else to
        else: end[int(who)] = 0 if out else to; explicit.add(int(who))
    # forced runners whose move is not written (walks and the like, force plays with the batter safe)
    if bat and bat < 4:
        taken = {bat}
        for r in sorted(end):
            while 0 < end[r] < 4 and end[r] in taken: end[r] += 1
            if 0 < end[r] < 4: taken.add(end[r])
    return end, bat, basic, mods, av

def read(folder):
    rows = []; bad = collections.Counter()
    for y in (2024, 2025, 2026):
        for f in sorted(glob.glob(os.path.join(folder, str(y), '*.EV?'))):
            gid = None; cur = None; occ = set(); outs = 0; gtype = 'regular'; pend = None
            for L in open(f, encoding='latin-1'):
                c = L.rstrip('\r\n').split(',')
                if c[0] == 'id': gid = c[1]; cur = None; gtype = 'regular'; pend = None
                elif c[0] == 'info' and len(c) > 2 and c[1] == 'gametype': gtype = c[2]
                elif c[0] == 'radj': pend = int(c[2])
                elif c[0] == 'play':
                    inn, half = int(c[1]), int(c[2]); pit = c[5]; ev = ','.join(c[6:])
                    if (inn, half) != cur: cur = (inn, half); occ = set(); outs = 0
                    if pend: occ.add(pend); pend = None
                    if ev == 'NP': continue
                    try: end, bat, basic, mods, av = one_play(ev, occ)
                    except ValueError as e:
                        bad[str(e)] += 1; continue
                    made = sum(v == 0 for v in end.values()) + (bat == 0)
                    rows.append((y, gid, gtype, inn, half, frozenset(occ), outs, dict(end), bat, made, basic, mods, av, pit))
                    occ = {v for v in list(end.values()) + ([bat] if bat else []) if v and v < 4}; outs += made
    return rows, bad

if __name__ == '__main__':
    rows, bad = read(sys.argv[1])
    pickle.dump(rows, open(sys.argv[2], 'wb'))
    reg = [r for r in rows if r[2] == 'regular']
    print('plays', len(rows), 'regular', len(reg), 'not read', sum(bad.values()), dict(bad))
    g = collections.Counter((r[0]) for r in {(r[0], r[1]) for r in reg}); print('regular games by year', dict(g))
    ends = collections.Counter(); last = {}
    for r in reg: last[(r[1], r[3], r[4])] = r[6] + r[9]
    print('outs at the end of a half', dict(collections.Counter(last.values())))
