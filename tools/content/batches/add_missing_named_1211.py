"""12-11: two jobs from the gap lists.

1. Nine works that place notes already named, by authors missing from the atlas (handoff 1.6; the Shiji and
   The Peach Blossom Fan were added on 12-10):
   - The Bridge over the River Kwai: new pin at the bridge at Tha Ma Kham, Kanchanaburi, on which the plot is based
   - Polidori's The Vampyre: Villa Diodati (the 'Extract of a Letter from Geneva' printed before the tale)
   - Uncle Remus: Eatonton, Harris's home town
   - Dorothy Wordsworth's Grasmere Journal: Dove Cottage, and the daffodils entry on Glencoyne Bay
   - Gary Snyder's Riprap: new pin at Sourdough Mountain Lookout, where he was the lookout in 1953
   - Bret Easton Ellis's The Rules of Attraction: Bennington College, the model for its Camden College
   - Prešeren's A Wreath of Sonnets: Prešeren Square, Ljubljana
   - Alfonsina Storni's El dulce daño: Café Tortoni (book record in data/sa, with the other South American books)
   - Olga Berggolts's epitaph: Piskaryovskoye Memorial Cemetery
   Public-domain works get verbatim excerpts; works in copyright get scene notes.
2. Verbatim excerpts for four public-domain books of batch 8 that had only scene notes: Up from Slavery,
   Twelve Years a Slave, Casanova's memoirs and Madame de Sévigné's letters.

usage: <venv python> -I add_missing_named_1211.py <app_dir> <src_dir> <kwai 960px jpg> <sourdough jpg>
  src_dir holds sonetni_venec.txt (sl.wikisource raw) and storni_blanca.txt (es.wikisource raw)
"""
import re
import sys
from PIL import Image

APP, SRC_DIR, KWAI, SOUR = sys.argv[1:5]
sys.path.insert(0, APP + "/tools/content")
import batchlib as b

DATE = "2026-12-11"
PDM = "https://creativecommons.org/publicdomain/mark/1.0/"


def at(cc):
    b.init(APP, APP + "/cache/pg", cc, DATE)


def photo(src, out, **meta):
    im = Image.open(src).convert("RGB")
    w = min(800, im.width)
    h = round(im.height * w / im.width)
    assert w >= h
    im.resize((w, h), Image.LANCZOS).save(f"{APP}/images/places/{out}.jpg", quality=82)
    return dict(file=f"images/places/{out}.jpg", width=w, height=h, **meta)


def ws_poem(path, first, n):
    """n verse lines from Wikisource raw wikitext, from the line that starts with `first` (bold markup removed)"""
    rows = [re.sub(r"'''", "", r).strip() for r in open(path, encoding="utf-8").read().split("\n")]
    i = next(k for k, r in enumerate(rows) if r.startswith(first))
    out = []
    for r in rows[i:]:
        if r.startswith("</poem>"):
            break
        out.append(r)
    out = out[:n + out[:n].count("")]
    return "\n".join(out)


def X(id, book_id, places, loc, loc_zh, en, hl_en, zh, hl_zh, translation, checked, orig=None, hl_orig=None):
    for h in hl_en:
        assert h in en, (id, h)
    for h in hl_zh:
        assert h in zh, (id, h)
    d = dict(id=id, book_id=book_id, place_ids=places, location=loc, location_zh=loc_zh)
    if orig:
        for h in hl_orig:
            assert h in orig, (id, h)
        d.update(text_orig=orig, highlight_orig=hl_orig)
    d.update(text_en=en, highlight_en=hl_en, text_zh=zh, highlight_zh=hl_zh, translation=translation,
             status="draft", checked=checked)
    return d


def set_book(cc, bid, **kv):
    path = f"{APP}/data/{cc}/books.js"
    s = open(path, encoding="utf-8").read()
    i = s.index(f'{{ id: "{bid}"')
    j = s.index("}", i)
    rec = s[i:j]
    for k, v in kv.items():
        if f" {k}: " in rec:
            rec = re.sub(rf"( {k}: )(null|\"[^\"]*\")", lambda m: m.group(1) + b.js(v), rec)
        else:
            rec = rec.rstrip() + f", {k}: {b.js(v)} "
    open(path, "w", encoding="utf-8").write(s[:i] + rec + s[j:])


