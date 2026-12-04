"""12-04: Côte d'Ivoire, second pack. The first pack left out Marguerite Abouet and Clément Oubrerie's Aya of Yop City
(Aya de Yopougon, 2005-2023) as a graphic novel; the reader pointed out that the atlas already has comics (Black
Butler, The Eternaut, Daytripper), so it comes in. Côte d'Ivoire has no national list, so like the first pack it is
taken as a recognised classic (the 12-02 rule): first-album prize at Angoulême 2006, about 7,400 Goodreads ratings for
the first volume, the most of any book set in the country. It is set in Yopougon, a district of Abidjan.
Usage: python3 -I tools/content/batches/add_ci2.py <app_dir> tools/content/batches/coords/add_ci2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
EXT = set()
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
b.init(APP, "", "ci", DATE)
W = "https://en.wikipedia.org/wiki/"

books = [
    dict(id="aya-of-yop-city", title="Aya of Yop City", title_zh="约普贡的阿娅", title_orig="Aya de Yopougon",
         author="Marguerite Abouet and Clément Oubrerie", author_zh="玛格丽特·阿布埃、克莱芒·乌布勒里",
         year="2005–2023", orig_lang="fr", public_domain=False, source_url=None,
         aliases=["Aya de Yopougon", "Aya", "Aya: Life in Yop City", "Yop City"], orig_note="漫画，阿布埃编剧，乌布勒里绘"),
]

places = [
    b.ORIG("ci-yopougon", "Yopougon (Yop City)", "约普贡", *C("ci-yopougon"),
        "Large working-class district on the western side of Abidjan, nicknamed Yop City. Marguerite Abouet set her comic series Aya of Yop City here, loosely drawing on her own youth in Yop City; drawn by Clément Oubrerie, it ran to eight albums from 2005 to 2023 and was made into an animated film by its two authors in 2013. The first album won the prize for a first album at the Angoulême International Comics Festival in 2006, and with about 7,400 Goodreads ratings it is the most read of the books set in Côte d'Ivoire. Côte d'Ivoire has no national list, so it is taken as a recognised modern classic. The photo shows a street in Yopougon. The pin is the district",
        "阿比让西部一个很大的平民城区，人称“约普城”。玛格丽特·阿布埃把她的漫画系列《约普贡的阿娅》放在这里，故事有几分取材于她自己在约普城的青春；画家是克莱芒·乌布勒里，从 2005 到 2023 年共出了八册，2013 年两位作者又把它拍成了动画电影。第一册获得 2006 年昂古莱姆国际漫画节最佳处女作奖；第一册在 Goodreads 上约有 7400 人评分，是以科特迪瓦为背景的书里读者最多的。科特迪瓦没有本国名单，所以作为公认的现代经典破例收入。照片是约普贡的一条街。图钉标在城区"),
]

lines = [
    b.S("ci-aya-1", "aya-of-yop-city", "ci-yopougon", "The first album", "第一册",
        "Côte d'Ivoire, 1978: a golden time of prosperity, when every evening family and friends gather at Aya's house in Yopougon to watch the country's first television advertisements, for Solibra, the strong man's beer. Aya is nineteen, studious and clear-sighted, and wants to become a doctor, while her father, a manager at the brewery, would rather see her marry well. Her easygoing friends Adjoua and Bintou want to dance, flirt and have a good time in the open-air bars of Yop City, and party with Moussa, the hapless son of a wealthy merchant. When Adjoua gets pregnant, she names Moussa as the father, and a hasty wedding follows, while Aya, more and more an observer, watches money reshape her family and friendships.",
        "1978 年的科特迪瓦，一段繁荣的黄金时光。每天晚上，亲友们聚在阿娅位于约普贡的家里，看这个国家的第一支电视广告——“壮汉啤酒”索利布拉。十九岁的阿娅勤奋好学、头脑清醒，想当医生，而她在啤酒厂当经理的父亲宁愿她嫁个好人家。她那两个无忧无虑的朋友阿朱瓦和宾图只想在约普城的露天酒吧里跳舞、调情、玩个痛快，还跟富商那个不成器的儿子穆萨一起厮混。阿朱瓦怀孕后，说穆萨是孩子的父亲，随后是一场仓促的婚礼；阿娅则越来越像个旁观者，看着金钱改变她的家人和友谊。",
        ["Yopougon"], ["约普贡"], W + "Aya_of_Yop_City ; https://www.goodreads.com/book/show/308424 ; https://academic.macmillan.com/academictrade/9781770460829/ayalifeinyopcity ; https://academic.macmillan.com/academictrade/9781770460928/ayaloveinyopcity ; https://muse.jhu.edu/article/254127/pdf"),
]

allb = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): allb |= ids_in(f)
assert EXT <= allb, EXT - allb
assert not {x["id"] for x in books} & allb
assert not {p["id"] for p in places} & ids_in(b.data("places.js")) and {p["id"] for p in places} == set(CO)
assert not {l["id"] for l in lines} & ids_in(b.data("lines.js"))
for l in lines: assert l["book_id"] in {x["id"] for x in books} | EXT and l["place_ids"][0] in set(CO), l["id"]
assert {l["book_id"] for l in lines} == {x["id"] for x in books} | EXT

if __name__ == "__main__":
    M = "12-04: second pack, Abouet and Oubrerie's Aya of Yop City at Yopougon, added at the reader's suggestion (tools/content/batches/add_ci2.py)"
    b.append(b.data("books.js"), books, M); b.append(b.data("places.js"), places, M); b.append(b.data("lines.js"), lines, M)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
