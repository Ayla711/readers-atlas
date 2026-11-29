"""11-29: photos for the new places of add_us_v2_1129_7.py (United States, batch 7: Illinois, Wisconsin, Iowa and Minnesota):
freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by
eye from a contact sheet of candidates (tools/content/photos/find_photos.py). The stock yard gate is shown on a postcard of
about 1901–1907, the years of The Jungle; the Tabor photo shows the Reverend John Todd's house.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_7.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-stock-yard-gate", "https://commons.wikimedia.org/wiki/File:Union_Stock_Yards,_Chicago,_Illinois,_circa_1901-1907.jpg", "https://upload.wikimedia.org/wikipedia/commons/7/79/Union_Stock_Yards%2C_Chicago%2C_Illinois%2C_circa_1901-1907.jpg", "Alfred Holzman Co. (postcard)", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "A postcard of about 1901–1907 showing the stone gate of the Union Stock Yards hung with flags", "约 1901 至 1907 年的明信片：挂满旗帜的联合牲畜场石头大门"],
    ["us-lincoln-il", "https://commons.wikimedia.org/wiki/File:Lincoln,_Illinois_(2015).jpg", "https://upload.wikimedia.org/wikipedia/commons/4/48/Lincoln%2C_Illinois_%282015%29.jpg", "David Wilson", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "Brick storefronts along Kickapoo Street in Lincoln, Illinois", "伊利诺伊州林肯镇基卡普街上的一排砖砌店面"],
    ["us-sauk-centre", "https://commons.wikimedia.org/wiki/File:Commercial_buildings_on_the_west_side_of_Sauk_Centre%27s_main_street_looking_south.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/56/Commercial_buildings_on_the_west_side_of_Sauk_Centre%27s_main_street_looking_south.jpg", "Myotus", "CC BY 4.0", "https://creativecommons.org/licenses/by/4.0", "Old brick shops on the main street of Sauk Centre", "索克森特大街上的老砖店铺"],
    ["us-tabor-iowa", "https://commons.wikimedia.org/wiki/File:Reverend_John_Todd_House.jpg", "https://upload.wikimedia.org/wikipedia/commons/f/f9/Reverend_John_Todd_House.jpg", "Jim Roberts", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The small white frame house of the abolitionist minister John Todd in Tabor", "塔博尔镇废奴派牧师约翰·托德的白色小木屋"],
    ["us-milwaukee", "https://commons.wikimedia.org/wiki/File:Milwaukee_June_2022_28_(skyline).jpg", "https://upload.wikimedia.org/wikipedia/commons/e/e7/Milwaukee_June_2022_28_%28skyline%29.jpg", "Michael Barera", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Downtown Milwaukee seen across the Milwaukee River", "隔着密尔沃基河望见的密尔沃基市中心"],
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
