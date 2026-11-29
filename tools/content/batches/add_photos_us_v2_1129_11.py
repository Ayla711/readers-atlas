"""11-29: photos for the new places of add_us_v2_1129_11.py (United States, batch 11: leftover books with a real place): freely
licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from
a contact sheet of candidates (tools/content/photos/find_photos.py). For Wounded Knee the photographs of the dead taken after the
massacre were left out; the photo used shows the entrance to the cemetery with the memorial. Commons has no photo of Tinker Creek in Virginia, so
its place shows the Hollins campus, and the alt text says so.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_11.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-wounded-knee", "https://commons.wikimedia.org/wiki/File:Wounded_Knee_National_Historic_Landmark_Oglala_Lakota_Co_SD_looking_northwest,_entrance_to_Catholic_Cemetery_with_Wounded_Knee_Monument_at_center.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/57/Wounded_Knee_National_Historic_Landmark_Oglala_Lakota_Co_SD_looking_northwest%2C_entrance_to_Catholic_Cemetery_with_Wounded_Knee_Monument_at_center.jpg", "SharonPapierdreams", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The brick gateway of the cemetery at Wounded Knee, with the memorial beyond", "伤膝墓地的砖砌大门，门后是纪念碑"],
    ["us-tinker-creek", "https://commons.wikimedia.org/wiki/File:HollinsCampus.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/59/HollinsCampus.jpg", "Rmj12345", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "Autumn trees on the front quadrangle of Hollins University, where the Tinker Creek greenway begins (the creek itself is not shown)", "霍林斯大学前院的秋树，廷克溪绿道就从这里开始（照片里没有拍到小溪）"],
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
