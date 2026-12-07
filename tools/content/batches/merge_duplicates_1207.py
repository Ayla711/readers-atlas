"""12-07: five books had two records each (found by docs/genre-audit-1207.md section 4). Keep one record per book, in the
author's own country folder, fold the other record's aliases into it, and point every place and scene note at the kept id.
  Slaughterhouse-Five   keep us `slaughterhouse`, renamed slaughterhouse-five; drop de `slaughterhouse-five`
  The Tin Drum          keep de `the-tin-drum`;          drop pl `pl-blechtrommel`
  The Count of Monte Cristo keep fr `fr-count-monte-cristo`; drop it `count-of-monte-cristo`
  Candide               keep fr `fr-candide`;            drop sa `candide`
  Pereira Maintains     keep it `pereira-maintains`;     drop pt `pt-pereira-maintains`
Usage: python3 -I merge_duplicates_1207.py <app_dir>"""
import glob, json, re, sys
APP = sys.argv[1]
PLAN = [  # (kept file, kept id, new id, dropped file, dropped id)
    ("us", "slaughterhouse", "slaughterhouse-five", "de", "slaughterhouse-five"),
    ("de", "the-tin-drum", "the-tin-drum", "pl", "pl-blechtrommel"),
    ("fr", "fr-count-monte-cristo", "fr-count-monte-cristo", "it", "count-of-monte-cristo"),
    ("fr", "fr-candide", "fr-candide", "sa", "candide"),
    ("it", "pereira-maintains", "pereira-maintains", "pt", "pt-pereira-maintains"),
]
def rd(p): return open(p, encoding="utf-8").read()
def wr(p, s): open(p, "w", encoding="utf-8").write(s)
def line_of(s, bid):
    m = re.search(r'^  \{ id: "' + re.escape(bid) + r'".*\n', s, re.M); assert m, bid; return m
def aliases(rec):
    m = re.search(r'aliases: (\[[^\]]*\])', rec); return json.loads(m.group(1)) if m else []
for kc, kid, nid, dc, did in PLAN:
    kp, dp = f"{APP}/data/{kc}/books.js", f"{APP}/data/{dc}/books.js"
    ds = rd(dp); dm = line_of(ds, did); drec = dm.group(0)
    wr(dp, ds[:dm.start()] + ds[dm.end():])                      # drop the duplicate record
    ks = rd(kp); km = line_of(ks, kid); krec = km.group(0)
    al = aliases(krec); al += [a for a in aliases(drec) if a not in al]
    if "aliases:" in krec:
        krec2 = re.sub(r'aliases: \[[^\]]*\]', "aliases: " + json.dumps(al, ensure_ascii=False).replace('","', '", "'), krec)
    elif al:
        krec2 = re.sub(r' \},?\n$', lambda m: ", aliases: " + json.dumps(al, ensure_ascii=False).replace('","', '", "') + m.group(0), krec)
    else:
        krec2 = krec
    if "title_orig" not in krec2 and "title_orig" in drec:
        to = re.search(r'title_orig: "[^"]*"', drec).group(0)
        krec2 = krec2.replace(", author:", f", {to}, author:", 1)
    krec2 = krec2.replace(f'{{ id: "{kid}"', f'{{ id: "{nid}"', 1)
    wr(kp, ks[:km.start()] + krec2 + ks[km.end():])
    # repoint references in places and lines everywhere
    for f in glob.glob(f"{APP}/data/*/places.js") + glob.glob(f"{APP}/data/*/lines.js"):
        s = rd(f); t = s
        for old in {did, kid} - {nid}:
            t = t.replace(f'book_id: "{old}"', f'book_id: "{nid}"')
            t = re.sub(r'(book_ids: \[[^\]]*)"' + re.escape(old) + '"', lambda m: m.group(1) + f'"{nid}"', t)
        # a place that listed both ids keeps one
        t = re.sub(r'book_ids: (\[[^\]]*\])', lambda m: "book_ids: " + json.dumps(list(dict.fromkeys(json.loads(m.group(1)))), ensure_ascii=False).replace('","', '", "'), t)
        if t != s: wr(f, t)
# no record may still name a dropped id
for _, kid, nid, _, did in PLAN:
    for old in {did, kid} - {nid}:
        for f in glob.glob(f"{APP}/data/*/*.js"):
            if f.endswith("index.js"): continue
            assert f'"{old}"' not in rd(f), (old, f)
print("merged", len(PLAN))
