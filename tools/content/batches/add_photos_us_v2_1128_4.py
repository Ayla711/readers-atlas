"""11-28: photos for the new places of add_us_v2_1128_4.py (United States, batch 4: Pennsylvania, Maryland and Washington,
D.C.): freely licensed Wikimedia Commons photos (CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences),
chosen by eye from a contact sheet of candidates (tools/content/photos/find_photos.py). The Reading photo was taken from the
Pagoda on Mount Penn; the Franklin Court photo is a National Park Service photo (public domain).

Usage: python3 -I tools/content/batches/add_photos_us_v2_1128_4.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["us-franklin-court", "https://commons.wikimedia.org/wiki/File:The_large_white_steel_frame_in_the_foreground_marks_the_location_and_size_of_Benjamin_Franklin%27s_home_in_Franklin_Court_(3d00c6b9-155d-451f-67cb-cdfa110dc69e).jpg", "https://upload.wikimedia.org/wikipedia/commons/7/73/The_large_white_steel_frame_in_the_foreground_marks_the_location_and_size_of_Benjamin_Franklin%27s_home_in_Franklin_Court_%283d00c6b9-155d-451f-67cb-cdfa110dc69e%29.jpg", "National Park Service", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "The white steel ghost frame tracing Benjamin Franklin's house in Franklin Court", "富兰克林庭院里勾出富兰克林住宅轮廓的白色钢架"],
    ["us-reading-pa", "https://commons.wikimedia.org/wiki/File:ReadingPennsylvaniaSkyline.jpg", "https://upload.wikimedia.org/wikipedia/commons/a/ab/ReadingPennsylvaniaSkyline.jpg", "BigCheddah", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Downtown Reading and its surrounding hills seen from the Pagoda on Mount Penn", "从佩恩山宝塔上望见的雷丁市中心和周围的山丘"],
    ["us-norristown", "https://commons.wikimedia.org/wiki/File:Train_at_Norristown_Main_Street_next_to_Route_202,_October_2014.jpg", "https://upload.wikimedia.org/wikipedia/commons/6/6c/Train_at_Norristown_Main_Street_next_to_Route_202%2C_October_2014.jpg", "Montgomery County Planning Commission", "CC BY-SA 2.0", "https://creativecommons.org/licenses/by-sa/2.0", "A commuter train at Norristown's Main Street station beside a busy road", "诺里斯敦主街车站，一列通勤火车停在繁忙的马路边"],
    ["us-little-round-top", "https://commons.wikimedia.org/wiki/File:View_from_Little_Round_Top,_looking_West.jpg", "https://upload.wikimedia.org/wikipedia/commons/c/c4/View_from_Little_Round_Top%2C_looking_West.jpg", "Northern-Virginia-Photographer", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "The fields and woods of the Gettysburg battlefield seen westward from Little Round Top", "从小圆顶向西望去的葛底斯堡战场田野和树林"],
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
