"""12-02: South Korea, the books that qualify under rule v2 (tools/selection/kr.md; the reader chose on 12-01 to open the
countries not yet covered, the great literatures first, 5 to 10 books each). Korea is the third country of this round.
There are two national lists, the 2002 survey of 109 scholars and critics by the quarterly Munhagin and the Korean
Society of Creative Writing, and the 2004 survey of 145 writers by Munhak Sasang; 16 books are in one top ten or the
other. To keep to ten: the four books in both, Han Kang's The Vegetarian, then the next highest in each list (at the
shared 6th place, Muddy Stream, whose town is certain). Yi Sang, Yi Kwang-su, Kim Yu-jeong and Chae Man-sik died in
1937-1950, so their books are in the public domain in Korea; all ten are still given as scene notes. Places:
- Seoul: Wings, Three Generations, The Square, The Dwarf and The Vegetarian are set in the city.
- Samnangjin (Miryang): the flood-stricken stop at the end of The Heartless.
- Suncheon: the model for Mujin in Record of a Journey to Mujin.
- Pyeongsa-ri (Hadong): the village where Land begins; the Choi Champan house is the pin.
- Kim Yu-jeong Literary Village (Chuncheon): Kim's family village of Sille; Camellias is kept here.
- Gunsan: the port town of Muddy Stream.
The map of South Korea (data/kr/geo.js) is built from Natural Earth admin-1: 9 provinces and 8 metropolitan or special
cities.
Usage: python3 -I tools/content/batches/add_kr1.py <app_dir> tools/content/batches/coords/add_kr1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-02"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "kr", DATE)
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

KO = "https://ko.wikipedia.org/wiki/"
books = [
    BK("the-square-choi", "The Square", "广场", "광장", "Choi In-hun", "崔仁勋", "1960", "ko", False, ["광장", "Gwangjang", "Lee Myung-jun"]),
    BK("wings-yi-sang", "Wings", "翅膀", "날개", "Yi Sang", "李箱", "1936", "ko", True, ["날개", "Nalgae"]),
    BK("three-generations-yom", "Three Generations", "三代", "삼대", "Yom Sang-seop", "廉想涉", "1931", "ko", False, ["삼대", "Samdae"]),
    BK("mujeong", "The Heartless", "无情", "무정", "Yi Kwang-su", "李光洙", "1917", "ko", True, ["무정", "Mujeong", "Yi Hyeong-sik"]),
    BK("the-vegetarian-han-kang", "The Vegetarian", "素食者", "채식주의자", "Han Kang", "韩江", "2007", "ko", False, ["채식주의자", "Yeong-hye"]),
    BK("the-dwarf-cho", "The Dwarf", "矮子射上去的小球", "난장이가 쏘아올린 작은 공", "Cho Se-hui", "赵世熙", "1978", "ko", False, ["난장이가 쏘아올린 작은 공", "A Little Ball Launched by a Dwarf", "Haengbok-dong"]),
    BK("mujin-gihaeng", "Record of a Journey to Mujin", "雾津纪行", "무진기행", "Kim Seung-ok", "金承钰", "1964", "ko", False, ["무진기행", "Mujin"]),
    BK("toji-land", "Land", "土地", "토지", "Pak Kyong-ni", "朴景利", "1994", "ko", False, ["토지", "Toji", "Choi Seo-hui"]),
    BK("camellias-kim-yujeong", "Camellias", "山茶花", "동백꽃", "Kim Yu-jeong", "金裕贞", "1936", "ko", True, ["동백꽃", "Dongbaekkkot", "Jeom-sun"]),
    BK("muddy-stream", "Muddy Stream", "浊流", "탁류", "Chae Man-sik", "蔡万植", "1938", "ko", True, ["탁류", "Takryu", "Cho-bong"]),
]
OLD = []

places = [
    b.ORIG("kr-seoul", "Seoul", "首尔", *C("kr-seoul"),
        "Capital of South Korea, on the Han River; under Japanese rule it was called Gyeongseong. Five of the novels most praised by Korean writers and scholars are set here: Yom Sang-seop's Three Generations (1931), Yi Sang's Wings (1936), Choi In-hun's The Square (1960), Cho Se-hui's The Dwarf (1978) and Han Kang's The Vegetarian (2007). The photo shows the hanok lanes of Bukchon. The pin is the city",
        "韩国首都，在汉江边；日本殖民统治时期叫京城。韩国作家和学者评价最高的长篇里，有五部发生在这里：廉想涉的《三代》（1931）、李箱的《翅膀》（1936）、崔仁勋的《广场》（1960）、赵世熙的《矮子射上去的小球》（1978）和韩江的《素食者》（2007）。照片是北村的韩屋巷子。图钉标在城里"),
    b.ORIG("kr-samnangjin", "Samnangjin, Miryang", "密阳三浪津", *C("kr-samnangjin"),
        "Railway town in Miryang, South Gyeongsang. In Yi Kwang-su's The Heartless (1917), held to be the first modern Korean novel, the train carrying the main characters is held up for four hours at Samnangjin, where floods have struck; they put on a charity concert for the flood victims and talk about what they should study to serve their people. The pin is the town",
        "庆尚南道密阳的铁路小镇。李光洙的《无情》（1917）被视为韩国第一部现代长篇小说，书中主人公们乘坐的火车在遭了水灾的三浪津耽搁了四个钟头；他们为灾民办了一场义演，又讨论起该学些什么来报效民族。图钉标在镇上"),
    b.ORIG("kr-suncheon", "Suncheon (Mujin)", "顺天（雾津）", *C("kr-suncheon"),
        "City in South Jeolla, the hometown of the writer Kim Seung-ok. Mujin, the small port famed for its fog in his story Record of a Journey to Mujin (1964), does not exist; Kim modelled it on Suncheon. The photo shows the reed beds of Suncheon Bay. The pin is the city",
        "全罗南道的城市，作家金承钰的故乡。他的小说《雾津纪行》（1964）里那座以雾闻名的小港城雾津并不存在，原型就是顺天。照片是顺天湾的芦苇荡。图钉标在城里"),
    b.ORIG("kr-pyeongsa-ri", "Pyeongsa-ri, Hadong (Land)", "河东平沙里（《土地》）", *C("kr-pyeongsa-ri"),
        "Farming village in Agyang-myeon, Hadong County, South Gyeongsang, in a basin closed in on three sides by the ranges of Jirisan. Pak Kyong-ni's Land (1969-94) begins here, with the fall of the Choi family, the village's landowners, and their tenants. In 2001 the Choi Champan house of the novel was built in the village and opened to visitors. The pin is the house",
        "庆尚南道河东郡岳阳面的农村，三面被智异山的山岭环抱。朴景利的《土地》（1969–1994）从这里写起：村里的地主崔家和佃户们，以及崔家的没落。2001 年，小说里的崔参判宅在村里建成，向游人开放。图钉标在崔参判宅"),
    b.PIL("kr-kim-yujeong", "Kim Yu-jeong Literary Village, Chuncheon", "春川金裕贞文学村", *C("kr-kim-yujeong"),
        "In Sille village, Chuncheon, where Kim Yu-jeong's family had lived for generations and which he thought of as his hometown (his sister said he was born in Seoul). The Literary Village, with his birthplace house restored, opened in 2002, and the nearby station was renamed Gimyujeong in 2004. Here is kept his story Camellias (1936), set in a country village of the 1930s. The pin is the Literary Village",
        "春川的实雷村，金裕贞家族几代人住在这里，他自己也把这里当作故乡（他姐姐则说他生在首尔）。修复了他出生的老屋的文学村 2002 年开放，附近的车站 2004 年改名为金裕贞站。地图把他写 1930 年代乡村的短篇《山茶花》（1936）放在这里。图钉标在文学村",
        ["camellias-kim-yujeong"]),
    b.ORIG("kr-gunsan", "Gunsan", "群山", *C("kr-gunsan"),
        "Port city in North Jeolla, at the mouth of the Geum River. Chae Man-sik's Muddy Stream (serialised 1937-38), a satirical realist novel of manners, follows the misfortunes of Cho-bong, eldest daughter of a poor family in Gunsan. The photo shows the Gunsan Modern History Museum. The pin is the city",
        "全罗北道的港口城市，在锦江入海口。蔡万植的《浊流》（1937–1938 年连载）是一部讽刺写实的世态小说，写群山一户穷人家的长女初凤坎坷的命运。照片是群山近代历史博物馆。图钉标在城里"),
]

lines = [
    b.S("kr-sq-1", "the-square-choi", "kr-seoul", "The novel as a whole", "全书",
        "Lee Myung-jun, a philosophy student living in Seoul in the house of his father's friend, finds in the South only closed private rooms and no \"square\" where people live together, and crosses to the North, where he finds none either. Taken prisoner in the war, he refuses both Koreas and chooses a neutral country; on the ship, two seagulls bring back his dead lover Eun-hye and the child she carried, and he takes his own life.",
        "哲学系学生李明俊寄住在首尔父亲朋友的家里。他在南方只看到关起门来的密室，找不到人们共处的“广场”，于是投奔北方，在那里也没有找到。战争中他成了俘虏，南北两边都不要，执意选择去中立国；在船上，两只海鸥让他想起死去的恋人恩惠和她腹中的孩子，他随后自尽。",
        ["neutral country"], ["中立国"], KO + "%EA%B4%91%EC%9E%A5_(%EC%86%8C%EC%84%A4) ; " + W + "Choe_Inhun"),
    b.S("kr-wi-1", "wings-yi-sang", "kr-seoul", "The story as a whole", "全篇",
        "An intellectual who cannot earn a living lives shut away in a dim room next to his wife's in colonial Seoul. Over five outings he tries to find his own self again; on the last he wanders up to the rooftop of the Mitsukoshi department store, and as the noon siren sounds he cries, \"Wings, grow again!\"",
        "一个养活不了自己的知识分子，在殖民地京城整天关在妻子房间隔壁的昏暗小屋里。他前后出门五次，想找回本来的自我；最后一次，他漫无目的地走上三越百货的屋顶，正午的汽笛响起时，他喊道：“翅膀啊，再长出来吧！”",
        ["Mitsukoshi"], ["三越百货"], KO + "%EB%82%A0%EA%B0%9C_(%EC%86%8C%EC%84%A4)"),
    b.S("kr-tg-1", "three-generations-yom", "kr-seoul", "The novel as a whole", "全书",
        "Three generations of the wealthy Jo family under colonial rule: the self-made grandfather, who buys a genealogy to pass as a yangban; his son Sang-hun, a would-be leader of his people turned churchman, who sinks into dissipation; and the grandson Deok-gi, a student in Kyoto, fair-minded but indecisive, caught between them. When the grandfather dies, poisoned by his concubine, the fight over his will brings the family's quarrels into the open.",
        "殖民统治下富裕的赵家三代人：白手起家的祖父，花钱买族谱冒充两班；儿子相勋，年轻时想做民族的领袖，后来信了教，却沉溺于酒色；孙子德基在京都读书，正直却优柔寡断，夹在两代人之间。祖父被小妾毒死后，遗嘱引发的争夺让一家人的矛盾全都摆到了台面上。",
        ["Deok-gi"], ["德基"], KO + "%EC%82%BC%EB%8C%80 ; " + W + "Yom_Sang-seop"),
    b.S("kr-mj-1", "mujeong", "kr-samnangjin", "The novel as a whole", "全书",
        "Yi Hyeong-sik, an English teacher at a school in Gyeongseong, tutors Seon-hyeong, the daughter of Elder Kim, who is preparing to study in America, and is torn between her and Yeong-chae, the daughter of his old teacher. At the end their train is held up at flooded Samnangjin; the young people give a charity concert for the victims and resolve to study for the good of their nation.",
        "京城一所学校的英语教师李亨植给准备去美国留学的金长老之女善馨补习英语，又在她与恩师之女英彩之间左右为难。小说结尾，他们的火车在遭了水灾的三浪津耽搁下来；年轻人为灾民办了义演，立志为民族而求学。",
        ["Samnangjin"], ["三浪津"], KO + "%EB%AC%B4%EC%A0%95_(%EC%86%8C%EC%84%A4)"),
    b.S("kr-ve-1", "the-vegetarian-han-kang", "kr-seoul", "The novel as a whole", "全书",
        "Yeong-hye, an ordinary housewife in Seoul, dreams of eating raw, bloody meat and from then on refuses all meat, growing thinner by the day. In three parts, seen in turn through her husband, her brother-in-law, a video artist, and her sister In-hye, the book follows her withdrawal until, in a hospital in the mountains, she comes to believe she is a plant. It won the Man Booker International Prize in 2016.",
        "首尔一个普通的家庭主妇英惠，梦见自己生吃鲜血淋漓的肉，从此拒绝吃肉，一天天消瘦下去。全书三部分，依次透过她的丈夫、身为录像艺术家的姐夫和姐姐仁惠的眼睛，写她一步步退缩，直到她住进山中的医院，认为自己是一株植物。2016 年获曼布克国际奖。",
        ["Yeong-hye"], ["英惠"], KO + "%EC%B1%84%EC%8B%9D%EC%A3%BC%EC%9D%98%EC%9E%90_(%EC%86%8C%EC%84%A4)"),
    b.S("kr-dw-1", "the-dwarf-cho", "kr-seoul", "The linked stories as a whole", "全书",
        "A dwarf, his wife and their three children, Yeong-su, Yeong-ho and Yeong-hui, live in an unlicensed house in Haengbok-dong (\"Happiness\") in Nagwon-gu (\"Paradise\"), Seoul, until a demolition notice arrives in the 1970s redevelopment. Twelve linked stories follow the family and their neighbours into the factories, telling the human cost of Korea's rush to industrialise; the book became a text of the labour movement of the 1980s.",
        "一个矮子和妻子，带着三个孩子英洙、英浩、英姬，住在首尔乐园区幸福洞的无证房屋里，直到 1970 年代的旧城改造送来了拆迁通知。十二篇连作短篇跟着这一家和他们的邻居走进工厂，写韩国急速工业化付出的人的代价；这本书后来成了 1980 年代工人运动的读本。",
        ["Haengbok-dong"], ["幸福洞"], W + "The_Dwarf_(Cho_novel) ; " + KO + "%EB%82%9C%EC%9E%A5%EC%9D%B4%EA%B0%80_%EC%8F%98%EC%95%84%EC%98%AC%EB%A6%B0_%EC%9E%91%EC%9D%80_%EA%B3%B5 ; https://news.bizwatch.co.kr/article/ceo/2015/06/04/0026"),
    b.S("kr-mg-1", "mujin-gihaeng", "kr-suncheon", "The story as a whole", "全篇",
        "At his wife's urging, Yun Hui-jung goes back to his hometown, Mujin, a small port known for its fog. There he passes the days with an old friend who is now the police chief, a younger schoolteacher and Ha In-suk, the music teacher. Then a telegram calls him back to Seoul; he tears up the letter he meant to leave for her and returns to his ordinary life.",
        "尹熙中在妻子的劝说下回到故乡雾津，一座以雾闻名的小港城。他在那里和做了警察署长的老朋友、后辈教师朴先生，还有音乐老师河仁淑一起消磨时光。一封从首尔发来的电报催他回去，他撕掉了原想留给她的信，回到平常的生活里。",
        ["fog"], ["雾"], KO + "%EB%AC%B4%EC%A7%84%EA%B8%B0%ED%96%89"),
    b.S("kr-la-1", "toji-land", "kr-pyeongsa-ri", "The novel as a whole", "全书",
        "Pak Kyong-ni spent twenty-five years on this saga of five parts and sixteen volumes. It follows the Choi family of Pyeongsa-ri and the villagers around them from the last years of Joseon through Japanese rule to liberation: Seo-hui, the last of the Choi line, loses the family estate to a scheming relative, makes a fortune in Yongjeong in Manchuria, takes her revenge and comes home. It ends with the news of Japan's surrender.",
        "朴景利用二十五年写成这部五部十六卷的长河小说。它跟着平沙里的崔家和村里人，从朝鲜王朝末年经过日本殖民统治一直写到光复：崔家最后的继承人西姬被心怀叵测的亲戚夺走家产，在满洲龙井发了家，报了仇，又回到故乡。小说以日本投降的消息结束。",
        ["Seo-hui"], ["西姬"], KO + "%ED%86%A0%EC%A7%80_(%EC%86%8C%EC%84%A4)"),
    b.S("kr-cm-1", "camellias-kim-yujeong", "kr-kim-yujeong", "The story as a whole", "全篇",
        "Jeom-sun, the daughter of the landlord's steward, offers the narrator, a tenant's son, some potatoes: \"You don't have these at your house, do you?\" Stung, he turns them down, and from then on she torments him, setting her rooster on his. A comic tale of a country girl who already knows love and a simple boy who does not yet understand it.",
        "地主管家的女儿点顺递给佃户的儿子“我”几个土豆：“你家没有这个吧？”“我”觉得受了冒犯，没有接；从那以后点顺就变着法子折腾他，还让自家的公鸡去斗他的公鸡。一个已经懂得爱情的乡下姑娘和一个还不开窍的憨小子，写得诙谐又有趣。",
        ["Jeom-sun"], ["点顺"], KO + "%EB%8F%99%EB%B0%B1%EA%BD%83_(%EC%86%8C%EC%84%A4)"),
    b.S("kr-ms-1", "muddy-stream", "kr-gunsan", "The novel as a whole", "全书",
        "Cho-bong loves Nam Seung-jae, a lodger who works at the pharmacy, but her father, a poor clerk, marries her to a corrupt bank clerk for money. Ten days after the wedding her husband is killed when his affair is found out, and her troubles only deepen: she flees Gunsan and falls from one man's power into another's, until she strikes back. Chae paints the society of the 1930s with biting satire.",
        "初凤爱着在药房做事、租住在附近的南胜在，可她穷困的父亲为了钱，把她嫁给了一个贪腐的银行职员。婚后十天，丈夫偷情败露被杀，她的苦难却越陷越深：她逃离群山，从一个男人手里落到另一个男人手里，直到最后奋起反抗。蔡万植用辛辣的讽刺描绘了 1930 年代的世态。",
        ["Cho-bong"], ["初凤"], KO + "%ED%83%81%EB%A5%98"),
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

HEAD = "// South Korea, hand-written content (tools/content/batches/add_kr1.py, 2026-12-02).\n"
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
