/* The Reader's Atlas — country data loader (R-5b, 11-09).
   A country's data lives in plain script files (data/<code>/geo.js, books.js, places.js, lines.js) that assign to
   window.RA_GEO and window.RA_DATA, so a double-clicked index.html still works and content packs need no build step.
   load(cfg) injects those files together (they download side by side and run in order), hands their contents back as one
   object and clears the globals for the next country. Loads are queued, so two countries never write the globals at the
   same time; load(cfg, true) goes to the head of the queue: something the reader is waiting for, before the background
   loading. warm(cfgs) starts the downloads of several countries at once, so that their turn in the queue is short.
   Exposed as window.RA_LOAD. */
(function () {
  "use strict";
  const V = (document.currentScript && document.currentScript.dataset.v) || ""; // cache-busting version for data files
  let busy = false;
  const waiting = []; // { code, run } in the order they will be loaded
  const pending = new Map(); // code -> promise, so a country asked for twice loads once
  const url = (src) => src + (V ? (src.includes("?") ? "&" : "?") + "v=" + V : "");
  function script(src, inOrder) {
    return new Promise((resolve, reject) => {
      const s = document.createElement("script");
      if (inOrder) s.async = false;
      s.src = url(src);
      s.onload = () => { s.remove(); resolve(); };
      s.onerror = () => { s.remove(); reject(new Error("failed to load " + src)); };
      document.head.append(s);
    });
  }
  function next() {
    if (busy || !waiting.length) return;
    busy = true;
    const done = () => { busy = false; next(); }; // a failed country does not block the next
    waiting.shift().run().then(done, done);
  }
  const warmed = new Set();
  function warm(cfgs) {
    for (const cfg of cfgs) if (!pending.has(cfg.code)) for (const f of cfg.data) {
      if (warmed.has(f)) continue;
      warmed.add(f);
      const l = document.createElement("link");
      l.rel = "preload"; l.as = "script"; l.href = url(f);
      l.onload = l.onerror = () => l.remove();
      document.head.append(l);
    }
  }
  function load(cfg, soon) {
    if (pending.has(cfg.code)) {
      const at = soon ? waiting.findIndex((x) => x.code === cfg.code) : -1;
      if (at > 0) waiting.unshift(waiting.splice(at, 1)[0]);
      return pending.get(cfg.code);
    }
    let settle;
    const p = new Promise((resolve, reject) => { settle = [resolve, reject]; });
    const run = async () => {
      window.RA_GEO = null;
      window.RA_DATA = {};
      // all of them are waited for, a failed one too: a late file must not write into the next country's globals
      const failed = (await Promise.allSettled(cfg.data.map((f) => script(f, true)))).find((r) => r.status === "rejected");
      if (failed) throw failed.reason;
      const geo = window.RA_GEO, data = window.RA_DATA;
      window.RA_GEO = null;
      window.RA_DATA = {};
      if (!geo || !data.places) throw new Error(`country ${cfg.code}: data files incomplete`);
      return { cfg, geo, data: { books: data.books || [], places: data.places || [], lines: data.lines || [] } };
    };
    const job = { code: cfg.code, run: () => run().then(settle[0], (e) => { settle[1](e); throw e; }) };
    if (soon) waiting.unshift(job); else waiting.push(job);
    pending.set(cfg.code, p);
    p.catch(() => pending.delete(cfg.code)); // so it can be retried
    next();
    return p;
  }
  // data/index.js (tools/build_index.js): which countries hold a linked place, book, author or region. Fetched once,
  // and only when a link points at something not loaded yet; resolves to { place, book, author, region } maps of
  // id -> [country codes], or to null when the file is missing (the app then looks through the countries in turn).
  let indexP = null;
  function index() {
    if (!indexP) indexP = script("data/index.js").then(() => {
      const raw = window.RA_INDEX; window.RA_INDEX = null;
      if (!raw) return null;
      const out = {};
      for (const kind of Object.keys(raw)) {
        out[kind] = new Map();
        for (const codes of Object.keys(raw[kind])) { const list = codes.split(" "); for (const id of raw[kind][codes].split(" ")) out[kind].set(id, list); }
      }
      return out;
    }).catch(() => null);
    return indexP;
  }
  window.RA_LOAD = { load, warm, index };
})();
