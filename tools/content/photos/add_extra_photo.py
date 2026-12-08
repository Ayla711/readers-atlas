"""Add one more photo to a busy place (photos_more), e.g. a writer's grave inside a large cemetery.
Usage: python3 -I add_extra_photo.py <app_dir> <country> <place_id> <slug> <downloaded.jpg> <spec.json>
spec.json: {"author","license","license_url","source","alt_en","alt_zh","caption_en","caption_zh","crop": [x0,y0,x1,y1] or null}
Writes images/places/<place_id>--<slug>.jpg (800 px wide, JPEG q82), appends to the place's photos_more and to
docs/photo-credits.md."""
import json, re, sys
from PIL import Image
APP, CC, PID, SLUG, SRC, SPEC = sys.argv[1:7]
sp = json.load(open(SPEC, encoding="utf-8"))
im = Image.open(SRC).convert("RGB")
if sp.get("crop"):
    x0, y0, x1, y1 = sp["crop"]; im = im.crop((round(x0 * im.width), round(y0 * im.height), round(x1 * im.width), round(y1 * im.height)))
if im.width > 800:
    im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
assert im.width >= im.height, "portrait images are not used"
rel = f"images/places/{PID}--{SLUG}.jpg"
im.save(f"{APP}/{rel}", "JPEG", quality=82, optimize=True, progressive=True)
ph = {"file": rel, "width": im.width, "height": im.height, "author": sp["author"], "license": sp["license"], "license_url": sp["license_url"],
      "source": sp["source"], "alt_en": sp["alt_en"], "alt_zh": sp["alt_zh"], "caption_en": sp["caption_en"], "caption_zh": sp["caption_zh"]}
if sp.get("crop"): ph["cropped"] = True
pp = f"{APP}/data/{CC}/places.js"; s = open(pp, encoding="utf-8").read()
m = re.search(r'^  \{ id: "' + re.escape(PID) + r'".*$', s, re.M); assert m, PID
rec = m.group(0)
mm = re.search(r'photos_more: (\[.*?\])(?=, [a-z_]+: |\s*\},?$)', rec)
if mm:
    cur = json.loads(mm.group(1)); assert all(x["file"] != rel for x in cur), "already there"
    rec2 = rec[:mm.start(1)] + json.dumps(cur + [ph], ensure_ascii=False) + rec[mm.end(1):]
else:
    end = re.search(r' \},?$', rec); rec2 = rec[:end.start()] + ", photos_more: " + json.dumps([ph], ensure_ascii=False) + rec[end.start():]
open(pp, "w", encoding="utf-8").write(s[:m.start()] + rec2 + s[m.end():])
name = re.search(r'name: "([^"]*)"', rec).group(1)
with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as fh:
    fh.write(f"| {name} ({sp['caption_en']}) | {sp['author']} | [{sp['license']}]({sp['license_url']}) | [Commons]({sp['source']}) |\n")
print("added", rel, im.size)
