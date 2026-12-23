// The test suite past every failed check: a check that fails is printed with its place and the test goes on, so no failure hides another.
//   cd COPY && NODE_OPTIONS="--require=ABSOLUTE/past.js" node tools/test.js --jobs=4 | grep PAST      (each place once, with how often it failed)
'use strict';
const M = require('module'), load = M._load, real = require('assert'), seen = {}, sync = require('fs').writeSync;
const soft = (f) => function () {
  try { return f.apply(this, arguments); } catch (e) {
    const at = (String(e.stack).split('\n').find((l) => /tests\/\w[\w-]*\.test\.js:\d+/.test(l)) || '').replace(/.*tests\/([\w-]+\.test\.js:\d+).*/, '$1') || 'elsewhere';
    if (!seen[at]) { seen[at] = 0; sync(1, 'PAST ' + at + ' | ' + String(e.message).split('\n').filter(Boolean).slice(0, 6).join(' ').slice(0, 260) + '\n'); } seen[at]++;
  }
};
const A = soft(real); for (const k of Object.keys(real)) A[k] = typeof real[k] === 'function' && !/^[A-Z]/.test(k) ? soft(real[k]) : real[k];
M._load = function (r) { return r === 'assert' && arguments[1] && /tests\/[\w-]+\.test\.js$/.test(arguments[1].filename || '') ? A : load.apply(this, arguments); };
process.on('exit', () => { for (const k in seen) if (seen[k] > 1) sync(1, 'PAST ' + k + ' failed ' + seen[k] + ' times\n'); });