GAP = b.GAP
credits = []

# ---------------------------------------------------------------- 1. the four batch-8 books
at("us")
set_book("us", "up-from-slavery", source_url=b.G + "2376")
set_book("us", "twelve-years-a-slave", source_url=b.G + "45631")
set_book("fr", "letters-of-madame-de-sevigne", source_url=b.G + "43901")
set_book("it", "histoire-de-ma-vie", source_url=b.G + "2981",
         orig_note="Casanova wrote his memoirs in French. The excerpt is from Arthur Machen's English translation "
                   "(1894); the French original is not given here.")

us_lines = [
    X("us-up-from-slavery-2", "up-from-slavery", ["us-tuskegee-university"], "Chapter VII, Early Days at Tuskegee",
      "第七章《在塔斯基吉的最初日子》",
      b.prose(2376, "My first task was to find a place", "while I ate breakfast."),
      ["a rather dilapidated shanty near the coloured Methodist church"],
      "我的第一件事，是找个地方把学校办起来。仔细把镇子看了一遍之后，能弄到的最合适的地方，似乎是有色人卫理公会教堂旁边一间"
      "相当破旧的棚屋，外加把教堂本身当作礼堂。教堂和棚屋都破得不能再破了。我记得，我在这栋房子里教书的头几个月，它年久失修，"
      "每逢下雨，就会有一个年纪大些的学生好心地放下功课，替我撑着伞，让我听其他人背书。我还记得，不止一次，我的房东太太在我"
      "吃早饭的时候替我撑着伞。",
      ["教堂旁边一间相当破旧的棚屋"], "original", f"Project Gutenberg #2376, {DATE}"),
    X("us-twelve-years-2", "twelve-years-a-slave", ["us-saratoga-springs"], "Chapter II", "第二章",
      b.prose(45631, "One morning, towards the latter part", "should arrive.") + GAP +
      b.prose(45631, "On the corner of Congress street and Broadway", "player\non the violin.".replace("\n", " ")),
      ["the village of Saratoga Springs", "On the corner of Congress street and Broadway"],
      "1841 年 3 月下旬的一个早上，我那时手头没有什么要紧的事，在萨拉托加斯普林斯村里四处走着，盘算着在旺季到来之前，眼下能"
      "找到什么活计。\n…\n在国会街和百老汇街的拐角，靠近当时由穆恩先生经营——据我所知现在还是他——的那家客栈，我遇见了两位"
      "衣着体面的先生，两人我都完全不认识。我印象中是我的某个熟人把我介绍给他们的，还说我小提琴拉得很好，可这人是谁，我怎么也"
      "想不起来了。",
      ["萨拉托加斯普林斯村", "国会街和百老汇街的拐角"], "original", f"Project Gutenberg #45631, {DATE}"),
]

at("cz")
cz_lines = [
    X("cz-casanova-2", "histoire-de-ma-vie", ["cz-duchcov-casanova"],
      "Episode 27, Expelled from Spain, chapter X (Machen's translation)", "第 27 部《被逐出西班牙》第十章（马钦英译本）",
      b.prose(2981, "I was convinced, and promised never", "at Dux."),
      ["this castle of Count Waldstein, or Wallenstein, at Dux"],
      "我被说服了，答应决不干这种傻事；可尽管如此，我已经写了七年回忆录，虽然后悔开了头，却已发誓要写到底。不过，我写的时候"
      "希望这些回忆录永远不见天日：首先，审查不会允许它们付印；其次，我希望到了最后一场病来临时，我能有足够的决心，让人当着我"
      "的面把我所有的稿子烧掉。如果做不到，我就只能指望读者宽容了，请他们记住：我写自己的故事，只是为了不让自己发疯——在杜克斯，"
      "在瓦尔德施泰因（或者说华伦斯坦）伯爵的这座城堡里，同住的那些心怀嫉妒的无赖，每天都让我受着种种小小的侮辱和烦心事。",
      ["在杜克斯，在瓦尔德施泰因（或者说华伦斯坦）伯爵的这座城堡里"], "Arthur Machen (1894)",
      f"Project Gutenberg #2981, {DATE}"),
]

