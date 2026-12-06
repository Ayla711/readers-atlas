"""12-05: excerpts for the German books that had none (the reader asked 12-05 to fill the books with no excerpts, the
biggest gaps first, translated and marked draft). Public-domain books: a passage cut from a downloaded text (Project
Gutenberg or German Wikisource, never typed); German passages keep the original with our own English and Chinese
(translation "own"), English ones keep the English with our Chinese. Books still in copyright, and public-domain books
with no usable text here: a scene note in our own words in both languages (kind: scene), checked against the Wikipedia
article given in fact_source. All status draft. Effi Briest, The Magic Mountain and Nathan the Wise have no place in
Germany yet and are left out.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_de_1205.py"""
import os, sys, re
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); import batchlib as b
ROOT = os.getcwd()
b.init(ROOT, os.path.join(ROOT, "cache/pg"), "de", "2026-12-05")
W = "https://en.wikipedia.org/wiki/"
D = ", 2026-12-05"

def _tx(d):
    b.TX = os.path.join(ROOT, "cache", d); b._cache.clear()
def PG(n, a, z): _tx("pg"); return b.prose(n, a, z)
def WS(name, a, z): _tx("ws"); return b.prose(name, a, z)

def G(id, book, places, loc, loc_zh, src, orig, hl_o, en, hl_en, zh, hl_zh):
    assert hl_o in orig, (id, hl_o); assert hl_en in en, (id, hl_en); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_orig=orig, highlight_orig=[hl_o],
                text_en=en, highlight_en=[hl_en], text_zh=zh, highlight_zh=[hl_zh], translation="own", status="draft", checked=src + D)
def Q(id, book, places, loc, loc_zh, src, text, hl, zh, hl_zh, tr="original"):
    assert hl in text, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=text, highlight_en=[hl],
                text_zh=zh, highlight_zh=[hl_zh], translation=tr, status="draft", checked=src + D)
def S(id, book, places, en, zh, hl, hl_zh, src, loc="The book", loc_zh="全书"):
    assert hl in en, (id, hl); assert hl_zh in zh, (id, hl_zh)
    return dict(id=id, kind="scene", book_id=book, place_ids=places, location=loc, location_zh=loc_zh, text_en=en, text_zh=zh,
                highlight_en=[hl], highlight_zh=[hl_zh], status="draft", fact_source=src)

# Heinrich von Ofterdingen: no German text on Project Gutenberg or German Wikisource, so it is quoted in English (as
# Poetry and Truth is); the book gets an orig_note saying so, and its Gutenberg page as source_url.
bp = b.data("books.js"); bs = open(bp, encoding="utf-8").read()
OLD = 'id: "heinrich-von-ofterdingen", '
if "orig_note" not in bs.split(OLD)[1].split("\n")[0]:
    line = bs.split(OLD)[1].split("\n")[0]
    new = line.replace('public_domain: true, source_url: null', 'public_domain: true, source_url: "https://www.gutenberg.org/ebooks/31873", orig_note: "The German original is not on Project Gutenberg or German Wikisource; quoted in an anonymous English translation (Cambridge, Mass., 1842)"', 1)
    assert new != line
    open(bp, "w", encoding="utf-8").write(bs.replace(OLD + line, OLD + new, 1))

# Public-domain books quoted here that had no source_url showed "In copyright: no full-text link yet" on their page;
# each gets the text the passage was cut from.
WSU = "https://de.wikisource.org/wiki/"
SRC = {"elective-affinities": "https://www.gutenberg.org/ebooks/2403", "the-sandman": "https://www.gutenberg.org/ebooks/6341",
       "hyperion": WSU + "Hyperion", "the-marquise-of-o": "https://www.gutenberg.org/ebooks/6645", "lenz": WSU + "Lenz_(Georg_B%C3%BCchner)",
       "woyzeck": WSU + "Wozzeck", "mary-stuart": WSU + "Maria_Stuart", "intrigue-and-love": "https://www.gutenberg.org/ebooks/6498",
       "minna-von-barnhelm": "https://www.gutenberg.org/ebooks/9187", "the-rider-on-the-white-horse": "https://www.gutenberg.org/ebooks/74008",
       "the-robbers": "https://www.gutenberg.org/ebooks/47804", "simplicissimus": "https://www.gutenberg.org/ebooks/55171",
       "max-and-moritz": "https://www.gutenberg.org/ebooks/17161", "thus-spoke-zarathustra": "https://www.gutenberg.org/ebooks/7205",
       "in-a-german-pension": "https://www.gutenberg.org/ebooks/1472", "elizabeth-in-rugen": "https://www.gutenberg.org/ebooks/33762",
       "white-rose-leaflets": WSU + "Weisse_Rose", "communist-manifesto": WSU + "Manifest_der_Kommunistischen_Partei",
       "under-der-linden": WSU + "Under_der_linden_(Lachmann)"}
bs = open(bp, encoding="utf-8").read()
for bid, url in SRC.items():
    head = 'id: "%s", ' % bid
    line = bs.split(head)[1].split("\n")[0]
    if "source_url: null" in line:
        bs = bs.replace(head + line, head + line.replace("source_url: null", 'source_url: "%s"' % url, 1), 1)
open(bp, "w", encoding="utf-8").write(bs)

