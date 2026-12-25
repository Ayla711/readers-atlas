/* The favourites bookshelf on the My books page (spec F9, 11-06; fixed places 11-07). Draws an SVG bookcase, two shelves a page, styled after the user's references: a pencil-drawn case with a thick top, thin posts and a footed
   base; outlined books with a blank label on the spine; warm browns with a few greyed cool spines.
   Books go on in the order they were favourited, like a real shelf being filled: each shelf from the left post, and a
   shelf is full only when the next book has no room on it (so about 10–13 standing books a shelf). Each book's size, colour, pose (standing, lying in a stack at the start of a shelf, or
   leaning back onto its neighbour or the post) and place are worked out from the books before it only, so adding a
   favourite never moves or recolours the books already there; it just goes on after the last one.
   Look (12-06): drawn by hand, and flat on purpose. A cabinet with a cornice, a row of dentils, fluted posts, corner
   brackets and a shaped apron between bracket feet (the inside, where the books go, is where it always was). Flat colour
   laid a little off its outline, as in a two-colour print, with the tooth of the paper showing through it (#sh-tooth).
   Lines have a hierarchy: the structure (each piece's outline, each book's) in a firm line drawn twice with a slight
   wobble and overshoot at the corners, as a pen does; mouldings, flutes, grain, hatching and the rules on the spines
   in a fine one. Flat tone and hatching where shade would be; no shadows, no gradients. Titles are lettered on the
   spine, pale on dark cloth and dark on pale, and every book is put together from its id (so it never changes): one of eight layouts (rules, a title label in
   another colour, a paper label, coloured head and tail, a coloured foot, stripes...), a stamping colour, a small
   device, and a way of lettering the title.
   For js/bookopen.js each book still starts with a rect in its colour, has a first line in the dark colour, and ends
   with a rect in its label tint (the last two are invisible carriers); data-shelf-book, .shelf-title as before.
   window.RA_SHELF.html(items, page) returns the markup; after it is in the document call fit(root) so long titles shrink
   to their labels. items: [{ id, title, author }], oldest favourite first. */
