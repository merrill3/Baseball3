// R2.3d1 (the launch-and-soft sweep; docs/overhaul/phase2-r23.md section 2): one point of the grid as a tweak module, for
// B3_TWEAK (tools/lib/load.js) or batted.js --tweak. Measuring only: nothing here goes into tune.js.
// The point comes from the environment: B3_D1="share=0.5,soft=1,offLoss=0.36,collision=0.22" (each optional).
//   share      the launch shift's share, 0 (today's knobs) to 1 (state.md 180's settings re-fitted on today's flight,
//              tools/lib/audit/d1/shift.json): each knob is today's value + share x (the fit's - today's) (Claude's default:
//              a straight line in every knob)
//   soft       PIT.soft (0.89 in R2.3d1; R2.3d2 deleted the key and its factor, so on today's code this sets nothing)
//   offLoss    SWING.offLoss, the run hold on mishits
//   collision  SWING.collision, the squared-up exit-speed lever (Claude's default: it scales a squared-up ball's exit speed,
//              collision x pitch speed + (1 + collision) x bat speed, so it takes the most off the balls met best)
//   any other  Section.key=value sets that tune value (for the fit's own trial points), e.g. BAT.launchK=29
'use strict';
const fs = require('fs');
const path = require('path');

const SHIFT = path.join(__dirname, 'audit', 'd1', 'shift.json');
// The knobs the launch shift moves, by section.
const KNOBS = [['BAT', 'launchK'], ['BAT', 'launchSd'], ['SWING', 'launchBase'], ['SWING', 'attack'], ['SWING', 'launchCurve'],
  ['SWING', 'launchCurveUnder'], ['SWING', 'offUnder']];
// state.md 180's settings (fitted on the old flight); shift.json, once written, holds the re-fit.
const S180 = { launchK: 29.1, launchSd: 6.0, launchBase: 0.66, attack: 16.1, launchCurve: 0.045, launchCurveUnder: 0.19, offUnder: 0.77 };

function parse(s) {
  const o = {};
  for (const kv of String(s || '').split(',').filter(Boolean)) {
    const i = kv.indexOf('=');
    o[kv.slice(0, i).trim()] = Number(kv.slice(i + 1));
  }
  return o;
}

function shiftTarget() {
  return fs.existsSync(SHIFT) ? JSON.parse(fs.readFileSync(SHIFT, 'utf8')).knobs : S180;
}

function apply(B3, point) {
  const T = B3.tune, p = point || {};
  if (p.share !== undefined && p.share !== 0) {
    const fit = shiftTarget();
    for (const [sec, k] of KNOBS) T[sec][k] = T[sec][k] + p.share * (fit[k] - T[sec][k]);
  }
  if (p.soft !== undefined) T.PIT.soft = p.soft;
  if (p.offLoss !== undefined) T.SWING.offLoss = p.offLoss;
  if (p.collision !== undefined) T.SWING.collision = p.collision;
  for (const k of Object.keys(p)) {
    const i = k.indexOf('.');
    if (i > 0) T[k.slice(0, i)][k.slice(i + 1)] = p[k];
  }
  return B3;
}

module.exports = (B3) => apply(B3, parse(process.env.B3_D1));
module.exports.apply = apply;
module.exports.parse = parse;
module.exports.KNOBS = KNOBS;
module.exports.S180 = S180;
