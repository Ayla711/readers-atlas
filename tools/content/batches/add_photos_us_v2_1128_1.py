"""11-28: photos for the new places of add_us_v2_1128_1.py (United States, batch 1: Manhattan): freely licensed Wikimedia Commons
photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from a contact sheet of candidates
(tools/content/photos/find_photos.py). The Polo Grounds photo shows the Polo Grounds Towers that stand on the site; the Audubon
Ballroom photo shows the kept facade, now the Malcolm X and Dr. Betty Shabazz Memorial and Educational Center.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_1.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-grand-central", "https://commons.wikimedia.org/wiki/File:Grand_Central_Terminal_Main_Concourse_2019-10-03_20-02.jpg", "https://upload.wikimedia.org/wikipedia/commons/3/30/Grand_Central_Terminal_Main_Concourse_2019-10-03_20-02.jpg", "Axel Tschentscher", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The Main Concourse of Grand Central Terminal under its painted ceiling", "中央车站主大厅和它彩绘的穹顶"],
    ["us-central-park-carousel", "https://commons.wikimedia.org/wiki/File:Central_Park_Carousel_(49019860351).jpg", "https://upload.wikimedia.org/wikipedia/commons/7/7b/Central_Park_Carousel_%2849019860351%29.jpg", "Ajay Suresh", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "The brick carousel building in Central Park in autumn", "秋天中央公园里的旋转木马砖房"],
    ["us-morgan-library", "https://commons.wikimedia.org/wiki/File:Morgan_Library_%26_Museum_(51877263417).jpg", "https://upload.wikimedia.org/wikipedia/commons/e/e1/Morgan_Library_%26_Museum_%2851877263417%29.jpg", "Ajay Suresh", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "The marble library building of the Morgan Library & Museum at Madison Avenue and 36th Street", "麦迪逊大道和 36 街路口摩根图书馆的大理石馆舍"],
    ["us-polo-grounds", "https://commons.wikimedia.org/wiki/File:Polo_Grounds_Towers_at_W_155th_St,_Manhattan.jpg", "https://upload.wikimedia.org/wikipedia/commons/c/c7/Polo_Grounds_Towers_at_W_155th_St%2C_Manhattan.jpg", "Magnus Bäck", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0", "West 155th Street with one of the Polo Grounds Towers, built on the site of the ballpark", "西 155 街和一栋马球场大楼，大楼建在球场旧址上"],
    ["us-audubon-ballroom", "https://commons.wikimedia.org/wiki/File:The_Malcolm_X_%26_Dr_Betty_Shabazz_Memorial_and_Educational_Center_(51241365958).jpg", "https://upload.wikimedia.org/wikipedia/commons/3/3e/The_Malcolm_X_%26_Dr_Betty_Shabazz_Memorial_and_Educational_Center_%2851241365958%29.jpg", "Ajay Suresh", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "The kept facade of the Audubon Ballroom on Broadway, now the Malcolm X and Dr. Betty Shabazz Memorial and Educational Center", "百老汇大道上奥杜邦舞厅保留下来的立面，如今是马尔科姆·X 与贝蒂·沙巴兹博士纪念教育中心"],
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
