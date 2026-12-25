/* The Reader's Atlas — account (cloud steps 1 and 2, 11-19/20): sign in with a code sent by email, no password,
   and the reader's records kept with their account.
   The backend is Supabase for now (js/vendor/supabase.js). The key below is the project's publishable key: it is meant
   to be public, and the database's row-level security decides what it can reach. No secret key belongs in this repo.

   Looking is free. Keeping something (a flag, a trip, a shelf mark, a note, a diary entry) needs an account: app.js
   asks RA_CLOUD.require(what, then) at that moment, the dialog opens, and once the reader is in and their records
   have arrived, `then` runs, so the thing they pressed happens without pressing it again. Signed out, nothing in the page chrome asks for an account;
   the My travels and My books tabs carry a sign-in card (promptHTML). Signed in, the reader's portrait
   (js/portrait.js: a small animal they pick; until they do, their account id picks one) sits beside the language toggle and opens the account dialog.

   Records (cloud step 2). Each reader has one row in the table user_data (docs/cloud-sync.sql): their wishlist,
   visited places, trips, shelf, favourites, notes, diary text, chosen portrait and the view they had open last, as one JSON document that only
   they can read or write (row-level security). store.js keeps a working copy per reader in this browser. Signing in
   reads the row; a change here is written back a moment later; coming back to the tab reads it again, so two
   browsers on one account follow each other, and changes made in both are merged (see "How a save stays safe"). Diary photos are not uploaded: they stay in the browser that added them.

   Opened as a local file (file://) there is no account: gated is false and everything stays in this browser.
   Where the reader was. When a reader signs in and their records have arrived, onArrive(fn) listeners get
   { fresh, then }: fresh is true when they have just signed in through the dialog or the emailed link (false for a
   session carried over a reload); then is the action of the control they had pressed, if any. app.js decides from
   that whether to stay on the page or return to the view the account had open last.
   Exposed as window.RA_CLOUD = { gated, user(), client, onChange(fn), onArrive(fn), require(what, then), promptHTML(text), sync(), rank(), number() }. */
