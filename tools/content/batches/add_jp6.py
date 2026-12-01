"""11-30: Japan, sixth pack: two books the reader found missing when the country portraits were checked against
thegreatestbooks.org (docs/selection-rubric.md section 13): Kawabata's Thousand Cranes (3rd on that site's list of
Japanese books) and Mishima's Confessions of a Mask (5th). Three places.

Both books are in copyright: scene notes in our own words, no quotation. The facts in them are from the Wikipedia
articles named in each `fact_source`. Karuizawa is a prototype place: the Japanese Wikipedia synopsis of Confessions
of a Mask gives it as the place where Sonoko's family has been evacuated.

Coordinates are those of the place's Japanese Wikipedia article (coords/add_jp6.json).

Usage: python3 -I add_jp6.py <app_dir> <coords.json>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-11-30"
b.init(APP, "", "jp", DATE)
W = b.W
JAW = "https://ja.wikipedia.org/wiki/"

def BK(id, title, title_zh, title_orig, author, author_zh, author_orig, year, **kw):
    d = dict(id=id, title=title, title_zh=title_zh, title_orig=title_orig, author=author, author_zh=author_zh, year=year,
             orig_lang="ja", public_domain=False, source_url=None, author_orig=author_orig)
    d.update(kw)
    return d

def C(pid):
    c = CO[pid]
    return c["lat"], c["lon"], c["st"], c["su"]

def ORIG(pid, name, zh, en_note, zh_note, **kw): return b.ORIG(pid, name, zh, *C(pid), en_note, zh_note, **kw)
def PROTO(pid, name, zh, en_note, zh_note, **kw): return b.PROTO(pid, name, zh, *C(pid), en_note, zh_note, **kw)
def PIL(pid, name, zh, en_note, zh_note, ids, **kw): return b.PIL(pid, name, zh, *C(pid), en_note, zh_note, ids, **kw)
S = b.S

books = [
    BK("thousand-cranes", "Thousand Cranes", "千只鹤", "千羽鶴", "Yasunari Kawabata", "川端康成", "川端康成", "1949–1951",
       aliases=["Senbazuru", "Kikuji", "Mrs Ota", "Fumiko", "菊治", "太田夫人", "文子", "千羽鹤"]),
    BK("confessions-of-a-mask", "Confessions of a Mask", "假面的告白", "仮面の告白", "Yukio Mishima", "三岛由纪夫", "三島由紀夫", "1949",
       aliases=["Kamen no Kokuhaku", "Sonoko", "Omi", "园子", "近江", "假面自白"]),
]

places = [
    ORIG("jp-engakuji", "Engaku-ji, Kamakura", "镰仓 · 圆觉寺",
         "One of the great Zen temples of Kamakura, opened in 1282, beside Kita-Kamakura station. Thousand Cranes begins in its grounds, at a tea ceremony given by Chikako, a tea teacher who was once the mistress of Kikuji's father; among the guests is a girl carrying a kerchief with the pattern of a thousand cranes that gives the novel its name. The tea room Ensokuken at Butsunichi-an, one of the temple's sub-temples, is given as the model for the tea room in the novel",
         "镰仓的禅宗大寺，1282 年开堂，就在北镰仓站旁边。《千只鹤》从这里的一场茶会写起：办茶会的茶道师匠近子，从前是菊治父亲的情人；客人里有一位姑娘，手里拿着一方千羽鹤图案的包袱皮，小说由此得名。寺内塔头佛日庵的茶室烟足轩，据说就是小说里那间茶室的原型",
         book_ids=["thousand-cranes"], fact_source=JAW + "円覚寺 ; " + W + "Thousand_Cranes"),
    PROTO("jp-karuizawa", "Karuizawa", "轻井泽",
          "The highland resort under Mount Asama. In Confessions of a Mask the narrator is invited to the place in the highlands where Sonoko's family has taken refuge from the air raids, identified as Karuizawa; walking there with her, he tries the kiss he has long had in mind, feels nothing, and knows what that means",
          "浅间山下的高原避暑地。《假面的告白》里，“我”应邀去园子一家躲避空袭的高原疏散地，一般认为就是轻井泽；他和园子在那里散步，试了那个惦记已久的吻，却毫无感觉，由此明白了自己",
          book_ids=["confessions-of-a-mask"], fact_source=JAW + "仮面の告白"),
    PIL("jp-mishima-museum", "Mishima Yukio Literary Museum, Lake Yamanaka", "山中湖 · 三岛由纪夫文学馆",
        "The only museum devoted to Mishima, opened in 1999 in a wooded park near Lake Yamanaka, at the foot of Mount Fuji, and run by the village. It keeps the first editions of all his books, with manuscripts, notebooks and letters, and shows a part of them. In the courtyard stands a statue of Apollo that recalls the garden of his house in Tokyo. Confessions of a Mask (1949) was the novel that made his name",
        "唯一一座三岛由纪夫的文学馆，1999 年开馆，在富士山脚下山中湖附近的一片林间公园里，由山中湖村管理。馆内收藏他全部著作的初版本，以及手稿、创作笔记和书信，展出其中一部分。中庭里立着一尊阿波罗像，仿的是他东京家中的庭院。《假面的告白》（1949）是他的成名作",
        ["confessions-of-a-mask", "golden-pavilion", "spring-snow", "sound-of-waves"], fact_source=JAW + "三島由紀夫文学館 ; " + JAW + "仮面の告白"),
]

lines = [
    S("senbazuru-s1", "thousand-cranes", "jp-engakuji", "Chapter 1, 'Thousand Cranes'", "第一章《千只鹤》",
      "Kikuji, whose parents are both dead, comes to Engaku-ji in Kamakura for a tea ceremony given by Chikako, a tea teacher who was briefly his father's mistress; he still remembers the dark birthmark on her breast that he saw as a child. She means him to meet the Inamura girl, who carries a kerchief patterned with a thousand cranes. But Mrs Ota, the woman his father loved for the rest of his life, is there too with her daughter Fumiko, and before the night is over Kikuji and Mrs Ota have become lovers.",
      "父母双亡的菊治来到镰仓的圆觉寺，参加茶道师匠近子办的茶会。近子曾短暂做过他父亲的情人，他至今记得小时候看见的她胸前那块黑痣。近子是想让他见见稻村家的小姐，那位姑娘手里拿着一方千羽鹤图案的包袱皮。可是父亲至死爱着的太田夫人也带着女儿文子来了；当天夜里，菊治和太田夫人走到了一起。",
      ["Engaku-ji"], ["圆觉寺"], W + "Thousand_Cranes"),
    S("kamen-s1", "confessions-of-a-mask", "jp-karuizawa", "Chapter 3", "第三章",
      "In the last months of the war the narrator, a student put to work at a naval arsenal, writes letters to Sonoko, his friend's sister, whose family has left Tokyo for the highlands, and finds that distance lets him play the part of an ordinary lover. Invited to visit, he walks with her on the plateau and tries the kiss he has long had in mind. He feels nothing at all, and understands what he has been hiding from himself.",
      "战争的最后几个月，被动员到海军工厂做工的“我”同朋友的妹妹园子通着信，她一家已经离开东京，疏散到了高原上。隔着距离，他发现自己很容易扮演一个寻常的恋人。应邀去探望时，他和园子在高原上散步，试了那个惦记已久的吻。他什么感觉也没有，终于明白了自己一直在回避的事。",
      ["the plateau"], ["高原"], JAW + "仮面の告白"),
]

ids = lambda name: set(re.findall(r'\{ id: "([^"]+)"', open(b.data(name), encoding="utf-8").read()))
old_books, old_places, old_lines = ids("books.js"), ids("places.js"), ids("lines.js")
new_b, new_p, new_l = {x["id"] for x in books}, {x["id"] for x in places}, {x["id"] for x in lines}
assert len(new_b) == len(books) and len(new_p) == len(places) and len(new_l) == len(lines)
assert not new_b & old_books and not new_p & old_places and not new_l & old_lines, (new_b & old_books, new_p & old_places, new_l & old_lines)
assert new_p == set(CO), new_p ^ set(CO)
bids, pids = new_b | old_books, new_p | old_places
for l in lines:
    assert l["book_id"] in bids and all(p in pids for p in l["place_ids"]), l["id"]
for p in places:
    assert all(i in bids for i in p.get("book_ids", [])), p["id"]
covered = {l["book_id"] for l in lines} | {i for p in places for i in p.get("book_ids", [])}
assert not new_b - covered, new_b - covered

if __name__ == "__main__":
    M = "11-30: sixth pack (tools/content/batches/add_jp6.py)"
    b.append(b.data("books.js"), books, M)
    b.append(b.data("places.js"), places, M)
    b.append(b.data("lines.js"), lines, M)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
