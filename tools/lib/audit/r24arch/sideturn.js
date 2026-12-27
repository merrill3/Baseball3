// The side turn's answer, tested: Nathan's published flight (as quoted in gemini/side-turn's answer) beside our flight, same balls.
// node sideturn.js  -> rows: launch, exit speed, started toward pull | ours: carry, turn ft, landed | Nathan: the same (no spin decay; decay 25 s)
const fs = require('fs'), root = '/home/user/Baseball3', vm = require('vm'), html = fs.readFileSync(root + '/index.html', 'utf8'); global.window = global;
for (const m of html.matchAll(/src="(js\/core\/[^"]+)"/g)) vm.runInThisContext(fs.readFileSync(root + '/' + m[1], 'utf8'), m[1]);
const B3 = global.B3; B3.data.fenceAt = () => 1e6; B3.data.wallAt = () => 0;
const D = Math.PI / 180;
function nathan(ev, la, s, o) { // s: toward pull, a right-hander (pull = -x)
  o = o || {}; const c0 = 0.005316, r = 9.125 / (2 * Math.PI) / 12, th = la * D, ph = -s * D, v0 = ev * 1.4667;
  const wb = (o.wb !== undefined ? o.wb : -763 + 120 * la - 21 * s) * (o.bk || 1), ws = (94 * s - 849) * (o.sk || 1); // ws > 0: turns toward pull
  const u = [Math.cos(th) * Math.sin(ph), Math.cos(th) * Math.cos(ph), Math.sin(th)], n = [-Math.sin(th) * Math.sin(ph), -Math.sin(th) * Math.cos(ph), Math.cos(th)];
  const b = [u[1] * n[2] - u[2] * n[1], u[2] * n[0] - u[0] * n[2], u[0] * n[1] - u[1] * n[0]];
  const w0 = [0, 1, 2].map(i => (wb * b[i] + ws * n[i]) * Math.PI / 30), wm0 = Math.hypot(...w0), rpm0 = Math.hypot(wb, ws);
  let p = [0, 0, 3], v = u.map(a => a * v0), t = 0; const dt = 0.002, tau = o.tau || 1e9;
  const acc = (v, t) => { const s = Math.hypot(...v), dec = Math.exp(-t / tau), rpm = rpm0 * dec, S = r * wm0 * dec / s, cd = 0.3008 + 0.0292 * rpm / 1000, cl = o.cl2 ? 1.12 * S / (0.583 + 2.333 * S) : S / (0.4 + 2.32 * S);
    const wx = [w0[1] * v[2] - w0[2] * v[1], w0[2] * v[0] - w0[0] * v[2], w0[0] * v[1] - w0[1] * v[0]], k = wm0 > 0 ? c0 * cl * s / wm0 : 0; // (w x v) / |w|: of size s when the two are square
    return [-c0 * cd * s * v[0] + k * wx[0], -c0 * cd * s * v[1] + k * wx[1], -c0 * cd * s * v[2] + k * wx[2] - 32.174]; };
  while (p[2] > 0 && t < 12) { const a1 = acc(v, t), vm_ = v.map((x, i) => x + a1[i] * dt / 2), a2 = acc(vm_, t + dt / 2); p = p.map((x, i) => x + vm_[i] * dt); v = v.map((x, i) => x + a2[i] * dt); t += dt; }
  return out(p[0], p[1], t, ph, wb, ws);
}
function out(x, y, t, ph, wb, ws) { const hx = Math.sin(ph), hy = Math.cos(ph); return { r: Math.hypot(x, y), turn: -(x * hy - y * hx), dir: -Math.atan2(x, y) / D, t, wb, ws }; } // turn: ft toward pull, off the starting line
function ours(ev, la, s) { const f = B3.ball.flight({ ev, la, sp: -s, pull: s, L: false }), l = f.land; return out(l.x, l.y, l.t, -s * D); }
const A = process.argv[2] || 'table';
if (A === 'table') for (const [ev, la] of [[98, 28], [98, 20], [98, 36], [90, 28], [105, 28], [98, 12]]) { console.log(`\n${ev} mph, ${la} deg | started toward pull | ours: carry, turn, landed | Nathan no decay (his lift; the 2.333 form) | decay 25 s | his backspin, sidespin`);
  for (let s = -40; s <= 45; s += 5) { const a = ours(ev, la, s), n = nathan(ev, la, s), n2 = nathan(ev, la, s, { cl2: 1 }), n3 = nathan(ev, la, s, { tau: 25 });
    console.log(`${String(s).padStart(4)} | ${a.r.toFixed(0)} ${a.turn.toFixed(0).padStart(4)} ${a.dir.toFixed(0).padStart(4)} | ${n.r.toFixed(0)} ${n.turn.toFixed(0).padStart(4)} ${n.dir.toFixed(0).padStart(4)} (${n2.r.toFixed(0)} ${n2.turn.toFixed(0)}) | ${n3.r.toFixed(0)} ${n3.turn.toFixed(0).padStart(4)} | ${n.wb.toFixed(0)} ${n.ws.toFixed(0)}`); } }
