"""11-28: photos for the new places of add_us_v2_1128_2.py (United States, batch 2: New York and New Jersey): freely licensed
Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from a contact
sheet of candidates (tools/content/photos/find_photos.py). The Upper East Side photo shows a corner of Madison Avenue, the avenue of
Didion's building, further north in Carnegie Hill.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_2.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-williamsburg", "https://commons.wikimedia.org/wiki/File:Williamsburg_Bridge_and_Midtown_Manhattan_skyline_as_seen_from_424_Bedford,_Williamsburg,_Brooklyn_-_20200904.jpg", "https://upload.wikimedia.org/wikipedia/commons/8/89/Williamsburg_Bridge_and_Midtown_Manhattan_skyline_as_seen_from_424_Bedford%2C_Williamsburg%2C_Brooklyn_-_20200904.jpg", "Andre Carrotflower", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Williamsburg's low blocks and the foot of the Williamsburg Bridge, with Midtown Manhattan beyond", "威廉斯堡低矮的街区和威廉斯堡大桥的桥脚，远处是曼哈顿中城"],
    ["us-long-beach-ny", "https://commons.wikimedia.org/wiki/File:Long_Beach,_NY_boardwalk_at_sunset.jpg", "https://upload.wikimedia.org/wikipedia/commons/7/7a/Long_Beach%2C_NY_boardwalk_at_sunset.jpg", "kolikzuz", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The boardwalk and beach of Long Beach at sunset", "日落时长滩的海滨木栈道和沙滩"],
    ["us-upper-east-side", "https://commons.wikimedia.org/wiki/File:1321_Madison_Avenue_(aka_51_East_93rd_Street),_Carnegie_Hill,_Upper_East_Side,_Manhattan,_NY.jpg", "https://upload.wikimedia.org/wikipedia/commons/3/34/1321_Madison_Avenue_%28aka_51_East_93rd_Street%29%2C_Carnegie_Hill%2C_Upper_East_Side%2C_Manhattan%2C_NY.jpg", "Deans Charbal", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "A red-brick corner house on Madison Avenue in the Upper East Side", "上东区麦迪逊大道街角的一座红砖楼"],
    ["us-rfk-bridge", "https://commons.wikimedia.org/wiki/File:Robert_F._Kennedy_Bridge_(7263771416).jpg", "https://upload.wikimedia.org/wikipedia/commons/b/ba/Robert_F._Kennedy_Bridge_%287263771416%29.jpg", "Metropolitan Transportation Authority / Patrick Cashin", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "The suspension span of the Robert F. Kennedy (Triborough) Bridge lit at dusk", "暮色中亮起灯的罗伯特·F. 肯尼迪大桥（三区大桥）悬索桥段"],
    ["us-weequahic-high", "https://commons.wikimedia.org/wiki/File:Weequahic_High_School,_Newark,_NJ.jpg", "https://upload.wikimedia.org/wikipedia/commons/f/fd/Weequahic_High_School%2C_Newark%2C_NJ.jpg", "Zeete", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The Art Deco front of Weequahic High School in Newark", "纽瓦克威夸希克高中的装饰艺术风格正门"],
    ["us-baseball-hall-of-fame", "https://commons.wikimedia.org/wiki/File:National_Baseball_Hall_of_Fame_and_Museum,_Cooperstown,_NY.jpg", "https://upload.wikimedia.org/wikipedia/commons/a/af/National_Baseball_Hall_of_Fame_and_Museum%2C_Cooperstown%2C_NY.jpg", "Kenneth C. Zirkel", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The red-brick front of the National Baseball Hall of Fame and Museum on Main Street, Cooperstown", "库珀斯敦主街上国家棒球名人堂博物馆的红砖正面"],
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
