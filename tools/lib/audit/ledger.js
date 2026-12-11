// The ledger (ratings overhaul packet L1; docs/overhaul/phase1-plan.md section 8.3): reads every tools/lib/audit/out/*.json and
// writes docs/overhaul/ledger.md and tools/lib/audit/ledger.json. No new analysis: every number is copied from a JSON.
'use strict';
const fs = require('fs');
const path = require('path');
const { OUT } = require('./report');

const ROOT = path.join(__dirname, '..', '..', '..');
const MD = path.join(ROOT, 'docs', 'overhaul', 'ledger.md');
const LJSON = path.join(__dirname, 'ledger.json');
const PLAN = path.join(ROOT, 'docs', 'overhaul', 'phase1-plan.md');

// The architect's rulings, read by hand (gate id -> ledger verdict, reason, source). Never parsed from prose.
const RULINGS = {
  'G-HZN.short': ['fail', 'provisional pass by the rule (H1); H4 did not replicate it in 2026 (autocorrelation p 0.030, n 4,192 pitcher-games); no 2-3-innings layer', 'briefs/H1.md and H4.md, architect\'s rulings'],
  'G-HZN.inning': ['fail', 'a consistent fail in both seasons (its 2026 "no" comes only from a failing estimate\'s sign flipping)', 'briefs/H4.md'],
  'G-FORM': ['fail', 'H2 applied the n >= 150 floor to its horizon gates; bat speed meets it (n 282 / 277) and delta-BIC is negative in both seasons (starters too): no Form layer', 'briefs/H2.md'],
  'G-COND': ['fail', 'fails on part (b): a speed state exists (lag-1 excess 0.33 / 0.31) but early speed does not predict later run value (-0.05 [-0.21, 0.11], n 102 pitcher-seasons); Condition only as an optional cosmetic speed state', 'briefs/H2.md'],
  'G-HZN-adj': ['pass', 'passes on fastball speed only (the same speed state); no inning-momentum hook', 'briefs/H2.md'],
  'G-TTO': ['inconclusive', 'stays inconclusive: order and pitch count are nearly collinear, so wOBA cannot size them; no refit of PITCH.familiar or fade; the K mix and xwOBA by order become R2.5 targets', 'briefs/H3.md'],
  'G-ADAPT': ['fail', 'a consistent fail in both seasons; no opposition-adaptation layer', 'briefs/H3.md, H4.md'],
  'P1-parity': ['pass', 'accepted: the meatball 0.29 is stale (Savant\'s data moved)', 'state.md section 139'],
  'G-KN': ['inconclusive', 'too thin to calibrate on (2026: 313 pitches, 2 pitchers at 10 %); the knuckleball is parked. The label "inconclusive" is Claude\'s reading of "too thin"', 'state.md section 139'],
  'G-SOFT': ['fail', 'same verdict; Deception itself is retired by Part 1, so no part of pit.soft stays', 'state.md section 139; briefs/P5.md'],
  'G-STUFF': ['pass', 'same verdict; the target becomes a small negative Stuff-Location r (2026 -0.13 [-0.24, -0.02], n 277)', 'briefs/H4.md'],
};

