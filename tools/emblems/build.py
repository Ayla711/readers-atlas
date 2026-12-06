"""Write data/emblems/<code>.js for the landmarks in marks.py and data/sheet-emblems.js with their versions."""
import hashlib, os, sys, json
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import marks
APP = sys.argv[1]; d = os.path.join(APP, "data/emblems"); vers = {}
for code, fn in marks.MARKS.items():
    svg = fn(); assert "'" not in svg and "\\" not in svg, code
    vers[code] = hashlib.sha1(svg.encode("utf-8")).hexdigest()[:10]
    open(os.path.join(d, code + ".js"), "w", encoding="utf-8").write("// The landmark drawn behind %s's sheet in the list of countries (%s); made by tools/emblems (kit.py, marks.py).\n(window.RA_EMBLEMS = window.RA_EMBLEMS || {})[\"%s\"] = '%s';\n" % (code, marks.LABELS[code], code, svg))
out = "// Countries and territories that have no literary portrait yet (data/portraits.js) but do have a landmark drawing for\n// their sheet in the list of countries (js/app.js introCountries): code -> the drawing's version, as in portraits.js.\n// Written by tools/emblems/build.py; the drawings are data/emblems/<code>.js.\nwindow.RA_SHEET_EMBLEMS = " + json.dumps(vers, indent=1, sort_keys=True) + ";\n"
open(os.path.join(APP, "data/sheet-emblems.js"), "w", encoding="utf-8").write(out)
print(len(vers), "drawings;", sum(os.path.getsize(os.path.join(d, c + ".js")) for c in vers) // 1024, "KB")