(function () {
  "use strict";
  const URL_ = "https://silmbyjeyotyngdnwcdf.supabase.co";
  const KEY = "sb_publishable_Ft7WS4ta2Vc4jXqqhyFueA_W84FlSwO";
  const dlg = document.getElementById("account-dialog");
  const btn = document.getElementById("account-btn");
  const RS = window.RA_STORE;
  const T = () => window.RA_I18N[RS.prefs.get("lang", "en") === "zh" ? "zh" : "en"];
  const online = /^https?:$/.test(location.protocol) && !!window.supabase && !!dlg;
  if (!online) { window.RA_CLOUD = { gated: false, user: () => null, client: null, onChange: () => () => {}, onArrive: () => () => {}, require: (w, then) => then && then(), promptHTML: () => "", sync: () => "off", rank: async () => null }; return; }
  RS.account(null); // on the site, records belong to an account: nobody is signed in yet

  // ---------- a sign-in link coming back ----------
  // The email carries a code; if it also carries a link (the default template), the link returns here with the
  // session, or an error, after the #. The app's router reads the # too and clears what it does not know, so take it
  // now, before app.js runs, and leave a clean address behind.
  let arrived = null;
  if (/^#(.*&)?(access_token|error_description|error_code)=/.test(location.hash)) {
    arrived = new URLSearchParams(location.hash.slice(1));
    history.replaceState(null, "", location.pathname + location.search);
  }

  const client = window.supabase.createClient(URL_, KEY, { auth: { detectSessionInUrl: false, persistSession: true, autoRefreshToken: true } });
  let user = null;
  let view = "email", email = "", message = "", what = "", pending = null;
  let justSignedIn = false; // set while a sign-in through the dialog or the emailed link is under way
  const listeners = new Set(), arrivals = new Set();
  const esc = (s) => String(s).replace(/[&<>"']/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;", "'": "&#39;" }[c]));

  // the portrait: the animal the reader picked, else one chosen by their account id
  const P = window.RA_PORTRAIT;
  const picks = () => RS.prefs.get("portrait", {}) || {};
  const mine = () => { const k = user && picks()[user.id]; return P.keys.includes(k) ? k : P.pick(user ? user.id : ""); };
  const zh = () => RS.prefs.get("lang", "en") === "zh";
  // the name the reader gives themselves (12-06): shown beside their row on the readers' board, to other readers too.
  // Kept like the portrait, by account id in this browser and with the account's records. Empty: they stay "A reader".
  const NAME_MAX = 24;
  const names = () => RS.prefs.get("name", {}) || {};
  const tidyName = (s) => String(s == null ? "" : s).replace(/[\u0000-\u001f\u007f\u200b-\u200f\u2028-\u202f\u2066-\u2069]/g, "").replace(/\s+/g, " ").trim().slice(0, NAME_MAX).trim();
  const myName = () => (user ? tidyName(names()[user.id]) : "");
  let editingName = false;   // the account card shows the name; the pencil beside it opens the field
  function paintButton() {
    if (!btn) return;
    btn.hidden = false;
    // nobody signed in (12-24): the same round place holds a grey figure, and a click there opens the sign-in
    if (!user) { btn.innerHTML = `<svg width="28" height="28" viewBox="0 0 28 28" aria-hidden="true"><circle cx="14" cy="14" r="13.25" fill="#fff" stroke="#d0d0d0" stroke-width="1"/><circle cx="14" cy="11.2" r="4.3" fill="#b4b4b4"/><path d="M5.6 23.4c1.2-4.3 4.4-6.4 8.4-6.4s7.2 2.1 8.4 6.4A13.2 13.2 0 0 1 14 27.2a13.2 13.2 0 0 1-8.4-3.8z" fill="#b4b4b4"/></svg>`; btn.setAttribute("aria-label", T().acctSignIn); btn.title = T().acctSignIn; return; }
    btn.innerHTML = P(mine(), 28);
    btn.setAttribute("aria-label", T().acctTitle);
    btn.title = T().acctTitle;
  }
  function paint() {
    const t = T();
    const note = message ? `<p class="acct-msg" role="alert">${esc(message)}</p>` : "";
    if (view === "account" && user) {
      dlg.innerHTML = `<form method="dialog"><h2>${t.acctTitle}</h2>
        <div class="acct-portrait">${P(mine(), 104)}</div>
        ${editingName
          ? `<label class="acct-name"><span>${t.acctName}</span> <span class="acct-name-row"><input type="text" name="reader-name" maxlength="${NAME_MAX}" autocomplete="nickname" spellcheck="false" placeholder="${esc(t.acctNamePlaceholder)}" value="${esc(myName())}"><button type="button" class="dark" data-acct="name-done">${t.acctNameDone}</button></span></label>
        <p class="acct-hint">${t.acctNameHint}</p>`
          : `<p class="acct-who"><span class="acct-who-name${myName() ? "" : " is-empty"}">${esc(myName() || t.acctNamePlaceholder)}</span><button type="button" class="acct-edit" data-acct="name-edit" aria-label="${esc(t.acctNameEdit)}" title="${esc(t.acctNameEdit)}"><svg viewBox="0 0 16 16" width="14" height="14" aria-hidden="true"><path d="M2.5 13.5l.6-3L10.6 3a1.2 1.2 0 0 1 1.7 0l.7.7a1.2 1.2 0 0 1 0 1.7L5.5 12.9z" fill="none" stroke="currentColor" stroke-width="1.3" stroke-linejoin="round"/><path d="M9.6 4l2.4 2.4" stroke="currentColor" stroke-width="1.3"/></svg></button></p>`}
        <p class="acct-line acct-email">${esc(user.email)}</p>
        <p class="acct-sync" role="status">${syncLine()}</p>
        <p class="acct-label">${t.acctChoose}</p>
        <div class="acct-choices" role="radiogroup" aria-label="${t.acctChoose}">${P.keys.map((k) => `<button type="button" role="radio" aria-checked="${k === mine()}" aria-label="${P.label(k, zh())}" title="${P.label(k, zh())}" data-pick="${k}">${P(k, 38)}</button>`).join("")}</div>
        <div class="dialog-actions"><button type="button" class="ghost" data-acct="out">${t.acctSignOut}</button><button type="button" class="dark" data-acct="close">${t.acctClose}</button></div></form>`;
      return;
    }
    if (view === "code") {
      dlg.innerHTML = `<form id="account-code"><h2>${t.acctCodeTitle}</h2><p class="acct-line">${esc(t.acctSent(email))}</p>
        <label><span>${t.acctCode}</span> <input type="text" name="code" required inputmode="numeric" autocomplete="one-time-code" pattern="[0-9 ]{6,12}" maxlength="12" class="acct-code"></label>${note}
        <div class="dialog-actions"><button type="button" class="ghost" data-acct="back">${t.acctAgain}</button><button class="solid" id="account-go">${t.acctVerify}</button></div></form>`;
    } else {
      dlg.innerHTML = `<form id="account-email"><h2>${t.acctSignIn}</h2><p class="acct-line">${what ? esc(t.acctFor(what)) + " " : ""}${t.acctHint}</p>
        <label><span>${t.acctEmail}</span> <input type="email" name="email" required autocomplete="email" value="${esc(email)}"></label>${note}
        <div class="dialog-actions"><button type="button" class="ghost" data-acct="close">${t.cancel}</button><button class="solid" id="account-go">${t.acctSend}</button></div></form>`;
    }
    const first = dlg.querySelector("input");
    if (first && dlg.open) first.focus();
  }
  function open(forWhat, then) {
    what = forWhat || "";
    pending = then || null;
    view = "email";
    message = "";
    paint();
    if (!dlg.open) dlg.showModal();
  }
  function setUser(u) {
    const was = user && user.id;
    user = u || null;
    if ((user && user.id) === was) { paintButton(); return; }
    // another reader, or nobody: their records, not the last reader's
    clearTimeout(timer);
    rev = 0; moved = 0; ready = false; status = user ? "busy" : "off";
    RS.account(user ? user.id : null);
    loadNote();
    if (user && RS.takeUnclaimed()) mark();
    paintButton();
    tell();
    if (user) {
      if (dlg.open) dlg.close("in");
      // once their records are here and the page shows them: do what they had asked for, in the place app.js picks
      const then = pending, uid = user.id, fresh = justSignedIn;
      pending = null; justSignedIn = false;
      pull().then(() => setTimeout(() => {
        if (!user || user.id !== uid) return;
        if (!arrivals.size) { if (then) then(); return; }
        for (const fn of arrivals) { try { fn({ fresh, then }); } catch (e) { /* listener error */ } }
      }, 0));
    }
  }
  const failure = (error, t) => (error.status === 429 || /rate limit|security purposes/i.test(error.message || "") ? t.acctErrRate : null);

  dlg.addEventListener("close", () => { if (dlg.returnValue !== "in") pending = null; });
  dlg.addEventListener("click", async (e) => {
    const act = e.target.dataset && e.target.dataset.acct;
    if (act === "close") dlg.close();
    if (act === "back") { view = "email"; message = ""; paint(); }
    const actBtn = e.target.closest && e.target.closest("[data-acct='name-edit'], [data-acct='name-done']");
    if (actBtn && user) {
      editingName = actBtn.dataset.acct === "name-edit";
      paint();
      const next = dlg.querySelector(editingName ? "input[name='reader-name']" : "[data-acct='name-edit']");
      if (next) { next.focus(); if (next.select) next.select(); }
    }
    const pickBtn = e.target.closest && e.target.closest("[data-pick]");
    if (pickBtn && user) { const n = picks(); n[user.id] = pickBtn.dataset.pick; RS.prefs.set("portrait", n); paint(); paintButton(); const again = dlg.querySelector(`[data-pick="${pickBtn.dataset.pick}"]`); if (again) again.focus(); }
    if (act === "out") { e.target.disabled = true; clearTimeout(timer); if (note().dirty || moved) await push(); await client.auth.signOut({ scope: "local" }); dlg.close(); } // this browser only; unsaved changes go first
  });
  // the name is kept as it is typed (and written to the account a moment later, like any other record)
  dlg.addEventListener("input", (e) => {
    if (!user || !e.target || e.target.name !== "reader-name") return;
    const n = names(), v = tidyName(e.target.value);
    if (v) n[user.id] = v; else delete n[user.id];
    RS.prefs.set("name", n);
  });
  // Enter in the name field finishes the name; it must not close the whole card
  dlg.addEventListener("keydown", (e) => {
    if (e.key !== "Enter" || !e.target || e.target.name !== "reader-name") return;
    e.preventDefault();
    editingName = false; paint();
    const pen = dlg.querySelector("[data-acct='name-edit']"); if (pen) pen.focus();
  });
  if (btn) btn.addEventListener("click", () => { if (!user) return open(); view = "account"; message = ""; pending = null; editingName = false; paint(); dlg.showModal(); });
  dlg.addEventListener("submit", async (e) => {
    // only the two sign-in forms are handled here; the account card has nothing to submit
    if (e.target.id !== "account-email" && e.target.id !== "account-code") return;
    e.preventDefault();
    const t = T(), go = document.getElementById("account-go");
    go.disabled = true;
    let error = null;
    if (e.target.id === "account-email") {
      email = e.target.email.value.trim();
      go.textContent = t.acctSending;
      try { ({ error } = await client.auth.signInWithOtp({ email, options: { emailRedirectTo: location.origin + location.pathname } })); } catch (err) { error = err; }
      message = error ? failure(error, t) || t.acctErrGeneric : "";
      if (!error) view = "code";
      paint();
    } else {
      const token = e.target.code.value.replace(/\s+/g, "");
      go.textContent = t.acctVerifying;
      justSignedIn = true;
      try { ({ error } = await client.auth.verifyOtp({ email, token, type: "email" })); } catch (err) { error = err; }
      if (error) justSignedIn = false;
      if (error) { message = failure(error, t) || t.acctErrCode; paint(); }
      // success: onAuthStateChange closes the dialog and runs what was pending
    }
  });

  // ---------- the reader's records, kept with the account ----------
  // How a save stays safe. Nothing is written before this page has read the row once (`ready`), so a failed or slow
  // first read can never put an empty copy over the reader's records. Each write names the version it was made from
  // (the row's updated_at) and the database changes nothing when the row has moved on since; then the row is read
  // again and the two copies are merged against the one both last agreed on (`base`, RS.mergeDocs), so what was
  // removed on either side stays removed. One exchange runs at a time.
  const TABLE = "user_data";
  let status = "off"; // off | busy | saved | failed
  let rev = 0, timer = null, applying = false, lastPull = 0;
  let moved = 0; // the reader has moved to another view since the last save (kept apart from `dirty`: it is not a change to their records)
  let ready = false; // this page has read the row of the reader who is signed in
  // what this page knows of the row: `at` its updated_at when they last matched, `dirty` changes not yet written,
  // `base` the records as they were then. Held here, because two tabs of one browser may be at different versions,
  // and written to the browser so that the next visit starts from it.
  let mem = { at: null, dirty: false, base: null };
  const tell = () => { for (const fn of listeners) { try { fn(user); } catch (e) { /* listener error */ } } };
  const note = () => mem;
  function keepNote() {
    RS.mine.set("sync", { at: mem.at, dirty: mem.dirty });
    const b = RS.mine.get("base", null);
    if ((b && b.at) === mem.at) return;
    if (!mem.base || !RS.mine.set("base", { at: mem.at, data: mem.base })) RS.mine.remove("base"); // no room: merge without it
  }
  function loadNote() {
    const n = RS.mine.get("sync", {}) || {}, b = RS.mine.get("base", null);
    mem = { at: n.at || null, dirty: !!n.dirty, base: b && b.at && b.at === n.at ? b.data : null };
  }
  const mark = () => { rev++; mem.dirty = true; keepNote(); };
  const setStatus = (v) => { status = v; const line = dlg.querySelector(".acct-sync"); if (line) line.textContent = syncLine(); };
  function syncLine() { const t = T(); return status === "saved" ? t.acctSaved : status === "failed" ? t.acctSaveFailed : status === "busy" ? t.acctSaving : ""; }
  // the database writes the same moment another way (+00:00 for Z)
  const sameAt = (a, b) => a === b || (!!a && !!b && Date.parse(a) === Date.parse(b));
  const usable = (d) => !!d && d.app === "readers-atlas" && Array.isArray(d.user_places);
  function doc() {
    const d = RS.exportData();
    delete d.user_prefs; delete d.exported_at; // language and sound belong to the browser
    d.portrait = picks()[user.id] || null;
    d.name = myName() || null;
    return d;
  }
  // put `d` into this browser as the reader's records
  function take(d) {
    applying = true;
    const here = moved ? RS.where.get() : null; // where this browser is now is newer than where the account says
    try {
      RS.replaceData(d);
      if (here !== null) RS.where.set(here);
      if (P.keys.includes(d.portrait)) { const n = picks(); n[user.id] = d.portrait; RS.prefs.set("portrait", n); }
      const n = names(), v = tidyName(d.name); if (v) n[user.id] = v; else delete n[user.id]; RS.prefs.set("name", n);
    } finally { applying = false; }
  }
  const later = (ms) => { clearTimeout(timer); timer = setTimeout(push, ms); };
  const failed = () => { setStatus("failed"); later(20000); return false; };
  // Write this browser's copy over the version of the row it was made from (null: there is no row yet).
  // Resolves to "ok", "stale" (the row has changed, or someone else has made one) or "error".
  async function write(uid, from) {
    const at = rev, was = moved, sent = doc(), row = { data: sent, updated_at: new Date().toISOString() };
    let data = null, error = null;
    try {
      const q = from === null ? client.from(TABLE).insert({ user_id: uid, ...row }) : client.from(TABLE).update(row).eq("user_id", uid).eq("updated_at", from);
      ({ data, error } = await q.select("updated_at"));
    } catch (err) { error = err; }
    if (!user || user.id !== uid) return "error";
    if (error) return from === null && error.code === "23505" ? "stale" : "error";
    if (!data || !data.length) return "stale";
    mem = { at: data[0].updated_at, dirty: rev !== at, base: sent };
    keepNote();
    if (moved === was) moved = 0;
    return "ok";
  }
  // Read the row and bring the two copies together; write when this browser has something the row has not.
  async function exchange(uid) {
    for (let tries = 0; tries < 5; tries++) {
      lastPull = Date.now();
      let row = null, error = null;
      try { ({ data: row, error } = await client.from(TABLE).select("data, updated_at").eq("user_id", uid).maybeSingle()); } catch (err) { error = err; }
      if (!user || user.id !== uid) return false;
      if (error) return failed();
      const had = !!row && usable(row.data);
      let send = moved > 0;
      if (had) {
        // a row that has not changed since we last matched it is itself the base
        const same = sameAt(row.updated_at, mem.at), base = same ? row.data : mem.at ? mem.base : null;
        const unsaved = mem.dirty || (!mem.at && RS.hasRecords());
        const next = !unsaved ? (same ? null : row.data) : same ? null : RS.mergeDocs(base, doc(), row.data);
        if (next && !RS.sameDocs(next, doc())) { take(next); paintButton(); if (dlg.open && view === "account") paint(); tell(); }
        else if (next && !unsaved && !moved && typeof row.data.last_view === "string") { applying = true; try { RS.where.set(row.data.last_view); } finally { applying = false; } }
        mem = { at: row.updated_at, dirty: unsaved, base: row.data };
        keepNote();
        send = send || (unsaved && !RS.sameDocs(doc(), row.data));
        if (unsaved && !send) { mem.dirty = false; keepNote(); }
      } else send = true; // nothing kept with the account yet
      ready = true;
      if (!send) { setStatus("saved"); return true; }
      const done = await write(uid, row ? row.updated_at : null);
      if (!user || user.id !== uid) return false;
      if (done === "ok") { setStatus(mem.dirty ? "busy" : "saved"); if (mem.dirty) later(1200); return true; }
      if (done === "error") return failed();
      // "stale": someone else wrote in between; read again
    }
    return failed();
  }
  let running = null; // one exchange at a time; a call made meanwhile waits for it, then does its own
  function inTurn(fn) {
    const p = (running || Promise.resolve()).then(fn, fn);
    running = p;
    p.catch(() => {}).then(() => { if (running === p) running = null; });
    return p;
  }
  function push() {
    return inTurn(async () => {
      if (!user) return false;
      clearTimeout(timer);
      const uid = user.id;
      setStatus("busy");
      if (!ready || !mem.at) return exchange(uid);
      if (!mem.dirty && !moved) { setStatus("saved"); return true; }
      const done = await write(uid, mem.at);
      if (!user || user.id !== uid) return false;
      if (done === "error") return failed();
      if (done === "stale") return exchange(uid);
      setStatus(mem.dirty ? "busy" : "saved");
      if (mem.dirty) later(1200);
      return true;
    });
  }
  const pull = () => inTurn(() => (user ? exchange(user.id) : false));
  RS.onChange((k) => {
    if (!user || applying || k === "account" || (k.startsWith("prefs:") && k !== "prefs:portrait" && k !== "prefs:name")) return;
    // moving to another view is saved too, but quietly and less often, and it never counts as an unsaved record
    if (k === "last") { moved++; later(mem.dirty ? 1200 : 4000); return; }
    mark();
    setStatus("busy");
    later(1200);
  });
  // Where this reader stands among readers (docs/cloud-sync.sql, reader_rank): the database counts from the row
  // saved with the account, so unsaved changes are written first. Resolves to the numbers, or null when there is
  // no answer (signed out, offline, or the function has not been added to the database yet).
  async function rank() {
    if (!user) return null;
    const uid = user.id;
    if (note().dirty) { clearTimeout(timer); if (!(await push())) return null; }
    let data = null, error = null;
    try { ({ data, error } = await client.rpc("reader_rank")); } catch (err) { error = err; }
    if (error || !data || !user || user.id !== uid) return null;
    return data;
  }
  // The readers' board (docs/cloud-sync.sql, reader_board): the five readers with the most visited places and the
  // caller's own row, each as { rank, places, portrait, me }. Resolves to null when there is no answer.
  async function board() {
    if (!user) return null;
    const uid = user.id;
    let data = null, error = null;
    try { ({ data, error } = await client.rpc("reader_board")); } catch (err) { error = err; }
    if (error || !Array.isArray(data) || !user || user.id !== uid) return null;
    return data;
  }
  // Which reader this one was to join (docs/cloud-sync.sql, reader_number): one whole number, asked once for an account and
  // kept while the page is open. Resolves to null when there is no answer (signed out, offline, or the function has not
  // been added to the database yet).
  let numberOf = null; // { uid, n }
  async function number() {
    if (!user) return null;
    const uid = user.id;
    if (numberOf && numberOf.uid === uid) return numberOf.n;
    let data = null, error = null;
    try { ({ data, error } = await client.rpc("reader_number")); } catch (err) { error = err; }
    if (error || !Number.isInteger(data) || data < 1 || !user || user.id !== uid) return null;
    numberOf = { uid, n: data };
    return data;
  }
  // back on this tab: another browser may have changed the records meanwhile
  const refresh = () => { if (user && !document.hidden && Date.now() - lastPull > 4000) pull(); };
  document.addEventListener("visibilitychange", refresh);
  window.addEventListener("focus", refresh);

  client.auth.onAuthStateChange((event, session) => { setTimeout(() => setUser(session ? session.user : null), 0); });
  if (arrived && arrived.get("access_token") && arrived.get("refresh_token")) {
    justSignedIn = true;
    client.auth.setSession({ access_token: arrived.get("access_token"), refresh_token: arrived.get("refresh_token") }).then(({ error }) => {
      if (error) { open(""); message = T().acctErrLink; paint(); }
    });
  } else if (arrived) {
    window.addEventListener("load", () => { open(""); message = T().acctErrLink; paint(); });
  }

  // the sign-in card and the footer live inside the reading panel, which app.js redraws: listen from the document
  document.addEventListener("click", (e) => {
    const b = e.target.closest && e.target.closest("[data-acct-open]");
    if (b) open("");
  });
  RS.onChange((k) => { if (k === "prefs:lang") { paintButton(); if (dlg.open) paint(); } });

  window.RA_CLOUD = {
    gated: true,
    client,
    user: () => user,
    onChange(fn) { listeners.add(fn); return () => listeners.delete(fn); },
    require(forWhat, then) { if (user) { if (then) then(); return; } open(forWhat, then); },
    sync: () => status,
    rank,
    board,
    number,
    name: myName,
    onArrive(fn) { arrivals.add(fn); return () => arrivals.delete(fn); },
    promptHTML: (text) => `<div class="card acct-card"><p>${esc(text)}</p><div class="actions"><button class="btn" data-acct-open>${T().acctSignIn}</button></div></div>`,
  };
})();
