"""11-28: photos for the new places of add_us_v2_1128_6.py (United States, batch 6: Georgia, Florida and Virginia): freely
licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from
a contact sheet of candidates (tools/content/photos/find_photos.py). The Carters Lake photo is a U.S. Army Corps of Engineers
aerial view of the dam (public domain); the Big Scrub photo shows scrub in the Juniper Prairie Wilderness.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_6.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-columbus-ga", "https://commons.wikimedia.org/wiki/File:Chattahoocheerwdillingham.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/56/Chattahoocheerwdillingham.jpg", "Gndcsu10 (G. N. Deloach)", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "The Chattahoochee River and the riverwalk in Columbus, with brick buildings on the bank", "哥伦布的查塔胡奇河和河滨步道，岸边是一排砖楼"],
    ["us-carters-lake", "https://commons.wikimedia.org/wiki/File:USACE_Carters_Lake_and_Dam.jpg", "https://upload.wikimedia.org/wikipedia/commons/1/14/USACE_Carters_Lake_and_Dam.jpg", "Adrien Lamarre, U.S. Army Corps of Engineers", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "Aerial view of Carters Dam holding back the Coosawattee River among wooded mountains", "卡特斯大坝的航拍：大坝在林木覆盖的群山间拦住了库萨沃蒂河"],
    ["us-big-scrub", "https://commons.wikimedia.org/wiki/File:Juniper_Prairie_(5746805599).jpg", "https://upload.wikimedia.org/wikipedia/commons/b/b7/Juniper_Prairie_%285746805599%29.jpg", "Chris M Morris", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "Low scrub and palmettos stretching to the horizon in the Juniper Prairie Wilderness, Ocala National Forest", "奥卡拉国家森林杜松草原荒野里，一直铺到天边的低矮灌丛和棕榈"],
    ["us-courtland", "https://commons.wikimedia.org/wiki/File:Downtown_Courtland,_Virginia.jpg", "https://upload.wikimedia.org/wikipedia/commons/6/6f/Downtown_Courtland%2C_Virginia.jpg", "Ser Amantio di Nicolao", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The low brick storefronts of Main Street in Courtland, the county seat of Southampton County", "南安普顿县县城考特兰主街上低矮的砖砌店面"],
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