if (A === 'land') { // carry by where it landed, at 98 mph, launch bands' middles: ours and Nathan's, mean balls (no scatter)
  for (const la of [12, 16, 20, 24, 28, 32.5, 37.5]) for (const [nm, f] of [['ours', ours], ['nathan', (e, l, s) => nathan(e, l, s, { tau: 25 })], ['nathan-flatback', (e, l, s) => nathan(e, l, s, { tau: 25, wb: -763 + 120 * l })]]) {
    const pts = []; for (let s = -60; s <= 60; s += 1) { const a = f(98, la, s); pts.push([a.dir, a.r]); }
    const row = []; for (let lo = -45; lo < 45; lo += 10) { const q = pts.filter(p => p[0] >= lo && p[0] < lo + 10); row.push(q.length ? (q.reduce((a, p) => a + p[1], 0) / q.length).toFixed(0) : '  -'); }
    console.log(`${la} ${nm.padEnd(16)} ${row.join(' ')}`); } }
if (A === 'fit') { // which backspin-by-direction and sidespin size does MLB's carry map ask for, under Nathan's air? shapes only: each row less its middle
  const M = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(l => / MLB /.test(l)).map(l => { const a = l.split('|')[0].trim().split(/\s+/); return [+a[0], a.slice(2).map(Number)]; });
  const shape = r => r.map(v => v - r[4]);
  const rows = (f) => M.map(([la]) => { const pts = []; for (let s = -62; s <= 62; s += 2) { const a = f(98, la, s); pts.push([a.dir, a.r]); } const row = []; for (let lo = -45; lo < 45; lo += 10) { const q = pts.filter(p => p[0] >= lo && p[0] < lo + 10); row.push(q.reduce((a, p) => a + p[1], 0) / q.length); } return row; });
  const miss = (R) => { let e = 0, n = 0; R.forEach((r, i) => { const a = shape(r), b = shape(M[i][1]); a.forEach((v, k) => { if (k !== 4) { e += (v - b[k]) ** 2; n++; } }); }); return Math.sqrt(e / n); };
  const lows = (R) => { let e = 0, n = 0; R.forEach((r, i) => { e += (r[4] - M[i][1][4]); n++; }); return e / n; };
  console.log('ours: shape off (rms ft)', miss(rows(ours)).toFixed(1), '| middle less MLB', lows(rows(ours)).toFixed(1));
  let best = null;
  for (const bs of [0, 10, 21, 30, 40, 50]) for (const sk of [0.5, 0.65, 0.8, 0.9, 1, 1.15]) { const R = rows((e, l, s) => nathan(e, l, s, { tau: 25, wb: -763 + 120 * l - bs * s, sk })), m = miss(R); console.log(`Nathan's air, backspin ${bs} rpm a degree toward the opposite field, sidespin x ${sk}: shape off ${m.toFixed(1)}`); if (!best || m < best[0]) best = [m, bs, sk, R]; }
  console.log('best', best[0].toFixed(1), best[1], best[2]); best[3].forEach((r, i) => console.log(M[i][0], 'best', shape(r).map(v => v.toFixed(0).padStart(4)).join(''), '| MLB', shape(M[i][1]).map(v => v.toFixed(0).padStart(4)).join(''), '| ours', shape(rows(ours)[i]).map(v => v.toFixed(0).padStart(4)).join('')));
  for (const s of [-25, 0, 35]) { const a = nathan(98, 28, s, { tau: 25, wb: -763 + 120 * 28 - best[1] * s, sk: best[2] }), o = ours(98, 28, s); console.log(`98 mph 28 deg, started ${s}: best fit turns ${a.turn.toFixed(0)} ft, ours ${o.turn.toFixed(0)}`); }
}
if (A === 'climb') { // 545's point: with the bat's climb by where the ball lands (MLB's means, climbdir.py), what does our flight's shape read?
  const M = fs.readFileSync(process.argv[3], 'utf8').split('\n').filter(l => / MLB /.test(l)).map(l => { const a = l.split('|')[0].trim().split(/\s+/); return [+a[0], a.slice(2).map(Number)]; }), CL = JSON.parse(fs.readFileSync(process.argv[4] || "climbdir.json", "utf8"));
  const shape = r => r.map(v => v - r[4]); const fly = (la, s, aa) => { const f = B3.ball.flight({ ev: 98, la, sp: -s, pull: s, L: false, aa }), l = f.land; return out(l.x, l.y, l.t, -s * D); };
  const aaAt = (la, dir) => { const r = CL[String(la)], x = Math.max(0, Math.min(8, (dir + 40) / 10)), i = Math.min(7, Math.floor(x)); return r[i] + (r[i + 1] - r[i]) * (x - i); };
  for (const mode of ['one bat', 'climb by direction']) { let e = 0, n = 0; const lines = [];
    M.forEach(([la, mr]) => { const pts = []; for (let s = -62; s <= 62; s += 1) { let a = fly(la, s, undefined); if (mode !== 'one bat') for (let k = 0; k < 3; k++) a = fly(la, s, aaAt(la, a.dir)); pts.push([a.dir, a.r]); }
      const row = []; for (let lo = -45; lo < 45; lo += 10) { const q = pts.filter(p => p[0] >= lo && p[0] < lo + 10); row.push(q.reduce((x, p) => x + p[1], 0) / q.length); }
      const a = shape(row), b = shape(mr); a.forEach((v, k) => { if (k !== 4) { e += (v - b[k]) ** 2; n++; } }); lines.push(`${la} ours ${a.map(v => v.toFixed(0).padStart(4)).join('')} | MLB ${b.map(v => v.toFixed(0).padStart(4)).join('')}`); });
    console.log(mode, ': shape off', Math.sqrt(e / n).toFixed(1)); lines.forEach(l => console.log('  ' + l)); }
}