// The consumer in Phase 2 (step and hook), by gate id or prefix, from each gate's consequence and brief (plan section 3: R2.0-R2.5).
const CONSUMERS = [
  ['A5-parity', 'R2.5: the engine cache is the engine (tooling only)'], ['B1-parity', 'tooling only (cache and tables trusted)'],
  ['B2-def', 'R2.2: count Sq-up Savant\'s way'], ['G-SQ', 'R2.2: bat.square stays, owned by Contact (owner\'s choice)'],
  ['G-RP-barrelCost', 'R2.2: barrelCost, with speedCost'], ['G-RP', 'R2.2: refit SWING.effort, speedCost, barrelCost, twoStrike (Layer 1)'],
  ['G-LAY', 'R2.3: layOff stays a function of Recognition, log5 with Discipline'], ['G-AGG', 'R2.2: GEN.aggLean > 0'],
  ['B4-SWPATH', 'R2.2: Swing path payoffs (the owner\'s call)'], ['G-E2-CONTACT', 'R2.4: generation links GEN.hitLinks (not Contact\'s physics)'],
  ['G-E2-LAUNCH', 'R2.2: Launch (no stage flagged; la_sd value is a target)'], ['G-HZN-adj', 'Phase 3: optional speed state only; no inning-momentum hook'],
  ['G-HZN', 'R2.5: horizon ladder target; no new mechanism'], ['G-COND', 'Phase 3: optional cosmetic speed state'], ['G-FORM', 'none (no Form layer)'],
  ['G-TTO', 'R2.5: K-mix and xwOBA by order targets; no refit'], ['G-ADAPT', 'none (no League Exposure scalar)'], ['P1-parity', 'tooling only'],
  ['G-KN', 'R2.4: knuckleball left out of generation (parked)'], ['G-READ', 'R2.3: Gate 1 reproduces the pitcher spread (target)'],
  ['G-MOV', 'R2.1: spin capacity plus per-pitch Mastery (structure B)'], ['G-SLOT', 'R2.4: no rarity term in the overall; slot joint distributions'],
  ['G-SCAT', 'R2.3: one Command scatter, not three steps'], ['G-AIM', 'R2.3: hidden zone-intent scalar'], ['G-SOFT', 'R2.3: pit.soft removed; exit speed emerges'],
  ['G-SHAPE', 'R2.1: shape (the owner kept it as a hidden tilt)'], ['G-VELO-engine', 'R2.1: re-size Velocity\'s whiff effect'], ['G-VELO', 'R2.1: size Velocity to targets P6.*'],
  ['G-SEP', 'R2.3: fastball-speed term for secondaries'], ['G-MIRROR', 'R2.5: no interaction hook; targets L2.mirror.*'], ['X1-placebo', 'method check (X1)'],
  ['X2-sane', 'method check (X2)'], ['G-STUFF', 'R2.5: Stuff/Location engine check'], ['G-VAA', 'R2.3: additive effects, no interaction'],
  ['G-PLAT', 'R2.3: platoon from break side'], ['G-AIR', 'R2.1: air density on pitch movement'], ['G-STRETCH', 'R2.3: runners-in-scoring-position fastball share rule'],
  ['G-SYN', 'R2.3: synergy pairs retired'], ['X4-SWPATH', 'R2.4: Swing path (Lift) sizing'],
];
const consumer = (id) => { const c = CONSUMERS.find(([k]) => id === k || id.startsWith(k + '.') || id.startsWith(k + '-')); return c ? c[1] : '?'; };

const cell = (s) => String(s).replace(/\|/g, '/').replace(/\s+/g, ' ');
const short = (s, k) => (s.length > (k || 70) ? s.slice(0, (k || 70) - 1) + '…' : s);
const ci = (c) => (Array.isArray(c) ? ` [${c[0]}, ${c[1]}]` : '');
const fmt = (v, c, n) => (v !== null && typeof v === 'object' ? short(JSON.stringify(v)) : String(v) + ci(c)) + (n !== undefined ? ` (n ${n})` : '');

function value2026(g) {
  const r = g.replicated;
  if (r && typeof r === 'object' && !Array.isArray(r)) {
    if (r.value !== undefined) return fmt(r.value, r.ci, r.n) + (r.verdict_2026 ? ' → ' + r.verdict_2026 : '');
    if (r.reason) return 'none: ' + short(r.reason, 90);
  }
  const keys = ['value_2026', 'ci_2026', 'class', 'verdict2026', 'worth_2026', 'sb_2026'].filter((k) => g[k] !== undefined);
  if (keys.length) return short(keys.map((k) => k + ' ' + JSON.stringify(g[k])).join('; '), 90);
  if (r) return short(JSON.stringify(r), 90);
  return 'not in the JSON';
}

function build() {
  const gates = [], targets = [];
  for (const f of fs.readdirSync(OUT).filter((x) => x.endsWith('.json')).sort()) {
    const j = JSON.parse(fs.readFileSync(path.join(OUT, f), 'utf8'));
    for (const g of j.gates) {
      const r = RULINGS[g.id];
      gates.push({ packet: j.packet, id: g.id, rule: short(g.rule || g.question || '', 140), y2025: fmt(g.value, g.ci, g.n), y2026: value2026(g), frozen: g.verdict,
        ledger: r ? r[0] : g.verdict, reason: r && (r[0] !== g.verdict || r[1]) ? r[1] : '', source: r ? r[2] : '', consumer: consumer(g.id) });
    }
    for (const t of j.targets) {
      const k = ['value', 'slope', 'mean', 'p', 'per', 'var', 'table'].find((x) => t[x] !== undefined);
      targets.push({ id: t.id, layer: t.layer, stat: short(t.stat || '', 80), value: k ? (k === 'table' ? '(table)' : fmt(t[k], t.ci)) : '—', n: t.n !== undefined ? t.n : null, packet: j.packet });
    }
  }
  const plan = fs.readFileSync(PLAN, 'utf8').split('### 4.4')[1].split('## 5.')[0];
  const base = [].concat(...plan.split('\n').filter((l) => /^\| G-/.test(l)).map((l) => l.split('|')[1].split(',').map((s) => s.trim())));
  const match = (id, b) => id === b || id.startsWith(b + '.') || id.startsWith(b + '-');
  const counts = {};
  gates.forEach((g) => { counts[g.ledger] = (counts[g.ledger] || 0) + 1; });
  return { schema: 'b3-ledger/1', counts, gates, targets, plan44: base,
    missing_from_json: base.filter((b) => !gates.some((g) => match(g.id, b))), not_in_44: gates.filter((g) => !base.some((b) => match(g.id, b))).map((g) => g.id) };
}