at("fr")
fr_lines = [
    X("fr-sevigne-2", "letters-of-madame-de-sevigne", ["fr-rochers-sevigne"],
      "Letter of Sunday 31 May 1671, to Madame de Grignan", "1671 年 5 月 31 日（星期日）致格里尼昂夫人",
      b.prose(78579, "At last, my child, I am at the Rocks.", "a heart like mine."),
      ["I am at the Rocks"],
      "女儿，我终于到了这可怜的罗谢：重见这些小径、这些题铭、这间小书房、这些书、这个房间，怎能不伤心欲绝？有些回忆是愉快的，"
      "可有些回忆那么鲜明、那么温柔，叫人难以承受；我对你的回忆就是这样。你难道体会不到，这对我这样一颗心会有怎样的影响吗？",
      ["我终于到了这可怜的罗谢"], "Sarah Josepha Hale, ed. (1878)",
      f"Project Gutenberg #43901 (French), #78579 (English), {DATE}",
      orig=b.prose(43901, "Enfin, ma fille, me voici dans ces pauvres rochers", "cœur comme le mien?"),
      hl_orig=["me voici dans ces pauvres rochers"]),
]

# ---------------------------------------------------------------- 2. the nine missing works
new_books = {
    "fr": [dict(id="bridge-over-the-river-kwai", title="The Bridge over the River Kwai", title_zh="桂河大桥",
                title_orig="Le Pont de la rivière Kwaï", author="Pierre Boulle", author_zh="皮埃尔·布尔",
                author_orig="Pierre Boulle", year="1952", orig_lang="fr", public_domain=False, source_url=None)],
    "uk": [dict(id="the-vampyre", title="The Vampyre", title_zh="吸血鬼", author="John William Polidori",
                author_zh="约翰·威廉·波利多里", year="1819", orig_lang="en", public_domain=True,
                source_url=b.G + "6087"),
           dict(id="grasmere-journals", title="The Grasmere Journals", title_zh="格拉斯米尔日记",
                author="Dorothy Wordsworth", author_zh="多萝西·华兹华斯", year="1800–1803", orig_lang="en",
                public_domain=True, source_url=b.G + "42856", aliases=["Grasmere Journal", "Journals of Dorothy Wordsworth"])],
    "us": [dict(id="uncle-remus", title="Uncle Remus, His Songs and His Sayings", title_zh="雷木斯大叔",
                author="Joel Chandler Harris", author_zh="乔尔·钱德勒·哈里斯", year="1881", orig_lang="en",
                public_domain=True, source_url=b.G + "2306", aliases=["Uncle Remus", "Br'er Rabbit"]),
           dict(id="riprap", title="Riprap", title_zh="砌石", author="Gary Snyder", author_zh="加里·斯奈德",
                year="1959", orig_lang="en", public_domain=False, source_url=None),
           dict(id="the-rules-of-attraction", title="The Rules of Attraction", title_zh="吸引力法则",
                author="Bret Easton Ellis", author_zh="布雷特·伊斯顿·埃利斯", year="1987", orig_lang="en",
                public_domain=False, source_url=None)],
    "si": [dict(id="wreath-of-sonnets", title="A Wreath of Sonnets", title_zh="十四行诗花环", title_orig="Sonetni venec",
                author="France Prešeren", author_zh="弗兰策·普雷舍伦", author_orig="France Prešeren", year="1834",
                orig_lang="sl", public_domain=True, source_url="https://sl.wikisource.org/wiki/Sonetni_venec",
                aliases=["A Garland of Sonnets"])],
    "sa": [dict(id="el-dulce-dano", title="The Sweet Harm", title_zh="甜蜜的伤害", title_orig="El dulce daño",
                author="Alfonsina Storni", author_zh="阿方西娜·斯托尔妮", author_orig="Alfonsina Storni", year="1918",
                orig_lang="es", public_domain=True,
                source_url="https://es.wikisource.org/wiki/El_dulce_da%C3%B1o_(libro)", aliases=["Sweet Pain"])],
    "ru": [dict(id="piskaryovskoye-epitaph", title="Epitaph at the Piskaryovskoye Memorial Cemetery",
                title_zh="皮斯卡廖夫公墓碑文", author="Olga Berggolts", author_zh="奥尔加·别尔戈利茨",
                year="1960", orig_lang="ru", public_domain=False, source_url=None)],
}

