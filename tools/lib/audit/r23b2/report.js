'use strict';
// R2.3b2 (phase2-r23.md 6.3 item 1s; state.md 349, 353; report 350): reads out/mlb-apps.json and out/runs/*.json, prints and writes the
// tables. Usage:
//   node tools/lib/audit/r23b2/report.js tables                  (MLB against the head: seeds 25-30 pooled, and 1-3 beside; out/tables.md/.json)
//   node tools/lib/audit/r23b2/report.js points NAME[,NAME...]   (each point's headline row and the pre-set rule; out/points.md/.json)
//
// THE PRE-SET RULE (written before any head-against-MLB number was read; Claude's defaults):
// - The role pattern is five measures: the mean entry leverage of the 1st-, 2nd- and 3rd-ranked relievers; the 1st-ranked's share of
//   entries with a lead of 1-3 in the 7th or later; the 1st-ranked's share of 4+-out outings. MLB's value = cache v2 pooled; a
//   measure's BAND = the largest of (i) the range of MLB's three seasons' values, (ii) 2 x the head's seed-to-seed SD of that measure
//   on seeds 25-30, (iii) a floor of 0.10 leverage or 3 points of share. Distance D = the root mean square of (point - MLB) / band.
// - A point BRINGS THE PATTERN TO MLB'S when every one of the five is within its band (pooled seeds 25-30) and:
//     R3 the starters are held: each seed's innings a start within +-0.10 and pitches a start within +-1.5 of the head's on that seed;
//     R4 runs 4.3-4.6 a team-game on each seed (the packets' gate);
//     R5 the busiest reliever (the mean of the 12 league-seasons) is NOT above 96 innings and the most relief games (mean) is at most
//        75 (DESIGN.md section 8's targets, the flagged workload line, fix (e)). A point that passes the pattern but fails R5 is a
//        TRADE: it is reported as one and not named. (Amended after the head's seeds 25-30 were read: the head's own busiest reliever
//        is 81.9 innings there, under the target's 84, so a lower bound would fail the head and every point beside it; the rule is
//        the packet's "pushing rank 1 past 96", the upper end only. The head's and each point's number is still printed against
//        84-96 and 75, and MLB's own 78.8 most games is also above 75.)
//   A set is NAMED only when it brings the pattern and holds R3-R5. Else the closest by D among those holding R3 and R4 is given, with
//   the parts it fails, and nothing is named. Nothing here is fitted on seeds 25-30 (read only, fix (f)); b1's seeds 1-3 are shown beside.
const fs = require('fs');
const path = require('path');
const M = require(path.join(__dirname, 'measures'));
const OUT = path.join(__dirname, 'out');
const RUNS = path.join(OUT, 'runs');
const FRESH = ['25', '26', '27', '28', '29', '30'], OLD = ['1', '2', '3'];
const KEYS = ['li_rank1', 'li_rank2', 'li_rank3', 'lead13_7p_rank1', 'four_outs_rank1'];
const FLOOR = { li_rank1: 0.1, li_rank2: 0.1, li_rank3: 0.1, lead13_7p_rank1: 3, four_outs_rank1: 3 };
const mean = (a) => a.reduce((s, x) => s + x, 0) / a.length;
const sd = (a) => { const m = mean(a); return a.length > 1 ? Math.sqrt(a.reduce((s, x) => s + (x - m) * (x - m), 0) / (a.length - 1)) : NaN; };

function readRun(name, seed) { const f = path.join(RUNS, name + '-s' + seed + '.json'); return fs.existsSync(f) ? JSON.parse(fs.readFileSync(f, 'utf8')) : null; }
function mlbApps() { return JSON.parse(fs.readFileSync(path.join(OUT, 'mlb-apps.json'), 'utf8')); }
function pooled(name, seeds) {
  const runs = seeds.map((s) => readRun(name, s)).filter(Boolean);
  return { runs, apps: [].concat(...runs.map((r) => r.apps)) };
}
const f1 = (x, d) => (typeof x === 'number' && isFinite(x) ? x.toFixed(d === undefined ? 1 : d) : String(x));

function tableRows(title, cols, rows) {
  const L = ['**' + title + '**', '| ' + cols.join(' | ') + ' |', '|' + cols.map(() => '---').join('|') + '|'];
  for (const r of rows) L.push('| ' + r.join(' | ') + ' |');
  return L.join('\n');
}
function groupRow(side, g) {
  return [side, g.group === undefined ? '' : g.group, f1(g.per_team_game, 2), f1(g.outs_share_pct), f1(g.mean_li, 2), f1(g.mean_li_outs_weighted, 2), f1(g.high_pct) + ' / ' + f1(g.mid_pct) + ' / ' + f1(g.low_pct),
    f1(g.lead13_7p_pct), f1(g.trailing_pct) + ' / ' + f1(g.tied_pct), f1(g.outs_per_app, 2), f1(g.four_outs_pct)];
}
const GCOLS = ['side', 'group', 'entries a team-game', 'share of relief outs %', 'mean LI', 'LI outs-weighted', 'high / mid / low LI % of entries', 'lead 1-3 in 7th+ %', 'trailing / tied %', 'outs an appearance', '4+ outs %'];

