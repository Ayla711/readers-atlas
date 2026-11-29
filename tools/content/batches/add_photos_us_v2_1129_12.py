"""11-29: photos for the new places of add_us_v2_1129_12.py (United States, batch 12: books with no place given a real one):
freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by
eye from candidates found with the Commons geosearch. Commons has no photo of Caddie Woodlawn Park itself, so its place shows the
Dunnville Barrens a few miles east, and the alt text says so. For Clifton, Idaho, no private home is shown: the photo is a lake
below the hills, geotagged about 2 km from the town. For Wellpinit, the photo shows hills on the Spokane Indian Reservation.

Usage: python3 -I tools/content/batches/add_photos_us_v2_1129_12.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-caddie-woodlawn-park", "https://commons.wikimedia.org/wiki/File:Dunnvillebarrens3.jpg", "https://upload.wikimedia.org/wikipedia/commons/8/8a/Dunnvillebarrens3.jpg", "Aarongunnar", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Grass and woods of the Dunnville Barrens State Natural Area, a few miles east of Caddie Woodlawn Park (the park itself is not shown)", "丹维尔荒原州立自然保护区的草地和树林，在凯蒂·伍德朗公园以东几英里（照片里没有拍到公园本身）"],
    ["us-clifton-idaho", "https://commons.wikimedia.org/wiki/File:Weekday_on_the_Lake_-_panoramio.jpg", "https://upload.wikimedia.org/wikipedia/commons/f/f9/Weekday_on_the_Lake_-_panoramio.jpg", "JF Hobbs", "CC BY 3.0", "https://creativecommons.org/licenses/by/3.0", "A lake below a dry, sage-covered hill near Clifton, Idaho", "爱达荷州克利夫顿附近，一座长着鼠尾草的干燥山丘下的湖"],
    ["us-wellpinit", "https://commons.wikimedia.org/wiki/File:Ylhki_1b_(16617372327).jpg", "https://upload.wikimedia.org/wikipedia/commons/f/fc/Ylhki_1b_%2816617372327%29.jpg", "Greg Goebel", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "Wooded hills and meadows of the Spokane Indian Reservation under a cloudy sky", "阴云下斯波坎印第安保留地上的林木山丘和草地"],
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