function render(L) {
  const T = (rows) => rows.map((r) => '| ' + r.map(cell).join(' | ') + ' |').join('\n');
  const diff = L.gates.filter((g) => g.ledger !== g.frozen);
  const inc = L.gates.filter((g) => g.ledger === 'inconclusive');
  return `# The ledger (Phase 1 → the spec)

Written by \`node tools/audit.js ledger\` from \`tools/lib/audit/out/*.json\`; do not edit by hand. The **frozen verdict** is the gate's rule applied as pre-registered; the **ledger verdict** is the frozen one unless an architect's ruling reads it otherwise (the small table in \`tools/lib/audit/ledger.js\`). Every number carries its n.

**Counts by ledger verdict (${L.gates.length} gates):** ${Object.keys(L.counts).sort().map((k) => `${k} ${L.counts[k]}`).join(', ')}. Ledger differs from frozen on ${diff.length}: ${diff.map((g) => `${g.id} (${g.frozen} → ${g.ledger})`).join(', ')}.

**Inconclusive (the spec must say so wherever it leans on one):** ${inc.map((g) => g.id).join(', ')}.

**Against plan section 4.4's table:** gates with no JSON row: ${L.missing_from_json.join(', ') || 'none'}. JSON gates not in 4.4 (plumbing checks and packet-owned gates): ${L.not_in_44.join(', ') || 'none'}.

## Gates

| Packet | Gate | Rule | 2025 | 2026 | Frozen | Ledger | Why it differs, or the ruling | Phase 2 consumer |
|---|---|---|---|---|---|---|---|---|
${T(L.gates.map((g) => [g.packet, g.id, g.rule, g.y2025, g.y2026, g.frozen, g.ledger === g.frozen ? g.ledger : '**' + g.ledger + '**', g.reason ? g.reason + ' (' + g.source + ')' : '', g.consumer]))}

## Targets (Layers 1–3; ${L.targets.length})

| Target | Layer | Stat | Value | n | Packet |
|---|---|---|---|---|---|
${T(L.targets.map((t) => [t.id, t.layer, t.stat, t.value, t.n === null ? 'none in the JSON' : t.n, t.packet]))}

## Claude's defaults (this file)
- The ledger verdict of G-KN is "inconclusive" (the state.md ruling says only "too thin to calibrate on").
- A ruling that agrees with the frozen verdict is still listed in the "Why" column when it adds a reading the spec needs (G-HZN.inning, G-HZN-adj, G-TTO, G-ADAPT, G-SOFT, G-STUFF).
- The consumer column is one hand-keyed line per gate (code table), from each gate's consequence and brief; "tooling only" marks plumbing checks.
- Rule text is cut at 140 characters, values at 70; the JSONs hold the full text.
- Targets show their first of value, slope, mean, p, per, var, table; a table target prints "(table)".
`;
}

function check() {
  const probs = [];
  if (!fs.existsSync(LJSON)) return ['tools/lib/audit/ledger.json is missing (run node tools/audit.js ledger)'];
  const L = JSON.parse(fs.readFileSync(LJSON, 'utf8'));
  const ids = new Set(L.gates.map((g) => g.id));
  for (const f of fs.readdirSync(OUT).filter((x) => x.endsWith('.json'))) {
    for (const g of JSON.parse(fs.readFileSync(path.join(OUT, f), 'utf8')).gates) if (!ids.has(g.id)) probs.push('ledger.json lacks gate ' + g.id);
  }
  return probs;
}

function run() {
  const L = build();
  fs.writeFileSync(LJSON, JSON.stringify(L, null, 1) + '\n');
  fs.writeFileSync(MD, render(L));
  console.log(`ledger: ${L.gates.length} gates (${JSON.stringify(L.counts)}), ${L.targets.length} targets; missing from JSON: ${L.missing_from_json.join(', ') || 'none'}; not in 4.4: ${L.not_in_44.join(', ')}`);
}

module.exports = { build, check, run, RULINGS };