function tables() {
  const mlb = M.all(mlbApps());
  const mlbBy = {};
  for (const y of ['2024', '2025', '2026']) mlbBy[y] = M.all(mlbApps().filter((a) => a.lg.startsWith(y)));
  const head = M.all(pooled('head', FRESH).apps), head13 = M.all(pooled('head', OLD).apps);
  const out = { mlb, mlbBy, head, head13 };
  fs.writeFileSync(path.join(OUT, 'tables.json'), JSON.stringify(out, null, 1));
  const md = [];
  const pair = (title, key) => {
    const rows = [];
    for (let i = 0; i < mlb[key].length; i++) { rows.push(groupRow('MLB', mlb[key][i])); rows.push(groupRow('head 25-30', head[key][i])); rows.push(groupRow('head 1-3', head13[key][i])); }
    md.push(tableRows(title, GCOLS, rows));
  };
  md.push(tableRows('All relief entries', GCOLS, [groupRow('MLB', mlb.all), groupRow('head 25-30', head.all), groupRow('head 1-3', head13.all)]));
  pair('(b) By bullpen rank (1st to 8th by relief innings; 9+)', 'byRank');
  pair('(b) By role by use (closer, setup, long, middle; the same definitions on both sides)', 'byUse');
  pair('(a) By entry inning', 'byEntryInning');
  md.push(tableRows('Special spots', GCOLS, [
    groupRow('MLB', Object.assign({ group: 'save spot (9th+, lead 1-3)' }, mlb.save9)), groupRow('head 25-30', Object.assign({ group: 'save spot (9th+, lead 1-3)' }, head.save9)),
    groupRow('MLB', Object.assign({ group: 'tied 9th+' }, mlb.tie9)), groupRow('head 25-30', Object.assign({ group: 'tied 9th+' }, head.tie9)),
    groupRow('MLB', Object.assign({ group: 'first reliever after the starter' }, mlb.firstReliever)), groupRow('head 25-30', Object.assign({ group: 'first reliever after the starter' }, head.firstReliever))]));
  md.push(tableRows("The engine's own day labels (not MLB's; shown apart)", GCOLS, head.byLabel.map((g) => groupRow('head 25-30', g))));
  md.push(tableRows("pickReliever's branch (engine only; the CL branch = the 9th+ with a lead of 0-3, SU = the 7th+ with a lead of 0-3, else = the first MR / LR)", ['branch', 'share of entries %'].concat(GCOLS.slice(2)), head.branches.map((b) => [b.branch, f1(b.share_pct)].concat(groupRow('', b).slice(2)))));
  md.push('**The cause as measured (engine, seeds 25-30):** ' + JSON.stringify(head.cause));
  md.push(tableRows('Workload line (per league-season: busiest reliever innings / relief games; target 84-96 and at most 75)', ['side', 'busiest mean ip', 'busiest by league-season', 'most games (mean)', 'top-3 ip', 'top-3 games', 'ranks 1-8 innings', 'relievers used'], [
    ['MLB', f1(mlb.workload.busiest_ip_mean), mlb.workload.busiest.map((x) => x.ip + '/' + x.g).join(' '), f1(mlb.workload.most_games_mean), f1(mlb.workload.top3_ip), f1(mlb.workload.top3_g), mlb.workload.rank_ip.join(' '), f1(mlb.workload.relievers_used)],
    ['head 25-30', f1(head.workload.busiest_ip_mean), head.workload.busiest.map((x) => x.ip + '/' + x.g).join(' '), f1(head.workload.most_games_mean), f1(head.workload.top3_ip), f1(head.workload.top3_g), head.workload.rank_ip.join(' '), f1(head.workload.relievers_used)],
    ['head 1-3', f1(head13.workload.busiest_ip_mean), head13.workload.busiest.map((x) => x.ip + '/' + x.g).join(' '), f1(head13.workload.most_games_mean), f1(head13.workload.top3_ip), f1(head13.workload.top3_g), head13.workload.rank_ip.join(' '), f1(head13.workload.relievers_used)]]));
  // per-seed spread of the five measures
  const per = {};
  for (const s of FRESH) { const r = readRun('head', s); if (r) per[s] = M.headline(M.all(r.apps)); }
  out.perSeed = per; fs.writeFileSync(path.join(OUT, 'tables.json'), JSON.stringify(out, null, 1));
  md.push(tableRows('The head by seed (seeds 25-30)', ['seed'].concat(KEYS, ['busiest ip', 'most games']), Object.keys(per).map((s) => [s].concat(KEYS.map((k) => f1(per[s][k], 2)), [per[s].busiest_ip, per[s].most_games]))));
  md.push(tableRows('MLB by season', ['season'].concat(KEYS, ['busiest ip', 'most games']), ['2024', '2025', '2026'].map((y) => { const h = M.headline(mlbBy[y]); return [y].concat(KEYS.map((k) => f1(h[k], 2)), [h.busiest_ip, h.most_games]); })));
  const txt = md.join('\n\n');
  fs.writeFileSync(path.join(OUT, 'tables.md'), txt + '\n');
  console.log(txt);
}

