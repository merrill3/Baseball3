# The noise check's seasons: today's engine as its own build. The same stored seasons under other seeds (each moved half the list on), so that head and build are two draws of one engine and their means are equal.   python3 selfcheck.py SEASONS_DIR 104-127 NEW_DIR ; then rule.js chance RULE --seeds=104-127 --head=today --build=again --dir=NEW_DIR
import sys, os, glob, json, shutil
O, a, D = sys.argv[1:4]; lo, hi = map(int, a.split('-')); s = list(range(lo, hi + 1)); os.makedirs(D)
for i, x in enumerate(s):
    y = s[(i + len(s) // 2 - 1 + (i % 2) * 2) % len(s)]
    for f in glob.glob(f'{O}/today-{x}.*'): shutil.copy(f, D)
    for f in glob.glob(f'{O}/today-{y}.*'):
        j = json.load(open(f)); g = os.path.basename(f).replace(f'today-{y}', f'again-{x}')
        if g == f'again-{x}.json': j['seed'] = type(j['seed'])(x)
        json.dump(j, open(f'{D}/{g}', 'w'))
