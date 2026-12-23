// tools/test.js --jobs=N prints the same text and ends the same way as without it.
'use strict';
const assert = require('assert');
const fs = require('fs');
const os = require('os');
const path = require('path');
const { spawnSync } = require('child_process');

module.exports = (t) => {
  const run = (files, ...args) => {
    const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'b3-jobs-')), env = Object.assign({}, process.env, { B3_TESTS_DIR: dir });
    delete env.B3_TEST_FILE;
    try {
      for (const f in files) fs.writeFileSync(path.join(dir, f + '.test.js'), files[f]);
      const r = spawnSync('node', [path.join(__dirname, '..', 'test.js')].concat(args), { env, encoding: 'utf8' });
      return [r.status, r.stdout];
    } finally { fs.rmSync(dir, { recursive: true, force: true }); }
  };
  const ok = (n, ms) => 'module.exports = (t) => { for (let i = 0; i < ' + n + '; i++) t.test("n" + i, async () => { await new Promise((r) => setTimeout(r, ' + ms + ')); console.log("said " + i); }); };';
  const bad = 'module.exports = (t) => { t.test("fine", () => {}); t.test("breaks", () => { throw new Error("on purpose"); }); };';
  t.test('all pass, one fails, a filter, no test: the same output and exit code', () => {
    for (const [files, args, code] of [[{ a: ok(2, 60), b: ok(3, 1), c: ok(1, 1) }, [], 0], [{ a: ok(1, 40), b: bad, c: ok(1, 1) }, [], 1], [{ a: bad, b: ok(1, 1), bb: ok(1, 1) }, ['b.test'], 0], [{ a: ok(1, 1) }, ['zzz'], 1]]) {
      const one = run(files, ...args), many = run(files, ...args, '--jobs=3');
      assert.strictEqual(one[0], code);
      assert.deepStrictEqual(many, one);
    }
  });
  t.test('a file that ends its process is a failure, not a pass', () => {
    const r = run({ a: ok(1, 1), b: 'module.exports = (t) => t.test("x", () => process.exit(0));' }, '--jobs=2');
    assert.strictEqual(r[0], 1); assert.ok(/b: the file ended early/.test(r[1]), r[1]);
  });
};