# --- new pins
at("th")
KSRC = "https://commons.wikimedia.org/wiki/File:River_Kwai_Bridge.jpg"
kwai = b.PROTO(
    "th-river-kwai-bridge", "The bridge over the Khwae Yai, Kanchanaburi", "北碧府 · 桂河大桥", 14.0417974, 99.5040471,
    "OpenStreetMap node 4572311991 (สะพานข้ามแม่น้ำแคว, Tha Ma Kham)", "https://www.openstreetmap.org/node/4572311991",
    "The bridge of Pierre Boulle's novel is largely invented, but its plot is based on the building in 1942 of one of "
    "the railway bridges over the Mae Klong river, renamed Khwae Yai in the 1960s, here at Tha Ma Kham, 5 km from "
    "Kanchanaburi. It carried the Burma Railway, which prisoners of war and conscripted labourers were forced to build "
    "and on which many thousands of them died. The photo shows a train crossing the bridge",
    "皮埃尔·布尔《桂河大桥》里的桥大半是虚构的，但故事依据的是 1942 年在夜功河（1960 年代改名大桂河）上修建的一座铁路桥，"
    "就在这里，距北碧府城 5 公里的塔马堪。它是泰缅铁路的一段，这条铁路由战俘和被强征的劳工修建，数以万计的人死在工地上。"
    "照片是一列火车正驶过这座桥",
    fact_source="https://en.wikipedia.org/wiki/The_Bridge_over_the_River_Kwai ('The largely fictitious plot is based "
                "on the building in 1942 of one of the railway bridges over the Mae Klong river—renamed Khwae Yai in the "
                "1960s—at a place called Tha Ma Kham, 5 kilometres (3.1 mi) from the Thai town of Kanchanaburi')",
    photo=photo(KWAI, "th-river-kwai-bridge", author="Krzysztof Golik", license="CC BY-SA 4.0",
                license_url="https://creativecommons.org/licenses/by-sa/4.0", source=KSRC,
                alt_en="A train crossing the steel bridge over the Khwae Yai at Kanchanaburi",
                alt_zh="一列火车驶过北碧府桂河上的钢桥"))
credits.append(f"| Bridge over the Khwae Yai, Kanchanaburi (The Bridge over the River Kwai) | Krzysztof Golik | "
               f"[CC BY-SA 4.0](https://creativecommons.org/licenses/by-sa/4.0) | [Commons]({KSRC}) |")
th_lines = [
    b.S("th-kwai-s1", "bridge-over-the-river-kwai", "th-river-kwai-bridge", "The novel as a whole", "全书",
        "Colonel Nicholson marches his British prisoners into a Japanese camp, where Colonel Saito orders them to build "
        "a bridge over the River Kwai to complete the railway between Bangkok and Rangoon, and demands that the officers "
        "work too. Nicholson's refusal forces Saito to give way, and for Nicholson, a proud perfectionist, building the "
        "bridge becomes a matter of professional pride, while a team from 'Force 316' in Calcutta is sent to sabotage "
        "it. Boulle had himself been a prisoner of the Japanese in Southeast Asia.",
        "尼科尔森上校率领英军战俘走进一座日军战俘营，营长斋藤上校命令他们在桂河上架一座桥，好打通曼谷到仰光的铁路，还要求军官"
        "也去干活。尼科尔森拒不服从，最终逼得斋藤让步；对这位骄傲的完美主义者来说，把桥造好成了关乎职业尊严的事。与此同时，"
        "加尔各答的“316 部队”派出一支小队，要把这座桥炸掉。布尔本人在东南亚当过日军的俘虏。",
        ["a bridge over the River Kwai"], ["在桂河上架一座桥"],
        "https://en.wikipedia.org/wiki/The_Bridge_over_the_River_Kwai"),
]

