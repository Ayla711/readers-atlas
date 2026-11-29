"""11-28: photos for the new places of add_ca_v2_1128_5.py (Canada, batch 5: the West): freely licensed Wikimedia Commons photos
(CC0, public domain, CC BY, CC BY-SA; never NC or ND, never ported licences), chosen by eye from contact sheets of candidates
(tools/content/photos/find_photos.py). Whaletown shows a sunrise on Cortes Island; Slocan shows Slocan Lake, at whose south end
the village lies; Neepawa shows Hamilton Street. The Margaret Laurence Home keeps its photo.

Usage: python3 -I tools/content/batches/add_photos_ca_v2_1128_5.py <app_dir> [<cache_dir>]
<cache_dir>/<id>.jpg is used when present (the downloads made while choosing); otherwise the thumbnail is downloaded."""

import json, os, re, sys, time, urllib.parse, urllib.request
from PIL import Image

APP = sys.argv[1]; CACHE = sys.argv[2] if len(sys.argv) > 2 else None
UA = {"User-Agent": "ReadersAtlas/1.0 (https://github.com/Ayla711/readers-atlas; student project)"}
# id, Commons file page, original file URL, author, license, license URL, alt (en), alt (zh)
PHOTOS = [
    ["ca-calgary", "https://commons.wikimedia.org/wiki/File:Calgary_(222078725).jpg", "https://upload.wikimedia.org/wikipedia/commons/2/2f/Calgary_%28222078725%29.jpg", "Tony Hisgett", "CC BY 2.0", "https://creativecommons.org/licenses/by/2.0", "Downtown Calgary above the Bow River", "弓河上方的卡尔加里市中心"],
    ["ca-whaletown", "https://commons.wikimedia.org/wiki/File:Cortes_Island_sunrise.jpg", "https://upload.wikimedia.org/wikipedia/commons/3/3e/Cortes_Island_sunrise.jpg", "Stephen Hui", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Sunrise over the rocky shore of Cortes Island, where Whaletown lies", "鲸镇所在的科尔特斯岛，礁石海岸上的日出"],
    ["ca-kitamaat", "https://commons.wikimedia.org/wiki/File:Kitamaat_Village_-_panoramio.jpg", "https://upload.wikimedia.org/wikipedia/commons/3/35/Kitamaat_Village_-_panoramio.jpg", "Sam Beebe/Ecotrust", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Forested mountains and the Douglas Channel near Kitamaat Village", "基塔马特村附近的林山和道格拉斯水道"],
    ["ca-slocan", "https://commons.wikimedia.org/wiki/File:Slocan_Lake_1996_02.jpg", "https://upload.wikimedia.org/wikipedia/commons/c/ce/Slocan_Lake_1996_02.jpg", "LBM1948", "CC BY-SA 4.0", "https://creativecommons.org/licenses/by-sa/4.0", "Slocan Lake in the Kootenays, at whose south end lies the village of Slocan", "库特尼的斯洛坎湖，斯洛坎村就在湖的南端"],
    ["ca-vancouver-chinatown", "https://commons.wikimedia.org/wiki/File:View_up_West_Pender_Street,_including_the_Entrance_to_Chinatown_and_the_Sun_Tower._-_panoramio.jpg", "https://upload.wikimedia.org/wikipedia/commons/1/15/View_up_West_Pender_Street%2C_including_the_Entrance_to_Chinatown_and_the_Sun_Tower._-_panoramio.jpg", "Shane Smith", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "Pender Street at the gate of Vancouver's Chinatown", "温哥华唐人街牌楼前的片打街"],
    ["ca-frank-slide", "https://commons.wikimedia.org/wiki/File:Frank_Slide,_Canada.jpg", "https://upload.wikimedia.org/wikipedia/commons/5/56/Frank_Slide%2C_Canada.jpg", "Marek Ślusarczyk (Tupungato)", "CC BY 2.5", "https://creativecommons.org/licenses/by/2.5", "Turtle Mountain and the boulder field of the Frank Slide", "海龟山和弗兰克滑坡留下的巨石场"],
    ["ca-neepawa", "https://commons.wikimedia.org/wiki/File:Hamilton_Street_%26_Museum,_Neepawa,_Manitoba.jpg", "https://upload.wikimedia.org/wikipedia/commons/0/0a/Hamilton_Street_%26_Museum%2C_Neepawa%2C_Manitoba.jpg", "JTbuer at English Wikipedia", "Public domain", "https://en.wikipedia.org/wiki/Public_domain", "Autumn trees along Hamilton Street in Neepawa, Manitoba", "马尼托巴尼帕瓦汉密尔顿街两旁的秋树"],
    ["ca-frog-lake", "https://commons.wikimedia.org/wiki/File:Frog_Lake_National_Historic_Site.JPG", "https://upload.wikimedia.org/wikipedia/commons/5/50/Frog_Lake_National_Historic_Site.JPG", "Grapher78", "CC BY-SA 3.0", "https://creativecommons.org/licenses/by-sa/3.0", "The cairn at Frog Lake National Historic Site, in the cemetery with graves of some of those killed", "弗罗格湖国家历史遗址的石冢，旁边的墓地里埋着部分遇难者"],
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