function bandsOf() {
  const mlbAll = M.headline(M.all(mlbApps()));
  const by = ['2024', '2025', '2026'].map((y) => M.headline(M.all(mlbApps().filter((a) => a.lg.startsWith(y)))));
  const heads = FRESH.map((s) => readRun('head', s)).filter(Boolean).map((r) => M.headline(M.all(r.apps)));
  const band = {};
  for (const k of KEYS) {
    const v = by.map((h) => h[k]);
    band[k] = Math.max(Math.max(...v) - Math.min(...v), 2 * sd(heads.map((h) => h[k])), FLOOR[k]);
  }
  return { mlb: mlbAll, band };
}

function points(names) {
  const { mlb, band } = bandsOf();
  const headRuns = {}; for (const s of FRESH) headRuns[s] = readRun('head', s).line;
  const rows = [], res = {};
  for (const n of ['head'].concat(names)) {
    const P = pooled(n, FRESH);
    if (P.runs.length < FRESH.length) { console.error('skip ' + n + ': ' + P.runs.length + ' of ' + FRESH.length + ' seeds'); continue; }
    const o = M.all(P.apps), h = M.headline(o);
    const z = KEYS.map((k) => (h[k] - mlb[k]) / band[k]);
    const D = Math.sqrt(mean(z.map((x) => x * x)));
    const within = z.every((x) => Math.abs(x) <= 1);
    const r3 = P.runs.every((r, i) => Math.abs(r.line.starter_ip_per_start - headRuns[FRESH[i]].starter_ip_per_start) <= 0.10 && Math.abs(r.line.starter_pitches_per_start - headRuns[FRESH[i]].starter_pitches_per_start) <= 1.5);
    const r4 = P.runs.every((r) => r.line.runs_per_team_game >= 4.3 && r.line.runs_per_team_game <= 4.6);
    const r5 = o.workload.busiest_ip_mean <= 96 && o.workload.most_games_mean <= 75;
    const status = within && r3 && r4 ? (r5 ? 'NAMED' : 'TRADE (pattern met, workload R5 failed)') : within ? 'pattern met, R3/R4 failed' : '';
    const old = pooled(n, OLD); const h13 = old.runs.length === OLD.length ? M.headline(M.all(old.apps)) : null;
    const sIP = P.runs.map((r) => r.line.starter_ip_per_start), sP = P.runs.map((r) => r.line.starter_pitches_per_start), rr = P.runs.map((r) => r.line.runs_per_team_game);
    const c = o.cause || {};
    res[n] = { headline: h, z, D, within, r3, r4, r5, status, starters_ip: sIP, starters_pitches: sP, runs: rr, reliever_era: mean(P.runs.map((r) => r.line.reliever_era)), headline_seeds_1_3: h13, rank_ip: o.workload.rank_ip,
      high_li_to_MR_LR_pct: c.high_li_to_MR_LR_pct, low_li_to_CL_SU_pct: c.low_li_to_CL_SU_pct, busiest_by_lgs: o.workload.busiest, byRank: o.byRank.slice(0, 3).map((g) => ({ group: g.group, li: g.mean_li, four: g.four_outs_pct, lead13_7p: g.lead13_7p_pct, outs_per_app: g.outs_per_app })), tie9: o.tie9.per_team_game, save9: o.save9.per_team_game };
    rows.push([n, f1(h.li_rank1, 2), f1(h.li_rank2, 2), f1(h.li_rank3, 2), f1(h.lead13_7p_rank1), f1(h.four_outs_rank1), f1(D, 2), f1(h.busiest_ip) + ' (' + h.busiest_range + ')', f1(h.most_games), f1(h.top3_ip) + ' / ' + f1(h.top3_g),
      f1(mean(sIP), 2) + ' / ' + f1(mean(sP)) + (r3 ? '' : ' R3 fails'), f1(mean(rr), 2) + (r4 ? '' : ' R4 fails'), f1(res[n].reliever_era, 2), f1(h.four_outs_all), status]);
  }
  rows.unshift(['MLB', f1(mlb.li_rank1, 2), f1(mlb.li_rank2, 2), f1(mlb.li_rank3, 2), f1(mlb.lead13_7p_rank1), f1(mlb.four_outs_rank1), '', f1(mlb.busiest_ip) + ' (' + mlb.busiest_range + ')', f1(mlb.most_games), f1(mlb.top3_ip) + ' / ' + f1(mlb.top3_g) + ' (b2b ' + f1(mlb.b2b_top3) + '%, 3-in-4 ' + f1(mlb.three4_top3) + '%)', '', '', '', f1(mlb.four_outs_all), '']);
  rows.splice(1, 0, ['band (+-)'].concat(KEYS.map((k) => f1(band[k], 2)), ['', '84-96', '<= 75', '', '', '', '', '', '']));
  const md = tableRows('Each point, seeds 25-30 pooled (LI = mean entry leverage; lead13 = share of rank 1\'s entries in the 7th+ with a lead of 1-3, %; 4+ = rank 1\'s share of 4+-out outings, %; D = distance in bands)',
    ['point', 'LI r1', 'LI r2', 'LI r3', 'lead 1-3 7th+ r1 %', '4+ outs r1 %', 'D', 'busiest ip (12 lg-seasons)', 'most games', 'top-3 ip / games', 'starters ip / pitches', 'runs', 'RP ERA', '4+ outs all %', 'rule'], rows);
  // b1's seeds 1-3 beside (fix (f)): the same measures and bands, R3 and R4 against the head's on the same seeds
  const hr13 = {}; for (const sd0 of OLD) hr13[sd0] = readRun('head', sd0).line;
  const rows13 = [];
  for (const n of ['head'].concat(names)) {
    const P = pooled(n, OLD);
    if (P.runs.length < OLD.length) continue;
    const o = M.all(P.apps), h = M.headline(o), z = KEYS.map((k) => (h[k] - mlb[k]) / band[k]);
    const r3 = P.runs.every((r, i) => Math.abs(r.line.starter_ip_per_start - hr13[OLD[i]].starter_ip_per_start) <= 0.10 && Math.abs(r.line.starter_pitches_per_start - hr13[OLD[i]].starter_pitches_per_start) <= 1.5);
    const r4 = P.runs.every((r) => r.line.runs_per_team_game >= 4.3 && r.line.runs_per_team_game <= 4.6);
    rows13.push([n, f1(h.li_rank1, 2), f1(h.li_rank2, 2), f1(h.li_rank3, 2), f1(h.lead13_7p_rank1), f1(h.four_outs_rank1), f1(Math.sqrt(mean(z.map((x) => x * x))), 2), f1(h.busiest_ip) + ' (' + h.busiest_range + ')', f1(h.most_games), f1(h.top3_ip) + ' / ' + f1(h.top3_g),
      f1(mean(P.runs.map((r) => r.line.starter_ip_per_start)), 2) + ' / ' + f1(mean(P.runs.map((r) => r.line.starter_pitches_per_start))) + (r3 ? '' : ' R3 fails'), f1(mean(P.runs.map((r) => r.line.runs_per_team_game)), 2) + (r4 ? '' : ' R4 fails'), f1(mean(P.runs.map((r) => r.line.reliever_era)), 2), z.every((x) => Math.abs(x) <= 1) ? 'pattern within bands' : '']);
  }
  const md2 = tableRows("b1's seeds 1-3 beside (the same bands; read as the independent look: the points were chosen on 25-30)", ['point', 'LI r1', 'LI r2', 'LI r3', 'lead 1-3 7th+ r1 %', '4+ outs r1 %', 'D', 'busiest ip (6 lg-seasons)', 'most games', 'top-3 ip / games', 'starters ip / pitches', 'runs', 'RP ERA', 'pattern'], rows13);
  console.log(md2);
  fs.writeFileSync(path.join(OUT, 'points.md'), md + '\n\n' + md2 + '\n'); fs.writeFileSync(path.join(OUT, 'points.json'), JSON.stringify({ mlb, band, res }, null, 1));
  console.log(md);
}

const mode = process.argv[2];
if (mode === 'tables') tables(); else if (mode === 'points') points((process.argv[3] || '').split(',').filter(Boolean)); else console.error('usage: report.js tables | points NAMES');