at("us")
SSRC = "https://commons.wikimedia.org/wiki/File:Sourdough_mountain_lookout.JPG"
sour = b.PIL(
    "us-sourdough-mountain-lookout", "Sourdough Mountain Lookout, North Cascades", "北喀斯喀特 · 酸面团山瞭望台",
    48.7425, -121.10916667, "Sourdough Mountain Lookout (English Wikipedia, article coordinates)",
    "https://en.wikipedia.org/wiki/Sourdough_Mountain_Lookout",
    "A fire lookout built by the Civilian Conservation Corps in 1933 on top of Sourdough Mountain in North Cascades "
    "National Park, a five-mile hike from the trailhead. Gary Snyder was the lookout here in the summer of 1953, and "
    "his poem 'Mid-August at Sourdough Mountain Lookout' is based on that time. Two years later the Forest Service "
    "barred him from another season, and his friend the poet Philip Whalen took his place",
    "北喀斯喀特国家公园里酸面团山顶上的一座山火瞭望台，1933 年由民间资源保护队修建，从步道口上去要走 8 公里。1953 年夏天，"
    "加里·斯奈德在这里当瞭望员，他的诗《八月中旬在酸面团山瞭望台》写的就是那段日子。两年后林务局不再雇他，由他的朋友、"
    "诗人菲利普·惠伦接替",
    ["riprap"],
    fact_source="https://en.wikipedia.org/wiki/Sourdough_Mountain_Lookout ; https://en.wikipedia.org/wiki/Gary_Snyder",
    photo=photo(SOUR, "us-sourdough-mountain-lookout", author="R Seifried", license="Public domain",
                license_url=PDM, source=SSRC,
                alt_en="The lookout cabin on the rocky top of Sourdough Mountain, with a hiker on the path below",
                alt_zh="酸面团山岩石山顶上的瞭望小屋，下方小路上有一位徒步者"))
credits.append(f"| Sourdough Mountain Lookout (Riprap) | R Seifried | [Public domain]({PDM}) | [Commons]({SSRC}) |")
us_lines += [
    X("us-uncle-remus-1", "uncle-remus", ["eatonton"], "I. Uncle Remus Initiates the Little Boy",
      "第一篇《雷木斯大叔给小男孩开讲》",
      b.prose(2306, "One evening recently, the lady whom Uncle Remus", "This is what \"Miss Sally\" heard:"),
      ["the old man's cabin"],
      "不久前的一个傍晚，雷木斯大叔称作“萨莉小姐”的那位太太找不见她七岁的孩子了。她屋里屋外、院前院后地找，听见老人的小屋里"
      "有说话声；从窗口望进去，只见孩子坐在雷木斯大叔身边，头靠着老人的胳膊，正全神贯注地望着那张饱经风霜、粗糙却慈祥地朝他"
      "笑着的脸。下面就是“萨莉小姐”听到的：",
      ["老人的小屋"], "original", f"Project Gutenberg #2306, {DATE}"),
    b.S("us-riprap-s1", "riprap", "us-sourdough-mountain-lookout", "The book as a whole", "全书",
        "Riprap, Gary Snyder's first book (1959), drew on his work as a forest fire lookout and on a trail crew in "
        "Yosemite. He spent the summer of 1953 as the lookout on Sourdough Mountain in the North Cascades; his poem "
        "'Mid-August at Sourdough Mountain Lookout' is based on that summer.",
        "《砌石》是加里·斯奈德的第一本书（1959），取材于他当山火瞭望员和在优胜美地修步道的经历。1953 年夏天，他在北喀斯喀特"
        "的酸面团山当瞭望员，诗作《八月中旬在酸面团山瞭望台》就来自那个夏天。",
        ["the lookout on Sourdough Mountain"], ["酸面团山当瞭望员"],
        "https://en.wikipedia.org/wiki/Gary_Snyder ; https://en.wikipedia.org/wiki/Sourdough_Mountain_Lookout"),
    b.S("us-rules-of-attraction-s1", "the-rules-of-attraction", "us-bennington", "The novel as a whole", "全书",
        "Ellis's second novel is set at Camden College, a fictional liberal arts college in New Hampshire based on his "
        "own college, Bennington; its 'Dress to Get Screwed' parties are modelled on Bennington's real 'Dress to Get "
        "Laid' parties. Its three main characters, who rarely go to class, end up in a love triangle, and other "
        "students tell parts of the story in their own voices.",
        "埃利斯的第二部小说发生在卡姆登学院，一所虚构的新罕布什尔州文理学院，原型是他自己念过的本宁顿学院；书里那种“穿成欠干"
        "的样子”派对，照的就是本宁顿真实的“穿成想被睡的样子”派对。三个很少去上课的主角卷进了一段三角恋，其他学生也轮流用自己"
        "的口吻讲述故事的片段。",
        ["Bennington"], ["本宁顿学院"], "https://en.wikipedia.org/wiki/The_Rules_of_Attraction"),
]

