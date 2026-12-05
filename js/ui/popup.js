// The popup stack (M3 step 3.1 task 3, Session 45; DESIGN.md section 9: popups only for short choices and confirmations; one
// stack; Escape or Back closes the top popup only; every popup closes when the page changes).
//
//   B3.popup.open(opts)        opens a popup on top of the stack and returns it: { el (the popup), body, close(value) }.
//                              opts: { title, kind: 'dialog' (default; a bottom sheet on phones, centered on desktops) |
//                              'menu' (Settings' drawer: from the left) | 'panel' (one of Settings' panels: laid inside
//                              opts.into, sliding in from the right and out on close; step 3.3 task 7), build(body, popup)
//                              fills it, onClose(value), label (for screen readers when there is no title), into (the
//                              element a panel is laid in; it has no scrim of its own) }
//   B3.popup.confirm(text, opts)  Promise of true or false: a short question with opts.yes (the action's label) and opts.no
//                              ('Cancel'); opts.danger marks the action as destructive
//   B3.popup.closeTop()        closes the top popup (as Escape)
//   B3.popup.closeAll()        closes every popup (the router calls it when the page changes)
//   B3.popup.closeAllThen(fn)  closes every popup as Escape would, then runs fn (a popup's choice that changes the page)
//   B3.popup.depth()           how many are open
//
// How Back works (Claude's default): each popup adds a history entry for the same address (history.pushState), so the
// browser's Back and a phone's back gesture close the top popup and stay on the page. A popup closed another way (Escape,
// its × or a choice) takes its entry back off (history.back), and the popstate that follows is ignored. When the page
// changes, the popups close and their entries stay behind the new page, so Back from it returns to the old page. Where
// pushState fails, popups still work and Back simply changes the page.
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};
  const stack = [];
  let skipPops = 0;
  let histOk = true;
  let after = null; // what to do once the history step of a closing finishes (closeAllThen)

  function focusables(node) {
    return Array.prototype.filter.call(node.querySelectorAll('button, [href], input, select, textarea, [tabindex]:not([tabindex="-1"])'),
      (x) => !x.disabled && x.offsetParent !== null);
  }

  function open(opts) {
    opts = opts || {};
    const { el, button } = B3.dom;
    const depth = stack.length;
    const scrim = el('div', 'scrim');
    scrim.style.zIndex = String(200 + depth * 2);
    const box = el('div', 'popup popup-' + (opts.kind || 'dialog'));
    box.style.zIndex = String(201 + depth * 2);
    box.setAttribute('role', 'dialog');
    box.setAttribute('aria-modal', 'true');
    box.dataset.depth = String(depth);
    const head = el('div', 'popup-head');
    if (opts.title) {
      const h = el('h2', 'popup-title', opts.title);
      h.id = 'popup-title-' + depth;
      box.setAttribute('aria-labelledby', h.id);
      head.append(h);
    } else box.setAttribute('aria-label', opts.label || 'Popup');
    const body = el('div', 'popup-body');
    const p = { el: box, body: body, opener: document.activeElement, onClose: opts.onClose, closed: false, into: opts.into || null };
    const x = button('×', 'close-popup', () => close(p, undefined, true), 'popup-x');
    x.setAttribute('aria-label', 'Close');
    head.append(x);
    box.append(head, body);
    scrim.addEventListener('click', () => close(p, undefined, true));
    p.scrim = scrim;
    p.close = (value) => close(p, value, true);
    stack.push(p);
    if (opts.build) opts.build(body, p);
    if (p.into) p.into.append(box); else document.body.append(scrim, box);
    document.body.classList.add('has-popup');
    if (histOk) {
      try { root.history.pushState({ b3popup: stack.length }, ''); } catch (e) { histOk = false; }
    }
    const f = focusables(body)[0] || x;
    f.focus();
    return p;
  }

  // Closes p and every popup above it. fromUi: closed by Escape, ×, the scrim or a choice, so its history entry goes too.
  function close(p, value, fromUi) {
    const i = stack.indexOf(p);
    if (i < 0) return;
    const gone = stack.splice(i);
    for (const q of gone) q.closed = true;
    for (let k = gone.length - 1; k >= 0; k--) {
      const q = gone[k];
      q.scrim.remove();
      // A panel whose drawer stays open slides out (step 3.3 task 7); anything else goes at once.
      if (q.into && q.into.isConnected && !gone.some((x) => x.el === q.into) && !(B3.look && B3.look.calm())) {
        const node = q.el;
        node.classList.add('popup-out');
        node.setAttribute('aria-hidden', 'true');
        node.inert = true;
        setTimeout(() => node.remove(), 200);
      } else q.el.remove();
      if (q.onClose) { try { q.onClose(k === 0 ? value : undefined); } catch (e) { setTimeout(() => { throw e; }); } }
    }
    if (!stack.length) document.body.classList.remove('has-popup');
    if (fromUi && histOk && gone.length) {
      skipPops += 1;
      try { root.history.go(-gone.length); } catch (e) { skipPops -= 1; }
    }
    const back = gone[0].opener;
    if (back && back.isConnected && typeof back.focus === 'function') back.focus();
  }

  // Closes every popup as the user would (their history entries go too), then runs fn: how a popup's choice changes the
  // page, so no stale popup entries stay behind the new page.
  function closeAllThen(fn) {
    // A history step still under way (a popup that just closed, e.g. a confirm): wait for it, so two steps never race (the
    // M3 review, Session 60).
    if (skipPops > 0) { const prev = after; after = () => { if (prev) prev(); closeAllThen(fn); }; return; }
    if (!stack.length) { fn(); return; }
    const before = skipPops;
    close(stack[0], undefined, true);
    if (skipPops > before) after = fn; else fn();
  }

  function closeTop() { if (stack.length) close(stack[stack.length - 1], undefined, true); }
  // The page changed: close everything and leave the history entries where they are.
  function closeAll() { if (stack.length) close(stack[0], undefined, false); }

  function confirm(text, opts) {
    opts = opts || {};
    return new Promise((resolve) => {
      let answered = false;
      open({
        title: opts.title || null, label: 'Confirm',
        onClose: (v) => { if (!answered) { answered = true; resolve(v === true); } },
        build: (body, p) => {
          const { el, button } = B3.dom;
          body.append(el('p', 'popup-text', text));
          const row = el('div', 'popup-actions');
          row.append(button(opts.no || 'Cancel', 'no', () => p.close(false)),
            button(opts.yes || 'OK', 'yes', () => p.close(true), opts.danger ? 'danger' : 'primary'));
          body.append(row);
        }
      });
    });
  }

  if (root.addEventListener) {
    root.addEventListener('popstate', (e) => {
      if (skipPops > 0) {
        skipPops--;
        if (!skipPops && after) { const fn = after; after = null; fn(); }
        return;
      }
      const want = (e.state && e.state.b3popup) || 0; // how many popups this history entry stands for
      while (stack.length > want) close(stack[stack.length - 1], undefined, false);
    });
    root.addEventListener('keydown', (e) => {
      if (!stack.length) return;
      if (e.key === 'Escape') { e.preventDefault(); closeTop(); return; }
      if (e.key === 'Tab') {
        // Keep the focus inside the top popup.
        const f = focusables(stack[stack.length - 1].el);
        if (!f.length) return;
        const first = f[0], last = f[f.length - 1];
        if (e.shiftKey && document.activeElement === first) { e.preventDefault(); last.focus(); } else if (!e.shiftKey && document.activeElement === last) { e.preventDefault(); first.focus(); }
      }
    });
  }

  B3.popup = { open: open, confirm: confirm, closeTop: closeTop, closeAll: closeAll, closeAllThen: closeAllThen, depth: () => stack.length };
})(typeof globalThis !== 'undefined' ? globalThis : this);
