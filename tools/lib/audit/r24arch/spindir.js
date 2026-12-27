const fs = require('fs'), root = '/home/user/Baseball3', vm = require('vm'), html = fs.readFileSync(root + '/index.html', 'utf8'); global.window = global;
for (const m of html.matchAll(/src="(js\/core\/[^"]+)"/g)) vm.runInThisContext(fs.readFileSync(root + '/' + m[1], 'utf8'), m[1]);
const B3 = global.B3; B3.data.fenceAt = () => 1e6; B3.data.wallAt = () => 0;
for (const L of [false, true]) { const o = []; for (let pull = -50; pull <= 50; pull += 5) { const sp = L ? pull : -pull, l = B3.ball.flight({ ev: 98, la: 28, sp, pull, L }).land, dir = Math.atan2(l.x, l.y) * 180 / Math.PI, pd = L ? dir : -dir; o.push(`${pull}>${pd.toFixed(0)}: ${l.r.toFixed(0)}`); } console.log(L ? 'left ' : 'right', 'ours, started toward pull > landed: carry |', o.join('  ')); }
