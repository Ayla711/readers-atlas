"""Keep each country's emblem (the sepia drawing behind its literary portrait) in its own file, data/emblems/<code>.js,
so that the site loads a drawing only when that country's page is opened (js/app.js introPortrait). data/portraits.js
keeps, in place of the drawing, its version: the first ten characters of the drawing's SHA-1, which js/app.js puts on
the file's address so a changed drawing is never served stale from a cache.
Run after writing a drawing into data/portraits.js as `emblem: '<g ...>'`: python3 -I tools/split_emblems.py <app_dir>.
A drawing already split (`emblem: "<version>"`) is left as it is."""
import hashlib, os, re, sys
APP = sys.argv[1]
p = os.path.join(APP, "data/portraits.js"); d = os.path.join(APP, "data/emblems"); os.makedirs(d, exist_ok=True)
lines = open(p, encoding="utf-8").read().split("\n"); cur = None; n = 0
for i, l in enumerate(lines):
    m = re.match(r"^  ([a-z]{2}): \{$", l)
    if m: cur = m.group(1); continue
    m = re.match(r"^    emblem: '(.*)',$", l)
    if m and cur:
        svg = m.group(1); assert "'" not in svg and "\\" not in svg, cur
        v = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:10]
        f = os.path.join(d, cur + ".js")
        open(f + ".new", "w", encoding="utf-8").write("// The emblem of %s's literary portrait (data/portraits.js), split out by tools/split_emblems.py.\n(window.RA_EMBLEMS = window.RA_EMBLEMS || {})[\"%s\"] = '%s';\n" % (cur, cur, svg))
        os.replace(f + ".new", f)
        lines[i] = '    emblem: "%s",' % v; n += 1
s = "\n".join(lines)
open(p + ".new", "w", encoding="utf-8").write(s); os.replace(p + ".new", p)
print(n, "emblems split;", len(s), "bytes left in data/portraits.js")
