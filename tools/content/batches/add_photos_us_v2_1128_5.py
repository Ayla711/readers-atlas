"""11-28: photos for the new places of add_us_v2_1128_5.py (United States, batch 5: Louisiana, Mississippi and Alabama):
freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by
eye from a contact sheet of candidates (tools/content/photos/find_photos.py). The Canal Street photo is an undated postcard of
the late 1950s, the novel's era, with the D. H. Holmes sign at right. Commons has no photo of DeLisle, so its place shows the
beach at nearby Bay St. Louis in October 2005, after Hurricane Katrina, and the alt text says so.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_5.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-holmes-clock", "https://commons.wikimedia.org/wiki/File:CanalStreetPostcardIgnatiusEraHolmses.jpg", "https://upload.wikimedia.org/wikipedia/commons/a/a6/CanalStreetPostcardIgnatiusEraHolmses.jpg", "Customcraft Adv. & Dist. Co. (postcard publisher)", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "A late-1950s postcard of Canal Street at dusk, with the D. H. Holmes sign at right", "五十年代末的明信片：黄昏的运河街，右边是 D. H. 霍姆斯百货的招牌"],
    ["us-delisle", "https://commons.wikimedia.org/wiki/File:Bay_St._Louis_MS_October_2005,_aftermath_of_Hurricane_Katrina_-_01.jpg", "https://upload.wikimedia.org/wikipedia/commons/9/92/Bay_St._Louis_MS_October_2005%2C_aftermath_of_Hurricane_Katrina_-_01.jpg", "NatalieMaynor", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "Storm debris on the beach at Bay St. Louis, a few miles from DeLisle, in October 2005 after Hurricane Katrina", "2005 年 10 月卡特里娜飓风过后，离德莱尔几英里的圣路易斯湾镇海滩上满是残骸"],
]

def thumb(u):
    m = re.match(r"https://upload\.wikimedia\.org/wikipedia/commons/(\w)/(\w\w)/(.+)$", u)
    return f"https://upload.wikimedia.org/wikipedia/commons/thumb/{m.group(1)}/{m.group(2)}/{m.group(3)}/960px-{m.group(3)}" if m else u

def image(pid, url):
    if CACHE and os.path.exists(os.path.join(CACHE, pid + ".jpg")):
        return Image.open(os.path.join(CACHE, pid + ".jpg"))
    f = os.path.join(APP, "images", "places", pid + ".download")
    for u in (thumb(url), url):
        try:
            open(f, "wb").write(urllib.request.urlopen(urllib.request.Request(u, headers=UA), timeout=60).read()); break
        except urllib.error.HTTPError as e:
            if e.code == 429: time.sleep(60)
    time.sleep(4)
    im = Image.open(f); im.load(); os.replace(f, f + ".done"); return im

def write(path, s):
    open(path + ".new", "w", encoding="utf-8").write(s); os.replace(path + ".new", path)

assert len({p[0] for p in PHOTOS}) == len(PHOTOS)
files = {}
for pid, page, url, author, lic, lic_url, alt_en, alt_zh in PHOTOS:
    pp = os.path.join(APP, "data", pid.split("-")[0], "places.js")
    s = files.get(pp) or open(pp, encoding="utf-8").read()
    m = re.search(r'(\{ id: "' + re.escape(pid) + r'".*?)( \},?\n)', s)
    assert m, pid
    assert "photo:" not in m.group(1), pid + ": already has a photo"
    im = image(pid, url).convert("RGB")
    if im.width > 800:
        im = im.resize((800, round(im.height * 800 / im.width)), Image.LANCZOS)
    assert im.width >= im.height, pid
    rel = f"images/places/{pid}.jpg"
    im.save(os.path.join(APP, rel), "JPEG", quality=82, optimize=True, progressive=True)  # no EXIF carried over
    photo = {"file": rel, "width": im.width, "height": im.height, "author": author, "license": lic, "license_url": lic_url,
             "source": page, "alt_en": alt_en, "alt_zh": alt_zh}
    files[pp] = s[:m.end(1)] + ", photo: " + json.dumps(photo, ensure_ascii=False) + s[m.end(1):]
    name = re.search(r'name: "([^"]*)"', m.group(1)).group(1)
    files.setdefault("credits", []).append(f"| {name} | {author} | [{lic}]({lic_url}) | [Commons]({page}) |")
for pp, s in files.items():
    if pp != "credits": write(pp, s)
cred = os.path.join(APP, "docs", "photo-credits.md")
write(cred, open(cred, encoding="utf-8").read().rstrip("\n") + "\n" + "\n".join(files["credits"]) + "\n")
print(len(files["credits"]), "photos attached")
