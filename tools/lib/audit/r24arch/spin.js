const fs = require('fs'), path = require('path'), root = '/home/user/Baseball3';
const vm = require('vm'), html = fs.readFileSync(root + '/index.html', 'utf8'); global.window = global;
for (const m of html.matchAll(/src="(js\/core\/[^"]+)"/g)) vm.runInThisContext(fs.readFileSync(root + '/' + m[1], 'utf8'), m[1]);
const B3 = global.B3; B3.data.fenceAt = () => 1e6; B3.data.wallAt = () => 0;
const f = (c) => { const r = B3.ball.flight(Object.assign({ ev: 98, sp: 0, pull: 10.5 }, c)); const l = r.land; return [l.r !== undefined ? l.r : Math.hypot(l[1], l[2]), l]; };
const one = f({ la: 28 }); console.log('land', JSON.stringify(one[1]).slice(0, 200));
console.log('98 mph to center. launch | carry ft | +1 sd backspin | -1 sd | sidespin: pull 30 less pull 10.5 carry, and ft of side turn | +1 sd drag');
for (const la of [10, 14, 18, 22, 26, 30, 34, 38, 42, 46, 50]) {
  const b = f({ la })[0], up = f({ la, spinZ: 1 })[0], dn = f({ la, spinZ: -1 })[0], dr = f({ la, dragZ: 1 })[0];
  const s0 = B3.ball.flight({ ev: 98, la, sp: 0, pull: 10.5 }).land, s1 = B3.ball.flight({ ev: 98, la, sp: 0, pull: 35 }).land, s2 = B3.ball.flight({ ev: 98, la, sp: 0, pull: -25 }).land;
  const X = (l) => l.x !== undefined ? l.x : l[1];
  console.log(String(la).padStart(3), b.toFixed(0).padStart(5), (up - b).toFixed(1).padStart(6), (dn - b).toFixed(1).padStart(6), '| pulled', (f({ la, pull: 35 })[0] - b).toFixed(1).padStart(6), 'turn', X(s1).toFixed(0).padStart(4), '| opposite', (f({ la, pull: -25 })[0] - b).toFixed(1).padStart(6), 'turn', X(s2).toFixed(0).padStart(4), '| drag', (dr - b).toFixed(1).padStart(6));
}
