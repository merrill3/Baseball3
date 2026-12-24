# Writes the fourth trial's rule.json from the second's: every line as it is, byte for byte; only the title, the note, the fitting seeds, the folder of seasons and two levers' names are new.   python3 mkrule4.py
import json, os
H = os.path.dirname(os.path.abspath(__file__)); s = open(H + '/../trial2/rule.json').read(); cut = s.index('"lines": ['); a, b = s[:cut], s[cut:]; end = b.rindex('\n ]'); lines = b[:end]
def sub(x, y):
    global a, b
    n = a.count(x) + b.count(x); assert n == 1, (x, n); a, b = a.replace(x, y), b.replace(x, y)
sub(': the second trial"', ': the fourth trial"'); sub('trial2/plan.md is the plan it was written from.', "trial4/plan.md is the plan; every line is the second trial's (trial2/rule.json, trial2/plan.md).")
sub('"SWING.twoStrike": ', '"SWING.noStrike": {\n   "new": true,\n   "for": "the share of a hitter\'s spread with no strikes (today 1)"\n  },\n  "CPU.pitch.zoneType": "cutters\' lean toward the zone (today 0.0394); no other type moves",\n  "SWING.twoStrike": ')
sub('"fit": "104-115"', '"fit": "104-127"'); sub('trial2/out/seasons', 'trial4/out/seasons')
A, B = json.loads(s), json.loads(a + b); assert lines == b[:len(lines)] and A['lines'] == B['lines'] and A['seeds']['judge'] == B['seeds']['judge'] == '305-328' and A['reader'] == B['reader'] and '281-304' in B['seeds']['reserved']; open(H + '/rule.json', 'w').write(a + b); print(len(B['lines']), 'lines, all as in the second trial; seeds', B['seeds'])
