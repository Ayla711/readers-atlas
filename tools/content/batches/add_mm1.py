"""12-03: Myanmar (tools/selection/mm.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Myanmar national
list was found. One book qualifies: Orwell's Burmese Days (thegreatestbooks.org 799, Goodreads). Taken as recognised
classics (no national list, so the 12-02 rule on classics applies): Ghosh's The Glass Palace, Ma Ma Lay's Not Out of
Hate, Orwell's essay Shooting an Elephant and Kipling's Barrack-Room Ballads (for "Mandalay"). Neruda's Residence on
Earth (already in data/sa) gets its first place, Rangoon, where he was consul in 1927-28.
Places, with the reason for each:
- Katha (real-life model): Kyauktada in Burmese Days is modelled on Katha, Orwell's last posting.
- Mandalay Palace: The Glass Palace opens with the British capture of Mandalay in 1885.
- Mawlamyinegyun: Not Out of Hate is set in Moulmeingyun.
- Mawlamyine: Shooting an Elephant is set in Moulmein; Kipling's "Mandalay" opens by the old Moulmein Pagoda. The town's
  coordinates fall outside Natural Earth's coastline, so the pin is Mawlamyine University.
- Yangon (author's place): Neruda's Rangoon.
The map (data/mm/geo.js) is Natural Earth admin-1 (7 regions and 7 states; Naypyidaw is inside Mandalay), which matches
Myanmar's outline in the China view.
Usage: python3 -I tools/content/batches/add_mm1.py <app_dir> tools/content/batches/coords/add_mm1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "mm", DATE)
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
    BK("burmese-days", "Burmese Days", "缅甸岁月", None, "George Orwell", "乔治·奥威尔", "1934", "en", True, ["Kyauktada", "Flory", "Elizabeth Lackersteen", "U Po Kyin", "Dr Veraswami"]),
    BK("the-glass-palace", "The Glass Palace", "玻璃宫殿", None, "Amitav Ghosh", "阿米塔夫·高希", "2000", "en", False, ["Rajkumar", "Dolly", "Saya John", "Thebaw"]),
    BK("not-out-of-hate", "Not Out of Hate", "不是出于恨", None, "Journal Kyaw Ma Ma Lay", "玛玛蕾", "1955", "my", False, ["Mone Ywe Mahu", "Ma Ma Lay", "Way Way", "U Saw Han", "Moulmeingyun"]),
    BK("shooting-an-elephant", "Shooting an Elephant", "射象", None, "George Orwell", "乔治·奥威尔", "1936", "en", True, ["Moulmein"]),
    BK("barrack-room-ballads", "Barrack-Room Ballads", "营房谣", None, "Rudyard Kipling", "鲁德亚德·吉卜林", "1892", "en", True, ["Mandalay", "Moulmein Pagoda", "Barrack-Room Ballads and Other Verses"]),
]
OLD = ["residence-on-earth"]

places = [
    b.PROTO("mm-katha", "Katha: Orwell's Kyauktada", "杰沙：奥威尔笔下的皎达", *C("mm-katha"),
        "Town on the Irrawaddy in northern Myanmar's Sagaing Region. Eric Blair, not yet George Orwell, served in the Indian Imperial Police in Burma from 1922 to 1927, and Katha was his last posting. His first novel, Burmese Days (1934), is set in Kyauktada, a district town modelled on Katha; the American edition came out first because his publisher feared the town and its people had been described too recognisably. The novel is 799th on thegreatestbooks.org's list and has some 34,000 Goodreads ratings. The photo shows Katha. The pin is the town",
        "缅甸北部实皆省伊洛瓦底江边的小城。还没改名乔治·奥威尔的埃里克·布莱尔 1922 到 1927 年在缅甸当印度帝国警察，杰沙是他最后的驻地。他的第一部小说《缅甸岁月》（1934）发生在以杰沙为原型的县城皎达；因为出版商担心书里的小城和人物写得太容易认出来，这本书先在美国出版。这部小说在 thegreatestbooks.org 排第 799，Goodreads 上有约 3.4 万人评分。照片是杰沙。图钉标在城里"),
    b.ORIG("mm-mandalay-palace", "Mandalay Palace", "曼德勒王宫", *C("mm-mandalay-palace"),
        "Royal palace of the last Burmese kings, inside a moated, walled square in the centre of Mandalay; what stands today is a reconstruction. In November 1885 British troops took Mandalay, and King Thebaw and Queen Supayalat were sent into exile in India. Amitav Ghosh's novel The Glass Palace (2000) opens here on those days. It has some 29,000 Goodreads ratings and no second line of evidence; Myanmar has no national list, so it is taken as a recognised classic. The photo shows the palace. The pin is the palace",
        "缅甸末代王朝的王宫，在曼德勒市中心一座有护城河和城墙围着的方城里；如今看到的是重建的。1885 年 11 月英军攻占曼德勒，锡袍王和素帕雅叻王后被流放到印度。阿米塔夫·高希的小说《玻璃宫殿》（2000）就从这几天写起。这本书在 Goodreads 上有约 2.9 万人评分，没有第二项证据；缅甸没有本国名单，所以作为公认的经典破例收入。照片是这座王宫。图钉标在王宫"),
    b.ORIG("mm-mawlamyinegyun", "Mawlamyinegyun (Moulmeingyun)", "毛淡棉江（毛淡棉均）", *C("mm-mawlamyinegyun"),
        "Small town in the rice country of the Ayeyarwady delta. Journal Kyaw Ma Ma Lay (1917-1982), born in the delta, was a journalist and one of the foremost Burmese writers of the 20th century; with her husband she founded the newspaper Journal Kyaw in 1939, and she wrote nearly 20 books. Her novel Not Out of Hate (1955), set in Moulmeingyun from 1939 to 1942, was hugely popular in Burma and in 1991 became the first Burmese novel translated into English and published outside the country. Myanmar has no national list, so it is taken as a recognised classic. The photo shows wooden boats at a village jetty among the mangroves of the delta. The pin is the town",
        "伊洛瓦底三角洲稻米产区里的小城。杂志玛玛蕾（1917—1982）生在三角洲，是记者，也是 20 世纪缅甸最重要的作家之一；1939 年她和丈夫一起创办了《杂志报》，一生写了近 20 本书。她的小说《不是出于恨》（1955）故事发生在 1939 到 1942 年的毛淡棉江，在缅甸极受欢迎；1991 年，它成了第一部译成英文、在缅甸以外出版的缅甸小说。缅甸没有本国名单，所以作为公认的经典破例收入。照片是三角洲红树林里一个村子码头边的木船。图钉标在城里"),
    b.ORIG("mm-mawlamyine", "Mawlamyine (Moulmein)", "毛淡棉", *C("mm-mawlamyine"),
        "Port city at the mouth of the Thanlwin (Salween), capital of Mon State, with the Kyaikthanlan Pagoda on the ridge above the town. Orwell was posted here as a police officer in 1926, and his essay Shooting an Elephant (1936), with some 13,000 Goodreads ratings, is set in Moulmein. Rudyard Kipling's poem Mandalay (1890), collected in Barrack-Room Ballads (1892), opens by the 'old Moulmein Pagoda', and Kipling is believed to have had the Kyaikthanlan Pagoda in mind. Myanmar has no national list, so both are taken as recognised classics. The town's own coordinates fall just outside the map's simplified coastline, so the pin is Mawlamyine University, on the edge of the town. The photo shows the Kyaikthanlan Pagoda",
        "萨尔温江（丹伦江）入海口的港城，孟邦首府，城边山脊上是吉谭兰佛塔。奥威尔 1926 年在这里当警官，他的散文《射象》（1936）就发生在毛淡棉，Goodreads 上有约 1.3 万人评分。鲁德亚德·吉卜林的诗《曼德勒》（1890）收在《营房谣》（1892）里，开头写的就是“毛淡棉的老佛塔”，一般认为吉卜林写的是吉谭兰佛塔。缅甸没有本国名单，所以这两部作品都作为公认的经典破例收入。城市本身的坐标落在地图简化过的海岸线外面一点，所以图钉标在城边的毛淡棉大学。照片是吉谭兰佛塔"),
    b.PIL("mm-yangon", "Yangon: Pablo Neruda's Rangoon", "仰光：聂鲁达的仰光", *C("mm-yangon"),
        "Myanmar's largest city and former capital, on the Yangon River, still lined with colonial buildings from the years when it was Rangoon. In 1927 Pablo Neruda, then 23, arrived here as Chile's honorary consul, a post that paid nothing; poor and lonely, he stayed until he was moved to Ceylon in 1928. He wrote the poems of the first Residence on Earth during his years in Asia, and two of them, Widower's Tango and Josie Bliss, came out of his affair in Rangoon with a Burmese woman who called herself Josie Bliss. The photo shows colonial Yangon. The pin is the city",
        "缅甸最大的城市、从前的首都，在仰光河边，街上还留着它叫 Rangoon 那些年的殖民时代建筑。1927 年，23 岁的巴勃罗·聂鲁达来这里当智利的名誉领事，这个职位没有薪水；他穷困又孤独，一直待到 1928 年被调往锡兰。《大地上的居所》第一部的诗是他在亚洲那几年写的，其中《鳏夫的探戈》和《乔西·布利斯》两首，来自他在仰光和一个自称乔西·布利斯的缅甸女子的恋情。照片是殖民时代的仰光。图钉标在城里",
        ["residence-on-earth"]),
]

lines = [
    b.S("mm-bd-1", "burmese-days", "mm-katha", "The novel as a whole", "全书",
        "Kyauktada, Upper Burma, 1926. John Flory, a timber merchant in his mid-thirties with a disfiguring birthmark, despises the bigotry of the town's small European Club but cannot break with it. His friend Dr Veraswami, the Indian civil surgeon, hopes to be elected its first non-white member, while U Po Kyin, the corrupt sub-divisional magistrate, schemes to ruin the doctor and win the seat himself. When Elizabeth Lackersteen arrives, Flory hopes to marry her, but she prefers the young military police officer Verrall. Verrall leaves without a word, and Elizabeth turns back to Flory, until U Po Kyin pays Flory's former Burmese mistress to make a scene in church. Disgraced and rejected, Flory shoots himself.",
        "1926 年，上缅甸的皎达。三十多岁、脸上有块难看胎记的木材商约翰·弗洛里，看不起镇上那个小小的欧洲人俱乐部里的偏见，却又离不开它。他的朋友、印度籍的维拉斯瓦米医生希望成为俱乐部第一个非白人会员，而贪腐的县法官吴波金一心要搞垮医生，自己拿到这个位子。伊丽莎白·莱克斯廷来了，弗洛里想娶她，她却更喜欢年轻的宪兵军官维拉尔。维拉尔不辞而别，伊丽莎白又回到弗洛里身边，直到吴波金花钱让弗洛里从前的缅甸情妇在教堂里大闹一场。名声扫地、又被拒绝的弗洛里开枪自杀。",
        ["Kyauktada"], ["皎达"], "https://en.wikipedia.org/wiki/Burmese_Days ; https://www.penguin.co.uk/books/57276/burmese-days-by-george-orwell-note-on-the-text-by-peter-davison/9780141185378 ; https://www.orwellfoundation.com/?p=1265 ; https://www.ebsco.com/research-starters/literature-and-writing/burmese-days-george-orwell"),
    b.S("mm-gp-1", "the-glass-palace", "mm-mandalay-palace", "Part One, Mandalay", "第一部，曼德勒",
        "November 1885: Rajkumar, an eleven-year-old orphan from India, works at Ma Cho's food stall in the shadow of the palace when British guns are heard on the river. As the royal family is led away and crowds of looters pour into the palace, he glimpses Dolly, a young maid to the princesses, and never forgets her. King Thebaw's household is sent into exile at Ratnagiri on India's west coast. Through Saya John, a teak merchant, Rajkumar learns the timber trade and makes a fortune; years later he goes to Ratnagiri, finds Dolly and marries her. The novel then follows their families through Burma, India and Malaya across the 20th century.",
        "1885 年 11 月，从印度来的十一岁孤儿拉杰库马尔在王宫脚下玛桥的小吃摊上干活，这时江上传来了英军的炮声。王室被押走，抢掠的人群涌进王宫，他瞥见了公主们年轻的侍女多莉，从此再也忘不了她。锡袍王一家被流放到印度西海岸的勒德纳吉里。拉杰库马尔跟着柚木商人萨亚·约翰学会了木材生意，发了大财；多年以后，他去勒德纳吉里找到多莉，娶了她。小说接着跟随两家人，穿过整个 20 世纪的缅甸、印度和马来亚。",
        ["Rajkumar"], ["拉杰库马尔"], "https://en.wikipedia.org/wiki/The_Glass_Palace ; https://www.nybooks.com/articles/2001/03/08/the-road-from-mandalay/ ; https://www.supersummary.com/the-glass-palace/summary/ ; https://bookpage.com/?p=112950 ; https://www.csmonitor.com/2001/0208/p20s1.html"),
    b.S("mm-nh-1", "not-out-of-hate", "mm-mawlamyinegyun", "The novel as a whole", "全书",
        "Moulmeingyun, in the Irrawaddy delta, from 1939. Way Way, the educated daughter of a rice dealer, keeps her father's accounts and enjoys the work. U Saw Han, a thoroughly Westernised Burmese who barely speaks his own language, arrives as the new agent of the British rice brokers Bullock Brothers, and they soon marry. Out of love rather than hate, he decides everything for her: what she wears, what she eats, Western food and milk in place of the Burmese dishes she craves, Western medicine in place of the remedies she trusts. Her brother Ko Nay U joins the anti-colonial agitation. When her father lies dying in Rangoon, Saw Han will not let her go, and she arrives only for the funeral.",
        "1939 年起，伊洛瓦底三角洲的毛淡棉江。米商的女儿薇薇受过教育，替父亲记账，也喜欢这份工作。彻底西化、连缅语都说不好的缅甸人吴苏汉来到镇上，当英国米商布洛克兄弟公司的新代理人，两人很快结了婚。不是出于恨而是出于爱，他替她决定一切：穿什么、吃什么——用西餐和牛奶代替她想吃的缅甸饭菜，用西药代替她信得过的偏方。她的哥哥哥奈乌投身反殖民运动。父亲在仰光病危，苏汉不让她去，她赶到时只赶上了葬礼。",
        ["Moulmeingyun"], ["毛淡棉江"], "https://www.themodernnovel.org/?p=1988 ; https://muse.jhu.edu/book/99369 ; https://so06.tci-thaijo.org/index.php/pub_jss/article/download/158242/114628/433485 ; https://complete-review.com/reviews/burma/mamalay.htm ; https://en.wikipedia.org/wiki/Journal_Kyaw_Ma_Ma_Lay"),
    b.S("mm-se-1", "shooting-an-elephant", "mm-mawlamyine", "The essay as a whole", "全篇",
        "In Moulmein the narrator, the town's sub-divisional police officer, is hated as a European and jeered at in the streets, though he has already come to hate the empire he serves. One morning he is called out because a tame elephant in musth has broken loose, wrecked the bazaar and killed a labourer. He sends for an elephant rifle and finds the animal peacefully eating grass in a paddy field. He does not want to shoot it, but a crowd of thousands has followed him and expects it, and he will not be laughed at; so he fires, and the elephant takes a long time to die. He draws the lesson that a ruler must act as the ruled expect, and so loses his own freedom.",
        "在毛淡棉，当县警官的叙述者作为欧洲人遭人憎恨，走在街上常被嘲弄，尽管他自己已经开始憎恨他所效力的帝国。一天早上，他被叫了出去：一头发情的家养大象挣脱了，捣毁了集市，还踩死了一个苦力。他派人取来猎象枪，却发现大象正在稻田里安静地吃草。他不想开枪，可身后跟来了成千上万的人，都等着看他开枪，他不愿被人笑话，于是开了枪，大象过了很久才死去。他由此明白：统治者只能按被统治者的期待行事，也就失去了自己的自由。",
        ["Moulmein"], ["毛淡棉"], "https://en.wikipedia.org/wiki/Shooting_an_Elephant ; https://www.litcharts.com/lit/shooting-an-elephant/summary-and-analysis ; https://interestingliterature.com/2021/03/george-orwell-shooting-an-elephant-summary-analysis/ ; https://www.encyclopedia.com/arts/culture-magazines/shooting-elephant ; https://www.ebsco.com/research-starters/literature-and-writing/shooting-elephant-george-orwell"),
    b.S("mm-brb-1", "barrack-room-ballads", "mm-mawlamyine", "Mandalay", "《曼德勒》",
        "In the soldiers' own Cockney speech, a former British private, back in grey, rainy London, remembers a Burmese girl who waited for him by the old Moulmein Pagoda, looking out to sea, and who shared her name with King Thebaw's queen. He hears the temple bells calling him back, and longs to be east of Suez again, on the road to Mandalay. Kipling wrote the poem in 1890, the year after passing through Moulmein on his way from India to England, and later said that on the pagoda steps he had eyes only for a Burmese girl.",
        "用士兵们自己的伦敦土腔，一个退了役的英国大兵在阴雨灰暗的伦敦，想起了一个缅甸姑娘：她曾在毛淡棉的老佛塔旁望着大海等他，名字和锡袍王的王后一样。他听见寺庙的钟声在召唤他回去，渴望再到苏伊士以东，走在去曼德勒的路上。吉卜林 1890 年写下这首诗，前一年他从印度回英国，途经毛淡棉；他后来说，在佛塔的台阶上，他眼里只有一个缅甸姑娘。",
        ["Moulmein Pagoda"], ["毛淡棉的老佛塔"], "https://en.wikipedia.org/wiki/Mandalay_(poem) ; https://www.kiplingsociety.co.uk/readers-guide/rg_mandalay1.htm ; https://en.wikipedia.org/wiki/Kyaikthanlan_Pagoda ; https://www.gutenberg.org/ebooks/2819"),
    b.S("mm-roe-1", "residence-on-earth", "mm-yangon", "Widower's Tango and Josie Bliss", "《鳏夫的探戈》和《乔西·布利斯》",
        "In 1927 Neruda arrived in Rangoon as Chile's unpaid honorary consul, and the isolation of his years in Asia runs through the dark, surreal poems of the first Residence on Earth. In Rangoon he took as his lover a Burmese woman who called herself Josie Bliss, worked as a typist and wore English clothes. Her love turned into a jealousy that grew threatening. When a cable moved him to Ceylon in 1928 he left, and in Widower's Tango the poet, now far off, speaks to the abandoned woman. She would return in his poetry for the rest of his life.",
        "1927 年，聂鲁达来到仰光，当不领薪水的智利名誉领事；他在亚洲那几年的孤独，贯穿了《大地上的居所》第一部里那些幽暗、超现实的诗。在仰光，他和一个自称乔西·布利斯的缅甸女子成了恋人，她当打字员，穿英式衣服。她的爱变成了越来越吓人的嫉妒。1928 年一封电报把他调往锡兰，他离开了；在《鳏夫的探戈》里，远去的诗人对这个被抛下的女人说话。此后终其一生，她一再回到他的诗里。",
        ["Rangoon"], ["仰光"], "https://www.britannica.com/biography/Pablo-Neruda ; https://lithub.com/pablo-nerudas-life-as-a-struggling-poet-in-sri-lanka/ ; https://www.irrawaddy.com/culture/nerudas-burmese-days.html ; https://www.gale.com/intl/databases-explored/literature/pablo-neruda ; https://revistas.upr.edu/index.php/reh/article/download/19941/17421/21896"),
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

HEAD = "// Myanmar, hand-written content (tools/content/batches/add_mm1.py, 2026-12-03).\n"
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
