"""12-04: Mongolia (tools/selection/mn.md; on 12-04 the reader asked to cover the rest of the world, two or three books
a country where few qualify). No Mongolian national list was found and no book set here has two lines of evidence, so
the two new books are taken as recognised classics (the 12-02 rule): The Secret History of the Mongols, the oldest work
of Mongolian literature, and Ferdynand Ossendowski's Beasts, Men and Gods (thegreatestbooks.org 15,658). Murakami's The
Wind-Up Bird Chronicle (data/jp) gets a place at the Khalkha River.
Places, with the reason for each:
- Burkhan Khaldun: the sacred mountain of the Secret History, where Temujin hides from the Merkit.
- Ulaanbaatar (Urga): where Ossendowski meets Baron Ungern-Sternberg.
- Khalkhin Gol: Lieutenant Mamiya's mission across the Khalkha River in 1938.
The map (data/mn/geo.js) is Natural Earth admin-1 (21 provinces and Ulaanbaatar), which matches Mongolia's outline in
the China view.
Usage: python3 -I tools/content/batches/add_mn1.py <app_dir> tools/content/batches/coords/add_mn1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mn", DATE)
ALL = {}
for f in glob.glob(f"{APP}/data/*/books.js"):
    for m in re.finditer(r'\{ id: "([^"]+)".*?author: "([^"]*)", author_zh: "([^"]*)"(?:.*?author_orig: "([^"]*)")?', open(f, encoding="utf-8").read()):
        ALL.setdefault(m.group(2), (m.group(2), m.group(3), m.group(4)))
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def BK(id, title, zh, orig, author, author_zh, year, lang, pd, aliases=()):
    a = ALL.get(author) or (author, author_zh, None)
    d = dict(id=id, title=title, title_zh=zh)
    if orig: d["title_orig"] = orig
    d.update(author=a[0], author_zh=a[1])
    if a[2]: d["author_orig"] = a[2]
    d.update(year=year, orig_lang=lang, public_domain=pd, source_url=None)
    if aliases: d["aliases"] = list(aliases)
    return d


books = [
    BK("secret-history-of-the-mongols", "The Secret History of the Mongols", "蒙古秘史", "Монголын нууц товчоо", "Anonymous", "佚名", "13th century", "mn", True, ["Mongqol-un niuča tobča'an", "Temüjin", "Chinggis Khan", "Genghis Khan", "Burkhan Khaldun", "Börte"]),
    BK("beasts-men-and-gods", "Beasts, Men and Gods", "兽、人与神", "Przez kraj ludzi, zwierząt i bogów", "Ferdynand Ossendowski", "费迪南·奥森多夫斯基", "1922", "pl", True, ["Ossendowski", "Urga", "Ungern-Sternberg", "Bogd Khan"]),
]
OLD = ["wind-up-bird"]

places = [
    b.ORIG("mn-burkhan-khaldun", "Burkhan Khaldun", "不儿罕山", *C("mn-burkhan-khaldun"),
        "Sacred mountain in the Khentii range of north-eastern Mongolia, at the head of the Onon and Kherlen rivers; with the landscape around it, it is a UNESCO World Heritage Site. The Secret History of the Mongols, the oldest surviving work of Mongolian literature, was finished in a Year of the Rat, at the earliest 1228, on the Kherlen River; it is the most important Mongolian account of Genghis Khan. Burkhan Khaldun runs through it, from the legend of the Mongols' first ancestors to the young Temüjin hiding on the mountain from his enemies. Mongolia has no national list, so it is taken as a recognised classic. The photo shows Burkhan Khaldun in winter. The pin is the mountain",
        "蒙古国东北部肯特山脉里的神山，在鄂嫩河和克鲁伦河的源头；它和周围的圣地景观一起是联合国教科文组织世界遗产。《蒙古秘史》是现存最古老的蒙古文学作品，在一个鼠年——最早是 1228 年——写成于克鲁伦河畔，是关于成吉思汗最重要的蒙古人自己的记述。不儿罕山贯穿全书，从蒙古人始祖的传说，一直到少年铁木真躲进山里逃避仇敌。蒙古国没有本国名单，所以作为公认的经典破例收入。照片是冬天的不儿罕山。图钉标在山上"),
    b.ORIG("mn-ulaanbaatar", "Ulaanbaatar (Urga)", "乌兰巴托（库伦）", *C("mn-ulaanbaatar"),
        "Capital of Mongolia, on the Tuul River, known until 1924 as Urga, the seat of the Bogd Khan, the 'living Buddha' who was also the country's ruler. In 1920 Ferdynand Ossendowski, a Polish scientist working in Siberia, fled the Bolsheviks south through the forests and into Mongolia, and in 1921 reached Urga, then held by the White Russian general Baron Ungern-Sternberg. His account, Beasts, Men and Gods (1922), went through more than twenty printings in its first year, though historians have questioned parts of it. It is 15,658th on thegreatestbooks.org's list; Mongolia has no national list, so it is taken as a recognised classic. The photo shows Gandan Monastery. The pin is the city",
        "蒙古国首都，在土拉河畔，1924 年以前叫库伦，是既为“活佛”又是国家君主的博格达汗的驻地。1920 年，在西伯利亚工作的波兰科学家费迪南·奥森多夫斯基为躲避布尔什维克，穿过森林一路向南逃进蒙古，1921 年到了当时被白俄将军温琴-施滕伯格男爵占据的库伦。他的记述《兽、人与神》（1922）出版第一年就印了二十多次，不过其中一些内容受到历史学家质疑。这本书在 thegreatestbooks.org 排第 15658；蒙古国没有本国名单，所以作为公认的经典破例收入。照片是甘丹寺。图钉标在城里"),
    b.ORIG("mn-khalkhin-gol", "Khalkhin Gol (the Khalkha River)", "哈拉哈河", *C("mn-khalkhin-gol"),
        "River on Mongolia's eastern border with China, where in 1939 Soviet and Mongolian forces defeated the Japanese Kwantung Army in the battles the Japanese call the Nomonhan Incident. In Haruki Murakami's The Wind-Up Bird Chronicle (1994-1995), Lieutenant Mamiya tells of a secret mission across the Khalkha River into Mongolia in 1938 and the dry well in the steppe into which he was thrown. The photo shows Soviet tanks at Khalkhin Gol in 1939. The pin is the river",
        "蒙古国东部与中国交界处的河流；1939 年苏联和蒙古军队在这里打败了日本关东军，日本称这场战役为“诺门罕事件”。在村上春树的《奇鸟行状录》（1994—1995）里，间宫中尉讲述了 1938 年渡过哈拉哈河潜入蒙古的秘密任务，以及他被扔进草原上那口枯井的经历。照片是 1939 年哈拉哈河畔的苏联坦克。图钉标在河上"),
]

lines = [
    b.S("mn-sh-1", "secret-history-of-the-mongols", "mn-burkhan-khaldun", "The chronicle as a whole", "全书",
        "The chronicle opens with the Mongols' legendary ancestors, a blue-grey wolf and a fallow doe, who come to Burkhan Khaldun. It follows Temüjin from his birth: his father Yesügei poisoned by the Tatars, the family abandoned by its clan and living on roots and fish, Temüjin killing his half-brother over a fish, his capture by the Taichiud and his escape. When the Merkit raid his camp and carry off his young wife Börte, he hides on Burkhan Khaldun, and afterwards vows that he and his descendants will honour the mountain every morning. With his blood brother Jamukha and the Kereit khan he wins Börte back; in time he unites the steppe tribes and in 1206 is proclaimed Chinggis Khan. The last part tells of his campaigns, his death, and the reign of his son Ögedei.",
        "这部编年史从蒙古人传说中的祖先——一只苍色的狼和一只惨白色的鹿——来到不儿罕山写起。它跟着铁木真从出生写下去：父亲也速该被塔塔儿人毒死，一家被族人抛弃，靠挖草根、捕鱼过活，铁木真为一条鱼杀了同父异母的兄弟，又被泰赤乌人俘虏后逃脱。蔑儿乞人袭击营地、抢走他的新婚妻子孛儿帖时，他躲进不儿罕山，事后发誓他和子孙每天早晨都要敬拜这座山。他和安答札木合、克烈部的汗一起夺回了孛儿帖；后来他统一草原诸部，1206 年被拥立为成吉思汗。最后一部分写他的征战、他的死，以及他的儿子窝阔台的统治。",
        ["Burkhan Khaldun"], ["不儿罕山"], "https://en.wikipedia.org/wiki/Secret_History_of_the_Mongols ; https://www.worldhistory.org/The_Secret_History_of_the_Mongols/ ; https://en.wikipedia.org/wiki/Rise_of_Genghis_Khan ; https://en.wikipedia.org/wiki/Burkhan_Khaldun"),
    b.S("mn-bmg-1", "beasts-men-and-gods", "mn-ulaanbaatar", "Parts II-V", "第二至第五部",
        "Hunted by the Bolsheviks as a counter-revolutionary, Ossendowski escapes from Krasnoyarsk into the Siberian forest in the winter of 1920 and makes his way south across Tuva and Mongolia with a band of fugitives, hoping to reach India through Tibet. Turned back, he drifts through a Mongolia at war, among lamas, nomads, Chinese troops and White Russian officers, until he reaches Urga. There he meets Baron Ungern-Sternberg, the 'Bloody Baron' who has driven out the Chinese and restored the Bogd Khan to his throne, records long conversations with him and the oracles of the living Buddha, and leaves the city shortly before Ungern is betrayed and shot by the Reds. The book ends with the legend of Agharti and the King of the World.",
        "被布尔什维克当作反革命分子追捕的奥森多夫斯基，1920 年冬天从克拉斯诺亚尔斯克逃进西伯利亚的森林，随一群逃亡者穿过图瓦和蒙古一路向南，想经西藏到印度去。去路被阻，他在战火中的蒙古辗转，周旋于喇嘛、牧民、中国军队和白俄军官之间，最后到了库伦。在那里，他见到了赶走中国军队、让博格达汗重登宝座的“血腥男爵”温琴-施滕伯格，记下了与男爵的长谈和活佛的神谕；他离开库伦后不久，温琴就被出卖、被红军枪决。全书以阿加尔塔和“世界之王”的传说作结。",
        ["Urga"], ["库伦"], "https://www.gutenberg.org/ebooks/2067 ; https://www.librarything.com/work/732612 ; https://obdg.blogspot.com/2025/10/beasts-men-and-gods-by-ferdynand.html ; https://www.thecrimson.com/article/1923/3/15/the-crimson-bookshelf-reviews-pwhen ; https://en.wikipedia.org/wiki/Ferdynand_Ossendowski"),
    b.S("mn-wub-1", "wind-up-bird", "mn-khalkhin-gol", "Book One, Lieutenant Mamiya's Long Story", "第一部，间宫中尉的长话",
        "In 1938 Lieutenant Mamiya, a young officer in the Kwantung Army, is ordered to accompany a civilian called Yamamoto on a secret mission: to cross the Khalkha River into Outer Mongolia. On the far bank they are caught by Mongolian soldiers led by a Russian officer, who has Yamamoto skinned alive in front of Mamiya. Mamiya himself is thrown into a deep, dry well in the steppe and left to die. For a few seconds each day a shaft of sunlight fills the well, and in that light he feels he is close to some grace he never reaches; days later Corporal Honda pulls him out. The story Mamiya tells Toru decades later sends Toru down a dry well of his own.",
        "1938 年，关东军的年轻军官间宫中尉奉命陪一个叫山本的平民执行秘密任务：渡过哈拉哈河，潜入外蒙古。他们在对岸被一名俄国军官带领的蒙古士兵抓住，俄国军官当着间宫的面叫人把山本活活剥了皮。间宫自己被扔进草原上一口又深又干的井里等死。每天有几秒钟，一束阳光照满井底，在那光里他觉得自己接近了某种永远够不着的恩典；几天后，本田伍长把他拉了上来。几十年后间宫讲给冈田亨听的这个故事，让亨也下到了一口自己的枯井里。",
        ["Khalkha River"], ["哈拉哈河"], "https://en.wikipedia.org/wiki/The_Wind-Up_Bird_Chronicle ; https://www.supersummary.com/the-wind-up-bird-chronicle/book-1-chapters-9-13-summary ; https://www.litcharts.com/lit/the-wind-up-bird-chronicle/characters/tokutaro-mamiya ; https://tvtropes.org/pmwiki/pmwiki.php/Literature/TheWindUpBirdChronicle"),
]

def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
all_books = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): all_books |= ids_in(f)
new_b, new_p = {x["id"] for x in books}, {x["id"] for x in places}
assert not new_b & all_books, new_b & all_books
assert all(o in all_books for o in OLD)
assert new_p == set(CO), new_p ^ set(CO)
for l in lines: assert l["book_id"] in new_b | set(OLD) and l["place_ids"][0] in new_p, l["id"]
assert {l["book_id"] for l in lines} == new_b | set(OLD)

HEAD = "// Mongolia, hand-written content (tools/content/batches/add_mn1.py, 2026-12-04).\n"
def write(name, key, entries, extra=""):
    os.makedirs(os.path.dirname(b.data(name)), exist_ok=True)
    with open(b.data(name) + ".new", "w", encoding="utf-8") as fh:
        fh.write(HEAD + extra + "window.RA_DATA = window.RA_DATA || {};\nwindow.RA_DATA." + key + " = [\n"
                 + ",\n".join("  " + b.obj(e) for e in entries) + "\n];\n")
    os.replace(b.data(name) + ".new", b.data(name))
if __name__ == "__main__":
    for f in ("books.js", "places.js", "lines.js"):
        assert not os.path.exists(b.data(f)), ("already there", f)
    write("books.js", "books", books)
    write("places.js", "places", places, "// Each place's admin-1 region is worked out from its coordinates by app.js.\n")
    write("lines.js", "lines", lines)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