at("ch")
ch_lines = [
    X("ch-vampyre-1", "the-vampyre", ["ch-diodati"],
      "'Extract of a Letter from Geneva', printed before the tale", "故事前所附的《日内瓦来信摘录》",
      b.prose(6087, "It appears that one evening Lord B.", "Miss M. W. Godwin."),
      ["began\nrelating ghost stories".replace("\n", " ")],
      "看来是这样：一天晚上，拜伦勋爵、珀·比·雪莱先生、两位女士，还有前面提到的那位先生，读完一本名叫《幻影集》的德国书后，"
      "开始讲起鬼故事来；勋爵念了当时还没发表的《克丽斯塔贝尔》的开头，这在雪莱先生心里留下了极强烈的印象，他突然站起身跑出了"
      "房间。医生和拜伦勋爵跟了出去，发现他靠在壁炉架上，冷汗顺着脸往下淌。给他喝了点东西提神之后，问他为什么受惊，才知道他"
      "狂野的想象力让他看见其中一位女士的胸口长着眼睛（据说他住的那一带有位女士就是这样），他只好离开房间，好把这个印象驱散。"
      "后来，大家在谈话中提议，在场的每个人都写一个靠超自然力量展开的故事；勋爵、医生和玛·沃·葛德文小姐接下了这个提议。",
      ["开始讲起鬼故事来"], "original", f"Project Gutenberg #6087, {DATE}"),
]

at("uk")
uk_lines = [
    X("uk-grasmere-1", "grasmere-journals", ["dove-cottage"], "14 May 1800, the first entry",
      "1800 年 5 月 14 日，第一篇",
      b.prose(42856, "I resolved to write a journal", "when he comes home again."),
      ["I resolved to write a journal"],
      "我下定决心，在威廉和约翰回来之前，把这段日子记成日记；我开始兑现这个决心，因为我不愿跟自己过不去，也因为等威廉回到家，"
      "这会让他高兴。",
      ["把这段日子记成日记"], "original", f"Project Gutenberg #42856, {DATE}"),
    X("uk-grasmere-2", "grasmere-journals", ["glencoyne-bay"], "Thursday 15 April 1802", "1802 年 4 月 15 日（星期四）",
      b.prose(42856, "When we were in the woods beyond", "ever\nchanging.".replace("\n", " ")),
      ["I never saw daffodils so beautiful"],
      "在高巴罗公园那边的树林里，我们看见水边有几株水仙。我们猜是湖水把种子冲上了岸，这一小片就这样长了起来。可越往前走越多，"
      "最后在树枝底下，我们看见沿着湖岸长长的一条，有一条乡间收费大路那么宽。我从没见过这么美的水仙。它们长在长满青苔的石头"
      "中间，石头四周、石头上面都是；有些把头靠在石头上，像倦了枕着枕头；其余的摇着、晃着、跳着舞，仿佛真的在和从湖上吹来的风"
      "一起笑；它们看上去那么快活，一直闪动，一直变幻。",
      ["我从没见过这么美的水仙"], "original", f"Project Gutenberg #42856, {DATE}"),
]

at("si")
si_orig = ws_poem(f"{SRC_DIR}/sonetni_venec.txt", "Ran mojih bo spomin in tvoje hvale", 4)
si_lines = [
    X("si-wreath-1", "wreath-of-sonnets", ["si-preseren-square"], "Sonnet 2, lines 1–4", "第二首，第 1–4 行",
      "The memory of my wounds and of your praise\nshall sound to the Slovenes in times to come,\n"
      "when moss has grown upon my early grave,\nand in it my present sorrows sleep.",
      ["shall sound to the Slovenes in times to come"],
      "我的伤痛和对你的赞美，\n将在未来的岁月里向斯洛文尼亚人传扬，\n那时我早逝的坟上已长满青苔，\n如今的痛苦都在坟里安睡。",
      ["向斯洛文尼亚人传扬"], "own", f"Slovene Wikisource, Sonetni venec, {DATE}",
      orig=si_orig, hl_orig=["glasil Slovencem se prihodnje čase"]),
]