L17161 = open(os.path.join(ROOT, "cache/pg/17161.txt"), encoding="utf-8").read().split("\n")
assert L17161[74].startswith("Ach, was muß") and L17161[78].startswith("[Illustration")
MAX = "\n".join([L17161[74], L17161[75], L17161[76], L17161[80]])      # the preface stanza, the picture caption left out
lind = open(os.path.join(ROOT, "cache/ws/linden.txt"), encoding="utf-8").read().split("\n")
i0 = [k for k, l in enumerate(lind) if l.strip().endswith("Under der linden") and "]" in l][0]
LINDEN = []
for l in lind[i0:]:
    l = l.strip().split("]")[-1].strip()                                # Lachmann's line numbers dropped
    if l and not l.isdigit(): LINDEN.append(l)
    if len(LINDEN) == 9: break
LINDEN = "\n".join(LINDEN)
_tx("ws"); STUART = "\n".join(b.verse("stuart3", "Eilende Wolken! Segler der Lüfte!", 7))

E = [
 Q("de-munch-1", "baron-munchausen", ["de-bodenwerder-munchhausen"], "Chapter II", "第 2 章", "Project Gutenberg #3154",
   PG(3154, "It is not easy to conceive my astonishment", "the weather-cock of the steeple."), "weather-cock of the steeple",
   "我发现自己竟躺在一个村子当中的教堂墓地里，那份惊讶可想而知；我的马也不见了，可不一会儿就听见它在我头顶上什么地方嘶叫。抬头一看，它正吊着缰绳，挂在教堂尖塔的风向标上。",
   "教堂尖塔的风向标"),
 G("de-ea-1", "elective-affinities", ["de-goethe-house-weimar"], "Part One, Chapter 1", "第一部第 1 章", "Project Gutenberg #2403",
   PG(2403, "Eduard—so nennen wir", "auf junge Stämme zu bringen."), "Baumschule",
   "Eduard—so we shall call a wealthy baron in the prime of life—Eduard had spent the loveliest hour of an April afternoon in his tree nursery, grafting freshly obtained scions onto young stocks.",
   "tree nursery",
   "爱德华——我们就这样称呼一位正当盛年的富有男爵——爱德华在他的苗圃里度过了一个四月午后最美好的时光，把新得来的接穗嫁接到幼小的砧木上。",
   "苗圃"),
 G("de-sand-1", "the-sandman", ["de-hoffmann-bamberg"], "Nathanael to Lothar", "纳塔奈尔致洛塔尔的信", "Project Gutenberg #6341",
   PG(6341, "An solchen Abenden war die Mutter sehr traurig", "das mußte der Sandmann sein."), "der Sandmann kommt",
   "On such evenings Mother was very sad, and the clock had hardly struck nine before she would say: \"Now, children! To bed! To bed! The Sandman is coming, I can tell.\" And sure enough, each time I would hear something come clumping up the stairs with a heavy, slow tread; that had to be the Sandman.",
   "The Sandman is coming",
   "这样的晚上母亲总是很忧伤，钟刚敲九下，她就说：“好了，孩子们！睡觉去！睡觉去！沙人来了，我已经觉出来了。”果然，每一回我都听见有什么东西迈着沉重缓慢的步子，咚咚地上楼来；那准是沙人。",
   "沙人来了"),
 G("de-hyp-1", "hyperion", ["de-hoelderlinturm"], "Volume I, Book 1, Hyperion to Bellarmine II", "第一卷第一部，许佩里翁致贝拉明第二封信",
   "German Wikisource, Hyperion an Bellarmin II",
   WS("hyp2", "Eines zu seyn mit Allem, was lebt", "der Wooge des Kornfelds gleicht."), "Eines zu seyn mit Allem, was lebt",
   "To be one with all that lives, to return in blessed self-forgetfulness into the All of Nature—that is the summit of thought and joy, that is the holy mountain height, the place of eternal rest, where noon loses its sultriness and the thunder its voice, and the boiling sea is like the swell of a cornfield.",
   "one with all that lives",
   "与一切生者合而为一，在幸福的忘我中回到自然的大全——这是思想与欢乐的顶峰，是神圣的山巅，是永恒安息之所；在那里，正午失去了它的闷热，雷霆失去了它的声音，沸腾的大海也像起伏的麦浪。",
   "与一切生者合而为一"),
 G("de-mo-1", "the-marquise-of-o", ["de-kleist-museum"], "Opening", "开头", "Project Gutenberg #6645",
   PG(6645, "In M..., einer bedeutenden Stadt", "entschlossen wäre, ihn zu heiraten."), "ohne ihr Wissen",
   "In M..., an important town in northern Italy, the widowed Marquise of O..., a lady of excellent reputation and the mother of several well-brought-up children, had it announced in the newspapers that she had, without her knowledge, come to be with child; that the father of the child she would bear should come forward; and that, out of consideration for her family, she was resolved to marry him.",
   "without her knowledge",
   "在意大利北部的重要城市 M……，守寡的 O 侯爵夫人——一位名声极好、养大了几个教养良好的孩子的贵妇——在报上登出启事：她在自己不知情的情况下有了身孕，请孩子的父亲前来相认；她出于家族的考虑，已决定嫁给他。",
   "不知情"),
 G("de-lenz-1", "lenz", ["de-buechnerhaus"], "Opening", "开头", "German Wikisource, Lenz (Georg Büchner)",
   WS("lenz", "Den 20. ging Lenz durchs Gebirg.", "daß er nicht auf dem Kopfe gehen konnte."), "durchs Gebirg",
   "On the 20th Lenz went through the mountains. The peaks and high slopes in snow, down the valleys grey stone, green patches, rocks and fir trees. It was wet and cold; the water trickled down the rocks and leapt across the path. The branches of the firs hung heavy in the damp air. Grey clouds moved across the sky, but everything so dense, and then the mist steamed up and drifted heavy and damp through the bushes, so sluggish, so clumsy. He walked on indifferently; the way meant nothing to him, now up, now down. He felt no tiredness, only sometimes it bothered him that he could not walk on his head.",
   "through the mountains",
   "20 日，伦茨走进山里。峰顶和高处的山坡覆着雪，山谷往下是灰色的岩石、绿色的草地、山岩和冷杉。天又湿又冷，水沿着岩石淌下来，溅过小路。冷杉的枝条沉沉地垂在潮湿的空气里。天上飘着灰云，可一切都那么密，接着雾气蒸腾上来，又重又湿地穿过灌木，那么迟缓，那么笨重。他漠然地往前走，路怎么走都无所谓，时而向上，时而向下。他不觉得累，只是有时觉得别扭：他不能用头走路。",
   "走进山里"),
 G("de-woy-1", "woyzeck", ["de-leipzig-markt"], "At the Captain's (the shaving scene)", "上尉家（刮脸一场）",
   "German Wikisource, Wozzeck (first edition of the fragment, ed. Karl Emil Franzos, 1879, who misread the name as Wozzeck)",
   WS("woyzeck", "Langsam, Wozzeck, langsam;", "Theil Er sich ein, Wozzeck!"), "Langsam, Wozzeck, langsam",
   "Slowly, Wozzeck, slowly; one thing after another. You make me quite dizzy. What am I to do with the ten minutes you're finishing early today? Wozzeck! Consider, you've still got your fine thirty years to live! Thirty years! That makes three hundred and sixty months, and then how many days, hours, minutes! What do you mean to do with all that enormous time? Divide it up, Wozzeck!",
   "Slowly, Wozzeck, slowly",
   "慢点，沃采克，慢点；一样一样来。你弄得我头都晕了。你今天早干完十分钟，那十分钟叫我拿来干什么？沃采克！你想想，你还有大好的三十年要活呢！三十年！那就是三百六十个月，还有多少天、多少钟头、多少分钟！这么一大把时间，你打算拿来干什么？把它分一分吧，沃采克！",
   "慢点，沃采克，慢点"),
 G("de-ms-1", "mary-stuart", ["de-schillerhaus-weimar"], "Act III, Scene 1", "第三幕第 1 场", "German Wikisource, Maria Stuart/Dritter Aufzug",
   STUART, "Eilende Wolken! Segler der Lüfte!",
   "Hurrying clouds! Sailors of the air!\nWhoever could wander with you, sail with you!\nGreet for me kindly the land of my youth!\nI am a prisoner, I am in chains,\nAh, I have no other envoy!\nFree through the air is your way,\nyou are no subjects of this queen.",
   "Hurrying clouds",
   "飞驰的云啊！天空的航船！\n谁能同你们一起漫游，一起航行！\n替我亲切地问候我少年时的故土！\n我是囚徒，我身陷枷锁，\n唉，我没有别的使者！\n你们在空中自由来去，\n你们不是这个女王的臣民。",
   "飞驰的云"),
 G("de-il-1", "intrigue-and-love", ["de-marbach"], "Act I, Scene 1", "第一幕第 1 场", "Project Gutenberg #6498",
   PG(6498, "Einmal für allemal! Der Handel wird ernsthaft.", "ich biete dem Junker aus."), "Der Präsident bekommt Wind",
   "Once and for all! The business is getting serious. My daughter's name is being talked about with the baron's. My house is getting a bad name. The President will get wind of it, and, in short, I'm showing the young gentleman the door.",
   "The President will get wind of it",
   "一句话说到底！这事闹大了。我女儿和男爵的闲话传开了。我这个家要坏了名声。宰相会听到风声的——总之，我要把那位少爷撵出门去。",
   "宰相会听到风声"),
 G("de-minna-1", "minna-von-barnhelm", ["de-lessinghaus"], "Act I, Scene 1", "第一幕第 1 场", "Project Gutenberg #9187",
   PG(9187, "Schurke von einem Wirte! Du, uns?", "Ich muß nur bald meinen armen Herrn aufsuchen."), "Schurke von einem Wirte!",
   "Scoundrel of a landlord! You, do that to us?—At him, brother!—Hit him, brother! (He swings his arm and is woken by the movement.) Hey! Again? I can't shut an eye without fighting him. If only he'd had half of all those blows!—But look, it's daylight! I must go and find my poor master soon.",
   "Scoundrel of a landlord",
   "无赖的店主！你敢这样对我们？——上啊，兄弟！——揍他，兄弟！（他挥手一打，自己给这一下惊醒了。）嘿！又来了？我一闭眼就跟他打架。要是他真挨了这些拳头的一半就好了！——可瞧，天亮了！我得赶紧去找我那可怜的主人了。",
   "无赖的店主"),
 G("de-schim-1", "the-rider-on-the-white-horse", ["de-storm-husum"], "Closing the new dike", "新堤合龙", "Project Gutenberg #74008",
   PG(74008, "Der Regen strömte, der Wind pfiff;", "neben der Schlucht beschäftigt waren."), "auf dem feurigen Schimmel",
   "The rain poured, the wind whistled; but his gaunt figure on the fiery white horse kept rising up, now here, now there, out of the black masses of people at work above and below on the north side of the dike beside the gap.",
   "on the fiery white horse",
   "大雨倾盆，狂风呼啸；可他那瘦削的身影骑在烈性的白马上，一会儿在这里，一会儿在那里，从黑压压的人群里冒出来——人们正在堤坝北侧的缺口旁上上下下地忙着。",
   "烈性的白马"),
 G("de-rob-1", "the-robbers", ["de-marbach"], "Act I, Scene 2", "第一幕第 2 场", "Project Gutenberg #47804",
   PG(47804, "Pfui! Pfui über das schlappe Kastraten-Jahrhundert", "mit Trauerspielen."), "Kastraten-Jahrhundert",
   "Pah! Pah on this limp, castrated century, good for nothing but chewing over the deeds of the past, flaying the heroes of antiquity with commentaries and botching them with tragedies.",
   "castrated century",
   "呸！呸，这个软塌塌的阉人的世纪，什么用也没有，只会反刍古人的事迹，用注释去剥古代英雄的皮，再用悲剧把他们糟蹋掉。",
   "阉人的世纪"),
 G("de-simp-1", "simplicissimus", ["de-gelnhausen"], "Book I, Chapter 1", "第一卷第 1 章", "Project Gutenberg #55171",
   PG(55171, "Mein Knän (dann also nennet man die Väter im Spessart)", "darauf das edel Getreid wächst."), "im Spessart",
   "My dad (for that is what they call fathers in the Spessart) had his palace as well as anyone, indeed no king could build a better one with his own hands. It was painted with loam, and instead of barren slate, cold lead and red copper it was roofed with straw, on which the noble grain grows.",
   "in the Spessart",
   "我的爹（施佩萨特山里的人就这么叫父亲）也有他的宫殿，跟别人一样，不，哪个国王亲手也盖不出更好的来。它用泥巴粉刷，屋顶不用贫瘠的石板、冰冷的铅和红铜，而是盖着麦秆——那上面长的可是高贵的粮食。",
   "施佩萨特山"),
 G("de-mm-1", "max-and-moritz", ["de-ebergoetzen"], "Preface", "序言", "Project Gutenberg #17161",
   MAX, "Max und Moritz",
   "Oh, what one so often has to hear\nor read about wicked children!\nLike, for example, these two here,\nwho went by the names of Max and Moritz.",
   "Max and Moritz",
   "唉，坏孩子的事儿，\n真是常常听说、常常读到！\n比方说这里这两个，\n他们的名字叫马克斯和莫里茨。",
   "马克斯和莫里茨"),
 G("de-zara-1", "thus-spoke-zarathustra", ["de-naumburg-nietzsche"], "Zarathustra's Prologue, 1", "查拉图斯特拉的前言，第 1 节", "Project Gutenberg #7205",
   PG(7205, "Als Zarathustra dreissig Jahr alt war", "wurde dessen zehn Jahr nicht müde."), "in das Gebirge",
   "When Zarathustra was thirty years old, he left his home and the lake of his home and went into the mountains. There he enjoyed his spirit and his solitude, and for ten years did not tire of it.",
   "into the mountains",
   "查拉图斯特拉三十岁时，离开了他的家乡和家乡的湖，走进山里。他在那里享受他的精神和他的孤独，十年都不厌倦。",
   "走进山里"),
 G("de-licht-1", "lichtenstein", ["de-lichtenstein"], "Chapter 21", "第 21 章", "Project Gutenberg #6726",
   PG(6726, "So viel ich gestern in der Nacht bemerken konnte", "sehr zusetzen."), "jähen Felsen",
   "As far as I could make out last night, the castle is set out on a single sheer rock? By God, a bold idea: no one could ever get across there unless he was in league with the vultures and had learned to fly; though now, of course, one could press it hard with cannon.",
   "a single sheer rock",
   "照我昨天夜里看出来的，这城堡是建在一块孤零零的陡峭岩石上的吧？天哪，真是大胆的念头，除非跟秃鹫结了盟、学会了飞，谁也过不去；当然，如今用大炮倒是能叫它吃不少苦头。",
   "孤零零的陡峭岩石"),
 Q("de-pens-1", "in-a-german-pension", ["de-bad-woerishofen"], "“Germans at Meat”, opening", "《吃饭的德国人》开头", "Project Gutenberg #1472",
   PG(1472, "Bread soup was placed upon the table.", "Bread soup was placed upon the table.") + "\n\n" +
   PG(1472, "\"Ah,\" said the Herr Rat, leaning upon the table", "and just the right consistency."), "Bread soup",
   "面包汤端上了桌。\n\n“啊，”枢密顾问先生俯身在桌上，打量着汤盆，说道，“这正是我需要的。我的‘胃’好几天都不对劲了。面包汤，稠得刚刚好。",
   "面包汤"),
 Q("de-rug-1", "elizabeth-in-rugen", ["de-ruegen"], "The Seventh Day", "第七天", "Project Gutenberg #33762",
   PG(33762, "The walk along the coast from Sassnitz to Stubbenkammer", "a series of exquisite surprises."), "from Sassnitz to Stubbenkammer",
   "单是从萨斯尼茨沿海岸走到施图本卡默这一段，就值得为它跑一趟吕根岛。我想世上从头到尾都这样美的步道没有几条。所以，旅人万万不可——他根本料不到近在咫尺竟有这样的美景——听人劝说走大路去施图本卡默。大路只会带他兜一圈漂亮的乡间风光，抄最近的路，完全看不见大海；而小路紧贴着悬崖边，一路都是美妙的惊喜。",
   "从萨斯尼茨沿海岸走到施图本卡默"),
 G("de-wr-1", "white-rose-leaflets", ["de-lmu-lichthof"], "Sixth leaflet (February 1943, written by Kurt Huber), opening", "第六份传单（1943 年 2 月，库尔特·胡贝尔执笔）开头",
   "German Wikisource, Flugblätter der Weissen Rose/VI",
   WS("rose6", "Kommilitoninnen! Kommilitonen!", "Kommilitoninnen! Kommilitonen!") + "\n\n" +
   WS("rose6", "Erschüttert steht unser Volk vor dem Untergang der Männer von Stalingrad.", "Erschüttert steht unser Volk vor dem Untergang der Männer von Stalingrad."),
   "Stalingrad",
   "Fellow students, women and men!\n\nOur people stand shaken before the destruction of the men of Stalingrad.",
   "Stalingrad",
   "同学们！\n\n斯大林格勒的将士覆灭了，我们的人民深受震动。",
   "斯大林格勒"),
 G("de-cm-1", "communist-manifesto", ["de-trier-marx"], "Preamble", "引言", "German Wikisource, Manifest der Kommunistischen Partei (1848)",
   WS("manifest", "Ein Gespenst geht um in Europa", "deutsche Polizisten."), "Ein Gespenst geht um in Europa",
   "A spectre is haunting Europe—the spectre of communism. All the powers of old Europe have joined in a holy hunt against this spectre: the Pope and the Tsar, Metternich and Guizot, French radicals and German police.",
   "A spectre is haunting Europe",
   "一个幽灵在欧洲游荡——共产主义的幽灵。为了围猎这个幽灵，旧欧洲的一切势力结成了神圣的同盟：教皇和沙皇，梅特涅和基佐，法国的激进派和德国的警察。",
   "一个幽灵在欧洲游荡"),
 G("de-udl-1", "under-der-linden", ["de-lusamgaertchen"], "Stanza 1", "第一节", "German Wikisource, Under der linden (ed. Karl Lachmann)",
   LINDEN, "Under der linden",
   "Under the lime tree\non the heath,\nwhere the bed of us two was,\nthere you may find\nlovely, both together,\nbroken flowers and grass.\nBefore the forest in a valley,\ntandaradei,\nsweetly sang the nightingale.",
   "Under the lime tree",
   "在椴树下，\n在荒野上，\n那里有我们俩的床，\n你们可以看见\n那里美美地一并\n压折了的花和草。\n林前的山谷里，\n坦达拉戴，\n夜莺唱得多么好听。",
   "椴树下"),
 Q("de-ofd-1", "heinrich-von-ofterdingen", ["de-novalis"], "Part I, Chapter I", "第一部第 1 章", "Project Gutenberg #31873",
   PG(31873, "But what most attracted his notice, was a tall, light-blue flower", "with inexpressible tenderness."), "blue flower",
   "可最吸引他目光的，是泉边最近处一株高高的浅蓝色的花，它宽大光亮的叶子碰着泉水。四周长着无数颜色各异的花，满空气都是浓郁的香。可他眼里只有这朵蓝花，久久地凝望着它，心里涌起说不出的柔情。",
   "蓝花", tr="anonymous translator (Cambridge, Mass.: John Owen, 1842)"),

 S("de-aib-s1", "alone-in-berlin", ["de-fallada-carwitz"],
   "Berlin, 1940. Otto and Anna Quangel, a quiet working-class couple whose only son has been killed in the war, begin leaving handwritten postcards around the city urging Germans to resist Hitler; the Gestapo inspector Escherich is put on the trail of the writer.",
   "1940 年的柏林。奥托和安娜·克万格尔是一对不声不响的工人夫妇，独子在战场上死了；他们开始在城里四处留下亲笔写的明信片，号召德国人反抗希特勒。盖世太保督察埃舍里希奉命追查写卡片的人。",
   "handwritten postcards", "亲笔写的明信片", W + "Every_Man_Dies_Alone"),
 S("de-lmwn-s1", "little-man-what-now", ["de-fallada-carwitz"],
   "The bookkeeper Johannes Pinneberg marries his girlfriend Lämmchen when she finds she is pregnant. In the Depression he gets a salesman's job in a Berlin department store, loses it under the pressure of sales quotas, and by November 1932 the family is living without permission in a former colleague's summer house outside the city.",
   "簿记员约翰内斯·平讷贝格得知女友“小羊羔”怀了孕，便娶了她。大萧条里他在柏林一家百货公司当上售货员，又在销售指标的压力下丢了差事；到 1932 年 11 月，一家人只好未经许可住进城外一位旧同事的避暑小屋。",
   "Berlin department store", "柏林一家百货公司", W + "Little_Man,_What_Now%3F_(novel)"),
 S("de-nut-s1", "nutcracker-and-mouse-king", ["de-hoffmann-bamberg"],
   "On Christmas Eve at the Stahlbaum house, Marie takes to a nutcracker among the presents; when her brother Fritz breaks its jaw on a nut that is too hard, she binds it up with a ribbon from her dress. That night, as the clock strikes, the seven-headed Mouse King comes up from under the floorboards and the toys go to war.",
   "平安夜，施塔尔鲍姆家的礼物里，玛丽偏偏喜欢上一个胡桃夹子；她的兄弟弗里茨拿一颗太硬的核桃去夹，弄断了它的下巴，玛丽便扯下裙子上的丝带给它包扎。夜里大钟敲响，七个脑袋的老鼠国王从地板下钻了出来，玩具们开战了。",
   "seven-headed Mouse King", "七个脑袋的老鼠国王", W + "The_Nutcracker_and_the_Mouse_King"),
 S("de-win-s1", "winnetou", ["de-radebeul"],
   "In Karl May's novels the narrator, Old Shatterhand, meets the Apache Winnetou; after a dramatic start the two become blood brothers and ride the West together, Winnetou on his horse Iltschi with his silver-studded double rifle.",
   "卡尔·迈的小说里，叙述者老铁手遇见了阿帕奇人温内图；两人起初经历了一番惊险，后来结为血盟兄弟，一同驰骋西部——温内图骑着他的马“伊尔奇”，带着那支镶银钉的双管枪。",
   "blood brothers", "血盟兄弟", W + "Winnetou"),
 S("de-lb-s1", "luther-bible", ["de-wartburg"],
   "Hidden in the Wartburg from May 1521 to March 1522, Luther translated the New Testament into German, helped by Melanchthon's Greek; it was printed in September 1522, which is why it is called the September Testament.",
   "1521 年 5 月到 1522 年 3 月，路德藏身瓦尔特堡，把《新约》译成德语，梅兰希通在希腊文上帮了他；译本在 1522 年 9 月印出，所以叫作“九月圣经”。",
   "New Testament", "《新约》", W + "Luther_Bible"),
 S("de-sw-s1", "steppenwolf", ["de-hesse-calw"],
   "Harry Haller, a middle-aged loner, feels himself half man and half 'wolf of the steppes'. He is handed a little treatise on the Steppenwolf that describes him uncannily, and one night at a dance hall meets Hermine, who mocks his self-pity and gives him a reason to go on living.",
   "中年的独行者哈里·哈勒觉得自己一半是人，一半是“荒原上的狼”。有人塞给他一本论荒原狼的小册子，写的简直就是他；一天夜里，他在舞厅遇见赫尔米娜，她嘲笑他的自怜，给了他活下去的理由。",
   "wolf of the steppes", "荒原上的狼", W + "Steppenwolf_(novel)"),
 S("de-ll-s1", "lottie-and-lisa", ["de-kaestner-museum"],
   "At a girls' summer camp by a lake, two nine-year-olds, Luise from Vienna and Lottie from Munich, are startled to find they look exactly alike. They turn out to be twins, separated as babies when their parents divorced, and they swap places to set things right.",
   "湖边的女孩夏令营里，两个九岁的小姑娘——维也纳来的路易丝和慕尼黑来的洛特——吃惊地发现彼此长得一模一样。原来她们是双胞胎，父母离婚时把襁褓中的她们分开了；于是两人互换身份，要把事情扳回来。",
   "summer camp", "夏令营", W + "Lisa_and_Lottie"),
 S("de-fc-s1", "the-flying-classroom", ["de-kaestner-museum"],
   "In the last days of term before Christmas, the boys of the Johann-Sigismund Gymnasium win back their stolen dictation books from the rival Realschule in a hard-fought snowball fight, and their punishment turns into coffee and cake with their housemaster, Dr Bökh, whom they call Justus.",
   "圣诞前学期的最后几天，约翰-西吉斯蒙德文理中学的男孩们打了一场苦仗般的雪仗，从对头实科中学手里夺回了被抢走的听写本；结果受罚，罚的却是去舍监博克博士——他们叫他“正义先生”——那里喝咖啡、吃蛋糕。",
   "snowball fight", "雪仗", W + "The_Flying_Classroom"),
 S("de-td-s1", "the-tin-drum", ["de-grass-house"],
   "Oskar Matzerath, born in Danzig in 1924, decides never to grow up and keeps a child's size through the Nazi years and the war, beating his toy tin drum and shattering glass with his scream. He tells it all from a mental hospital in the early 1950s.",
   "奥斯卡·马策拉特 1924 年生在但泽，他决定再也不长大，就这样带着孩子的身量度过纳粹年代和战争，敲着玩具铁皮鼓，一声尖叫就能震碎玻璃。这一切，是他五十年代初在精神病院里讲出来的。",
   "tin drum", "铁皮鼓", W + "The_Tin_Drum"),
 S("de-lg-s1", "the-little-ghost", ["de-krabat-mill"],
   "The Little Ghost haunts Eulenstein castle above the town of Eulenberg and longs, just once, to see the world by daylight. When it finally wakes at noon, a sunbeam turns it from white to black, and lost in the sewers it throws the whole town into a panic.",
   "小幽灵住在奥伊伦贝格城上方的奥伊伦施泰因城堡里，一心想看一回白天的世界。有一天它终于在正午醒来，一道阳光却把它从白色晒成了黑色，它钻进下水道迷了路，闹得全城人心惶惶。",
   "by daylight", "白天的世界", W + "The_Little_Ghost"),
 S("de-momo-s1", "momo", ["de-ende-kurpark"],
   "Momo, a little girl living in the ruins of an amphitheatre, helps people simply by listening to them. When the Men in Grey of the Timesavings Bank talk the town into 'saving time', life turns grey, and with the help of Master Hora and the tortoise Cassiopeia, Momo takes them on.",
   "小女孩毛毛住在一座圆形剧场的废墟里，只要静静地听人说话，就能帮上人的忙。“时间储蓄银行”的灰先生们劝全城人“节省时间”，生活变得灰暗无味；在时间管理者侯拉师傅和乌龟卡西奥佩亚的帮助下，毛毛和他们较量起来。",
   "Men in Grey", "灰先生", W + "Momo_(novel)"),
 S("de-jb-s1", "jim-button", ["de-ende-kurpark"],
   "The island of Lummerland has just room for a palace, a station, a shop and a ring of railway track. One day the postman brings a parcel with a baby inside: Jim Button. When the king decides the engine Emma must go, the engine driver Luke leaves with her, and Jim goes too.",
   "卢默兰岛小得只放得下一座宫殿、一个火车站、一家杂货铺和一圈铁轨。有一天，邮差送来的包裹里竟装着一个婴儿，就是吉姆·纽扣。国王说火车头“艾玛”得走，火车司机卢卡斯便带着艾玛离开，吉姆也跟着走了。",
   "Lummerland", "卢默兰岛", W + "Jim_Button_and_Luke_the_Engine_Driver"),
 S("de-mw-s1", "measuring-the-world", ["de-goettingen-observatory"],
   "Kehlmann sets two lives side by side: the mathematician Carl Friedrich Gauss, and the explorer Alexander von Humboldt, who travels the Americas with Aimé Bonpland; the two meet in 1828. A subplot follows Gauss's quarrel with his son Eugen, who wants to study languages but is made to study law.",
   "克尔曼把两个人的一生并排写：数学家卡尔·弗里德里希·高斯，和与邦普兰同行游历美洲的探险家亚历山大·冯·洪堡；1828 年，两人见了面。一条副线写高斯和儿子欧根的冲突：儿子想学语言，父亲却逼他学法律。",
   "Gauss", "高斯", W + "Measuring_the_World"),
 S("de-tyll-s1", "tyll", ["de-moelln-eulenspiegel"],
   "Kehlmann moves the jester Tyll Ulenspiegel into the Thirty Years' War: a miller's son whose father is tried and executed for witchcraft, he leaves the village with Nele and becomes a famous travelling performer, walking the high wire through a land laid waste by war.",
   "克尔曼把小丑蒂尔·欧伊伦施皮格尔搬进了三十年战争：他是磨坊主的儿子，父亲被当作巫师审判处死，他便和内勒一起离开村子，成了名声远扬的江湖艺人，在被战火蹂躏的土地上走高空绳索。",
   "Thirty Years' War", "三十年战争", W + "Tyll_(novel)"),
 S("de-aq-s1", "all-quiet-on-the-western-front", ["de-remarque-osnabrueck"],
   "Paul Bäumer and his classmates, stirred by their teacher Kantorek's patriotic speeches, volunteer and are sent to the Western Front, where the older reservist Kat becomes Paul's mentor. On home leave Paul finds the town unchanged and himself no longer belonging there.",
   "保罗·博伊默和同班同学听了老师康托雷克的爱国演说，全班报名参军，被送上西线；年纪大些的后备兵“卡特”成了保罗的引路人。回家休假时，保罗发现镇子一点没变，变了的是他自己，他已经不属于那里了。",
   "Western Front", "西线", W + "All_Quiet_on_the_Western_Front"),
 S("de-mc-s1", "mother-courage", ["de-berliner-ensemble"],
   "In the Thirty Years' War, the canteen woman Anna Fierling, called Mother Courage, hauls her cart of wares behind the armies and lives off the war, while it takes her children one by one: Swiss Cheese is killed, Eilif executed, and Kattrin shot while drumming to warn a sleeping town.",
   "三十年战争中，随军小贩安娜·菲尔林——人称“大胆妈妈”——拉着货车跟在军队后面，靠战争过活，而战争把她的孩子一个个夺走：瑞士奶酪被杀，埃利夫被处决，卡特琳为了叫醒熟睡的城镇敲响了鼓，被一枪打死。",
   "her cart", "货车", W + "Mother_Courage_and_Her_Children"),
 S("de-gal-s1", "life-of-galileo", ["de-augsburg-brechthaus"],
   "Galileo, a professor in Padua short of money, copies the telescope being sold in Amsterdam and presents it to Venice as his own. Turned to the sky, it leads him to the Inquisition in Rome, where, threatened with torture, he recants, and his students are shocked.",
   "帕多瓦的教授伽利略手头拮据，仿造了阿姆斯特丹在卖的望远镜，当作自己的发明献给威尼斯。他把它对准天空，最终被带到罗马的宗教裁判所，在酷刑的威胁下宣布放弃自己的学说，学生们为此震惊。",
   "telescope", "望远镜", W + "Life_of_Galileo"),
 S("de-rdr-s1", "the-reader", ["de-heidelberg-old-university"],
   "Six years after the affair, Michael, now a law student, goes with his seminar to watch a war-crimes trial of former SS guards from a satellite camp of Auschwitz, and is stunned to see Hanna, the woman he loved, among the defendants.",
   "那段恋情过去六年后，已是法学学生的米夏埃尔随研讨课去旁听一场战争罪审判，受审的是奥斯威辛一处分营的前党卫队女看守；他竟在被告里认出了他爱过的汉娜。",
   "war-crimes trial", "战争罪审判", W + "The_Reader", loc="Part Two", loc_zh="第二部"),
 S("de-itfl-s1", "in-times-of-fading-light", ["de-potsdam-academy"],
   "The novel follows four generations of an East German family over fifty years, its main thread set just before the fall of the Berlin Wall; several of them are deeply involved in the ruling party. Ruge drew on his own family, and the book won the German Book Prize.",
   "小说跟着一个东德家庭的四代人走过五十年，主线落在柏林墙倒塌前夕；家里好几个人深深卷进了执政党。鲁格写的多有自家的影子，这本书获得了德国图书奖。",
   "East German family", "东德家庭", W + "In_Times_of_Fading_Light_(novel)"),
 S("de-fab-s1", "fabian-kaestner", ["de-bebelplatz"],
   "Dr Jakob Fabian, a scholar of German working as an advertising copywriter, drifts through Berlin's nightlife, its brothels, dives and artists' studios, as a detached and ironic observer, while the city splits between Nazis and Communists. In 1933 most copies of the book were burned.",
   "文学博士雅各布·法比安靠给广告写文案过活，以冷眼旁观的讽刺姿态，在柏林的夜生活里游荡——妓院、下等酒馆、艺术家的画室——而这座城正在纳粹和共产党之间撕裂。1933 年，这本书大多被烧掉了。",
   "Berlin's nightlife", "柏林的夜生活", W + "Fabian:_The_Story_of_a_Moralist"),
 S("de-df-s1", "doctor-faustus", ["de-polling"],
   "The composer Adrian Leverkühn, whose life is told by his friend Serenus Zeitblom, finds the Schweigestill family at Pfeiffering, in the country an hour from Munich, and makes it his home and retreat. Mann modelled Pfeiffering on Polling.",
   "作曲家阿德里安·莱韦屈恩的一生由他的朋友塞雷努斯·蔡特布罗姆讲述；他在离慕尼黑一小时路程的乡下普法伊费林找到施魏格施蒂尔一家，从此以那里为家、为隐居之所。托马斯·曼照着波林写了普法伊费林。",
   "Pfeiffering", "普法伊费林", W + "Doctor_Faustus_(novel)"),
 S("de-jhb-s1", "joseph-and-his-brothers", ["de-buddenbrookhaus"],
   "Over sixteen years Mann retold Genesis from Jacob to Joseph in four novels, setting it in the Amarna age: the favourite son, thrown into a well by his jealous brothers, rises in Egypt to become vice-regent to the pharaoh Akhenaten.",
   "托马斯·曼花了十六年，把《创世记》从雅各到约瑟的故事改写成四部小说，放进阿玛尔那时代：受宠的儿子被嫉妒的哥哥们扔进井里，后来却在埃及步步高升，做了法老埃赫那顿的副王。",
   "Akhenaten", "埃赫那顿", W + "Joseph_and_His_Brothers"),
 S("de-gbg-s1", "glass-bead-game", ["de-hesse-calw"],
   "In the scholarly province of Castalia, Joseph Knecht is picked out as a boy by the Music Master and rises to become Magister Ludi, master of the Glass Bead Game, while his friend Plinio Designori keeps telling him that Castalia is an ivory tower.",
   "在学者之省卡斯塔利亚，约瑟夫·克乃希特少年时被音乐大师选中，一路成为“玻璃球游戏大师”；他的朋友普林尼奥·德西尼奥里却总说，卡斯塔利亚是一座象牙塔。",
   "Glass Bead Game", "玻璃球游戏", W + "The_Glass_Bead_Game"),
]
p = b.data("lines.js"); s = open(p, encoding="utf-8").read()
have = set(re.findall(r'\{ id: "([^"]+)"', s))
assert not have & {e["id"] for e in E}, have & {e["id"] for e in E}
assert len({e["id"] for e in E}) == len(E)
b.append(p, E, "12-05: excerpts for books that had none (German originals with our English and Chinese; English texts with our Chinese; scene notes for books in copyright or without a usable text), all draft")
print("added", len(E), "books", len({e["book_id"] for e in E}))
