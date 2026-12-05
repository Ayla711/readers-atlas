"""12-05: Mauritius (tools/selection/mu.md; on 12-04 the reader asked to cover the rest of the world, two or three books a
country where few qualify). No usable Mauritian national list was found, so all three books are taken as recognised
classics (the 12-02 rule): Bernardin de Saint-Pierre's Paul et Virginie (1788), Nathacha Appanah's The Last Brother
(2007; Prix du roman Fnac) and J. M. G. Le Clézio's The Prospector (1985). Places, with the reason for each:
- Port Louis: the novel opens in the hills behind the town (in the book).
- Beau-Bassin: the prison where Jewish refugees were held in 1940-45 and where Raj meets David (in the book).
- Anse aux Anglais, Rodrigues: where Alexis digs for the corsair's treasure (in the book).
The map (data/mu/geo.js) is Natural Earth admin-1: nine districts with the towns of Plaines Wilhems folded into their
district, plus Rodrigues and Agaléga.
Usage: python3 -I tools/content/batches/add_mu1.py <app_dir> tools/content/batches/coords/add_mu1.json
"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-05"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mu", DATE)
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
    BK("paul-et-virginie", "Paul and Virginia", "保尔和薇吉妮", "Paul et Virginie", "Jacques-Henri Bernardin de Saint-Pierre", "贝尔纳丹·德·圣皮埃尔", "1788", "fr", True, ["Paul et Virginie"]),
    BK("the-last-brother", "The Last Brother", "最后的兄弟", "Le Dernier Frère", "Nathacha Appanah", "纳塔莎·阿帕纳", "2007", "fr", False),
    BK("the-prospector", "The Prospector", "寻金者", "Le Chercheur d'or", "J. M. G. Le Clézio", "勒克莱齐奥", "1985", "fr", False),
]
OLD = []

places = [
    b.ORIG("mu-port-louis", "Port Louis", "路易港", *C("mu-port-louis"),
        "Capital and chief port of Mauritius, the French Île de France of the eighteenth century, at the foot of a ring of mountains. Bernardin de Saint-Pierre, who had lived on the island, set Paul et Virginie (1788) in the hills behind Port Louis: the novel's narrator, out walking from the town, comes upon the remains of two small huts and hears the story of the children who grew up there. One of the most widely read French novels of its time, it inspired operas and was later echoed by Balzac, Flaubert, Dickens and Borges. Mauritius has no national list that can be used, so it is taken as a recognised classic. The photo shows Port Louis and its harbour, with the mountains behind. The pin is the town",
        "毛里求斯的首都和主要港口，18 世纪时是法国的“法兰西岛”，背靠一圈群山。曾在岛上住过的贝尔纳丹·德·圣皮埃尔把《保尔和薇吉妮》（1788）放在路易港背后的山里：小说的叙述者从城里出来散步，看到两间小茅屋的遗迹，听人讲起在那里长大的两个孩子的故事。这是那个时代读者最多的法国小说之一，被改编成好几部歌剧，后来巴尔扎克、福楼拜、狄更斯和博尔赫斯都在作品里提到过它。毛里求斯没有可用的本国名单，所以作为公认的经典破例收入。照片是路易港和港湾，城后是群山。图钉标在城里", region="MU-PL"),
    b.ORIG("mu-beau-bassin", "Beau-Bassin", "博巴森", *C("mu-beau-bassin"),
        "Town in the uplands of Mauritius, now joined to Rose Hill. From December 1940 to 1945 about 1,500 Jewish refugees from Austria, Czechoslovakia and Poland, turned away from Palestine by the British, were held in the old colonial prison here; a memorial and information centre now tells their story. Nathacha Appanah, born in Mahébourg in 1973, built her novel The Last Brother (Le Dernier Frère, 2007) around them; it won the Prix du roman Fnac. Mauritius has no national list that can be used, so it is taken as a recognised classic. The photo shows the entrance to the memorial. The pin is the town",
        "毛里求斯高地上的一座小城，如今和罗斯希尔合为一市。1940 年 12 月到 1945 年，约 1500 名来自奥地利、捷克斯洛伐克和波兰的犹太难民被英国人拒于巴勒斯坦之外，关押在这里一座旧殖民监狱里；如今这里有一座纪念馆讲述他们的经历。1973 年生于马埃堡的纳塔莎·阿帕纳以这段历史写成小说《最后的兄弟》（2007），获法国 Fnac 小说奖。毛里求斯没有可用的本国名单，所以作为公认的经典破例收入。照片是纪念馆的入口。图钉标在城里"),
    b.ORIG("mu-anse-aux-anglais", "Anse aux Anglais, Rodrigues", "罗德里格斯岛英国人湾", *C("mu-anse-aux-anglais"),
        "Bay on the north coast of Rodrigues, the small island about 560 km east of Mauritius that belongs to it. J. M. G. Le Clézio, winner of the Nobel Prize in 2008, whose family has deep roots in Mauritius and counted a French corsair among its ancestors, sent the hero of The Prospector (Le Chercheur d'or, 1985) here to dig for a corsair's treasure. Mauritius has no national list that can be used, so the novel is taken as a recognised classic. The photo shows dusk over the bay. The pin uses Wikipedia's coordinates for Anse aux Anglais",
        "罗德里格斯岛北岸的一处海湾。罗德里格斯是毛里求斯以东约 560 公里的一座小岛，属毛里求斯管辖。2008 年诺贝尔文学奖得主勒克莱齐奥的家族在毛里求斯根基很深，祖上还出过一位法国私掠船长；他让《寻金者》（1985）的主人公来到这里挖掘一位私掠船长的宝藏。毛里求斯没有可用的本国名单，所以这部小说作为公认的经典破例收入。照片是海湾的黄昏。图钉用的是维基百科给英国人湾的坐标", region="MU-RO"),
]

lines = [
    b.S("mu-paul-virginie-1", "paul-et-virginie", "mu-port-louis", "The novel as a whole", "全书",
        "Two Frenchwomen, each left alone, the widowed Madame de la Tour and the abandoned Marguerite, make a home together with their two slaves in a remote valley of the Île de France, and bring up their children, Virginie and Paul, like brother and sister in a life of simple virtue close to nature. As they grow up, their childhood affection turns to love. Her mother's rich aunt in France calls Virginie over to inherit a fortune, and she leaves unwillingly; while she is away Paul learns to read and write so that he can write to her. After two years she sails home, but her ship is wrecked in a storm in sight of the shore, and Paul, struggling in the surf to reach her, watches her drown, refusing out of modesty to take off her clothes and swim. Paul soon dies of grief, and the two mothers follow.",
        "两个各自孤身一人的法国女人——守寡的德拉图尔夫人和被人抛弃的玛格丽特——带着两个奴隶，在法兰西岛一处偏僻的山谷里安了家，把孩子薇吉妮和保尔当兄妹一样养大，过着亲近自然、朴素善良的日子。长大后，两人的童年情谊变成了爱情。母亲在法国的有钱姑妈叫薇吉妮过去继承一笔遗产，她不情愿地走了；她不在的时候，保尔学会了读书写字，好给她写信。两年后她坐船回来，船却在暴风雨里、在看得见岸的地方触礁沉没；保尔在浪里拼命想救她，眼看着她因为羞怯不肯脱掉衣服游水，被海浪吞没。保尔不久就伤心而死，两位母亲也相继离世。",
        ["Île de France"], ["法兰西岛"], W + "Paul_et_Virginie"),
    b.S("mu-last-brother-1", "the-last-brother", "mu-beau-bassin", "The novel as a whole", "全书",
        "Raj, an old man, remembers the end of 1944, when he was nine. A mudslide in the cane fields of Mapou had killed both his brothers on the same day, and the family moved to a house in the forest near Beau-Bassin, where his violent father became a guard at the prison. Raj does not know that the prisoners are Jewish refugees turned away from Palestine. When his father beats him so badly that he is taken to the prison infirmary, he makes friends with David, a blond orphan from Czechoslovakia his own age, in the only language they share, broken French. After a storm brings down the prison fence, David escapes and Raj and his mother hide him from the father and from the men searching for him; then the two boys run away together through the forest, heading for Raj's old village.",
        "年迈的拉吉回忆起 1944 年末，那年他九岁。马普甘蔗地里的一场泥石流在同一天夺走了他两个哥哥，一家人搬到博巴森附近森林里的一座房子，脾气暴烈的父亲当上了监狱看守。拉吉并不知道，牢里关的是被拒于巴勒斯坦之外的犹太难民。父亲把他打得太狠，他被送进监狱的医务室，在那里和一个与他同岁、来自捷克斯洛伐克的金发孤儿大卫交上了朋友，两人用唯一的共同语言——蹩脚的法语——交谈。一场风暴吹倒了监狱的围栏，大卫逃了出来，拉吉和母亲把他藏起来，躲开父亲和搜捕的人；后来两个男孩一起穿过森林逃走，想回到拉吉从前的村子。",
        ["Beau-Bassin"], ["博巴森"], "https://www.pbs.org/newshour/arts/conversation-nathacha-appanah-author-of-the-last-brother ; https://historicalnovelsociety.org/?p=14874 ; https://www.librarycat.org/lib/FolioSeattle/item/131727398 ; https://libraryjournal.com/review/the-last-brother ; https://muse.jhu.edu/article/733417"),
    b.S("mu-prospector-1", "the-prospector", "mu-anse-aux-anglais", "The novel as a whole", "全书",
        "Alexis L'Étang grows up in Mauritius, close to his sister Laure, until his father's ventures fail and the family loses everything; his father dies soon after. Alexis becomes obsessed with the treasure of the \"Unknown Corsair\", said to be buried on Rodrigues, and in 1910 he goes there to look for it, camping at Anse aux Anglais and digging for years. There he falls in love with Ouma, a young local woman. The First World War cuts his search short and takes him to the battlefields of Europe.",
        "阿列克西·莱唐 在毛里求斯长大，和姐姐洛尔感情很深；后来父亲的生意破产，一家人倾家荡产，父亲不久也去世了。阿列克西迷上了传说埋在罗德里格斯岛上的“无名私掠船长”的宝藏，1910 年来到岛上寻宝，在英国人湾扎营，一挖就是好几年。在那里，他爱上了当地的年轻姑娘乌玛。第一次世界大战打断了他的寻宝，把他带上了欧洲的战场。",
        ["Rodrigues"], ["罗德里格斯"], W + "The_Prospector_(novel)"),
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

HEAD = "// Mauritius, hand-written content (tools/content/batches/add_mu1.py, 2026-12-05).\n"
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
