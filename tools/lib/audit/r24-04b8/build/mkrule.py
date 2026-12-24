# Writes the build's rule.json from the fourth trial's: every one of the 252 judged lines stays byte for byte (it stops if one doesn't). Changed: the title, the note, the seeds, the seasons' folder, and two script guards, as the brief sets them (docs/overhaul/r24/04b8-build.md; 488a): the ladders, and the season test one seed at a time.
#   python3 mkrule.py     from the repo's root
import json, os
H = os.path.dirname(os.path.abspath(__file__)); t = open(H + '/../trial4/rule.json').read(); old = json.loads(t); L = t.split('\n'); D = 'tools/lib/audit/r24-04b8/build'
def swap(a, b): global t; assert t.count(a) == 1, (t.count(a), a); t = t.replace(a, b)
def line(i, **new):  # one script guard, its line written again
    x = [l for l in L if l.strip().startswith('{"id": "%s",' % i)]; assert len(x) == 1; o = json.loads(x[0].strip().rstrip(',')); assert 'script' in o; o.update(new); swap(x[0], x[0][:len(x[0]) - len(x[0].lstrip())] + json.dumps(o, ensure_ascii=False) + (',' if x[0].rstrip().endswith(',') else ''))
swap(json.dumps(old['title'], ensure_ascii=False), json.dumps('Swings by pitch type and misses by strikes: the build', ensure_ascii=False))
swap(json.dumps(old['note'], ensure_ascii=False), json.dumps("The build's rule (docs/overhaul/r24/04b8-build.md): the fourth trial's 252 judged lines as they stand (mkrule.py checks it), on the build's judge seeds 281-304, read once. The ladder guard was changed before the first judge season (488, 488a). $HEAD is a copy of the engine before the build, 41a7cf741c53.", ensure_ascii=False))
swap('"305-328"', '"281-304"'); swap('"79-90, 97-99, 281-304"', '"79-90, 97-99"'); swap('r24-04b8/trial4/out/seasons', 'r24-04b8/build/out/seasons')
line('g ladders', what="both ladders on seed 58, --skip-time: every row equal to the rehearsal's (trial4/out/guards/bat.json, pitch.json), and against step 4's base (r24-04/base-r24c.json) 0 values outside beyond the 24 named in 482c and the 17 named in 488", script='tools/lib/audit/r24-04/ladders.sh . OUT; node %s/ladders.js OUT' % D, smoke='node %s/ladders.js tools/lib/audit/r24-04b8/trial4/out/guards' % D)
line('g seasontest', what='seeds 1 to 3 pass, the 90 s cap read one at a time')
new = json.loads(t); a, b = [[x for x in r['lines'] if 'script' not in x] for r in (old, new)]; assert a == b and len(a) == 252 and len(new['lines']) == len(old['lines']) == 260 and new['levers'] == old['levers'] and new['reader'] == old['reader']
kept = [x for x in old['lines'] if 'script' in x and x['id'] not in ('g ladders', 'g seasontest')]; assert all(x in new['lines'] for x in kept)
open(H + '/rule.json', 'w').write(t); print('252 judged lines unchanged, 2 of 8 script guards rewritten')
