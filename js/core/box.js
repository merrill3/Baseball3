// Box score and play-by-play, built from a game's log alone. Logic file: no DOM.
//   B3.box.build(g)   { line, teams: [away, home], result }; each team has R, H, E, LOB, PA, errors
//                     (ids of the fielders charged), batting (one line per lineup player: PA AB R H 2B
//                     3B HR RBI BB HBP K SB CS SF GIDP FC ROE OUT, where OUT is outs in play) and pitching
//                     (in order of appearance: outs IP BF P S H R ER BB HBP K HR; HBP from Session 37)
//                     Session 38 (M2 step 2.2): each pitching line also has the decisions W L SV HLD BS and GS GF CG SHO
//                     QS (0 or 1; below), and each team has fielding (one line per player who took the field: id, pos,
//                     outs in the field, PO, A, E; the DH has none)
//   B3.box.decisions(g)  { W, L, SV, HLD: [ids], BS: [ids] } by MLB's scoring rules (below); W, L, SV are ids or null
//   B3.box.text(g)    a printable box score
//   B3.box.plays(g)   the play-by-play, one line per event
//   B3.box.ip(outs)   innings pitched as text: 20 outs is "6.2"
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  const HIT = { '1B': 1, '2B': 2, '3B': 3, HR: 4 };
  const OUT_IN_PLAY = { GO: 1, FO: 1, LO: 1, PO: 1 };
  const BAT_KEYS = ['PA', 'AB', 'R', 'H', '2B', '3B', 'HR', 'RBI', 'BB', 'HBP', 'K', 'SB', 'CS', 'SF', 'GIDP', 'FC', 'ROE', 'OUT', 'CI']; // CI: R2.3r6 (not a season stat)
  const PIT_KEYS = ['outs', 'BF', 'P', 'S', 'H', 'R', 'ER', 'BB', 'HBP', 'K', 'HR', 'WP', 'BK']; // WP, BK: R2.3r3

  function ip(outs) { return Math.floor(outs / 3) + '.' + (outs % 3); }

  function zero(keys, extra) {
    const o = extra || {};
    for (const k of keys) o[k] = 0;
    return o;
  }

  function name(g, id) {
    for (const t of g.teams) if (t.players[id]) return t.players[id].name || id;
    return id;
  }

  function build(g) {
    const teams = g.teams.map((t) => {
      const batting = t.lineup.map((id) => zero(BAT_KEYS, { id: id, name: name(g, id), pos: t.pos[id] }));
      const pitching = t.used.map((id) => zero(PIT_KEYS, { id: id, name: name(g, id) }));
      return { id: t.id, name: t.name, code: t.code, R: 0, H: 0, E: 0, LOB: 0, PA: 0, errors: [], batting: batting, pitching: pitching };
    });
    const bat = {}, pit = {};
    teams.forEach((t, side) => {
      for (const b of t.batting) bat[b.id] = b;
      for (const p of t.pitching) pit[p.id] = p;
      t.side = side;
    });
    const line = [[], []];
    for (const e of g.log) {
      const off = teams[e.h], def = teams[1 - e.h];
      switch (e.e) {
        case 'pitch': {
          const p = pit[e.p];
          p.P++;
          if (e.fe) { def.E++; def.errors.push(e.fe === 'P' ? e.p : g.teams[1 - e.h].byPos[e.fe]); } // a foul fly dropped (state.md 517)
          if (e.r !== 'B' && e.r !== 'H') p.S++; // a pitch that hits the batter counts as a ball (Session 37)
          break;
        }
        case 'pa': {
          const b = bat[e.b], p = pit[e.p];
          b.PA++; off.PA++; p.BF++;
          p.outs += e.out;
          b.RBI += e.rbi;
          if (HIT[e.res]) {
            b.AB++; b.H++; off.H++; p.H++;
            if (e.res !== '1B') b[e.res]++;
            if (e.res === 'HR') p.HR++;
          } else if (e.res === 'BB') { b.BB++; p.BB++; }
          else if (e.res === 'HBP') { b.HBP++; p.HBP++; }
          else if (e.res === 'K') { b.AB++; b.K++; p.K++; }
          else if (OUT_IN_PLAY[e.res]) { b.AB++; b.OUT++; }
          else if (e.res === 'DP') { b.AB++; b.GIDP++; }
          else if (e.res === 'FC') { b.AB++; b.FC++; }
          else if (e.res === 'E') { b.AB++; b.ROE++; def.E++; def.errors.push(e.fl === 'P' ? e.p : g.teams[1 - e.h].byPos[e.fl]); }
          else if (e.res === 'SF') b.SF++;
          else if (e.res === 'CI') { b.CI++; def.E++; def.errors.push(g.teams[1 - e.h].byPos.C); } // R2.3r6: a PA, no AB, E-2
          if (e.err) { def.E++; def.errors.push(e.err.pos === 'P' ? e.p : g.teams[1 - e.h].byPos[e.err.pos]); } // R2.3r2: no ROE
          for (const s of e.sc) {
            bat[s.r].R++; off.R++;
            pit[s.p].R++;
            if (s.er) pit[s.p].ER++;
          }
          break;
        }
        case 'sb': bat[e.r].SB++; break;
        case 'cs': bat[e.r].CS++; pit[e.p].outs++; break;
        // R2.3r3: a wild pitch, passed ball, balk or pickoff throw that gets away; every runner took a base. A pickoff throw's
        // error is the pitcher's (E-1); the passed ball is the catcher's (his fielding line).
        case 'wp': case 'pb': case 'bk': case 'poe': case 'sbe':
          if (e.e === 'wp') pit[e.p].WP++;
          if (e.e === 'bk') pit[e.p].BK++;
          if (e.e === 'poe') { def.E++; def.errors.push(e.p); }
          if (e.e === 'sbe') { def.E++; def.errors.push(e.c); } // R2.3r6: the catcher's throw on a steal got away
          for (const s of e.sc) {
            bat[s.r].R++; off.R++;
            pit[s.p].R++;
            if (s.er) pit[s.p].ER++;
          }
          break;
        case 'half': line[e.h][e.i - 1] = e.runs; off.LOB += e.lob; break;
        default: break; // placed, sub, adv, end
      }
    }
    for (const t of teams) for (const p of t.pitching) p.IP = ip(p.outs);
    // Decisions and the starters' marks (Session 38).
    const d = decisions(g);
    teams.forEach((t, side) => {
      const used = g.teams[side].used, allowed = teams[1 - side].R;
      t.pitching.forEach((p, i) => {
        for (const k of DEC_KEYS) p[k] = 0;
        if (d.W === p.id) p.W = 1;
        if (d.L === p.id) p.L = 1;
        if (d.SV === p.id) p.SV = 1;
        if (d.HLD.indexOf(p.id) >= 0) p.HLD = 1;
        if (d.BS.indexOf(p.id) >= 0) p.BS = 1;
        if (i === 0) {
          p.GS = 1;
          if (used.length === 1) { p.CG = 1; if (allowed === 0) p.SHO = 1; }
          if (p.outs >= 18 && p.ER <= 3) p.QS = 1;
        } else if (i === used.length - 1) p.GF = 1;
      });
      t.fielding = fielding(g, side, t);
    });
    return { line: line, teams: teams, result: g.result };
  }

  // ---- Fielding (Session 38) ----
  // A line for each fielder (lineup players but the DH, and each pitcher): outs he was in the field for, putouts, assists,
  // errors. Credits come from each ball in play's pa.po and pa.a (B3.game, from the play script); a strikeout is the
  // catcher's putout (not one that got by him: R2.3r3); a passed ball is the catcher's PB and a pickoff throw that gets away the
  // pitcher's error; caught stealing is the catcher's assist and the putout of the cover man (B3.ball's: second base
  // SS, third base 3B, home the pitcher); a pitcher's credits go to the one on the mound.
  const CS_COVER = { 1: 'SS', 2: '3B', 3: 'P' }; // by the base the runner left
  function fielding(g, side, box) {
    const t = g.teams[side], rows = {}, list = [];
    const row = (id, pos) => { if (!rows[id]) { rows[id] = { id: id, pos: pos, outs: 0, PO: 0, A: 0, E: 0, PB: 0 }; list.push(rows[id]); } return rows[id]; };
    for (const id of t.lineup) if (t.pos[id] !== 'DH') row(id, t.pos[id]);
    for (const p of box.pitching) row(p.id, 'P').outs = p.outs;
    let total = 0;
    for (const p of box.pitching) total += p.outs;
    for (const id of t.lineup) if (rows[id]) rows[id].outs = total;
    let cur = t.used[0];
    const who = (pos) => (pos === 'P' ? cur : t.byPos[pos]);
    for (const e of g.log) {
      if (e.e === 'sub' && e.side === side) { cur = e.in; continue; }
      if (e.h === side) continue; // his team batting
      if (e.fe) rows[who(e.fe)].E++; // a foul fly dropped, the batter still up
      if (e.e === 'pa') {
        if (e.res === 'K' && !e.k3) rows[who('C')].PO++;
        if (e.po) for (const pos of e.po) rows[who(pos)].PO++;
        if (e.a) for (const pos of e.a) rows[who(pos)].A++;
        if (e.res === 'E') rows[who(e.fl)].E++;
        if (e.err) rows[who(e.err.pos)].E++; // R2.3r2: an error that only gave the runners a base
        if (e.res === 'CI') rows[who('C')].E++; // R2.3r6: catcher's interference
      } else if (e.e === 'cs') {
        rows[who('C')].A++;
        rows[who(CS_COVER[e.from])].PO++;
      } else if (e.e === 'pb') rows[who('C')].PB++;
      else if (e.e === 'poe') rows[who('P')].E++;
      else if (e.e === 'sbe') rows[who(e.pos || 'C')].E++; // R2.3r6; e.pos: ERR.steal
    }
    return list;
  }

  // ---- Decisions (Session 38; MLB's scoring rules 9.17-9.19, with the scorer's judgment as Claude's defaults) ----
  // Win: the pitcher of record of the winning team when it took the lead for the last time (the lead it never gave up);
  //   a starter needs 5 innings (4 in a game shorter than 6), else the win goes to the winning team's reliever with the
  //   most outs (the first of them on a tie).
  // Loss: the pitcher charged with the run that gave the winners that lead.
  // Save: the winning team's last pitcher, not the winner, with an out, who entered with a lead he never gave up and
  //   either entered with a lead of 3 or less and pitched an inning, or with the tying run on base, at bat or on deck,
  //   or pitched 3 innings.
  // Save situation (for holds and blown saves): a reliever enters with a lead of 3 or less, or with the tying run on
  //   base, at bat or on deck. Blown save: in one, the tying run scores while he pitches. Hold: in one, he gets an out
  //   and leaves with the lead, without a blown save, and doesn't finish the game.
  // A tie (Quick Game) has no decisions.
  const DEC_KEYS = ['W', 'L', 'SV', 'HLD', 'BS', 'GS', 'GF', 'CG', 'SHO', 'QS'];
  function decisions(g) {
    const out = { W: null, L: null, SV: null, HLD: [], BS: [] };
    if (!g.result || g.result.reason === 'tie' || g.score[0] === g.score[1]) return out;
    const win = g.score[0] > g.score[1] ? 0 : 1;
    const cur = [g.teams[0].used[0], g.teams[1].used[0]];
    const score = [0, 0];
    let bases = [null, null, null];
    const entry = {}; // reliever id: { lead, sit, blown, outs }
    const outs = {};
    const take = [null, null]; // [side]: { rec, charged } at the last time that side took the lead
    for (const e of g.log) {
      switch (e.e) {
        case 'sub': {
          const s = e.side, lead = score[s] - score[1 - s];
          const on = bases.filter((x) => x).length;
          entry[e.in] = { side: s, lead: lead, sit: lead > 0 && (lead <= 3 || lead <= on + 2), small: lead > 0 && lead <= 3, tying: lead > 0 && lead <= on + 2, blown: false };
          cur[s] = e.in;
          break;
        }
        case 'pa': {
          const def = 1 - e.h;
          outs[e.p] = (outs[e.p] || 0) + e.out;
          for (const r of e.sc) {
            score[e.h]++;
            const d = score[e.h] - score[def];
            if (d === 1) take[e.h] = { rec: cur[e.h], charged: r.p };
            if (d === 0) { const en = entry[cur[def]]; if (en && en.sit && !en.blown) { en.blown = true; out.BS.push(cur[def]); } }
          }
          bases = e.bs.slice();
          break;
        }
        case 'wp': case 'pb': case 'bk': case 'poe': case 'sbe': // R2.3r3: runs and bases from between pitches (R2.3r6: sbe)
          for (const r of e.sc) {
            score[e.h]++;
            const d = score[e.h] - score[1 - e.h];
            if (d === 1) take[e.h] = { rec: cur[e.h], charged: r.p };
            if (d === 0) { const en = entry[cur[1 - e.h]]; if (en && en.sit && !en.blown) { en.blown = true; out.BS.push(cur[1 - e.h]); } }
          }
          bases = e.to.slice();
          break;
        case 'sb': bases[e.from] = bases[e.from - 1]; bases[e.from - 1] = null; break;
        case 'cs': outs[e.p] = (outs[e.p] || 0) + 1; bases[e.from - 1] = null; break;
        case 'adv': bases[e.to - 1] = bases[e.from - 1]; bases[e.from - 1] = null; break;
        case 'placed': bases[1] = e.r; break;
        case 'half': bases = [null, null, null]; break;
        default: break;
      }
    }
    const used = g.teams[win].used, lose = g.teams[1 - win];
    const tk = take[win];
    let W = tk.rec;
    const need = g.rules.innings >= 6 ? 15 : 12;
    if (W === used[0] && (outs[W] || 0) < need && used.length > 1) {
      W = used.slice(1).reduce((best, id) => ((outs[id] || 0) > (outs[best] || 0) ? id : best), used[1]);
    }
    out.W = W;
    out.L = tk.charged;
    if (lose.used.indexOf(out.L) < 0) out.L = lose.used[lose.used.length - 1]; // cannot happen; a guard
    const last = used[used.length - 1], en = entry[last];
    if (last !== W && en && !en.blown && en.lead > 0 && (outs[last] || 0) >= 1 &&
        ((en.small && outs[last] >= 3) || en.tying || outs[last] >= 9)) out.SV = last;
    for (const id of used.slice(1)) {
      const x = entry[id];
      if (id !== last && id !== W && x && x.sit && !x.blown && (outs[id] || 0) >= 1) out.HLD.push(id);
    }
    // Holds go to the losing team's relievers too (MLB's rule): no blown save means he left with the lead.
    for (const id of lose.used.slice(1)) {
      const x = entry[id];
      if (id !== lose.used[lose.used.length - 1] && x && x.sit && !x.blown && (outs[id] || 0) >= 1) out.HLD.push(id);
    }
    return out;
  }

  // ---- Text ----

  function ordinal(n) {
    const s = n % 100 >= 11 && n % 100 <= 13 ? 'th' : ({ 1: 'st', 2: 'nd', 3: 'rd' })[n % 10] || 'th';
    return n + s;
  }
  const pad = (x, n) => String(x).padStart(n);
  const padR = (x, n) => String(x).padEnd(n);

  // A name in a column n wide, always followed by at least one space, so it never runs into the next column (R2.3t).
  // A name too long for it shows the first name as an initial ("H. Kawaguchi"), and one still too long is cut with a
  // period. Claude's default: batting names get 19 characters (all but about 1 in 1,000 generated names fit whole).
  function nameCell(s, n) {
    s = String(s);
    const fit = n - 1;
    if (s.length > fit) {
      const sp = s.indexOf(' ');
      if (sp > 0) s = s[0] + '. ' + s.slice(sp + 1);
      if (s.length > fit) s = s.slice(0, fit - 1) + '.';
    }
    return padR(s, n);
  }
  const NAME_W = 20, POS_W = 4, LABEL_W = NAME_W + POS_W; // the batting lines' name and position columns

  function endText(g) {
    const r = g.result;
    if (!r) return 'In progress';
    const extra = r.innings !== g.rules.innings ? ' in ' + r.innings + ' innings' : '';
    return { final: 'Final' + extra, walkoff: 'Final' + extra + ', walk-off', mercy: 'Final after ' + r.innings + ' innings, mercy rule', tie: 'Tie after ' + r.innings + ' innings' }[r.reason];
  }

  function text(g) {
    const box = build(g);
    const T = box.teams;
    const out = [];
    out.push(T[0].name + ' ' + T[0].R + ', ' + T[1].name + ' ' + T[1].R + ' (' + endText(g) + ')');
    out.push('');
    const n = Math.max(box.line[0].length, box.line[1].length);
    let head = padR('', 6);
    for (let i = 1; i <= n; i++) head += pad(i, 3);
    out.push(head + '    R  H  E');
    for (const t of T) {
      let row = padR(t.code, 6);
      for (let i = 0; i < n; i++) row += pad(box.line[t.side][i] === undefined ? 'X' : box.line[t.side][i], 3);
      out.push(row + '  ' + pad(t.R, 3) + pad(t.H, 3) + pad(t.E, 3));
    }
    for (const t of T) {
      out.push('');
      out.push(padR(t.name, LABEL_W) + '   PA  AB   R   H RBI  BB   K');
      const tot = zero(['PA', 'AB', 'R', 'H', 'RBI', 'BB', 'K']);
      for (const b of t.batting) {
        out.push(nameCell(b.name, NAME_W) + padR(b.pos, POS_W) + ['PA', 'AB', 'R', 'H', 'RBI', 'BB', 'K'].map((k) => { tot[k] += b[k]; return pad(b[k], 4); }).join(''));
      }
      out.push(padR('Totals', LABEL_W) + ['PA', 'AB', 'R', 'H', 'RBI', 'BB', 'K'].map((k) => pad(tot[k], 4)).join(''));
      const notes = [];
      for (const k of ['2B', '3B', 'HR', 'SF', 'GIDP', 'SB', 'CS']) {
        const who = t.batting.filter((b) => b[k]).map((b) => b.name + (b[k] > 1 ? ' ' + b[k] : ''));
        if (who.length) notes.push(k + ': ' + who.join(', '));
      }
      if (t.errors.length) notes.push('E: ' + t.errors.map((id) => name(g, id)).join(', '));
      notes.push('LOB: ' + t.LOB);
      out.push(notes.join('. ') + '.');
    }
    for (const t of T) {
      out.push('');
      out.push(padR(t.name + ' pitching', LABEL_W) + '   IP   H   R  ER  BB   K  HR    P-S');
      for (const p of t.pitching) {
        out.push(nameCell(p.name, LABEL_W) + pad(p.IP, 5) + ['H', 'R', 'ER', 'BB', 'K', 'HR'].map((k) => pad(p[k], 4)).join('') + pad(p.P + '-' + p.S, 7));
      }
      // R2.3r3: wild pitches and balks by the pitchers, passed balls by the catcher; a line only when there are any.
      const notes = [];
      for (const k of ['WP', 'BK']) {
        const who = t.pitching.filter((p) => p[k]).map((p) => p.name + (p[k] > 1 ? ' ' + p[k] : ''));
        if (who.length) notes.push(k + ': ' + who.join(', '));
      }
      const pbs = (t.fielding || []).filter((f) => f.PB).map((f) => name(g, f.id) + (f.PB > 1 ? ' ' + f.PB : ''));
      if (pbs.length) notes.push('PB: ' + pbs.join(', '));
      if (notes.length) out.push(notes.join('. ') + '.');
    }
    return out.join('\n');
  }

  const FIELD = { LF: 'left', CF: 'center', RF: 'right' };
  const BASE = { 1: 'first', 2: 'second', 3: 'third', 4: 'home' };
  // The fielder by role, for "reaches on an error by the shortstop" (R2.3t; B3.data.POS_NAME names the position).
  const ROLE = {
    P: 'pitcher', C: 'catcher', '1B': 'first baseman', '2B': 'second baseman', '3B': 'third baseman',
    SS: 'shortstop', LF: 'left fielder', CF: 'center fielder', RF: 'right fielder'
  };
  // A double (or triple) play worded by its batted ball (R2.3t): a ground-ball play by the ball's type (a line drive
  // fielded on the hop lines into it), a ball caught in the air with a runner doubled off by the catch's code.
  const BB_VERB = { ground: 'grounds', line: 'lines', fly: 'flies', popup: 'pops' };
  const CAUGHT_VERB = { LO: 'lines', FO: 'flies', PO: 'pops' };
  function multiPlay(e, verb, pos) { return verb + ' into a ' + (e.out >= 3 ? 'triple' : 'double') + ' play, ' + pos; }

  function list(names) {
    return names.length < 2 ? names.join('') : names.slice(0, -1).join(', ') + ' and ' + names[names.length - 1];
  }

  function paText(g, e, lastPitch) {
    const who = name(g, e.b);
    const pos = B3.data.POS_NAME[e.fl] || e.fl;
    const dir = FIELD[e.fl] || pos;
    let s;
    switch (e.res) {
      case '1B': s = 'singles to ' + dir; break;
      case '2B': s = 'doubles to ' + dir; break;
      case '3B': s = 'triples to ' + dir; break;
      case 'HR': s = 'homers to ' + dir + (e.sc.length === 4 ? ' (grand slam)' : ''); break;
      case 'BB': s = 'walks'; break;
      case 'HBP': s = 'is hit by a pitch'; break;
      case 'K':
        s = 'strikes out ' + (lastPitch && lastPitch.r === 'C' ? 'looking' : 'swinging');
        if (e.k3) s += '. Strike three gets by the catcher; ' + who + ' reaches first'; // R2.3r3
        break;
      case 'GO': s = 'grounds out to ' + pos; break;
      case 'FO': case 'LO': case 'PO':
        s = e.out >= 2 ? multiPlay(e, CAUGHT_VERB[e.res], pos) : CAUGHT_VERB[e.res] + ' out to ' + pos;
        break;
      case 'DP': s = multiPlay(e, BB_VERB[e.bb] || 'grounds', pos); break;
      case 'FC': s = 'reaches on a fielder\'s choice, ' + pos; break;
      case 'E': s = 'reaches on an error by the ' + (ROLE[e.fl] || pos); break;
      case 'CI': s = null; break; // R2.3r6: worded below
      case 'SF': s = 'hits a sacrifice fly to ' + pos; break;
      default: s = e.res;
    }
    let line = s === null ? 'Catcher\'s interference; ' + who + ' to first.' : who + ' ' + s + '.';
    if (e.tag && !e.tag.ok) line += ' ' + name(g, e.tag.r) + ' is thrown out tagging from ' + BASE[e.tag.from] + '.';
    else if (e.tag && e.tag.ok && e.tag.from < 3) line += ' ' + name(g, e.tag.r) + ' tags up and takes ' + BASE[e.tag.from + 1] + '.';
    // R2.3r2: an error that only gave the runners a base (Claude's default wording, R2.3t's form).
    if (e.err && e.err.r.length) {
      line += ' ' + list(e.err.r.map((id) => name(g, id))) + (e.err.r.length > 1 ? ' advance' : ' advances') + ' on an error by the ' +
        (ROLE[e.err.pos] || B3.data.POS_NAME[e.err.pos] || e.err.pos) + '.';
    }
    const runners = e.sc.filter((x) => !(e.res === 'HR' && x.r === e.b));
    if (runners.length) line += ' ' + list(runners.map((x) => name(g, x.r))) + (runners.length > 1 ? ' score.' : ' scores.');
    if (e.rbi && e.res !== 'HR') line += ' (' + e.rbi + ' RBI)';
    return line;
  }

  // R2.3r3: what happened between pitches, and where each runner went (Claude's default wording; no pronouns).
  const MOVE = { wp: 'Wild pitch', pb: 'Passed ball', bk: 'Balk', poe: 'Pickoff throw gets away' };
  function moveText(g, e) {
    const went = [];
    for (let k = 2; k >= 0; k--) if (e.bs[k]) went.push(name(g, e.bs[k]) + (k === 2 ? ' scores' : ' to ' + BASE[k + 2]));
    return MOVE[e.e] + '; ' + list(went) + '.';
  }

  function plays(g) {
    const out = [];
    let cur = null, lastPitch = null;
    const score = [0, 0];
    const T = g.teams;
    for (const e of g.log) {
      if (e.e === 'end') {
        out.push(endText(g) + ': ' + T[0].code + ' ' + e.score[0] + ', ' + T[1].code + ' ' + e.score[1] + '.');
        break;
      }
      const key = e.i + '.' + e.h;
      if (key !== cur) {
        cur = key;
        out.push((e.h === 0 ? 'Top' : 'Bottom') + ' of the ' + ordinal(e.i) + ' (' + T[e.h].name + ' batting)');
      }
      switch (e.e) {
        case 'pitch':
          lastPitch = e;
          if (e.fe) out.push('  ' + name(g, e.b) + '\'s foul fly is dropped, an error by the ' + ROLE[e.fe] + '.');
          break;
        case 'pa':
          score[e.h] += e.sc.length;
          out.push('  ' + paText(g, e, lastPitch) + (e.sc.length ? ' ' + T[0].code + ' ' + score[0] + ', ' + T[1].code + ' ' + score[1] + '.' : ''));
          break;
        case 'placed': out.push('  ' + name(g, e.r) + ' starts the inning on second base.'); break;
        case 'sub': out.push('  Pitching change: ' + name(g, e.in) + ' replaces ' + name(g, e.out) + '.'); break;
        case 'sb': out.push('  ' + name(g, e.r) + ' steals ' + BASE[e.from + 1] + '.'); break;
        case 'cs': out.push('  ' + name(g, e.r) + ' is caught stealing ' + BASE[e.from + 1] + '.'); break;
        case 'adv': out.push('  ' + name(g, e.r) + ' takes ' + BASE[e.to] + ' on the throw.'); break;
        case 'wp': case 'pb': case 'bk': case 'poe':
          score[e.h] += e.sc.length;
          out.push('  ' + moveText(g, e) + (e.sc.length ? ' ' + T[0].code + ' ' + score[0] + ', ' + T[1].code + ' ' + score[1] + '.' : ''));
          break;
        case 'sbe': { // R2.3r6: joined to the steal's line: "... steals second and takes third on the throwing error."
          score[e.h] += e.sc.length;
          const k = e.bs.indexOf(e.r), more = [];
          if (e.n !== undefined) { // ERR.steal: the runner's own bases, none to two; a runner on third scores
            const end = k + e.n, on3 = k === 1 && e.bs[2] ? name(g, e.bs[2]) + ' scores' : '';
            const t = (e.n ? (end >= 3 ? ' and scores' : ' and takes ' + BASE[end + 1]) + ' on the throwing error' + (on3 ? '; ' + on3 : '') : '; ' + on3 + ' on the throwing error') +
              '.' + (e.sc.length ? ' ' + T[0].code + ' ' + score[0] + ', ' + T[1].code + ' ' + score[1] + '.' : '');
            const was = out[out.length - 1], own = was && was.endsWith(name(g, e.r) + ' steals ' + BASE[k + 1] + '.');
            if (own) out[out.length - 1] = was.slice(0, -1) + t;
            else out.push('  ' + (e.n ? name(g, e.r) + t.replace(/^ and /, ' ') : t.slice(2)));
            break;
          }
          for (let m = k + 1; m <= 2 && e.bs[m]; m++) more.push(name(g, e.bs[m]) + (m === 2 ? ' scores' : ' to ' + BASE[m + 2]));
          const tail = (k === 2 ? ' and scores on the throwing error' : ' and takes ' + BASE[k + 2] + ' on the throwing error') +
            (more.length ? '; ' + list(more) : '') + '.' + (e.sc.length ? ' ' + T[0].code + ' ' + score[0] + ', ' + T[1].code + ' ' + score[1] + '.' : '');
          const prev = out[out.length - 1];
          if (prev && prev.endsWith(' steals ' + BASE[k + 1] + '.')) out[out.length - 1] = prev.slice(0, -1) + tail;
          else out.push('  ' + name(g, e.r) + tail.replace(/^ and /, ' '));
          break;
        }
        case 'half':
          out.push('  ' + e.runs + (e.runs === 1 ? ' run' : ' runs') + ', ' + e.lob + ' left on base.');
          break;
        default: break;
      }
    }
    return out;
  }

  B3.box = { build: build, text: text, plays: plays, ip: ip, decisions: decisions };
})(typeof globalThis !== 'undefined' ? globalThis : this);
