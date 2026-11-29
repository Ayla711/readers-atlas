"""11-28: photos for the new places of add_us_v2_1128_3.py (United States, batch 3: New England and upstate New York): freely
licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from
a contact sheet of candidates (tools/content/photos/find_photos.py). E. B. White's farm in Brooklin is a private home and Commons
has no photo of it, so its place shows a public-domain view of Center Harbor from 1909 in Brooklin, and the alt text says so.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_3.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-widener-library", "https://commons.wikimedia.org/wiki/File:Widener_Library,_Harvard_University.jpg", "https://upload.wikimedia.org/wikipedia/commons/2/23/Widener_Library%2C_Harvard_University.jpg", "Kenneth C. Zirkel", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0", "The columned front and steps of the Widener Library in Harvard Yard", "哈佛园里怀德纳图书馆的柱廊正面和台阶"],
    ["us-phillips-exeter", "https://commons.wikimedia.org/wiki/File:Phillips_Exeter_Academy_building.jpg", "https://upload.wikimedia.org/wikipedia/commons/e/e1/Phillips_Exeter_Academy_building.jpg", "Transmarinus", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "The red-brick Academy Building of Phillips Exeter Academy behind autumn trees and a lawn", "秋天的树和草坪后面，菲利普斯·埃克塞特学院的红砖主楼"],
    ["us-eb-white-house", "https://commons.wikimedia.org/wiki/File:View_at_Brooklin,_ME.jpg", "https://upload.wikimedia.org/wikipedia/commons/9/90/View_at_Brooklin%2C_ME.jpg", "Unknown photographer", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "A 1909 view of Center Harbor in Brooklin, Maine (White's farm itself is private and not shown)", "1909 年缅因州布鲁克林的中心港（怀特的农场是私宅，照片里没有拍到）"],
    ["us-st-agnes-cemetery", "https://commons.wikimedia.org/wiki/File:Fall_leaves_in_St._Agnes_cemetery_(Menands,_NY)_-_panoramio.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/5c/Fall_leaves_in_St._Agnes_cemetery_%28Menands%2C_NY%29_-_panoramio.jpg", "ronmcc", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0", "Yellow autumn leaves covering a lane in St. Agnes Cemetery, Menands", "梅南兹圣阿格尼丝公墓里，一条铺满黄色秋叶的小路"],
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
