/* The Reader's Atlas — the first-visit tour (12-06).
   A short guided walk for someone who has never been here: one thing at a time is ringed, a hand-inked arrow runs
   from a small card to it, and Next moves on. The tour drives the atlas itself (it opens the United Kingdom, then a
   place, as a click would), so each step is shown on the real page, not on a picture of it.
   When it starts by itself (auto, below), only in two cases:
   - a visitor who is not signed in, on the first visit in this browser,
     starting on the world page, after the opening animation;
   - a new account's first sign-in (the email confirmed by this very sign-in), unless this browser has already shown it
     (a visitor who watched it, then signed up, is not shown it twice).
   It counts as seen as soon as it has started (ra.tour = "done"), whether it is finished, skipped or left half-way.
   A returning reader on a new browser or device is not shown it. The ? beside the language button plays it again.
   Words: js/i18n.js, `tour`. Styles: css/style.css, .tour-*. Nothing in js/app.js knows about the tour: it moves about
   by putting a route in the address and announcing it, the same way the browser's Back button does; when it ends,
   the reader is put back on the page where it began.
   window.RA_TOUR = { start(), running() }. */
(function () {
  "use strict";
  const RS = window.RA_STORE;
  const CLOUD = window.RA_CLOUD;
  const T = () => window.RA_I18N[RS.prefs.get("lang", "en") === "zh" ? "zh" : "en"].tour;
  const reduce = window.matchMedia && matchMedia("(prefers-reduced-motion: reduce)").matches;
  const $ = (sel) => document.querySelector(sel);
  const visible = (el) => { if (!el) return false; const r = el.getBoundingClientRect(); return r.width > 0 && r.height > 0; };
  // several things ringed as one (the two tabs): a stand-in that answers with the box around them all
  const together = (...els) => {
    els = els.filter(visible);
    if (!els.length) return null;
    return { getBoundingClientRect() {
      const rs = els.map((e) => e.getBoundingClientRect());
      const left = Math.min(...rs.map((r) => r.left)), top = Math.min(...rs.map((r) => r.top));
      const right = Math.max(...rs.map((r) => r.right)), bottom = Math.max(...rs.map((r) => r.bottom));
      return { left, top, right, bottom, width: right - left, height: bottom - top };
    }, closest: () => null };
  };

  // a step: key (its words), route (where the atlas should be; undefined = stay), target (what to ring; none = a card
  // in the middle), side (where the card goes, by preference), pad (space between the ring and the thing)
  // key, route and side may be functions: the words and the pages depend on who is reading (signed out, My travels
  // and My books are a sign-in card; signed in, the reader's own pages) and on the book picked up on the way.
  // when: the step is shown only if this says so. enter / leave: run as the step opens and closes.
  const signedOut = () => !!(CLOUD && CLOUD.gated && !CLOUD.user());
  const tab = (v) => $(`.tabs .tab[data-view="${v}"]`);
  const PLACE = "#/place/westminster-bridge";
  // the book the tour picks up from the place's lines, to open, favourite and put on the shelf
  const demo = { id: "wordsworth-poems", title: "", author: "" };
  function pickBook() {
    const bl = $("#reader .quote [data-book]");
    if (!bl) return null;
    demo.id = bl.dataset.book; demo.title = bl.textContent.trim();
    demo.author = (bl.parentElement.textContent.replace(bl.textContent, "").split(/[·,，]/).map((x) => x.trim()).filter(Boolean)[0]) || "";
    return bl;
  }
  // an empty shelf gets that book as a sample while the tour shows it; nothing is saved, and the shelf is put back
  // A signed-out visitor has no shelf (My books is a sign-in card): a small one is stood under the card for the tour.
  let sample = null;
  function putSample() {
    if (!window.RA_SHELF || sample) return;
    let wrap = $("#reader .shelf-wrap"), made = false;
    if (!wrap) {
      const card = $("#reader .acct-card");
      if (!card) return;
      wrap = document.createElement("div");
      wrap.className = "shelf-wrap";
      card.after(wrap);
      card.hidden = true;                                          // the sign-in card waits for the last step
      made = true;
    } else if (wrap.querySelector("[data-shelf-book]")) return;   // the reader has favourites of their own: show those
    sample = { wrap, html: wrap.innerHTML, made };
    wrap.innerHTML = RA_SHELF.html([{ id: demo.id, title: demo.title || demo.id, author: demo.author }], 0).svg;
    wrap.classList.add("is-tour-sample");
    if (RA_SHELF.fit) RA_SHELF.fit(wrap);
  }
  function takeSample() {
    if (sample && sample.wrap.isConnected) {
      if (sample.made) { const card = $("#reader .acct-card"); if (card) card.hidden = false; sample.wrap.remove(); }
      else { sample.wrap.innerHTML = sample.html; sample.wrap.classList.remove("is-tour-sample"); }
    }
    sample = null;
  }
  // the sample pulled off the shelf and opened, as a click on it would; closed again as the step ends
  async function openSample() {
    const spine = $("#reader .shelf-wrap [data-shelf-book]");
    if (!spine || !window.RA_BOOKOPEN || RA_BOOKOPEN.isOpen()) return;
    root.classList.add("is-over");
    spine.dispatchEvent(new MouseEvent("click", { bubbles: true }));
    // the card comes up once the book lies open (so Next cannot be pressed while it is still flying), at most 8 s
    for (let k = 0; k < 80 && !document.querySelector(".ob.is-open"); k++) await wait(100);
  }
  async function closeSample() {
    // the book refuses to close while it is still opening: ask again until it is shut (at most about 10 s)
    for (let k = 0; k < 50 && window.RA_BOOKOPEN && RA_BOOKOPEN.isOpen(); k++) { await RA_BOOKOPEN.close(true); await wait(200); }
    if (root) root.classList.remove("is-over");
    takeSample();
  }
  // a flag planted on the place's marker, one kind after another (wishlist, trip, been), while the step is open;
  // nothing is put on any list, and the flag comes down as the step ends
  let flagRun = 0, flagDown = null;
  function plantFlags() {
    const run = ++flagRun;
    (async () => {
      for (let k = 0; run === flagRun; k = (k + 1) % 3) {
        for (let n = 0; n < 40 && run === flagRun && !(window.RA_FLAGS && $('#map .marker[data-id="westminster-bridge"]')); n++) await wait(100);
        if (run !== flagRun || !window.RA_FLAGS) return;
        if (flagDown) flagDown();
        flagDown = RA_FLAGS.demo("westminster-bridge", ["wish", "trip", "been"][k]);
        if (!flagDown) return;                                            // the reader's own flag is there: leave it be
        await wait(reduce ? 2000 : 1600);
      }
    })();
  }
  function pullFlags() { flagRun++; if (flagDown) flagDown(); flagDown = null; }
  // The order: first everything the atlas does, shown on the real pages (a place, its lines, a flag, a book, the
  // shelf); then, once, where it is all kept: signed out, one closing card about signing in; signed in, their travels
  // and their account.
  const STEPS = [
    { key: "welcome", route: "" },
    { key: "country", route: "", target: () => $('#map .country.is-open[data-iso="GBR"]'), side: ["right", "bottom", "left"], pad: 10, panel: false },
    { key: "portrait", route: "#/uk", target: () => $("#reader .portrait-sheet"), side: ["left", "bottom"], pad: 2, maxH: 320 },
    { key: "spot", route: PLACE, target: () => $('#map .marker[data-id="westminster-bridge"]'), side: ["right", "left", "bottom"], pad: 8 },
    { key: "lines", route: PLACE, target: () => $("#reader .quote"), side: ["left", "bottom"] },
    { key: "keep", route: PLACE, target: () => $("#reader .actions"), side: ["left", "top"] },
    { key: "flag", route: PLACE, target: () => $('#map .marker[data-id="westminster-bridge"]'), side: ["right", "left", "bottom"], pad: 16, enter: plantFlags, leave: pullFlags },
    { key: "bookLink", route: PLACE, target: pickBook, side: ["left", "bottom"], pad: 4 },
    { key: "fave", route: () => `#/book/${demo.id}`, target: () => $("#reader [data-fave]"), side: ["left", "bottom"], pad: 5 },
    { key: "shelf", route: "#/reading", enter: putSample, leave: (to) => { if (!to || to.key !== "open") takeSample(); },
      target: () => $("#reader .shelf-wrap [data-shelf-book]") || $("#reader .shelf-wrap"), side: ["left", "bottom"], pad: 8 },
    { key: "open", route: "#/reading", dock: true, enter: async () => { putSample(); await openSample(); }, leave: closeSample },
    { key: "search", target: () => $("#search-input"), side: ["bottom", "left"] },
    // signed out: the one card about signing in, over the two tabs and the sign-in card
    { key: "signIn", route: "#/reading", when: signedOut,
      target: () => together(tab("travel"), tab("reading"), $("#reader .acct-card")), side: ["left", "bottom"], pad: 6 },
    // signed in: their travels, then their account
    { key: "travels", route: "#/travel", when: () => !signedOut(), target: () => together(tab("travel"), $("#reader .tstats")), side: ["left", "bottom"] },
    { key: "account", route: "#/travel", when: () => !signedOut(), target: () => $("#account-btn"), side: ["bottom", "left"], pad: 5 },
    { key: "end", route: "" },
  ];
  const applies = (s) => !s.when || s.when();

  let follow = 0, root = null, hole = null, card = null, ink = null, at = -1, busy = false, lastFocus = null, home = "";

  // go to a route as the Back button would: put it in the address, then tell the page
  function go(route) {
    if ((location.hash || "") === route) return;
    history.replaceState(history.state, "", route || location.pathname + location.search);
    window.dispatchEvent(new PopStateEvent("popstate", { state: history.state }));
  }
  const wait = (ms) => new Promise((ok) => setTimeout(ok, ms));
  // bring a thing in the reading panel into view by scrolling the panel itself, up or down only. (scrollIntoView would
  // also scroll the page frame sideways, which has overflow hidden: the whole atlas then sat 30-odd px to the left,
  // with a strip of bare paper down the right, until the page was reloaded.)
  function intoView(el) {
    const panel = $("#reader");
    if (!panel) return;
    const p = panel.getBoundingClientRect(), r = el.getBoundingClientRect(), m = 16;
    if (r.top < p.top + m) panel.scrollTop -= p.top + m - r.top;
    else if (r.bottom > p.bottom - m) panel.scrollTop += Math.min(r.bottom - (p.bottom - m), r.top - (p.top + m));
  }
  // and should anything still have moved the frame sideways, put it back
  const square = () => { for (const el of document.querySelectorAll(".layout, .map-pane, .panel")) if (el.scrollLeft) el.scrollLeft = 0; };
  const box = (el) => { const r = el.getBoundingClientRect(); return [r.left, r.top, r.right, r.bottom].map(Math.round).join(","); };
  // wait until a thing has stopped moving (two looks 120 ms apart agree), for at most 1.5 s
  async function settled(el) {
    let last = box(el);
    for (let k = 0; k < 12; k++) { await wait(120); const now = box(el); if (now === last) return; last = now; }
  }
  async function until(fn, ms) {
    const end = Date.now() + ms;
    while (Date.now() < end) { const v = fn(); if (v && visible(v)) return v; await wait(80); }
    return null;
  }

  function build() {
    root = document.createElement("div");
    root.className = "tour";
    root.innerHTML = `<div class="tour-block"></div><div class="tour-hole" aria-hidden="true"></div>
      <svg class="tour-ink" aria-hidden="true"><path class="tour-ink-line" pathLength="1"/><path class="tour-ink-head"/></svg>
      <div class="tour-card" role="dialog" aria-modal="true" aria-labelledby="tour-title" aria-describedby="tour-body">
        <p class="tour-kicker"></p><h2 id="tour-title"></h2><p id="tour-body"></p>
        <div class="tour-actions"><button type="button" class="link-btn tour-skip"></button><span class="tour-gap"></span><button type="button" class="ghost tour-back"></button><button type="button" class="dark tour-next"></button></div>
      </div>`;
    document.body.appendChild(root);
    hole = root.querySelector(".tour-hole"); card = root.querySelector(".tour-card"); ink = root.querySelector(".tour-ink");
    root.querySelector(".tour-skip").addEventListener("click", () => finish());
    root.querySelector(".tour-back").addEventListener("click", () => show(at - 1));
    root.querySelector(".tour-next").addEventListener("click", () => (at >= STEPS.length - 1 ? finish() : show(at + 1)));
    root.addEventListener("keydown", (e) => {
      if (e.key === "Escape") { e.preventDefault(); finish(); }
      else if (e.key === "ArrowRight") { e.preventDefault(); if (at < STEPS.length - 1) show(at + 1); }
      else if (e.key === "ArrowLeft") { e.preventDefault(); if (at > 0) show(at - 1); }
      else if (e.key === "Tab") {                                   // keep the keyboard inside the card
        const f = [...card.querySelectorAll("button")].filter((b) => !b.hidden);
        if (e.shiftKey && document.activeElement === f[0]) { e.preventDefault(); f[f.length - 1].focus(); }
        else if (!e.shiftKey && document.activeElement === f[f.length - 1]) { e.preventDefault(); f[0].focus(); }
      }
    });
    window.addEventListener("resize", place);
    // keep the ring on its thing if the page moves under it (a panel sliding, a picture arriving, the page scrolling)
    let seenBox = "";
    follow = setInterval(() => { if (!target || busy) return; refind(); const b = box(target); if (b !== seenBox) { seenBox = b; place(); } }, 200);
  }

  // the arrow: a curved stroke of ink from the card's edge to the ring, bowed a little to one side, with an open head
  function drawInk(side, x, y, cw, ch, r) {
    const cx = (r.left + r.right) / 2, cy = (r.top + r.bottom) / 2;
    let a, b;                                                        // a: on the card; b: just short of the ring
    if (side === "left") { a = [x + cw + 4, Math.max(y + 22, Math.min(y + ch - 22, cy))]; b = [r.left - 6, Math.max(r.top + 8, Math.min(r.bottom - 8, a[1]))]; }
    else if (side === "right") { a = [x - 4, Math.max(y + 22, Math.min(y + ch - 22, cy))]; b = [r.right + 6, Math.max(r.top + 8, Math.min(r.bottom - 8, a[1]))]; }
    else if (side === "top") { a = [Math.max(x + 30, Math.min(x + cw - 30, cx)), y + ch + 4]; b = [Math.max(r.left + 8, Math.min(r.right - 8, a[0])), r.top - 6]; }
    else { a = [Math.max(x + 30, Math.min(x + cw - 30, cx)), y - 4]; b = [Math.max(r.left + 8, Math.min(r.right - 8, a[0])), r.bottom + 6]; }
    const dx = b[0] - a[0], dy = b[1] - a[1], len = Math.hypot(dx, dy) || 1;
    const bow = Math.min(26, len * 0.28);                            // the bend, to the reader's right of the stroke
    const c = [(a[0] + b[0]) / 2 - (dy / len) * bow, (a[1] + b[1]) / 2 + (dx / len) * bow];
    ink.querySelector(".tour-ink-line").setAttribute("d", `M${a[0].toFixed(1)} ${a[1].toFixed(1)} Q${c[0].toFixed(1)} ${c[1].toFixed(1)} ${b[0].toFixed(1)} ${b[1].toFixed(1)}`);
    const ang = Math.atan2(b[1] - c[1], b[0] - c[0]), h = 11, spread = 0.5;
    const p = (s) => `${(b[0] - h * Math.cos(ang + s)).toFixed(1)} ${(b[1] - h * Math.sin(ang + s)).toFixed(1)}`;
    ink.querySelector(".tour-ink-head").setAttribute("d", `M${p(spread)} L${b[0].toFixed(1)} ${b[1].toFixed(1)} L${p(-spread * 0.8)}`);
  }

  let target = null, step = null;
  // the page may draw itself again under a step (the reader's records arriving, a sync when the tab regains focus):
  // the thing ringed is then a new element and the one held has left the page. Look it up again, or the card fell
  // back to the middle and the ring and arrow went (12-06, the favourite button)
  function refind() {
    if (!target || target.isConnected || !step || typeof step.target !== "function") return;
    if (sample && !sample.wrap.isConnected) { sample = null; putSample(); }   // the sample shelf went with the old page: stand it again
    const t = step.target();
    if (t && t.isConnected) target = t;
  }
  function place() {
    if (!root || !step) return;
    refind();
    const vw = innerWidth, vh = innerHeight, cw = card.offsetWidth, ch = card.offsetHeight, gap = 54;
    root.classList.toggle("is-docked", !!step.dock);
    if (step.dock) {                                                // beside something the tour has opened: the card keeps to the corner
      root.classList.remove("is-centred");
      Object.assign(card.style, { left: "24px", top: `${Math.round(vh - ch - 24)}px` });
      return;
    }
    if (!target || !visible(target)) {                              // no thing to point at: the card sits in the middle
      root.classList.add("is-centred");
      Object.assign(card.style, { left: `${Math.round((vw - cw) / 2)}px`, top: `${Math.round((vh - ch) / 2)}px` });
      return;
    }
    root.classList.remove("is-centred");
    const r0 = target.getBoundingClientRect(), pad = step.pad == null ? 6 : step.pad;
    const EDGE = 10;                                                   // a ring never runs along the edge of the screen
    const r = { left: Math.max(EDGE, r0.left - pad), top: Math.max(EDGE, r0.top - pad), right: Math.min(vw - EDGE, r0.right + pad), bottom: Math.min(vh - EDGE, r0.bottom + pad) };
    if (step.maxH) r.bottom = Math.min(r.bottom, r.top + step.maxH);
    // a thing in the reading panel is ringed inside the panel: the ring never spills past its edge onto the page frame
    const panel = $("#reader");
    if (panel && r0.left >= panel.getBoundingClientRect().left - 1) {
      const p = panel.getBoundingClientRect();
      r.left = Math.max(r.left, p.left + 6); r.right = Math.min(r.right, p.right - EDGE);
    }
    Object.assign(hole.style, { left: `${r.left}px`, top: `${r.top}px`, width: `${r.right - r.left}px`, height: `${r.bottom - r.top}px` });
    const room = { left: r.left, right: vw - r.right, top: r.top, bottom: vh - r.bottom };
    const fits = (s) => (s === "left" || s === "right" ? room[s] >= cw + gap + 8 : room[s] >= ch + gap + 8);
    const side = ((typeof step.side === "function" ? step.side() : step.side) || ["bottom", "right", "left", "top"]).find(fits) || ["bottom", "top", "right", "left"].find(fits) || "bottom";
    const cx = (r.left + r.right) / 2, cy = (r.top + r.bottom) / 2;
    let x, y;
    // for a thing in the reading panel the card waits on the map, clear of the panel, and the arrow reaches across
    const inPanel = panel && r0.left >= panel.getBoundingClientRect().left - 1;
    if (side === "left") { x = r.left - gap - cw; if (inPanel) x = Math.min(x, panel.getBoundingClientRect().left - 28 - cw); y = cy - ch / 2; }
    else if (side === "right") { x = r.right + gap; y = cy - ch / 2; }
    else if (side === "top") { x = cx - cw / 2 + 40; y = r.top - gap - ch; }
    else { x = cx - cw / 2 + 40; y = r.bottom + gap; }
    x = Math.max(10, Math.min(vw - cw - 10, x)); y = Math.max(10, Math.min(vh - ch - 10, y));
    Object.assign(card.style, { left: `${Math.round(x)}px`, top: `${Math.round(y)}px` });
    card.dataset.side = side;
    drawInk(side, x, y, cw, ch, r);
  }

  async function show(i) {
    if (busy || i < 0 || i >= STEPS.length) return;
    busy = true;
    const t = T(), dir = i >= at ? 1 : -1;
    if (!applies(STEPS[i])) { busy = false; return show(i + dir); }
    root.classList.add("is-moving");
    if (step && step.leave) await step.leave(STEPS[i]);
    step = STEPS[i];
    if (step.route !== undefined) go(typeof step.route === "function" ? step.route() : step.route);
    if (step.enter) { await until(() => (step.route === "#/reading" ? $("#reader h2") : document.body), 4000); await wait(250); await step.enter(); }
    if (step.panel === false && !document.body.classList.contains("panel-closed")) { const c = $("#panel-close"); if (c) c.click(); await wait(reduce ? 0 : 420); }
    target = step.target ? await until(step.target, 6000) : null;
    if (step.target && !target) { busy = false; return show(i + dir); }        // the thing is not on this page (a narrow screen, missing data): pass over it
    if (target && target.closest && target.closest("#reader")) { intoView(target); await wait(60); }
    if (target) await settled(target);                                         // the panel may still be sliding open
    square();
    at = i;
    // the welcome and the last card are not counted as steps, nor those that do not apply to this reader
    const counted = STEPS.slice(1, -1).filter(applies), w = t[typeof step.key === "function" ? step.key() : step.key];
    root.querySelector(".tour-kicker").textContent = i === 0 || i === STEPS.length - 1 ? t.kicker : t.count(counted.indexOf(step) + 1, counted.length);
    root.querySelector("#tour-title").textContent = w.title;
    root.querySelector("#tour-body").textContent = w.body;
    const skip = root.querySelector(".tour-skip"), back = root.querySelector(".tour-back"), next = root.querySelector(".tour-next");
    skip.textContent = t.skip; skip.hidden = i === STEPS.length - 1;
    back.textContent = t.back; back.hidden = i < 2;
    next.textContent = i === 0 ? t.start : i === STEPS.length - 1 ? t.done : t.next;
    place();
    root.classList.remove("is-moving");
    ink.classList.remove("is-drawn"); void ink.getBoundingClientRect(); ink.classList.add("is-drawn");   // the arrow is drawn afresh each step
    next.focus({ preventScroll: true });
    busy = false;
  }

  function start() {
    if (root) return;
    lastFocus = document.activeElement;
    home = location.hash || "";
    RS.prefs.set("tour", "done");      // shown once is seen: closing the tab half-way does not bring it back, nor does signing up afterwards
    build(); at = -1;
    document.body.classList.add("tour-running");
    show(0);
  }
  async function finish() {
    if (!root) return;
    RS.prefs.set("tour", "done");
    if (step && step.leave) { const s0 = step; step = null; await s0.leave(null); }
    window.removeEventListener("resize", place);
    clearInterval(follow);
    root.remove(); root = null; step = null; target = null; busy = false;
    document.body.classList.remove("tour-running");
    go(home);                                                                  // back where the tour began
    square();
    if (lastFocus && lastFocus.focus) lastFocus.focus({ preventScroll: true });
  }

  // the ? beside the language button plays the tour again
  const again = document.getElementById("tour-btn");
  if (again) again.addEventListener("click", () => start());

  const seen = () => RS.prefs.get("tour", "") === "done";
  // start once the page is still: no opening animation, nothing loading, no dialog or opened book in front.
  // worldOnly: only if the reader is on the world page (a shared link is not interrupted)
  function whenStill(worldOnly) {
    let tries = 0;
    const tick = () => {
      if (root || seen()) return;
      const b = document.body.classList;
      const busyNow = b.contains("intro-running") || b.contains("is-loading") || document.querySelector(".intro-overlay") || document.querySelector("dialog[open]") || document.querySelector(".ob");
      if (busyNow) { if (++tries < 300) setTimeout(tick, 200); return; }
      setTimeout(() => {
        if (root || seen() || document.querySelector("dialog[open]") || document.querySelector(".ob")) return;
        if (worldOnly && location.hash) return;
        start();
      }, 900);
    };
    setTimeout(tick, 600);
  }
  // a session already kept in this browser (a returning reader): resolves true/false; no accounts (file://): false
  async function signedIn() {
    if (!CLOUD || !CLOUD.gated || !CLOUD.client) return false;
    if (CLOUD.user()) return true;
    try { const { data } = await CLOUD.client.auth.getSession(); return !!(data && data.session); } catch (e) { return false; }
  }
  // a new account: this sign-in is the one that confirmed its email
  function isNew(u) {
    if (!u) return false;
    const conf = Date.parse(u.email_confirmed_at || u.confirmed_at || ""), last = Date.parse(u.last_sign_in_at || "");
    return isFinite(conf) && isFinite(last) && Math.abs(last - conf) < 2 * 60 * 1000;
  }
  async function auto() {
    if (innerWidth <= 900) return;
    // case 1: a visitor, not signed in, first time in this browser
    if (!seen() && !(await signedIn())) whenStill(true);
  }
  // case 2: a new account's first sign-in (through the dialog's code or the emailed link); listened for from the
  // start, since the emailed link can bring the reader in before the page has finished loading
  if (CLOUD && CLOUD.onArrive) CLOUD.onArrive(({ fresh }) => {
    if (fresh && !seen() && innerWidth > 900 && isNew(CLOUD.user())) whenStill(false);
  });
  window.RA_TOUR = { start, running: () => !!root };
  if (document.readyState === "complete") auto(); else window.addEventListener("load", auto);
})();
