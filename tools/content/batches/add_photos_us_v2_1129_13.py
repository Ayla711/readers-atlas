"""11-29: photos for the new places of add_us_v2_1129_13.py (United States, batch 13: books taken after the one-by-one review):
freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by
eye from a contact sheet of candidates (tools/content/photos/find_photos.py). Norfolk shows the naval station from the air (a US
Navy photo); the Casa Marina shows the hotel from the sea in 1936, from the Monroe County library collection; no portraits.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_13.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-goldwin-smith-hall", "https://commons.wikimedia.org/wiki/File:Cornell_University_Goldwin_Smith_Hall_20240526.jpg", "https://upload.wikimedia.org/wikipedia/commons/2/20/Cornell_University_Goldwin_Smith_Hall_20240526.jpg", "颐园居", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The columned front of Goldwin Smith Hall at Cornell, across a lawn", "康奈尔大学戈德温·史密斯楼带柱廊的正面，前面是草坪"],
    ["us-augusta-ga", "https://commons.wikimedia.org/wiki/File:Savannah_River_Augusta_July_2024_2.jpg", "https://upload.wikimedia.org/wikipedia/commons/7/77/Savannah_River_Augusta_July_2024_2.jpg", "Thomson200", "CC0", "https://creativecommons.org/publicdomain/zero/1.0/", "The Savannah River seen from the railing of the Riverwalk in Augusta", "从奥古斯塔河滨步道的栏杆边望萨凡纳河"],
    ["us-norfolk-va", "https://commons.wikimedia.org/wiki/File:US_Navy_110707-N-XZ912-104_An_aerial_view_of_Norfolk_Naval_Station,_the_largest_naval_base_in_the_world.jpg", "https://upload.wikimedia.org/wikipedia/commons/e/e9/US_Navy_110707-N-XZ912-104_An_aerial_view_of_Norfolk_Naval_Station%2C_the_largest_naval_base_in_the_world.jpg", "Christopher B. Stoltz, U.S. Navy", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "Aerial view of the piers and ships of Naval Station Norfolk, 2011", "2011 年航拍的诺福克海军基地码头和舰船"],
    ["us-mit", "https://commons.wikimedia.org/wiki/File:MIT_Killian_Court.jpg", "https://upload.wikimedia.org/wikipedia/commons/9/94/MIT_Killian_Court.jpg", "Madcoverboy", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "The lawn of Killian Court leading to the Great Dome of MIT", "基利安广场的草坪一直通向麻省理工的大穹顶"],
    ["us-ocean-beach-sf", "https://commons.wikimedia.org/wiki/File:2015-19_views_of_San_Francisco.jpg", "https://upload.wikimedia.org/wikipedia/commons/b/ba/2015-19_views_of_San_Francisco.jpg", "Nemo bis", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Surfers paddling out through the breaking waves at Ocean Beach", "海洋海滩上，冲浪者划水穿过翻卷的浪头"],
    ["us-casa-marina-key-west", "https://commons.wikimedia.org/wiki/File:Casa_Marina_Hotel,_Key_West_Florida,_1936_-_From_the_Sea.jpg", "https://upload.wikimedia.org/wikipedia/commons/a/a3/Casa_Marina_Hotel%2C_Key_West_Florida%2C_1936_-_From_the_Sea.jpg", "Florida Keys Public Libraries", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "The Casa Marina hotel behind a row of palms, seen from the sea in 1936", "1936 年从海上望去，一排棕榈树后的卡萨玛丽娜酒店"],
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
