"""12-03: Bangladesh (tools/selection/bd.md; the reader chose on 12-01 to open the countries not yet covered, the great
literatures first, 5 to 10 books each, and on 12-03 that fewer is fine where few books qualify). No Bangladeshi national
list was found and no book set here has two lines of evidence, so the four new books are taken as recognised classics
(the 12-02 rule): Nasrin's Lajja, Manik Bandopadhyay's Padma Nadir Majhi, Syed Waliullah's Lalsalu and Rokeya Sakhawat
Hossain's Sultana's Dream. Three books already in the atlas get places here: Ghosh's The Shadow Lines (Dhaka, 1964),
Rushdie's Midnight's Children (the Sundarbans, 1971) and Tagore's Gitanjali (translated at Shilaidaha in 1912).
Places, with the reason for each:
- Dhaka: Lajja and the climax of The Shadow Lines.
- The Padma: Padma Nadir Majhi's invented village of Ketupur stands on its bank.
- Mymensingh (real-life model): the red-cloth shrine that inspired Lalsalu.
- Pairaband (author's place): Begum Rokeya's birthplace; no coordinates are published, so the pin is Mithapukur upazila.
- Shilaidaha (author's place): Tagore's estate house, where he began translating Gitanjali.
- The Sundarbans: Saleem's flight in Midnight's Children; the pin is in the Bangladeshi part of the forest.
The map (data/bd/geo.js) is Natural Earth admin-1 (7 divisions; Mymensingh Division, created in 2015, is still inside
Dhaka), which matches Bangladesh's outline in the China view.
Usage: python3 -I tools/content/batches/add_bd1.py <app_dir> tools/content/batches/coords/add_bd1.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-03"
W = "https://en.wikipedia.org/wiki/"
b.init(APP, "", "bd", DATE)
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
    BK("lajja", "Lajja (Shame)", "羞耻", "লজ্জা", "Taslima Nasrin", "塔斯利玛·纳斯林", "1993", "bn", False, ["Shame", "Suranjan", "Sudhamoy Dutta", "Maya", "Babri Masjid"]),
    BK("padma-nadir-majhi", "Padma Nadir Majhi (The Boatman of the Padma)", "帕德玛河上的船夫", "পদ্মা নদীর মাঝি", "Manik Bandopadhyay", "马尼克·邦多巴泰", "1936", "bn", False, ["The Boatman of the Padma", "Kuber", "Ketupur", "Hossain Mia", "Moynadwip"]),
    BK("lalsalu", "Lalsalu (Tree Without Roots)", "红布", "লালসালু", "Syed Waliullah", "赛义德·瓦利乌拉", "1948", "bn", False, ["Tree Without Roots", "Lal Shalu", "Majid", "Mahabbatnagar", "Jamila"]),
    BK("sultanas-dream", "Sultana's Dream", "苏尔塔娜之梦", None, "Rokeya Sakhawat Hossain", "罗基娅·萨哈瓦特·侯赛因", "1905", "en", True, ["Begum Rokeya", "Ladyland", "Sister Sara"]),
]
OLD = ["the-shadow-lines", "midnights-children", "gitanjali"]

places = [
    b.ORIG("bd-dhaka", "Dhaka", "达卡", *C("bd-dhaka"),
        "Capital of Bangladesh, on the Buriganga River, and the capital of East Pakistan from 1947 to 1971. Amitav Ghosh, who lived in Dhaka as a child in the 1960s when his father was posted there, set the climax of The Shadow Lines (1988), winner of the Sahitya Akademi Award, in the anti-Hindu riots that swept the city in 1964. Taslima Nasrin's Lajja (1993), set in Dhaka in the days after the Babri Masjid was demolished in India in December 1992, was banned by the Bangladeshi government six months after it appeared, and Nasrin, threatened with death, was driven into exile. Bangladesh has no national list, so Lajja is taken as a recognised classic. The photo shows the city. The pin is the city",
        "孟加拉国首都，在布里甘加河边，1947 到 1971 年是东巴基斯坦的首府。阿米塔夫·高希小时候在 20 世纪 60 年代随派驻这里的父亲住过达卡，他获印度文学院奖的《阴影线》（1988）把高潮放在 1964 年席卷这座城市的反印度教徒骚乱里。塔斯利玛·纳斯林的《羞耻》（1993）写的是 1992 年 12 月印度巴布里清真寺被拆毁后几天里的达卡；书出版半年就被孟加拉国政府查禁，纳斯林受到死亡威胁，被迫流亡。孟加拉国没有本国名单，所以《羞耻》作为公认的经典破例收入。照片是这座城市。图钉标在城里"),
    b.ORIG("bd-padma", "The Padma River", "帕德玛河", *C("bd-padma"),
        "Main channel of the Ganges in Bangladesh, wide, shifting and prone to floods, famous for its hilsa fish. Manik Bandopadhyay's Padma Nadir Majhi (1936), a classic of Bengali literature, follows the poor fishermen of Ketupur, an invented village on its bank; Goutam Ghose filmed it in 1993 as an Indian and Bangladeshi co-production. Ketupur is not on the map, so the pin is the river itself, at Wikidata's point for the Padma. Bangladesh has no national list, so the novel is taken as a recognised classic. The photo shows the Padma. The pin is the river",
        "恒河在孟加拉国境内的主河道，宽阔、多变、常泛洪水，以出产鲥鱼闻名。马尼克·邦多巴泰的《帕德玛河上的船夫》（1936）是孟加拉语文学的经典，写河岸上一个虚构的村子凯图普尔里的穷苦渔民；1993 年高塔姆·戈斯把它拍成了印度和孟加拉国合拍的电影。地图上没有凯图普尔，所以图钉标在河上，用的是维基数据给帕德玛河标的点。孟加拉国没有本国名单，所以这部小说作为公认的经典破例收入。照片是帕德玛河。图钉标在河上"),
    b.PROTO("bd-mymensingh", "Mymensingh: the shrine behind Lalsalu", "迈门辛：《红布》背后的圣墓", *C("bd-mymensingh"),
        "City on the old course of the Brahmaputra in northern Bangladesh. Syed Waliullah (1922-1971), born in Chittagong, drew his first novel, Lalsalu (1948), from a shrine draped in red cloth that he often passed while he lived in Mymensingh. The novel, which he later rewrote in English as Tree Without Roots (1967), became a classic of Bangladeshi fiction and was filmed in 2001. Bangladesh has no national list, so it is taken as a recognised classic. The photo shows Mymensingh. The pin is the city",
        "孟加拉国北部老布拉马普特拉河边的城市。生在吉大港的赛义德·瓦利乌拉（1922—1971）的第一部小说《红布》（1948），灵感来自他住在迈门辛时常常经过的一座盖着红布的圣墓。他后来亲自把这部小说改写成英文《无根之树》（1967）；它成了孟加拉国小说的经典，2001 年拍成了电影。孟加拉国没有本国名单，所以作为公认的经典破例收入。照片是迈门辛。图钉标在城里"),
    b.PIL("bd-pairaband", "Pairaband: Begum Rokeya's birthplace", "派拉班德：罗基娅的出生地", *C("bd-pairaband"),
        "Village in Mithapukur upazila of Rangpur District in northern Bangladesh, where Rokeya Sakhawat Hossain, known as Begum Rokeya, was born in 1880 into a family of Muslim landowners. Denied formal schooling as a girl, she learned English and Bengali at home, and in 1911 founded the Sakhawat Memorial Girls' School in Calcutta. In 1905 she wrote Sultana's Dream, an early feminist utopia, in English, and it appeared in The Indian Ladies' Magazine of Madras. Pairaband has no published coordinates, so the pin is Wikidata's point for Mithapukur upazila. Bangladesh has no national list, so the story is taken as a recognised classic. No freely licensed photo of the village was found, so the photo shows paddy fields in Dinajpur District, next to Rangpur. The pin is the upazila",
        "孟加拉国北部朗布尔县米塔普库尔乡的村子，以“罗基娅夫人”闻名的罗基娅·萨哈瓦特·侯赛因 1880 年生在这里一个穆斯林地主家庭。女孩不许上学，她在家里学会了英文和孟加拉文，1911 年在加尔各答创办了萨哈瓦特纪念女子学校。1905 年她用英文写了早期的女性主义乌托邦《苏尔塔娜之梦》，发表在马德拉斯的《印度妇女杂志》上。派拉班德没有公开的坐标，所以图钉标在维基数据给米塔普库尔乡标的点上。孟加拉国没有本国名单，所以这篇小说作为公认的经典破例收入。没有找到这个村子可以自由使用的照片，所以照片是朗布尔旁边迪纳杰布尔县的稻田。图钉标在乡里",
        ["sultanas-dream"]),
    b.PIL("bd-shilaidaha", "Shilaidaha Kuthibari: Tagore's estate house", "希莱达哈庄园：泰戈尔的乡居", *C("bd-shilaidaha"),
        "Village in Kumarkhali upazila of Kushtia District, near the Padma, where the Tagore family had an estate and a country house, the Kuthibari, now a museum. Rabindranath Tagore came here to manage the family estates and wrote many of his poems and songs here. In 1912, too ill to sail for Europe as planned, he stayed at Shilaidaha to recover and began translating the poems of Gitanjali into English; the translations appeared in London that November and won him the Nobel Prize in Literature in 1913. The photo shows the Kuthibari. The pin is the village",
        "库什蒂亚县库马尔卡利乡的村子，靠近帕德玛河，泰戈尔家族在这里有庄园和一座乡间宅邸，如今是博物馆。罗宾德拉纳特·泰戈尔来这里打理家族庄园，许多诗和歌都写于此地。1912 年他病得无法按计划启程去欧洲，便留在希莱达哈休养，开始把《吉檀迦利》的诗译成英文；译本当年 11 月在伦敦出版，让他获得了 1913 年诺贝尔文学奖。照片是这座宅邸。图钉标在村里",
        ["gitanjali"]),
    b.ORIG("bd-sundarbans", "The Sundarbans", "孙德尔本斯", *C("bd-sundarbans"),
        "The world's largest mangrove forest, in the delta of the Ganges, Brahmaputra and Meghna, shared by Bangladesh and India and home to the Bengal tiger; its Bangladeshi part is a UNESCO World Heritage Site. In Salman Rushdie's Midnight's Children (1981), winner of the Booker Prize, Saleem Sinai, serving with the Pakistani army in the 1971 war, flees into the Sundarbans with three young soldiers. The pin is Wikidata's point for the Sundarbans East Wildlife Sanctuary, in the Bangladeshi part of the forest. The photo shows the mangroves at Karamjal, in the Bangladeshi Sundarbans. The pin is the forest",
        "世界上最大的红树林，在恒河、布拉马普特拉河和梅克纳河的三角洲上，由孟加拉国和印度共有，是孟加拉虎的家园；孟加拉国境内的部分是联合国教科文组织世界遗产。在获布克奖的萨尔曼·鲁西迪《午夜之子》（1981）里，1971 年战争中在巴基斯坦军队服役的萨利姆·西奈，和三个少年兵一起逃进了孙德尔本斯。图钉标在维基数据给孙德尔本斯东野生动物保护区标的点上，在森林的孟加拉国部分。照片是孟加拉国一侧卡拉姆贾尔的红树林。图钉标在森林里"),
]

lines = [
    b.S("bd-lj-1", "lajja", "bd-dhaka", "The novel as a whole", "全书",
        "Over thirteen days in December 1992, after Hindu zealots tear down the Babri Masjid in Ayodhya, Muslim mobs in Bangladesh turn on their Hindu neighbours. In Dhaka the Duttas, a Hindu family, wait in fear: Sudhamoy, the father, still believes his homeland will not fail him, and his wife Kironmoyee and their daughter Maya look to the son, Suranjan, to find them a safe shelter. But Suranjan, a left-wing activist who has long rejected religion, cannot bring himself to act; he drifts through the streets in a daze as temples burn, while even his own comrades take it for granted that he, a Hindu, should keep out of sight.",
        "1992 年 12 月，印度教狂热分子在阿约提亚拆毁了巴布里清真寺，此后十三天里，孟加拉国的穆斯林暴徒转而攻击身边的印度教邻居。在达卡，印度教徒达塔一家在恐惧中等待：父亲苏达莫依仍然相信祖国不会辜负他，妻子基龙莫伊和女儿玛雅指望儿子苏兰詹找个安全的地方避一避。可早已摒弃宗教的左派活动分子苏兰詹怎么也行动不起来；寺庙在燃烧，他恍惚地在街上游荡，连他自己的同志都想当然地认为，他这个印度教徒该躲起来别露面。",
        ["Dhaka"], ["达卡"], "https://en.wikipedia.org/wiki/Lajja_(novel) ; https://www.librarything.com/work/939331 ; http://peacemagazine.org/archive/v12n1p28.htm ; https://penguin.co.in/?p=73698 ; https://www.refworld.org/docid/469f3869c.html"),
    b.S("bd-sl-1", "the-shadow-lines", "bd-dhaka", "Part Two, Coming Home", "第二部，回家",
        "The narrator's grandmother, Tha'mma, grew up in a big family house in old Dhaka that her father and his brother split in two with a wall running through doorways and lavatories. In 1964, now living in Calcutta, she flies back to Dhaka, which has become a foreign city in East Pakistan, to bring her aged uncle, Jethamoshai, home to India. With her go her nephew Tridib and May, the English woman he loves. Riots break out in Dhaka, and when a mob falls on them in the street, Tridib is killed going to May's rescue, and Jethamoshai dies with him, a death the narrator pieces together only years later.",
        "讲述者的祖母塔玛在老达卡一座大宅子里长大；她的父亲和伯父用一堵墙把房子一分为二，墙穿过门洞，连厕所也隔开了。1964 年，已经住在加尔各答的她飞回达卡——这座城市如今在东巴基斯坦，成了异国——要把年迈的伯父杰塔莫沙伊接回印度。同行的有她的侄子特里迪布和他所爱的英国女子梅。骚乱在达卡爆发；暴徒在街上扑向他们时，特里迪布为了救梅被杀害，杰塔莫沙伊也和他一起死去——这场死亡，讲述者多年后才拼凑出来。",
        ["Dhaka"], ["达卡"], "https://en.wikipedia.org/wiki/The_Shadow_Lines ; https://www.litcharts.com/lit/the-shadow-lines/2-coming-home ; https://deh.ulab.edu.bd/sites/default/files/Crossings_vol4-5_Wadud.pdf ; https://zenodo.org/records/3633282/files/Jan%202020%209.%20Nadia.pdf"),
    b.S("bd-pm-1", "padma-nadir-majhi", "bd-padma", "The novel as a whole", "全书",
        "Kuber is a poor fisherman of Ketupur, a village of fishermen and boatmen on the Padma, the river that feeds them and floods them in turn; as he tells his wife, the Padma gives a lot but takes a lot. When a storm wrecks the village, the trader Hossain Mia offers help, and with it his vision of Moynadwip, an island in the river where he is building a new settlement free of the old village's humiliations. Kuber resists, torn by his longing for his wife's sister Kapila, until a false charge of theft leaves him no choice, and in the end he sets out for Hossain Mia's island.",
        "库贝尔是凯图普尔的穷渔夫；这个渔民和船夫的村子在帕德玛河边，河养活他们，也一次次淹没他们——他对妻子说，帕德玛给得多，拿走的也多。一场风暴毁了村子，商人侯赛因·米亚伸出援手，也带来了他的梦想：河中的莫伊纳岛，他要在那里建一个没有旧村种种屈辱的新聚落。库贝尔一直抗拒，又为对妻妹卡皮拉的渴望所苦，直到一桩冤枉的偷窃罪名让他别无选择，最后他动身去了侯赛因·米亚的岛。",
        ["Padma"], ["帕德玛"], "https://indiannovelscollective.com/?p=970 ; https://www.revlox.com/literature/hossain-mia-padma-nadir-majhi-character-analysis/ ; https://cavac.at/cavacopedia/Padma%20Nadir%20Majhi ; https://thedreamingmachine.com/manik-bandyopadhyays-padmanodir-majhi-and-gabriel-garcia-marquez-cien-anos-de-soledad-a-comparative-study-of-their-towering-contributions-to-literature-razu-alauddin ; https://www.thedailystar.net/node/3010491"),
    b.S("bd-ls-1", "lalsalu", "bd-mymensingh", "The novel as a whole", "全书",
        "Majid, a rootless man in search of a place to settle, arrives in the village of Mahabbatnagar and declares that a neglected old grave on its edge is the tomb of a saint. The villagers rebuild the grave as a shrine draped in red cloth, the lalsalu of the title, and build Majid a house beside it. Through the shrine and his religious authority he grows rich and powerful, marries the obedient widow Rahima and then a young second wife, Jamila, and crushes anyone who threatens his hold, from a rival holy man to a villager who wants to open a school. Only Jamila defies him, and he has her tied up beside the shrine.",
        "想找个地方落脚的无根之人马吉德来到马哈巴特纳加尔村，宣称村边一座荒废的旧坟是一位圣人之墓。村民把坟修成盖着红布——书名里的“红布”——的圣墓，又在旁边给马吉德盖了房子。靠着圣墓和宗教权威，他变得富有又有权势，娶了顺从的寡妇拉希玛，又娶了年轻的二房贾米拉，并压制一切威胁他地位的人，从对手的圣人到想办学校的村民。只有贾米拉违抗他，他便叫人把她绑在圣墓旁边。",
        ["lalsalu"], ["红布"], "https://en.wikipedia.org/wiki/Lalsalu ; https://en.banglapedia.org/index.php/Lalsalu ; https://www.thedailystar.net/opinion/focus/news/controversy-classic-lal-shalu-after-75-years-3726976 ; https://www.thedailystar.net/node/1623145 ; https://en.wikipedia.org/wiki/Syed_Waliullah"),
    b.S("bd-sd-1", "sultanas-dream", "bd-pairaband", "The story as a whole", "全篇",
        "Sultana, a woman who lives in purdah, dozes off in her easy chair and finds herself walking with Sister Sara through Ladyland, a peaceful, scientific country where the roles are reversed: the women run everything, and the men are kept indoors in the mardana. Sister Sara explains how it came about. When an enemy army invaded and the men failed to stop it, the women scientists of the universities drove it off with concentrated heat from the sun, and the men agreed to stay at home. In Ladyland there is no crime, cooking and farming are done by solar power and electricity, and the work of the day takes two hours. Then Sultana wakes up in her chair.",
        "住在深闺里的苏尔塔娜在安乐椅上打了个盹，醒来发现自己正和萨拉姐姐一起走在“女儿国”里：那是一个和平、讲科学的国度，男女角色颠倒——女人管理一切，男人被关在家里的男宅中。萨拉姐姐讲了缘由：敌军入侵，男人们抵挡不住，大学里的女科学家用聚集起来的太阳热把敌人打退，男人们便同意待在家里。女儿国里没有犯罪，做饭、种地都靠太阳能和电，一天的工作两个小时就做完。然后苏尔塔娜在椅子上醒了过来。",
        ["Ladyland"], ["女儿国"], "https://en.wikipedia.org/wiki/Sultana%27s_Dream ; https://en.wikisource.org/wiki/Sultana%27s_Dream ; https://thereader.mitpress.mit.edu/the-brilliant-vision-of-rokeya-sakhawat-hossains-sultanas-dream/ ; https://sf-encyclopedia.com/entry/hossain_rokeya_sakhawat ; https://www.dawn.com/news/1072250"),
    b.S("bd-gj-1", "gitanjali", "bd-shilaidaha", "The English Gitanjali (1912)", "英文版《吉檀迦利》（1912）",
        "Song Offerings, the English Gitanjali, gathers 103 prose poems that Tagore translated himself from several of his Bengali collections, more than half of them from the Bengali Gitanjali of 1910. He began the work in the quiet of Shilaidaha in 1912, while recovering from illness, and carried on during the voyage to England, where W. B. Yeats read the manuscript and wrote the introduction. The poems are addressed to a God sought in the ordinary world, in labour, in nature and in the poor; the book was published by the India Society in London in November 1912, and the next year Tagore became the first non-European to win the Nobel Prize in Literature.",
        "《献歌》，也就是英文版《吉檀迦利》，收了泰戈尔亲自从他几部孟加拉文诗集里译出的 103 首散文诗，一半以上出自 1910 年的孟加拉文《吉檀迦利》。1912 年他在希莱达哈养病时，在宁静中开始了翻译，在去英国的船上继续；在英国，叶芝读了手稿，并为它写了序。这些诗献给一位要在寻常世界里、在劳作中、在自然里和穷人中间寻找的神；1912 年 11 月，这本书由伦敦的印度学会出版，第二年泰戈尔成为第一位获得诺贝尔文学奖的非欧洲人。",
        ["Shilaidaha"], ["希莱达哈"], "https://en.wikipedia.org/wiki/Gitanjali ; https://en.wikipedia.org/wiki/Song_Offerings ; https://www.thedailystar.net/literature/tagore-gitanjali-and-the-nobel-1575010 ; https://scotstagore.org/announcement/tours-of-north-bengal-and-orissa-estates/ ; https://en.wikipedia.org/wiki/Shilaidaha"),
    b.S("bd-mc-1", "midnights-children", "bd-sundarbans", "Book Three, In the Sundarbans", "第三部，《在孙德尔本斯》",
        "Saleem, who has lost his memory and his name and serves the Pakistani army in 1971 as a human tracker dog, the 'buddha', is sent with three boy soldiers, Ayooba, Farooq and Shaheed, into the war in East Pakistan. Running from the war, they paddle into the Sundarbans, and the jungle swallows them: rain that never stops, voices and visions, and a crumbling temple where strange things happen to them. Saleem recovers his past, though not his name. At last a great wave, which no record notes, washes their boat out of the forest, and in a deserted village a sniper's bullet kills Ayooba as he stoops to comfort Saleem.",
        "失去记忆和名字的萨利姆，1971 年在巴基斯坦军队里当“人形追踪犬”，被叫作“佛陀”；他和三个少年兵阿尤巴、法鲁克、沙希德一起被派去东巴基斯坦打仗。为了逃离战争，他们划船进了孙德尔本斯，丛林吞没了他们：下个不停的雨、各种声音和幻象，还有一座残破的神庙，在那里他们遇上了种种怪事。萨利姆找回了自己的过去，却仍想不起名字。最后，一场没有任何记载的大浪把他们的船冲出森林；在一个空无一人的村子里，阿尤巴俯身安慰萨利姆时，被狙击手一枪打死。",
        ["Sundarbans"], ["孙德尔本斯"], "https://www.litcharts.com/lit/midnight-s-children/book-3-in-the-sundarbans ; https://www.sparknotes.com/lit/midnightschildren/section13/ ; https://www.litcharts.com/lit/midnight-s-children/book-3-the-buddha ; https://www.ebsco.com/research-starters/literature-and-writing/midnights-children-salman-rushdie"),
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

HEAD = "// Bangladesh, hand-written content (tools/content/batches/add_bd1.py, 2026-12-03).\n"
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
