"""12-05: Hawaii gets its own entry, "Hawaii (United States)" (tools/content/batches/add_hi1.py).
Takes Schofield Barracks (us-schofield) and its scene note (eternity-s1) out of the United States data; add_hi1.py
puts them in Hawaii as hi-schofield and hi-eternity-1 (From Here to Eternity stays in data/us/books.js). Also gives the
United States entry "pov_drop": ["US-HI"] in tools/countries.json, so a rebuilt data/us/geo.js leaves Hawaii out, as
the patched one does. Run once, before add_hi1.py.
Usage: python3 -I tools/content/batches/move_hi.py <app_dir>"""
import json, os, sys
APP = sys.argv[1]
def drop(path, ident):
    p = os.path.join(APP, path); lines = open(p, encoding="utf-8").read().split("\n")
    keep = [l for l in lines if not l.lstrip().startswith(f'{{ id: "{ident}"')]
    assert len(lines) - len(keep) == 1, (path, ident)
    s = "\n".join(keep).replace("},\n];", "}\n];")
    open(p, "w", encoding="utf-8").write(s)
drop("data/us/places.js", "us-schofield")
drop("data/us/lines.js", "eternity-s1")
p = os.path.join(APP, "tools/countries.json"); L = json.load(open(p, encoding="utf-8"))
us = next(c for c in (L if isinstance(L, list) else L["countries"]) if c["code"] == "us")
us["pov_drop"] = ["US-HI"]
open(p, "w", encoding="utf-8").write(json.dumps(L, ensure_ascii=False, indent=2) + "\n")
print("moved out of us: us-schofield, eternity-s1; us pov_drop US-HI")
