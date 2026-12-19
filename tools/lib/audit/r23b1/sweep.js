'use strict';
// R2.3b1 (state.md 328; report 327): each candidate bullpen lever alone, then the combinations the rule below allows. Usage:
//   node tools/lib/audit/r23b1/sweep.js run NAME[,NAME...] [--seeds=1,2,3] [--jobs=4]   (NAME = a file in tweaks/, or 'head';
//                                                                                     a+b plays a and b together)
//   node tools/lib/audit/r23b1/sweep.js judge [--mlb=out/mlb.json]                   (reads out/runs/, prints and writes out/judge.json)
// Each point is engine.js on seeds 1-3 with B3_TWEAK = tweaks/set.js (B3B1_SET = the names). Nothing in js/ or tune.js changes.
//
// THE PRE-SET RULE (written before any sweep number, and before the head's or MLB's tables were read; Claude's defaults):
// - The target is MLB's rank curve: the 2024-2026 pooled mean relief innings at ranks 1-8 (mlb.js, measures.js (a)).
// - Each rank's band = the largest of (i) the range of MLB's three seasons' means at that rank, (ii) 2 x the head's seed-to-seed
//   SD of that rank's mean (seeds 1-3, and 4-6 when run), (iii) 3 innings. The spread rule of the charter (5.6): bands come from
//   MLB or the engine's own noise, never narrower.
// - A point PASSES when, on seeds 1-3 pooled:
//     R1  every rank 1-8 sits within its band of MLB's mean;
//     R2  the busiest reliever of at least 5 of the 6 league-seasons sits in 60-80 innings (DESIGN.md section 8's target);
//     R3  the starters are held: on each seed, innings a start within +-0.10 and pitches a start within +-1.5 of the head's on the
//         same seed (the starters' lines are a gate here, state.md 328);
//     R4  runs 4.3-4.6 a team-game on each seed (the packets' gate).
// - The distance D = the root mean square over ranks 1-8 of (engine - MLB) / band; it orders points that fail.
// - The procedure: every lever alone at two points (tweaks/). Points that keep R3 and R4 and lower D below the head's, best first,
//   are combined greedily (a lever's better point added while D falls, at most 4 levers), each combination played on seeds 1-3.
//   The NAMED SET is the first combination, fewest levers first, that passes R1-R4. Levers that are owner's choices (staff.REST.pen
//   and REST.inRow, DESIGN.md section 8's rest rules) are measured and reported but never put in the named set. If no combination
//   passes, the closest (lowest D among those keeping R3 and R4) is reported with the parts it fails, and nothing is named.
const fs = require('fs');
const path = require('path');
const { spawn } = require('child_process');
const M = require(path.join(__dirname, 'measures'));
const OUT = path.join(__dirname, 'out', 'runs');
const OWNER = ['pen-strict', 'pen-loose', 'inrow1'];
function arg(k, d) { const a = process.argv.find((s) => s.startsWith('--' + k + '=')); return a ? a.slice(k.length + 3) : d; }

function runOne(name, seed) {
  return new Promise((res, rej) => {
    const f = path.join(OUT, name + '-s' + seed + '.json');
    if (fs.existsSync(f)) return res(f);
    const env = Object.assign({}, process.env);
    if (name !== 'head') { env.B3_TWEAK = path.join(__dirname, 'tweaks', 'set.js'); env.B3B1_SET = name.split('+').join(','); }
    else { delete env.B3_TWEAK; delete env.B3B1_SET; }
    const p = spawn(process.execPath, [path.join(__dirname, 'engine.js'), '--seed=' + seed, '--json=' + f], { env, stdio: ['ignore', 'pipe', 'inherit'] });
    let o = ''; p.stdout.on('data', (d) => { o += d; });
    p.on('close', (c) => (c === 0 ? (console.log(name + ' s' + seed + ' ' + o.trim().slice(0, 160)), res(f)) : rej(new Error(name + ' s' + seed + ' exit ' + c))));
  });
}

async function run(names, seeds, jobs) {
  fs.mkdirSync(OUT, { recursive: true });
  const q = [];
  for (const n of names) for (const s of seeds) q.push([n, s]);
  const work = async () => { while (q.length) { const [n, s] = q.shift(); await runOne(n, s); } };
  await Promise.all(Array.from({ length: jobs }, work));
}

function point(name, seeds) {
  const R = seeds.map((s) => { const f = path.join(OUT, name + '-s' + s + '.json'); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; });
  if (R.some((x) => !x)) return null;
  const ranks = [];
  for (let r = 0; r < 8; r++) ranks.push(M.mean(R.map((x) => x.tables.ranks.rows[r].ip)));
  return { name, R, ranks, busiest: [].concat(...R.map((x) => x.tables.ranks.busiest)) };
}

