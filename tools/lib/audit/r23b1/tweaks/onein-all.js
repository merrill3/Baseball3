'use strict';
// R2.3b1 sweep point (B3_TWEAK, tools/lib/load.js): CPU.pull.oneInning ['CL','SU'] -> ['CL','SU','MR'] (middle relief one inning too)
module.exports = (B3) => { B3.tune.CPU.pull.oneInning = ['CL', 'SU', 'MR']; };
