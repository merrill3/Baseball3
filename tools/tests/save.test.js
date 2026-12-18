// Saving (M2 step 2.4, Session 40): a saved franchise plays on exactly as the original; the checks and the upgrade steps.
'use strict';
const assert = require('assert');
const { loadCore } = require('../lib/load');
const fs = require('fs');
const path = require('path');
const zlib = require('zlib');

module.exports = function (reg) {
  const t = reg.test;
  const B3 = loadCore();
  const L = B3.league.create('save-test');
  const user = L.teams[3].id;
  const S = B3.season.create(L, { user: user, keepDays: 3 });
  B3.season.sim(L, S, { days: 6 });
  const text = B3.save.text(B3.save.pack(L, S));

  const refused = (fn, code) => {
    try { fn(); } catch (e) { assert.ok(e.refused, 'a Refused: ' + e.message); assert.strictEqual(e.code, code); assert.ok(e.message.length > 10); return; }
    assert.fail('not refused (' + code + ')');
  };

  t('save: a saved and loaded franchise plays on exactly as the original (league, rosters, injuries, results)', () => {
    const got = B3.save.unpack(B3.save.parse(text));
    assert.strictEqual(JSON.stringify(got.upgraded), '[]');
    assert.strictEqual(got.league.byId(user).full, L.byId(user).full);
    assert.strictEqual(JSON.stringify(got.league.teams), JSON.stringify(L.teams));
    const S2 = got.season;
    B3.season.sim(L, S, { days: 4 });
    B3.season.sim(got.league, S2, { days: 4 });
    assert.strictEqual(JSON.stringify(S2), JSON.stringify(S));
    assert.strictEqual(JSON.stringify(got.league.teams), JSON.stringify(L.teams));
    const sum = B3.save.summary(B3.save.pack(got.league, S2));
    assert.strictEqual(sum.team, L.byId(user).full);
    assert.strictEqual(sum.day, 10);
    assert.ok(/^\d+-\d+$/.test(sum.record));
  });

  t('save: refusals with plain messages (not a save, Baseball1, newer, damaged)', () => {
    refused(() => B3.save.parse('hello'), 'notSave');
    refused(() => B3.save.parse('{"a":1}'), 'notSave');
    refused(() => B3.save.parse(text.slice(0, text.length - 50)), 'broken');
    refused(() => B3.save.check({ version: 1, seed: 7, userTeamId: 'NYY', teams: [] }), 'baseball1');
    const x = JSON.parse(text);
    x.saveVersion = B3.save.VERSION + 1;
    refused(() => B3.save.check(x), 'newer');
    const y = JSON.parse(text);
    y.league.schedule.games[0].home = 'nobody';
    refused(() => B3.save.check(y), 'broken');
    const z = JSON.parse(text);
    delete z.season;
    refused(() => B3.save.check(z), 'broken');
    const w = JSON.parse(text);
    w.season.user = 'nobody';
    refused(() => B3.save.check(w), 'broken');
  });

  t('save: the upgrade steps run in order from the save\'s version, on a copy', () => {
    const save = JSON.parse(text);
    const V = B3.save.VERSION, seen = [];
    const steps = {};
    steps[V] = (x) => { seen.push(V); x.season.note = 'next'; };
    steps[V + 1] = (x) => { seen.push(V + 1); x.season.note += ' after'; };
    const got = B3.save.unpack(save, steps);
    assert.strictEqual(JSON.stringify(got.upgraded), JSON.stringify([V, V + 1]));
    assert.deepStrictEqual(seen, [V, V + 1]);
    assert.strictEqual(got.save.saveVersion, V + 2);
    assert.strictEqual(got.season.note, 'next after');
    assert.strictEqual(save.saveVersion, V, 'the argument is not changed');
    assert.strictEqual(save.season.note, undefined);
    // A missing step is a damaged save, not a silent skip.
    refused(() => B3.save.unpack(JSON.parse(text), { [V + 1]: () => {} }), 'broken');
  });

  // The ratings overhaul's clean reset (R2.0b; the charter, owner's choice): a version-1 save, from before the overhaul, is
  // refused with a plain message, not converted. The stored version-1 save (Session 40) is gone; a hand-made one stands in.
  t('save: a version-1 save (before the ratings overhaul) is refused as preOverhaul', () => {
    const x = JSON.parse(text);
    x.saveVersion = 1;
    refused(() => B3.save.check(x), 'preOverhaul');
    refused(() => B3.save.parse(JSON.stringify(x)), 'preOverhaul');
    try { B3.save.check(x); } catch (e) { assert.strictEqual(e.message, 'This franchise was saved before the ratings overhaul and can\'t be opened. Start a new franchise.'); }
  });

  // The stored version-2 save (tools/makefixture.js: league 'fixture-v2', 3 days played). Until the overhaul merges, a Phase 2 step
  // that changes what a save holds remakes it; after that, a format change adds an upgrade step (B3.save.STEPS) so this still loads.
  t('save: the stored version-2 save loads (through any upgrade steps) and plays on', () => {
    const file = path.join(__dirname, 'fixtures', 'save-v2.json.gz');
    const save = B3.save.parse(zlib.gunzipSync(fs.readFileSync(file)).toString('utf8'));
    assert.strictEqual(save.saveVersion, 2);
    const got = B3.save.unpack(save);
    assert.strictEqual(got.upgraded.length, B3.save.VERSION - 2);
    const S = got.season, L = got.league;
    assert.strictEqual(S.day, 3);
    const before = Object.keys(S.results).length;
    B3.season.sim(L, S, { days: 2 });
    let games = 0;
    for (let d = 3; d < 5; d++) games += B3.season.gamesOn(L, S, d).length;
    assert.strictEqual(Object.keys(S.results).length, before + games);
    for (const id in S.teams) assert.strictEqual(S.teams[id].W + S.teams[id].L, S.teams[id].games);
  });

  // R2.3k2a: version 3 adds Game Calling. STEPS[2] gives every catcher of a version-2 save the value a new league would draw for
  // the same player (B3.players.gameCallingOf, from the id), and nothing else in the save changes.
  t('save: STEPS[2] gives a version-2 save\'s catchers Game Calling, from the id, and changes nothing else', () => {
    assert.strictEqual(B3.save.VERSION, 3);
    assert.strictEqual(JSON.parse(text).saveVersion, 3, 'a new save is version 3');
    const file = path.join(__dirname, 'fixtures', 'save-v2.json.gz');
    const save = B3.save.parse(zlib.gunzipSync(fs.readFileSync(file)).toString('utf8'));
    const lists = ['regulars', 'bench', 'starters', 'relievers', 'reserves'];
    const players = (teams) => [].concat(...teams.map((tm) => [].concat(...lists.map((k) => tm.org[k]))));
    for (const p of players(save.league.teams)) assert.strictEqual(p.ratings.gameCalling, undefined, 'the fixture predates Game Calling');
    const got = B3.save.unpack(save);
    assert.strictEqual(JSON.stringify(got.upgraded), '[2]');
    const after = players(got.league.teams);
    const cs = after.filter((p) => p.pos === 'C');
    assert.ok(cs.length >= 60, 'catchers: ' + cs.length);
    for (const p of after) assert.strictEqual(p.ratings.gameCalling !== undefined, p.pos === 'C', p.id + ' gameCalling');
    for (const p of cs) assert.strictEqual(p.ratings.gameCalling, B3.players.gameCallingOf(p), p.id);
    // Everything else as it was: take the new key out again and the league is the saved one.
    const strip = JSON.parse(JSON.stringify(got.league.teams));
    for (const p of players(strip)) delete p.ratings.gameCalling;
    assert.strictEqual(JSON.stringify(strip), JSON.stringify(save.league.teams));
    assert.strictEqual(JSON.stringify(got.season), JSON.stringify(save.season));
    // The upgraded save packs as version 3 and loads with no step; a catcher that already has the key keeps it.
    const again = B3.save.unpack(B3.save.parse(B3.save.text(B3.save.pack(got.league, got.season))));
    assert.strictEqual(JSON.stringify(again.upgraded), '[]');
    const x = JSON.parse(JSON.stringify(save));
    const c0 = players(x.league.teams).find((p) => p.pos === 'C');
    c0.ratings.gameCalling = 77;
    const kept = B3.save.unpack(x);
    assert.strictEqual(players(kept.league.teams).find((p) => p.id === c0.id).ratings.gameCalling, 77);
    // A damaged version-2 save is still refused, not upgraded into a crash.
    const bad = JSON.parse(JSON.stringify(save));
    bad.league.teams = 'none';
    refused(() => B3.save.unpack(bad), 'broken');
    const noSeason = JSON.parse(JSON.stringify(save));
    delete noSeason.season;
    refused(() => B3.save.parse(JSON.stringify(noSeason)), 'broken');
  });
};