function judge(mlbFile) {
  const mlb = JSON.parse(fs.readFileSync(mlbFile, 'utf8'));
  const target = mlb.pooled.ranks.rows.map((x) => x.ip);
  const yrs = Object.values(mlb.bySeason).map((t) => t.ranks.rows.map((x) => x.ip));
  const headSeeds = ['1', '2', '3', '4', '5', '6'].filter((s) => fs.existsSync(path.join(OUT, 'head-s' + s + '.json')));
  const H = headSeeds.map((s) => JSON.parse(fs.readFileSync(path.join(OUT, 'head-s' + s + '.json'), 'utf8')));
  const band = target.map((t, r) => Math.max(Math.max(...yrs.map((y) => y[r])) - Math.min(...yrs.map((y) => y[r])), 2 * M.sd(H.map((h) => h.tables.ranks.rows[r].ip)), 3));
  const head = point('head', ['1', '2', '3']);
  const names = [...new Set(fs.readdirSync(OUT).map((f) => f.replace(/-s\d+\.json$/, '')))].sort();
  const rows = [];
  for (const n of names) {
    const p = point(n, ['1', '2', '3']);
    if (!p) continue;
    const z = p.ranks.map((x, r) => (x - target[r]) / band[r]);
    const D = Math.sqrt(M.mean(z.map((x) => x * x)));
    const R1 = z.every((x) => Math.abs(x) <= 1);
    const R2 = p.busiest.filter((b) => b.ip >= 60 && b.ip <= 80).length >= 5;
    const R3 = p.R.every((x, i) => Math.abs(x.line.starter_ip_per_start - head.R[i].line.starter_ip_per_start) <= 0.10 &&
      Math.abs(x.line.starter_pitches_per_start - head.R[i].line.starter_pitches_per_start) <= 1.5);
    const R4 = p.R.every((x) => x.line.runs_per_team_game >= 4.3 && x.line.runs_per_team_game <= 4.6);
    const L = (k) => +M.mean(p.R.map((x) => x.line[k])).toFixed(3);
    rows.push({ name: n, owner: n.split('+').some((x) => OWNER.includes(x)), D: +D.toFixed(3), R1, R2, R3, R4, pass: R1 && R2 && R3 && R4,
      ranks: p.ranks.map((x) => +x.toFixed(1)), busiest: p.busiest.map((b) => b.ip), most_g: p.busiest.map((b) => b.g),
      starter_ip: p.R.map((x) => +x.line.starter_ip_per_start.toFixed(2)), starter_p: p.R.map((x) => +x.line.starter_pitches_per_start.toFixed(1)),
      runs: p.R.map((x) => +x.line.runs_per_team_game.toFixed(2)), reliever_era: L('reliever_era'), starter_era: L('starter_era'),
      reserve_share: L('reserve_relief_ip_share_pct'), relievers_used: +M.mean(p.R.map((x) => x.tables.ranks.relievers_used)).toFixed(1),
      b2b_pct: +M.mean(p.R.map((x) => x.tables.rest.all.b2b_pct)).toFixed(1), three_in_four_pct: +M.mean(p.R.map((x) => x.tables.rest.all.three_in_four_pct)).toFixed(1),
      four_outs_pct: +M.mean(p.R.map((x) => x.tables.role.multi_all.four_outs_pct)).toFixed(1) });
  }
  rows.sort((a, b) => a.D - b.D);
  const out = { target: target.map((x) => +x.toFixed(1)), band: band.map((x) => +x.toFixed(1)), headSeeds, rows };
  fs.writeFileSync(path.join(__dirname, 'out', 'judge.json'), JSON.stringify(out, null, 1));
  console.log('MLB ranks 1-8 ' + out.target.join(' ') + '  band ' + out.band.join(' '));
  for (const r of rows) console.log((r.pass ? 'PASS ' : '     ') + (r.owner ? '(owner) ' : '') + r.name.padEnd(28) + ' D ' + r.D.toFixed(2) + ' R1' + +r.R1 + ' R2' + +r.R2 + ' R3' + +r.R3 + ' R4' + +r.R4 +
    '  ranks ' + r.ranks.join(' ') + '  busiest ' + r.busiest.join('/') + '  SP ' + r.starter_ip.join('/') + ' ip ' + r.starter_p.join('/') + ' p  runs ' + r.runs.join('/') + '  RP ERA ' + r.reliever_era.toFixed(2));
  return out;
}

if (require.main === module) {
  const cmd = process.argv[2];
  if (cmd === 'run') run(process.argv[3].split(','), arg('seeds', '1,2,3').split(','), Number(arg('jobs', '4'))).catch((e) => { console.error(e); process.exit(1); });
  else if (cmd === 'judge') judge(arg('mlb', path.join(__dirname, 'out', 'mlb.json')));
  else { console.error('usage: sweep.js run NAMES | judge'); process.exit(2); }
}
