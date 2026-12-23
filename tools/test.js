// Runs every tools/tests/*.test.js file. Usage: node tools/test.js [filter] [--jobs=N]
// --jobs=N: the files run in N processes at once, one process a file, longest known first; the output is printed file by file in
// the usual order, so it is the same text and the same exit code as without it.
// A test file exports function (t) and calls t.test(name, fn); fn may be async and throws to fail.
'use strict';
const fs = require('fs');
const path = require('path');

const args = process.argv.slice(2);
const dir = process.env.B3_TESTS_DIR || path.join(__dirname, 'tests'); // B3_TESTS_DIR: test.js's own test
const jobsArg = args.find((a) => a.startsWith('--jobs'));
const jobs = jobsArg ? Number(jobsArg.split('=')[1]) : 1;
const only = process.env.B3_TEST_FILE; // set by the parent on a --jobs child: this one file, its counts sent back
if (jobsArg && !(Number.isInteger(jobs) && jobs >= 1)) { console.log('--jobs takes a whole number from 1'); process.exit(1); }
const filter = args.find((a) => !a.startsWith('--')) || '';
const files = only ? [only] : fs.readdirSync(dir).filter((f) => f.endsWith('.test.js') && f.includes(filter)).sort();

function finish(count, failed) {
  console.log('');
  if (count === 0) {
    console.log('no tests found');
    process.exit(1);
  }
  if (failed) {
    console.log(failed + ' of ' + count + ' tests failed');
    process.exit(1);
  }
  console.log('all tests passed (' + count + ')');
}

async function serial() {
  const tests = [];
  for (const f of files) {
    require(path.join(dir, f))({ test: (name, fn) => tests.push({ name: f.replace('.test.js', '') + ': ' + name, fn }) });
  }
  let failed = 0;
  for (const { name, fn } of tests) {
    try {
      await fn();
      console.log('ok    ' + name);
    } catch (e) {
      failed++;
      console.log('FAIL  ' + name + '\n      ' + (e && e.message ? e.message : e));
    }
  }
  if (only) process.send({ count: tests.length, failed: failed }, () => process.exit(failed ? 1 : 0));
  else finish(tests.length, failed);
}

// The slow files first, so none starts last (seconds alone don't matter, only the order; a file not here goes after them).
const SLOW = ['manager', 'ball', 'home', 'staff', 'game', 'manage', 'injury', 'pitch']; // as timed in R2.4 step 1b

async function parallel() {
  const { fork } = require('child_process');
  const rank = (f) => { const i = SLOW.indexOf(f.replace('.test.js', '')); return i < 0 ? SLOW.length : i; };
  const queue = files.slice().sort((a, b) => rank(a) - rank(b)), done = {};
  let next = 0, count = 0, failed = 0;
  const flush = () => { while (next < files.length && done[files[next]]) process.stdout.write(done[files[next++]].text); };
  const one = (f) => new Promise((resolve) => {
    const c = fork(__filename, [], { env: Object.assign({}, process.env, { B3_TEST_FILE: f }), silent: true }), out = [];
    let r = null;
    c.stdout.on('data', (d) => out.push(d));
    c.stderr.on('data', (d) => out.push(d));
    c.on('message', (m) => { r = m; });
    c.on('close', (code) => {
      let text = Buffer.concat(out).toString('utf8');
      if (r) { count += r.count; failed += r.failed; } else { // it threw while loading, or something in it ended the process
        count++; failed++; text += 'FAIL  ' + f.replace('.test.js', '') + ': the file ended early (exit ' + code + ')\n';
      }
      done[f] = { text: text }; flush(); resolve();
    });
  });
  const worker = async () => { while (queue.length) await one(queue.shift()); };
  await Promise.all(Array.from({ length: Math.min(jobs, files.length) }, worker));
  finish(count, failed);
}

(jobs > 1 && !only ? parallel : serial)();