window.RA_SHELF = (() => {
  "use strict";
  // spine colour, band colour, label tint: a warm brown set
  const PALETTE = [
    ["#a65a3a", "#7a3f27", "#f1dccb"], ["#c7a08a", "#9a7560", "#f6ebe0"], ["#5a3a2a", "#3d2619", "#e9d6c3"], ["#b07a4f", "#86593a", "#f3e3cf"],
    ["#8b4a2b", "#64331c", "#eed8c6"], ["#d4a574", "#a67b4e", "#f8ecd8"], ["#9c6b55", "#73493a", "#eedcd0"], ["#7d5a46", "#5a3f30", "#ecdccf"],
  ];
  // a few cool spines from the site's own colours (stamp blue, sea sage, ink slate, the "been" green), greyed down so they sit with the browns
  const COOL = [
    ["#7d93a3", "#5b7284", "#e9eef1"], ["#9cb0a5", "#768d81", "#eff3f0"], ["#7a8590", "#59646f", "#ebedef"], ["#869c8c", "#62786a", "#ecf1ed"],
  ];
  const W = 300, H = 330, IL = 26, IR = 274;
  const EDGE = "#3d2414", GILT = "#d3b06a", TEX = "images/shelf/";
  const esc = (s) => String(s).replace(/[&<>"]/g, (c) => ({ "&": "&amp;", "<": "&lt;", ">": "&gt;", '"': "&quot;" }[c]));
  // deterministic jitter so a book always looks the same
  const jit = (seed, amt) => { const x = Math.sin(seed * 9301 + 49297) * 233280; return (x - Math.floor(x) - 0.5) * 2 * amt; };
  const hash = (s) => { let h = 0; for (const c of s) h = (h * 31 + c.charCodeAt(0)) >>> 0; return h; };

  // Colours, worked out once over the whole shelf in the order books were added. Each author keeps one colour. Every fifth
  // new author (the 3rd, 8th, 13th…) gets a cool spine; the others a warm one picked from the author's name, moved on to the
  // next shade if it would match the book just before it.
  function colourMap(items) {
    const m = new Map();
    let n = 0, prev = null;
    for (const b of items) {
      if (!m.has(b.author)) {
        const set = n % 5 === 2 ? COOL : PALETTE;
        let i = hash(b.author) % set.length;
        if (prev && set[i] === prev) i = (i + 1) % set.length;
        m.set(b.author, set[i]);
        n++;
      }
      prev = m.get(b.author);
    }
    return m;
  }
  let colours = new Map();
  const colourOf = (author) => colours.get(author) || PALETTE[hash(author) % PALETTE.length];

  // A book's size never changes: thickness 16–28 and height 96–112 from its id, the same whether it stands or lies.
  const dims = (b) => { const k = hash(b.id); return { t: 22 + Math.round(jit(k % 977, 6)), h: 104 + Math.round(jit(k % 1223, 8)), k }; };
  const STACK_MAX = 108, ROW = [172, 294];
  const START = IL + 6, END = IR - 6;   // both shelves fill from the left post rightwards

  // Place every book in order. A shelf starts with a stack sometimes; a book may lean back onto the standing book before it,
  // or onto the post if it is first; a book that does not fit goes to the next shelf, and after the lower shelf to a new page.
  // (dir is kept so a right-to-left shelf could come back; both shelves now run left to right.)
  function layout(items) {
    const pages = [];
    let page = null, si = 0, cur = null;
    const newPage = () => { page = [[], []]; pages.push(page); si = 0; cur = shelf(0); };
    const shelf = (i) => ({ i, dir: 1, x: START, stack: [], stackDone: false, last: null, count: 0 });
    newPage();
    for (const b of items) {
      const d = dims(b);
      let placed = false;
      while (!placed) {   // a shelf is full only when the next book has no room on it
        const p = place(cur, b, d);
        if (p) { page[si].push(p); placed = true; break; }
        if (si === 0) { si = 1; cur = shelf(1); } else newPage();
      }
    }
    return pages;
  }
  // try to put book b on shelf state c; returns a placement or null when it does not fit
  function place(c, b, d) {
    const { dir } = c, y0 = ROW[c.i], room = (w) => dir > 0 ? c.x + w <= END : c.x - w >= END;
    // lying: only at the start of a shelf, up to three books, while nothing stands yet. A stack costs a book's length of
    // shelf, so it starts on about one shelf in three and, once started, usually grows to two or three
    const stacking = !c.stackDone && (c.stack.length ? d.k % 4 !== 0 : c.count === 0 && d.k % 3 === 0);
    if (stacking && c.stack.length < 3 && c.stack.reduce((a, e) => a + e.t, 0) + d.t <= STACK_MAX) {
      const len = d.h, sx = Math.round(jit(d.k % 311, 3));
      const base = c.stack.length ? c.stack[0].x0 : c.x;
      const xx = dir > 0 ? base + sx : base - len + sx;
      if (!c.stack.length && !room(len + 3)) return null;
      const y = y0 - c.stack.reduce((a, e) => a + e.t, 0) - d.t;
      c.stack.push({ t: d.t, len, x0: base, xx });
      c.count++;
      c.last = { kind: "lie" };
      return { b, kind: "lie", x: xx, y, w: len, h: d.t };
    }
    if (c.stack.length && !c.stackDone) {   // the stack is finished: standing books start after its widest book
      const edge = dir > 0 ? Math.max(...c.stack.map((e) => e.xx + e.len)) : Math.min(...c.stack.map((e) => e.xx));
      c.x = edge + dir * 3;
    }
    c.stackDone = true;
    // leaning back onto the standing book before it (or the post, if first), about one book in four
    const onPost = c.count === 0, prev = c.last;
    const lean = (onPost && d.k % 5 === 1) || (prev && prev.kind === "stand" && d.k % 4 === 0);
    if (lean) {
      const th = (9 + Math.abs(jit(d.k % 1409, 7))) * Math.PI / 180;
      const wall = onPost ? (dir > 0 ? IL + 0.5 : IR - 0.5) : prev.outer + (dir > 0 ? 0.5 : -0.5);
      const hp = onPost ? 999 : prev.h;
      // the pivot is the bottom corner nearest the support; the top corner rests on the support's face, or the book's edge on its top corner
      const off = d.h * Math.cos(th) <= hp ? d.h * Math.sin(th) : hp * Math.tan(th);
      const pivot = wall + dir * off;
      const reach = off + d.t * Math.cos(th) + 1.5;   // from the support to the far side of the book's base
      if (dir > 0 ? wall + reach <= END : wall - reach >= END) {   // no room to lean: it stands instead (below)
      c.x = pivot + dir * (d.t * Math.cos(th) + 1.5);
      c.count++;
      c.last = { kind: "lean" };
      const x0 = dir > 0 ? pivot : pivot - d.t;
      return { b, kind: "lean", x: x0, y: y0 - d.h, w: d.t, h: d.h, rot: -dir * th * 180 / Math.PI, px: pivot, py: y0 };
      }
    }
    if (!room(d.t + 1.5)) return null;
    const x0 = dir > 0 ? c.x : c.x - d.t;
    c.x += dir * (d.t + 1.5);
    c.count++;
    c.last = { kind: "stand", h: d.h, outer: dir > 0 ? x0 + d.t : x0 };
    return { b, kind: "stand", x: x0, y: y0 - d.h, w: d.t, h: d.h };
  }

  const INK = "#463024", WOOD = "#d9af7e", WOOD_DK = "#c4935f", WOOD_LT = "#e9cca3", BACK = "#f6ead2", BACK2 = "#f0e0c3", TONE = "#e6d2ae";
  const HEAVY = 1.15, MID = 0.7, FINE = 0.32;   // structure, edges inside a piece, decoration
  const DEFS = `<defs><filter id="sh-tooth" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="6" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 .36  0 0 0 0 .22  0 0 0 0 .12  .55 0 0 0 -.2" result="d"/>
      <feComposite in="d" in2="SourceGraphic" operator="in" result="dd"/>
      <feTurbulence type="fractalNoise" baseFrequency="0.02 0.35" numOctaves="2" seed="2" result="s"/>
      <feColorMatrix in="s" type="matrix" values="0 0 0 0 1  0 0 0 0 .96  0 0 0 0 .86  0 .55 0 0 -.21" result="l"/>
      <feComposite in="l" in2="SourceGraphic" operator="in" result="ll"/>
      <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dd"/><feMergeNode in="ll"/></feMerge>
    </filter>
    <filter id="sh-tooth2" x="0" y="0" width="100%" height="100%" color-interpolation-filters="sRGB">
      <feTurbulence type="fractalNoise" baseFrequency="0.9" numOctaves="2" seed="8" result="n"/>
      <feColorMatrix in="n" type="matrix" values="0 0 0 0 .2  0 0 0 0 .12  0 0 0 0 .07  .42 0 0 0 -.16" result="d"/>
      <feComposite in="d" in2="SourceGraphic" operator="in" result="dd"/>
      <feMerge><feMergeNode in="SourceGraphic"/><feMergeNode in="dd"/></feMerge>
    </filter></defs>`;
  const lum = (hex) => { const n = parseInt(hex.slice(1), 16); return (0.299 * (n >> 16) + 0.587 * ((n >> 8) & 255) + 0.114 * (n & 255)) / 255; };
  const f1 = (n) => n.toFixed(1);
  // one pen stroke from a to b: it overshoots a little, bows a little, and wanders on a long run
  function stroke(x0, y0, x1, y1, seed, amt = 0.55, ov = 1) {
    const len = Math.hypot(x1 - x0, y1 - y0) || 1, ux = (x1 - x0) / len, uy = (y1 - y0) / len, over = ov * Math.min(1.1, len * .06) * (0.4 + Math.abs(jit(seed + 5, .6)));
    const n = Math.max(1, Math.round(len / 55));
    let d = `M${f1(x0 - ux * over + jit(seed, amt * .6))} ${f1(y0 - uy * over + jit(seed + 1, amt * .6))}`;
    for (let k = 1; k <= n; k++) {
      const t = k / n, tm = (k - .5) / n, e = k === n ? over : 0;
      const mx = x0 + (x1 - x0) * tm - uy * jit(seed + k * 7, amt), my = y0 + (y1 - y0) * tm + ux * jit(seed + k * 7, amt);
      d += ` Q${f1(mx)} ${f1(my)} ${f1(x0 + (x1 - x0) * t + ux * e + jit(seed + k * 11, amt * .6))} ${f1(y0 + (y1 - y0) * t + uy * e + jit(seed + k * 13, amt * .6))}`;
    }
    return d;
  }
  // a line through the points: long sides are pen strokes, runs of short sides (sampled curves) one wandering line
  function trace(pts, seed, closed, amt) {
    let d = "", pen = false;
    const n = closed ? pts.length : pts.length - 1, P = (k) => { const p = pts[k % pts.length]; return [p[0] + jit(seed + (k % pts.length) * 3, amt * .5), p[1] + jit(seed + (k % pts.length) * 3 + 1, amt * .5)]; };
    for (let k = 0; k < n; k++) {
      const p = pts[k], q = pts[(k + 1) % pts.length];
      if (Math.hypot(q[0] - p[0], q[1] - p[1]) > 12) { d += stroke(p[0], p[1], q[0], q[1], seed + k * 17, amt) + " "; pen = false; }
      else { const a = P(k), b = P(k + 1); d += (pen ? "" : `M${f1(a[0])} ${f1(a[1])}`) + `L${f1(b[0])} ${f1(b[1])} `; pen = true; }
    }
    return d;
  }
  // drawn twice: a firm line and a lighter second pass that does not quite follow it
  const sketch = (pts, seed, closed = true, col = INK, w = HEAVY) => `<path d="${trace(pts, seed, closed, .55)}" fill="none" stroke="${col}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round"/><path d="${trace(pts, seed + 500, closed, .8)}" fill="none" stroke="${col}" stroke-width="${(w * .45).toFixed(2)}" stroke-linecap="round" stroke-linejoin="round" opacity=".65"/>`;
  const fine = (d, w = FINE, op = .75) => `<path d="${d}" fill="none" stroke="${INK}" stroke-width="${w}" stroke-linecap="round" stroke-linejoin="round" opacity="${op}"/>`;
  const poly = (pts, fill, dx = .7, dy = .5) => `<path d="M${pts.map((p) => `${f1(p[0] + dx)} ${f1(p[1] + dy)}`).join("L")}Z" fill="${fill}"/>`;
  const rect = (x, y, w, h) => [[x, y], [x + w, y], [x + w, y + h], [x, y + h]];
  const samp = (n, fn) => Array.from({ length: n + 1 }, (_, k) => fn(k / n));
  // strokes of grain along a board: long ones that run on, short ones between
  function grain(x0, y0, x1, y1, n, seed, vert) {
    let d = "";
    for (let k = 0; k < n; k++) {
      const s = seed + k * 29, f = (k + .5 + jit(s, .3)) / n, a = Math.abs(jit(s + 1, .5)), l = k % 3 === 0 ? .5 + Math.abs(jit(s + 2, .3)) : .1 + Math.abs(jit(s + 2, .25));
      if (vert) { const x = x0 + f * (x1 - x0), ya = y0 + a * (y1 - y0); d += stroke(x, ya, x + jit(s + 3, .6), Math.min(y1, ya + l * (y1 - y0)), s, .5, 0) + " "; }
      else { const y = y0 + f * (y1 - y0), xa = x0 + a * (x1 - x0); d += stroke(xa, y, Math.min(x1, xa + l * (x1 - x0)), y + jit(s + 3, .6), s, .5, 0) + " "; }
    }
    return fine(d, FINE, .55);
  }
  // hatching: short slanted strokes of uneven length hanging from a line
  function hatch(x0, x1, y, seed) {
    let d = "";
    for (let x = x0 + 3, k = 0; x < x1 - 1; x += 3.4 + jit(seed + k, 1), k++) {
      const l = 3.5 + Math.abs(jit(seed + k * 3, 5));
      d += `M${f1(x)} ${f1(y + .6)}L${f1(x - l * .35 + jit(seed + k * 5, .4))} ${f1(y + l)} `;
    }
    return fine(d, .28, .5);
  }

  // ---- the cabinet's pieces (the inside stays IL..IR by 46..ROW[1]; everything else is free)
  const TOP = rect(4, 8, 292, 7);
  const cyma = (t) => 8 * (0.5 - 0.5 * Math.cos(Math.PI * t));   // the cornice's S-shaped end
  const CORNICE = [[9, 15], [291, 15], ...samp(7, (t) => [291 - cyma(t), 15 + 22 * t]).slice(1), ...samp(7, (t) => [9 + cyma(1 - t), 37 - 22 * t]).slice(0, -1)];
  const FRIEZE = rect(17, 37, 266, 9);
  const POSTS = [rect(17, 46, 9, 248), rect(274, 46, 9, 248)];
  const MIDB = rect(IL, ROW[0], IR - IL, 7), SILL = rect(8, ROW[1], 284, 7);
  // the plinth: bracket feet joined by an apron that rises in an ogee and dips to a small drop in the middle
  const apron = (x) => { const u = Math.abs(x - 150); return u > 114 ? 327 : u > 86 ? 327 - 15 * Math.pow(Math.sin((114 - u) / 28 * Math.PI / 2), .85) : u > 10 ? 312 + 1.8 * Math.pow(1 - (u - 10) / 76, 2.2) : 313.8 + 2.4 * Math.cos(u / 10 * Math.PI / 2); };
  const APRON = samp(76, (t) => [264 - 228 * t, apron(264 - 228 * t)]);
  const PLINTH = [[12, 301], [288, 301], [290, 327], [264, 327], ...APRON.slice(1, -1), [36, 327], [10, 327]];
  const bracket = (x, y, sg, r) => [[x, y], [x + sg * r, y], ...samp(6, (t) => [x + sg * r * Math.pow(1 - t, 2.2), y + r * Math.pow(t, 2.2)]).slice(1)];
  const BRACKETS = [bracket(IL, 46, 1, 10), bracket(IR, 46, -1, 10), bracket(IL, ROW[0] + 7, 1, 6), bracket(IR, ROW[0] + 7, -1, 6)];

  function html(items, page) {
    colours = colourMap(items);
    const pages = layout(items);
    page = Math.min(Math.max(0, page || 0), pages.length - 1);
    const pg = pages[page] || [[], []];
    let s = `<svg class="shelf" viewBox="0 0 ${W} ${H}" xmlns="http://www.w3.org/2000/svg" role="list">` + DEFS;
    // the back: planks in two close tones, a band of flat tone and hatching under the crown and the board, fine seams
    const PL = (IR - IL) / 7;
    let back = "";
    for (let i = 0; i < 7; i++) back += poly(rect(IL + i * PL, 46, PL, 248), i % 2 ? BACK2 : BACK, 0, 0);
    for (const y of [46, ROW[0] + 7]) back += `<path d="M${IL} ${y}H${IR}V${y + 7}${samp(20, (t) => `L${f1(IR - (IR - IL) * t)} ${f1(y + 7.5 + jit(y + t * 40, 1.3))}`).join("")}Z" fill="${TONE}"/>`;
    s += `<g filter="url(#sh-tooth2)">${back}</g>`;
    for (let i = 1; i < 7; i++) { const x = IL + i * PL; s += fine(stroke(x, 48, x + jit(i, .8), 292, i * 41, .5, 0), FINE, .5); }
    s += hatch(IL, IR, 46, 3) + hatch(IL, IR, ROW[0] + 7, 77);
    for (const shelfBooks of pg) {
      for (const p of shelfBooks) {
        const sp = spine(p.b, p.x, p.y, p.w, p.h, p.kind === "lie");
        s += p.kind === "lean" ? `<g transform="rotate(${p.rot.toFixed(2)} ${p.px.toFixed(2)} ${p.py})">${sp}</g>` : sp;
      }
    }
    // the cabinet: flat colour first (with the paper's tooth), then the fine lines, then the structure on top
    let fills = BRACKETS.map((b) => poly(b, WOOD_DK)).join("") + poly(PLINTH, WOOD) + poly(SILL, WOOD_LT) + POSTS.map((p) => poly(p, WOOD)).join("") + poly(MIDB, WOOD_LT)
      + poly(FRIEZE, WOOD) + poly(CORNICE, WOOD_DK) + poly(TOP, WOOD_LT);
    let dent = "";
    for (let x = 21.5; x < 277; x += 7.05) dent += `<path d="M${f1(x)} 40h4.2v4h-4.2Z" fill="${WOOD_DK}"/>`;
    fills += dent;
    // a flat darker side on each post and under the top board, as a printer would lay a second tone
    fills += `<path d="M23.2 46.5h3v247h-3ZM273.8 46.5h3v247h-3Z" fill="${WOOD_DK}" opacity=".55"/><path d="M9.5 15.5h282v2.6h-282Z" fill="${INK}" opacity=".16"/>`;
    s += `<g filter="url(#sh-tooth)">${fills}</g>`;
    // fine lines: grain, mouldings, dentils, flutes, the apron's inner line
    s += grain(7, 9.5, 293, 13.8, 5, 21) + grain(22, 19, 278, 35, 7, 133) + grain(11, ROW[1] + 1.5, 289, ROW[1] + 5.8, 4, 97) + grain(IL + 2, ROW[0] + 1.5, IR - 2, ROW[0] + 5.8, 4, 61);
    s += grain(18.5, 60, 22.5, 280, 3, 34, true) + grain(275.5, 60, 279.5, 280, 3, 50, true) + grain(15, 304, 36, 324, 3, 171) + grain(264, 304, 285, 324, 3, 187) + grain(66, 303, 234, 309.5, 3, 199);
    s += fine(stroke(11.5, 21, 288.5, 21, 15, .35, 0) + stroke(15.5, 31.5, 284.5, 31.5, 16, .35, 0)) + fine(stroke(18, 39, 282, 39, 17, .3, 0), FINE, .6);
    let dl = "";
    for (let x = 21.5, k = 0; x < 277; x += 7.05, k++) dl += `M${f1(x + jit(k, .15))} 44.2V${f1(40 + jit(k + 9, .2))}h4.2V44.2 `;
    s += fine(dl, .3, .7);
    for (const x of [17, 274]) s += fine(stroke(x + 3, 58, x + 3, 282, x, .3, 0) + stroke(x + 5.6, 58, x + 5.6, 282, x + 3, .3, 0)) + fine(stroke(x, 54, x + 9, 54, x + 5, .2, 0) + stroke(x, 286, x + 9, 286, x + 7, .2, 0), .45, .8) + `<circle cx="${x + 4.5}" cy="50" r="1.6" fill="none" stroke="${INK}" stroke-width=".35"/><circle cx="${x + 4.5}" cy="290" r="1.6" fill="none" stroke="${INK}" stroke-width=".35"/>`;
    s += fine("M" + APRON.filter((p) => Math.abs(p[0] - 150) < 84).map((p, k) => `${f1(p[0] + jit(k, .15))} ${f1(p[1] - 2.6 + jit(k + 50, .15))}`).join("L"), FINE, .7);
    s += fine(stroke(9, ROW[1] + 4.2, 291, ROW[1] + 4.2, 101, .3, 0), FINE, .6);
    // structure: every piece's outline, heaviest where it is the silhouette
    for (const [k, b] of BRACKETS.entries()) s += sketch(b.slice(1), 300 + k * 13, false, INK, MID);
    s += sketch(PLINTH, 211) + sketch(SILL, 89) + POSTS.map((p, k) => sketch(p, 31 + k * 16, true, INK, 1)).join("") + sketch(MIDB, 53, true, INK, 1) + sketch(FRIEZE, 67, true, INK, MID) + sketch(CORNICE, 11) + sketch(TOP, 1);
    s += `</svg>`;
    return { svg: s, page, pages: pages.length };
  }

  // (the binding is also written on the group as data-bind / data-stamp / data-acc, so js/bookopen.js can draw the same book's front cover)
  // one book: a flat colour a little off its outline, and a binding put together from the id, so that no two need look
  // alike and a book never changes: layout, stamping colour, accent colour, a small device, and the title's lettering
  const ACCENTS = ["#3a2a22", "#7a2e22", "#2f3f55", "#33483a", "#c9a04a", "#efe3c8", "#8d5a3c"];
  const ON_DARK = ["#f8ecd2", "#e6c77e", "#f3d3c2", "#dbe7da", "#f8ecd2", "#e9d7ae"], ON_PALE = ["#3b2416", "#7a2e22", "#2f3f55", "#33483a", "#3b2416"];
  function spine(b, x, y, w, h, lying, opt) {   // opt (the pile, below): { col: its own colour set, maxFont: lettering up to this size }
    const [fill, dk, tint] = (opt && opt.col) || colourOf(b.author);
    const k = hash(b.id), title = esc(b.title), pale = lum(fill) > 0.54;
    const layout = k % 8, device = (k >>> 3) % 6, typ = (k >>> 9) % 5;
    const stamp = (pale ? ON_PALE : ON_DARK)[(k >>> 6) % (pale ? ON_PALE.length : ON_DARK.length)];
    let acc = ACCENTS[(k >>> 12) % ACCENTS.length];
    for (let t = 1; Math.abs(lum(acc) - lum(fill)) < 0.16 && t < ACCENTS.length; t++) acc = ACCENTS[((k >>> 12) + t) % ACCENTS.length];
    const on = (c) => lum(c) > 0.54 ? "#3b2416" : "#f8ecd2";
    let g = `<g class="shelf-book" role="listitem" tabindex="0" data-shelf-book="${esc(b.id)}" data-bind="${layout},${device},${typ}" data-stamp="${stamp}" data-acc="${acc}"><title>${title} — ${esc(b.author)}</title>`;
    g += `<rect x="${x}" y="${y}" width="${w}" height="${h}" rx=".6" fill="${fill}" filter="url(#sh-tooth2)" transform="translate(${f1(jit(k % 97, .7))} ${f1(jit(k % 89, .5))})"/>`;
    g += `<line x1="${x}" y1="${y}" x2="${x}" y2="${y}" stroke="${dk}" stroke-width="0"/>`;
    const X = (u, v) => lying ? x + v : x + u, Y = (u, v) => lying ? y + u : y + v;   // u across the spine, v along it
    const len = lying ? w : h, acr = lying ? h : w, m = acr / 2;
    const ln = (v, sw = .35, col = stamp) => `<path d="${stroke(X(1.8, v), Y(1.8, v), X(acr - 1.8, v), Y(acr - 1.8, v), k % 1000 + v * 3, .3, 0)}" fill="none" stroke="${col}" stroke-width="${sw}" stroke-linecap="round"/>`;
    const block = (v0, v1, col, inset = 0) => { const a = [X(inset, v0), Y(inset, v0)], c = [X(acr - inset, v1), Y(acr - inset, v1)]; return `<path d="M${f1(a[0])} ${f1(a[1])}L${f1(lying ? c[0] : c[0])} ${f1(lying ? a[1] : a[1])}L${f1(c[0])} ${f1(c[1])}L${f1(a[0])} ${f1(c[1])}Z" fill="${col}" filter="url(#sh-tooth2)"/>`; };
    const dev = (v, col, kind = device) => {
      const cx = X(m, v), cy = Y(m, v), P = (du, dv) => `${f1(X(m + du, v + dv))} ${f1(Y(m + du, v + dv))}`;
      if (kind === 0) return `<path d="M${P(0, -2.4)}L${P(1.9, 0)}L${P(0, 2.4)}L${P(-1.9, 0)}Z" fill="${col}"/>`;
      if (kind === 1) return `<circle cx="${f1(cx)}" cy="${f1(cy)}" r="1.9" fill="none" stroke="${col}" stroke-width=".45"/>`;
      if (kind === 2) return [-2.6, 0, 2.6].map((d) => `<circle cx="${f1(X(m + d, v))}" cy="${f1(Y(m + d, v))}" r=".75" fill="${col}"/>`).join("");
      if (kind === 3) return `<path d="M${P(0, -2.3)}L${P(0, 2.3)}M${P(-2, -1.2)}L${P(2, 1.2)}M${P(-2, 1.2)}L${P(2, -1.2)}" stroke="${col}" stroke-width=".45" stroke-linecap="round" fill="none"/>`;
      if (kind === 4) return `<path d="M${P(0, -2)}L${P(2.2, 1.8)}L${P(-2.2, 1.8)}Z" fill="none" stroke="${col}" stroke-width=".45" stroke-linejoin="round"/>`;
      return `<path d="M${P(-2.4, 0)}L${P(2.4, 0)}" stroke="${col}" stroke-width="1.1" stroke-linecap="round"/>`;
    };
    let lv0, lv1, tcol = stamp, la = 2.5;   // the title runs from lv0 to lv1 along the spine, la in from each side
    if (layout === 0) {            // plain: a fine rule at head and tail, a device at the foot
      g += ln(6) + ln(len - 6) + dev(len - 11, stamp); lv0 = 10; lv1 = len - 16;
    } else if (layout === 1) {     // a title label in another colour
      g += ln(6, .45) + ln(len - 6, .45) + block(11, len - 11, acc, 2.2); tcol = on(acc); lv0 = 12; lv1 = len - 12; la = 3;
    } else if (layout === 2) {     // double rules at the head, a device between rules at the foot
      g += ln(6.5, .3) + ln(8.3, .6) + ln(len - 16, .3) + ln(len - 6, .3) + dev(len - 11, stamp); lv0 = 12; lv1 = len - 19;
    } else if (layout === 3) {     // a foot in another colour, with the device on it
      g += block(len - 20, len, acc) + ln(len - 20, .4, on(acc) === "#3b2416" ? dk : stamp) + dev(len - 10, on(acc)) + ln(7); lv0 = 11; lv1 = len - 23;
    } else if (layout === 4) {     // head and tail in another colour
      g += block(0, 9, acc) + block(len - 9, len, acc) + ln(11.5, .3) + ln(len - 11.5, .3); lv0 = 14; lv1 = len - 14;
    } else if (layout === 5) {     // a paper label, as on a library book, and a device below it
      const end = Math.round(len * .7);
      g += block(11, end, "#f3e9d3", 2.4) + `<path d="${trace(rect(X(2.4, 11), Y(2.4, 11), lying ? end - 11 : acr - 4.8, lying ? acr - 4.8 : end - 11), k % 700, true, .25)}" fill="none" stroke="${dk}" stroke-width=".35"/>` + dev((end + len) / 2, stamp);
      tcol = "#3b2416"; lv0 = 12.5; lv1 = end - 1.5; la = 3.2;
    } else if (layout === 6) {     // three stripes at head and tail
      g += [5, 7.6, 10.2].map((v, i2) => ln(v, i2 === 1 ? .9 : .35, i2 === 1 ? acc : stamp) + ln(len - v, i2 === 1 ? .9 : .35, i2 === 1 ? acc : stamp)).join(""); lv0 = 13.5; lv1 = len - 13.5;
    } else {                       // nothing but the title between two devices
      g += dev(8, stamp) + dev(len - 8, stamp); lv0 = 13; lv1 = len - 13;
    }
    g += sketch(rect(x, y, w, h), k % 5000, true, INK, .95);
    const lx = lying ? x + lv0 : x + la, ly = lying ? y + 2 : y + lv0;
    const lw = lying ? lv1 - lv0 : w - 2 * la, lh = lying ? h - 4 : lv1 - lv0;
    const cjk = /[\u3040-\u30ff\u3400-\u9fff]/.test(b.title);
    // the lettering: bold roman (twice as likely), italic, spaced sans capitals, or light spaced serif capitals
    const face = cjk || typ < 2 ? "" : typ === 2 ? "font-style:italic;font-weight:400;" : typ === 3 ? "font-family:var(--font-ui);font-weight:600;text-transform:uppercase;letter-spacing:.07em;" : "font-weight:400;text-transform:uppercase;letter-spacing:.1em;";
    const shrink = cjk || typ < 3 ? 1 : .8;
    if (!lying) {
      const fs = (Math.min(10, lw - 1) * shrink).toFixed(1);   // never wider than the spine
      if (cjk) {
        g += `<text class="shelf-title" data-max="${lh - 5}" x="${lx + lw / 2}" y="${ly + lh / 2}" font-size="${fs}" style="writing-mode:vertical-rl;text-orientation:upright;fill:${tcol}" text-anchor="middle">${title}</text>`;
      } else {
        g += `<text class="shelf-title" style="${face}fill:${tcol}" data-max="${lh - 5}" font-size="${Math.min(9.5 * shrink, fs)}" transform="translate(${lx + lw / 2} ${ly + lh / 2}) rotate(90)" text-anchor="middle" dominant-baseline="central">${title}</text>`;
      }
    } else {
      g += `<text class="shelf-title" style="${face}fill:${tcol}" data-max="${lw - 5}" font-size="${(Math.min((opt && opt.maxFont) || 8, lh * 0.8) * shrink).toFixed(1)}" x="${lx + lw / 2}" y="${ly + lh / 2 + 0.5}" text-anchor="middle" dominant-baseline="central">${title}</text>`;
    }
    g += `<rect x="${x}" y="${y}" width="0" height="0" fill="${tint}"/>`;
    return g + `</g>`;
  }

  // shrink long titles until they fit their label; squeeze as a last resort
  function fit(root) {
    for (const el of root.querySelectorAll("text.shelf-title")) {
      const max = parseFloat(el.dataset.max);
      let f = parseFloat(el.getAttribute("font-size"));
      while (el.getComputedTextLength() > max && f > 5.5) { f -= 0.5; el.setAttribute("font-size", f); }
      if (el.getComputedTextLength() > max) { el.setAttribute("textLength", max); el.setAttribute("lengthAdjust", "spacingAndGlyphs"); }
    }
  }
  // An author's books as a pile on a table (12-24), for the author's page: the same books as on the shelf, drawn by the same pen,
  // lying one on another with their spines out, in the order given (first on top). A book's thickness follows its length
  // when the record has one (b.words), else a middling one from its id; its length along the table differs from book to
  // book, and so does where it lies; each has a cloth of its own (on the shelf an author keeps one colour: here they are all
  // one author's), never the same as the book above it, a cool one now and then. The year is pencilled beside each book.
  // items: [{ id, title, author, year, words }]. Returns the markup; call fit(root) after, as for the shelf.
  function pile(items) {
    const PW = 300, L = 6, R = 262, TOP = 8;
    let y = TOP, prev = null, cool = 0, s = "", px = null, pw = [];
    // the ids of a series differ in their last letter only, and hash() then differs in its low bits only: seven Harry Potters
    // came out as three of one length and four of another (12-25). The figures are stirred first, so one letter changes all.
    const stir = (h) => { h ^= h >>> 16; h = Math.imul(h, 0x85ebca6b); h ^= h >>> 13; h = Math.imul(h, 0xc2b2ae35); return (h ^ (h >>> 16)) >>> 0; };
    const rows = items.map((b, n) => {
      const k = stir(hash(b.id));
      // b.short: a single poem, essay or story, not a volume (12-24): the thinnest there is
      const t = b.short ? 13 : b.words ? Math.round(Math.max(13, Math.min(46, 5 + Math.sqrt(b.words) / 15))) : 19 + (k % 10);
      // two books one on the other may be of a length, as in any pile; a third may not (12-25: a block of books of one
      // length and then a block of another is what must never be seen, and chance alone gave Jane Austen four): it is
      // drawn 16 to 31 shorter or longer, to whichever side there is room
      let w = Math.round((R - L) * (0.76 + ((k >>> 4) % 25) / 100));
      if (pw.length === 2 && Math.max(w, pw[0], pw[1]) - Math.min(w, pw[0], pw[1]) < 16) { const d = 16 + (k >>> 12) % 16, m = (pw[0] + pw[1]) / 2; w = Math.round(m - d >= (R - L) * 0.76 ? m - d : m + d); }
      // where it lies: a little in from the left, never more than 20, and never more than 12 to either side of the book above it
      // (12-24: a book set far to one side of the rest looked placed on purpose)
      let x = L + Math.min(R - L - w, Math.round(((k >>> 8) % 100) / 100 * 20));
      if (px !== null) x = Math.max(L, Math.min(R - w, Math.max(px - 12, Math.min(px + 12, x))));
      px = x;
      let set = (n % 4 === 2 && cool++ % 2 === 0) ? COOL : PALETTE, i = (k >>> 2) % set.length;
      if (set[i] === prev) i = (i + 1) % set.length;
      prev = set[i];
      // the year pencilled beside it is the short of what the record says (12-25: "1879–1880 (written); 1884 (Geneva)" ran
      // over the book): nothing in brackets, nothing after a semicolon or comma, "century" as "c."; the book's page has it whole.
      // What is still long gets its room from the book, which is drawn shorter.
      const yr = String(b.year || "").replace(/\s*\([^)]*\)/g, "").split(/[;,]/)[0].replace(/^written\s+/i, "").replace(/century/g, "c.").trim();
      const room = PW - 2 - yr.length * 4.3 - 5;
      if (yr && x + w > room) w = Math.max(150, Math.round(room - x));
      pw = [pw[pw.length - 1], w].filter((v) => v != null);
      const row = { b, x, y, w, t, col: set[i], k, yr };
      y += t + 0.4;
      return row;
    });
    const base = y + 0.6, Hh = base + 12;
    s += `<svg class="shelf shelf-pile" viewBox="0 0 ${PW} ${f1(Hh)}" xmlns="http://www.w3.org/2000/svg" role="list">` + DEFS;
    // the table: one firm line, a fine one under it, and a little hatching where the pile stands
    s += hatch(rows.length ? Math.min(...rows.map((r) => r.x)) + 4 : L, rows.length ? Math.max(...rows.map((r) => r.x + r.w)) - 2 : R, base + 1.2, 77);
    for (const r of rows) {
      // a book in the pile opens its page; it is not pulled out as one on the shelf is, so it carries another name
      s += spine(r.b, r.x, r.y, r.w, r.t, true, { col: r.col, maxFont: 11.5 }).replace('data-shelf-book="', 'data-pile-book="');
      if (r.yr) s += `<text class="pile-year" x="${PW - 2}" y="${f1(r.y + r.t / 2 + 0.4)}" text-anchor="end" dominant-baseline="central">${esc(r.yr)}</text><path d="${stroke(r.x + r.w + 4, r.y + r.t / 2, PW - 2 - r.yr.length * 4.3 - 3, r.y + r.t / 2, r.k % 900, .25, 0)}" fill="none" stroke="${INK}" stroke-width=".3" stroke-dasharray=".4 2.2" stroke-linecap="round" opacity=".7"/>`;
    }
    s += sketch([[1, base], [PW - 1, base]], 4321, false, INK, HEAVY) + fine(stroke(3, base + 2.2, PW - 4, base + 2.2, 99, .3, 0), FINE, .6);
    return s + `</svg>`;
  }
  return { html, fit, pile };
})();
