// Small DOM helpers shared by the screens (M3 step 3.1, Session 45). Claude's defaults.
//   B3.dom.el(tag, cls, text)                 an element with a class and text
//   B3.dom.button(text, act, onClick, cls)    a button (type=button) with data-act for the browser checks
//   B3.dom.link(text, href, cls)              a link
//   B3.dom.h(tag, attrs, ...children)         an element with attributes and children (strings become text)
(function (root) {
  'use strict';
  const B3 = root.B3 = root.B3 || {};

  function el(tag, cls, text) {
    const e = document.createElement(tag);
    if (cls) e.className = cls;
    if (text !== undefined && text !== null) e.textContent = text;
    return e;
  }
  function button(text, act, onClick, cls) {
    const b = el('button', 'btn' + (cls ? ' ' + cls : ''), text);
    b.type = 'button';
    if (act) b.dataset.act = act;
    if (onClick) b.addEventListener('click', onClick);
    return b;
  }
  function link(text, href, cls) {
    const a = el('a', cls, text);
    a.href = href;
    return a;
  }
  function h(tag, attrs) {
    const e = document.createElement(tag);
    for (const k in attrs || {}) {
      const v = attrs[k];
      if (v === null || v === undefined || v === false) continue;
      if (k === 'class') e.className = v;
      else if (k === 'text') e.textContent = v;
      else if (k.slice(0, 2) === 'on') e.addEventListener(k.slice(2), v);
      else e.setAttribute(k, v === true ? '' : v);
    }
    for (let i = 2; i < arguments.length; i++) {
      const c = arguments[i];
      if (c === null || c === undefined || c === false) continue;
      if (Array.isArray(c)) { for (const x of c) if (x) e.append(x); } else e.append(c);
    }
    return e;
  }

  B3.dom = { el: el, button: button, link: link, h: h };
})(typeof globalThis !== 'undefined' ? globalThis : this);
