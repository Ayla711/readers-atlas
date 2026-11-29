"""11-29: photos for the new places of add_us_v2_1129_9.py (United States, batch 9: California): freely licensed Wikimedia
Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from a contact sheet of
candidates (tools/content/photos/find_photos.py). Hollywood Boulevard is shown on a Tichnor Brothers postcard of about 1930–45;
the Macondray Lane photo shows its entrance from Jones Street (a photo without a named author was left out).

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_9.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-johns-grill", "https://commons.wikimedia.org/wiki/File:John%27s_Grill_interior.jpg", "https://upload.wikimedia.org/wikipedia/commons/b/b4/John%27s_Grill_interior.jpg", "Mx. Granger", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/", "The wood-panelled dining room of John's Grill, its walls hung with framed photographs", "约翰烧烤馆木护墙板的餐厅，墙上挂满了镜框照片"],
    ["us-macondray-lane", "https://commons.wikimedia.org/wiki/File:Macondray_Lane_entrance_between_1918_%26_1950_Jones_St.,_Russian_Hill-Macondray_Lane_Historic_District,_San_Francisco,_CA_9-3-2012_2-44-12_PM.JPG", "https://upload.wikimedia.org/wikipedia/commons/2/2d/Macondray_Lane_entrance_between_1918_%26_1950_Jones_St.%2C_Russian_Hill-Macondray_Lane_Historic_District%2C_San_Francisco%2C_CA_9-3-2012_2-44-12_PM.JPG", "Sanfranman59", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Steep Jones Street on Russian Hill at the entrance to Macondray Lane", "俄罗斯山上陡峭的琼斯街，麦康德雷巷的入口就在这里"],
    ["us-sf-chinatown", "https://commons.wikimedia.org/wiki/File:Chinatown,_Waverly_Pl._San_Francisco.jpg", "https://upload.wikimedia.org/wikipedia/commons/b/bc/Chinatown%2C_Waverly_Pl._San_Francisco.jpg", "Dannsandrade", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Brightly painted balconies along Waverly Place in San Francisco's Chinatown", "旧金山唐人街韦弗利坊两旁色彩鲜艳的阳台"],
    ["us-hollywood-blvd", "https://commons.wikimedia.org/wiki/File:Looking_east_on_Hollywood_Boulevard,_Hollywood,_California_(62696).jpg", "https://upload.wikimedia.org/wikipedia/commons/7/7d/Looking_east_on_Hollywood_Boulevard%2C_Hollywood%2C_California_%2862696%29.jpg", "Tichnor Brothers (postcard publisher)", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "A postcard of about 1930–45 looking east along Hollywood Boulevard", "约 1930 至 1945 年的明信片：向东望去的好莱坞大道"],
    ["us-occidental-college", "https://commons.wikimedia.org/wiki/File:Occidental_Thorne_Hall.jpg", "https://upload.wikimedia.org/wikipedia/commons/1/17/Occidental_Thorne_Hall.jpg", "The Port of Authority", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Thorne Hall at Occidental College, lit up at dusk across its forecourt", "暮色中亮着灯的西方学院索恩堂和它前面的广场"],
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
