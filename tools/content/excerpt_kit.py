"""Helpers shared by the 12-06 excerpt batches (one file per country): cut passages from downloaded texts in cache/
(never typed), build quote and scene lines, add full-text links to public-domain books that had none."""
import os, re, json, sys
sys.path.insert(0, os.path.dirname(__file__)); import batchlib as b
ROOT = os.getcwd()
W = "https://en.wikipedia.org/wiki/"
PGU = "https://www.gutenberg.org/ebooks/"
DATE = "2026-12-06"

def init(cc):
    b.init(ROOT, os.path.join(ROOT, "cache/pg"), cc, DATE)
def tx(d): b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def P(d, book, a, z): tx(d); return b.prose(book, a, z)
def PP(d, book, *pairs): tx(d); return b.paras(book, *pairs)
def _clean(l):
    l = re.sub(r"\[p\. \d+ modifica\]", "", b.norm(l.strip())).strip()
    return re.sub(r"\s+_?\d+$", "", l).strip()
def V(d, book, start, n, nth=0, skip=lambda l: False):
    """n lines from the nth line starting with `start` (verse, or a play's lines with speaker names);
    bare line-number lines, trailing line numbers and page marks dropped"""
    tx(d); ls = [_clean(l) for l in b.flat(book)[0].split("\n")]
    ls = [l for l in ls if l and not l.isdigit() and not skip(l)]
    i = [k for k, l in enumerate(ls) if l.startswith(start)][nth]
    return "\n".join(ls[i:i + n])
def PR(d, book, start, n, back=0):
    """n consecutive paragraphs from the one containing `start`"""
    tx(d); ps = [p for p in b.flat(book)[1] if p]
    i = [k for k, p in enumerate(ps) if start in p][0]
    return "\n".join(ps[i - back:i - back + n])

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh, translation="own"):
    for h, t in ((hl_o, orig), (hl_en, en), (hl_zh, zh)): assert h in t, (id, h)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation=translation, status="draft",
                checked=f"{src}, {DATE}")
def Q(id, book, places, loc, loc_zh, src, text, hl, zh, hl_zh, translation="original"):
    """an English text (original, or a public-domain translation credited in `translation`) with our Chinese"""
    assert hl in text, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=text, highlight_en=[hl],
                text_zh=zh, highlight_zh=[hl_zh], translation=translation, status="draft", checked=f"{src}, {DATE}")
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

def sources(urls):
    """{book_id: url}: set source_url on books that have none, in whichever data/<cc>/books.js holds them"""
    left = dict(urls)
    for d in sorted(os.listdir(os.path.join(ROOT, "data"))):
        p = os.path.join(ROOT, "data", d, "books.js")
        if not os.path.exists(p): continue
        s = open(p, encoding="utf-8").read(); s0 = s
        for bid in list(left):
            head = 'id: "%s", ' % bid
            if head not in s: continue
            line = s.split(head)[1].split("\n")[0]
            if "source_url: null" in line:
                s = s.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % left[bid], 1), 1)
            del left[bid]
        if s != s0: open(p, "w", encoding="utf-8").write(s)
    assert not left, left

def append(cc, E, marker):
    p = os.path.join(ROOT, "data", cc, "lines.js"); s = open(p, encoding="utf-8").read()
    have = set(re.findall(r'id: "([^"]+)"', s))
    assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
    assert len({e["id"] for e in E}) == len(E)
    b.append(p, E, marker)
    print(cc, "added", len(E), "books", len({e["book_id"] for e in E}))
