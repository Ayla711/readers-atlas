"""11-29: photos for the new places of add_us_v2_1129_8.py (United States, batch 8: Kansas, Oklahoma, New Mexico, Texas and
Arizona): freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences),
chosen by eye from a contact sheet of candidates (tools/content/photos/find_photos.py). For Holcomb, the Commons photos of the
Clutter house were left out (a private home); the photo used shows a freight train and grain elevator near the town.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_8.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-holcomb", "https://commons.wikimedia.org/wiki/File:Trains_and_planes.jpg", "https://upload.wikimedia.org/wikipedia/commons/1/13/Trains_and_planes.jpg", "chief_huddleston", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "A freight train passing a grain elevator on the flat plains near Holcomb and Garden City", "霍尔科姆和花园城附近的平原上，一列货车驶过谷仓"],
    ["us-tulsa", "https://commons.wikimedia.org/wiki/File:Downtown_Tulsa_Skyline.jpg", "https://upload.wikimedia.org/wikipedia/commons/c/c2/Downtown_Tulsa_Skyline.jpg", "Jordan Michael Winn", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/", "Downtown Tulsa seen from above a wide avenue", "从高处望见的塔尔萨市中心和一条宽阔的大街"],
    ["us-santa-rosa-nm", "https://commons.wikimedia.org/wiki/File:Downtown_Santa_Rosa,_New_Mexico,_February_1,_2024_-_3.jpg", "https://upload.wikimedia.org/wikipedia/commons/2/28/Downtown_Santa_Rosa%2C_New_Mexico%2C_February_1%2C_2024_-_3.jpg", "U.S. Department of Agriculture (Nicole King)", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "Low adobe-style shopfronts on a wide street in downtown Santa Rosa", "圣罗莎市中心宽阔街道边低矮的土坯风格店面"],
    ["us-yuma-crossing", "https://commons.wikimedia.org/wiki/File:Yuma-Ocean_to_Ocean_Bridge-1914-1.jpg", "https://upload.wikimedia.org/wikipedia/commons/b/bd/Yuma-Ocean_to_Ocean_Bridge-1914-1.jpg", "Marine 69-71", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The steel arch of the Ocean-to-Ocean Bridge over the Colorado River at the Yuma Crossing", "尤马渡口科罗拉多河上“洋到洋大桥”的钢拱"],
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