at("ar")
ar_orig = ws_poem(f"{SRC_DIR}/storni_blanca.txt", "Tú me quieres alba,", 14)
ar_lines = [
    X("ar-dulce-dano-1", "el-dulce-dano", ["ar-cafe-tortoni"], "'Tú me quieres blanca' (You want me white), stanzas 1–2",
      "《你要我洁白》第一、二节",
      "You want me dawn-white,\nyou want me made of foam,\nyou want me made of nacre.\nThat I be a lily,\n"
      "chaste above all.\nOf faint perfume.\nA closed corolla\n\nNot one ray of moonlight\nmay have filtered into me.\n"
      "Not one daisy\nmay call herself my sister.\nYou want me snowy,\nyou want me white,\nyou want me dawn-white.",
      ["you want me white"],
      "你要我洁白如晨曦，\n要我是浪花做的，\n要我是珍珠母做的。\n要我是一朵百合，\n比谁都贞洁。\n香气淡淡。\n花冠紧闭\n\n"
      "不许有一缕月光\n曾透进我的身子。\n不许有一朵雏菊\n自称是我的姐妹。\n你要我白如雪，\n你要我洁白，\n你要我洁白如晨曦。",
      ["你要我洁白，"], "own",
      f"Spanish Wikisource, Tu me quieres blanca; in El dulce daño (1918), p. 104 (contents page of the Wikisource "
      f"facsimile), {DATE}",
      orig=ar_orig, hl_orig=["Tú me quieres blanca"]),
]

at("ru")
ru_lines = [
    b.S("ru-piskaryovskoye-s1", "piskaryovskoye-epitaph", "ru-piskaryovskoye", "The inscription on the memorial wall",
        "纪念墙上的碑文",
        "Olga Berggolts spent almost every day of the siege of Leningrad working at the Leningrad Radio House, reading "
        "her speeches and poems to the hungry city. When the Piskaryovskoye Memorial Cemetery opened on 9 May 1960, her "
        "words were engraved on the wall behind the Motherland monument; their last line, 'No one is forgotten, nothing "
        "is forgotten', has become a phrase repeated in Russia on days of remembrance.",
        "列宁格勒被围困期间，奥尔加·别尔戈利茨几乎每天都在列宁格勒广播大楼工作，向饥饿的城市播讲她的讲话和诗。1960 年 5 月 9 日"
        "皮斯卡廖夫纪念公墓落成时，她写的碑文刻在了“祖国母亲”像后面的墙上；最后一句“谁也没有被忘记，什么也没有被忘记”后来成了"
        "俄罗斯纪念日里常被提起的话。",
        ["No one is forgotten, nothing is forgotten"], ["谁也没有被忘记，什么也没有被忘记"],
        "https://en.wikipedia.org/wiki/Olga_Berggolts"),
]

# ---------------------------------------------------------------- write
M = "12-11: books named in place notes; excerpts for batch-8 books"
for cc, bs in new_books.items():
    at(cc)
    b.append(b.data("books.js"), bs, M)
at("th"); b.append(b.data("places.js"), [kwai], M); b.append(b.data("lines.js"), th_lines, M)
at("us"); b.append(b.data("places.js"), [sour], M); b.append(b.data("lines.js"), us_lines, M)
for cc, ls in [("cz", cz_lines), ("fr", fr_lines), ("ch", ch_lines), ("uk", uk_lines), ("si", si_lines), ("ar", ar_lines), ("ru", ru_lines)]:
    at(cc)
    b.append(b.data("lines.js"), ls, M)

with open(f"{APP}/docs/photo-credits.md", "a", encoding="utf-8") as f:
    f.write("\n".join(credits) + "\n")
print("ok")
print(si_orig)
print(ar_orig)
