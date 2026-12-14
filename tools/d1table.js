// R2.3d1 (Claude's default): collects each sweep point's numbers from tools/d1sweep.sh's outputs into one JSON: node tools/d1table.js OUTDIR > grid.json
const fs = require('fs'), path = require('path');
const D = process.argv[2] || 'out/d1';
const rowsOf = (f) => { try { return JSON.parse(fs.readFileSync(f, 'utf8')).rows.filter((r) => r.id); } catch (e) { return null; } };
const get = (R, id) => { const r = R && R.find((x) => x.id === id); return r ? r : null; };
const eng = (R, id) => { const r = get(R, id); return r ? String(r.engine).replace(/\s+\(width.*$/, '') + (r.verdict === 'miss' ? '*' : '') : '-'; };
const out = {};
for (const n of fs.readdirSync(D).sort()) {
  const p = path.join(D, n), B = rowsOf(p + '/bat.json'), B2 = rowsOf(p + '/bat-2.json'), P = rowsOf(p + '/pitch.json');
  const S = [1, 2, 3].map((s) => { try { return JSON.parse(fs.readFileSync(p + '/season-' + s + '.json', 'utf8')); } catch (e) { return null; } }).filter(Boolean);
  const L = (k) => S.map((x) => (x.line || x)[k]);
  const o = { n, seasons: S.length };
  if (S.length) {
    o.runs = L('league.runs'); o.hr = L('league.hr'); o.avg = L('league.avg'); o.slg = L('league.slg');
    o.hrLead = L('league.hr_leader_1'); o.slg600 = L('league.slg600'); o.sec = L('league.seconds'); o.k = L('league.k_pct');
  }
  if (B) for (const id of ['B1.json gb', 'R2.2d2 la.shares', 'L1.launch.la_sd', 'R2.2d2 ev.la under 10', 'R2.2d2 ev.la 10-25', 'R2.2d2 ev.la 25-50', 'R2.2d2 ev.la over 50',
    'R2.2d2 ev.fb_minus_gb', 'L1.raw_power.ev', 'G-SQ worth', 'G-SQ residual', 'R2.2e r.zc_fsq.held', 'B4-SWPATH C1 bat', 'L1.contact.sq_contact']) o[id] = eng(B, id) + (B2 ? ' | ' + eng(B2, id) : '');
  if (B) { const c = JSON.parse(fs.readFileSync(p + '/bat.json', 'utf8')).counts; o.batCounts = c; if (B2) o.batCounts2 = JSON.parse(fs.readFileSync(p + '/bat-2.json', 'utf8')).counts; }
  if (P) for (const id of ['P5.ev_D.sb', 'P5.ev_D.sd_true', 'X3 SI_popup_steep', 'X3 SI_popup_middle', 'X3 SI_popup_flat', 'X3 SI_popup_gap', 'L1.shape.gb', 'L1.launch.popup']) o[id] = eng(P, id);
  if (P) o.pitchCounts = JSON.parse(fs.readFileSync(p + '/pitch.json', 'utf8')).counts;
  out[n] = o;
}
console.log(JSON.stringify(out, null, 1));
