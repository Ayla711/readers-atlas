"""12-06: excerpts for the books pinned to Austrian places that had none (all of Europe in one go). Public-domain books
with a text here: a passage cut from Project Gutenberg or German Wikisource, with our own English and Chinese. The rest
(in copyright, or no text here): a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_at_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("at")
WDE = "https://de.wikipedia.org/wiki/"
sources({"at-traumdeutung": PGU + "40739", "at-alpenkoenig": PGU + "6637", "at-walther-songs": "https://de.wikisource.org/wiki/Reichston"})
E = [
 G("at-traum-x1", "at-traumdeutung", ["at-berggasse"], "Chapter I, opening", "第 1 章开头", "Project Gutenberg #40739",
   P("pg", 40739, "Auf den folgenden Blättern", "einzureihen ist."), "Träume zu deuten",
   "In the following pages I shall prove that there is a psychological technique which makes it possible to interpret dreams, and that, when this method is applied, every dream turns out to be a meaningful psychical structure which can be given a definite place in the mental activity of waking life.",
   "interpret dreams",
   "在下面的篇幅里，我将证明有一种心理学技术，可以用来解释梦；运用这种方法，每一个梦都会显示为一个有意义的心理结构，可以在清醒时的心理活动中找到它确定的位置。",
   "解释梦"),
 G("at-alpen-x1", "at-alpenkoenig", ["at-gutenstein"], "Act I, Rappelkopf's song", "第一幕，拉佩尔科普夫的唱段", "Project Gutenberg #6637",
   V("pg", 6637, "Ja, das kann nicht mehr so bleiben,", 6), "Ins Gesicht werd ich belogen",
   "No, it can't go on like this,\nwhat they get up to is appalling.\nI'm lied to to my face,\ncheated brazenly behind my back,\nin the end I'll have to bury my money,\nfor they steal like ravens.",
   "I'm lied to to my face",
   "不，再也不能这样下去了，\n他们干的事真是吓人。\n当着我的面撒谎骗我，\n背着我明目张胆地欺诈，\n到头来我只好把钱埋起来，\n因为他们偷起东西来像乌鸦。",
   "当着我的面撒谎骗我"),
 G("at-walther-x1", "at-walther-songs", ["at-zeiselmauer"], "The Reichston, lines 1–8", "《帝国之歌》第 1—8 行", "German Wikisource, Reichston (Lachmann's numbering dropped)",
   V("ws", "reichston", "]  Ich saz", 8).replace("]  Ich saz", "Ich saz", 1), "Ich saz ûf eime steine",
   "I sat upon a stone\nand crossed one leg over the other,\nand on it I set my elbow;\nI had nestled into my hand\nmy chin and one of my cheeks.\nThen I thought very hard\nabout how one ought to live in the world.\nNo counsel could I give,",
   "I sat upon a stone",
   "我坐在一块石头上，\n把一条腿搭在另一条腿上，\n胳膊肘支在上面；\n我把下巴和一边脸颊\n埋进手掌里。\n我苦苦地想着，\n人在世上该怎样生活。\n我想不出一点主意，",
   "我坐在一块石头上"),
 G("at-lenau-x1", "at-lenau-poems", ["at-weidling"], "“Schilflied”", "《芦苇之歌》", "Project Gutenberg #8565 (A Book of German Lyrics, ed. Friedrich Bruns)",
   V("pg", 8565, "Auf dem Teich, dem regungslosen,", 12), "Auf dem Teich, dem regungslosen",
   "On the pond, the motionless pond,\nlingers the moon's sweet gleam,\nweaving its pale roses\ninto the reeds' green wreath.\nDeer wander there on the hill,\nlooking up into the night;\nnow and then the birds stir\ndreamily in the deep reeds.\nWeeping, my gaze must sink;\nthrough my deepest soul there goes\na sweet remembrance of you\nlike a quiet evening prayer!",
   "On the pond",
   "在那一动不动的池塘上，\n停留着月亮柔美的光，\n把它苍白的玫瑰\n编进芦苇绿色的花环。\n鹿群在那边的山丘上走着，\n抬头望着夜空；\n不时有鸟儿在深深的苇丛里\n梦一般地动一动。\n我的目光只好含泪低垂；\n一缕对你的甜蜜思念，\n穿过我灵魂的最深处，\n像一声安静的晚祷！",
   "池塘"),
 G("at-waffen-x1", "at-waffen-nieder", ["at-harmannsdorf"], "Book One, opening", "第一卷开头", "German Wikisource, Die Waffen nieder!/Erstes Buch",
   P("ws", "waffen1", "Mit siebzehn Jahren war ich", "nicht wären."), "Mit siebzehn Jahren",
   "At seventeen I was a rather overwrought young thing. I could hardly know that today, were it not for the diary pages I have kept.",
   "At seventeen",
   "十七岁时，我是个相当爱幻想、容易激动的小东西。要不是保存下来的那些日记，我今天大概已经不会知道这些了。",
   "十七岁时"),

 S("at-lumpazi-s1", "at-lumpazivagabundus", ["at-theater-an-der-wien"],
   "In Nestroy's magic farce the old magicians complain to Stellaris that the evil spirit Lumpazivagabundus is leading their sons into dissolute living; when Fortuna is asked to give the sons back their squandered fortune, Lumpazi laughs that it will not reform a single one of them.",
   "在内斯特罗伊这出魔法闹剧里，老魔法师们向斯特拉里斯抱怨：恶魔伦帕齐瓦加本杜斯把他们的儿子引上了放荡的路；有人请幸运女神把儿子们挥霍掉的家产还给他们，伦帕齐却大笑，说这改好不了他们中的任何一个。",
   "Lumpazivagabundus", "伦帕齐瓦加本杜斯", WDE + "Der_b%C3%B6se_Geist_Lumpacivagabundus"),
 S("at-altenberg-s1", "at-wie-ich-es-sehe", ["at-cafe-central"],
   "Altenberg's first book, a volume of prose sketches, came out in 1896 after he got to know Karl Kraus. He had studied law and medicine and trained as a bookseller, and dropped all three.",
   "阿尔滕贝格的第一本书，一册散文速写，1896 年在他结识卡尔·克劳斯之后出版。他读过法律、学过医，也当过书店学徒，三样都半途而废。",
   "prose sketches", "散文速写", WDE + "Peter_Altenberg"),
 S("at-chandos-s1", "at-chandos", ["at-rodaun"],
   "The fictional Philipp Lord Chandos, a celebrated young poet of twenty-six, writes in 1603 to his older mentor Francis Bacon to explain two years of silence: he no longer feels he is the man who wrote his poems, and has lost the ability to speak or think about anything coherently. Hofmannsthal wrote it in the summer of 1902.",
   "虚构的菲利普·钱多斯勋爵是位二十六岁、早负盛名的诗人。1603 年，他写信给年长的导师弗朗西斯·培根，解释自己两年的沉默：他不再觉得自己是写那些诗的人，也失去了连贯地言说和思考任何事物的能力。霍夫曼斯塔尔在 1902 年夏天写成这封信。",
   "Francis Bacon", "弗朗西斯·培根", WDE + "Ein_Brief_(Hofmannsthal)"),
 S("at-felder-s1", "at-felder-leben", ["at-schoppernau"],
   "Felder's autobiography, written in 1869, the year he died at twenty-nine, and published only in 1904. A mountain farmer's son from Schoppernau who lost an eye to a doctor's blunder, he wrote socially critical village novels after the model of Jeremias Gotthelf and was fiercely opposed by the clergy.",
   "费尔德的自传写于 1869 年——那年他二十九岁就去世了——直到 1904 年才出版。他是绍珀瑙山区农民的儿子，因为医疗事故失去了一只眼睛；他仿照耶雷米亚斯·戈特黑尔夫写批判社会的乡村小说，遭到教士们的激烈敌视。",
   "Schoppernau", "绍珀瑙", WDE + "Franz_Michael_Felder"),
 S("at-holz-s1", "at-holzfaellen", ["at-ohlsdorf"],
   "From a wing chair at an 'artistic dinner' given by the Auersbergers in Vienna, the narrator watches the guests grow drunker while they wait for a Burgtheater actor, and asks himself in a long monologue why he ever came. The book caused a scandal when it appeared.",
   "在维也纳奥尔斯贝格夫妇举办的一场“艺术晚宴”上，叙述者坐在一张高背扶手椅里，看着客人们一边等一位城堡剧院的演员、一边越喝越醉，并在一段长长的独白里自问：自己当初究竟为什么要来。这本书一出版就引起了轩然大波。",
   "artistic dinner", "艺术晚宴", WDE + "Holzf%C3%A4llen"),
 S("at-beton-s1", "at-beton", ["at-ohlsdorf"],
   "Rudolf, the narrator, lives withdrawn in his house at Peiskam, part of Ohlsdorf, where Bernhard himself had his farmhouse. For ten years he has been preparing a study of his favourite composer, Mendelssohn, piling up material, and he cannot get past the first sentence.",
   "叙述者鲁道夫隐居在佩斯卡姆的家里——那里属于奥尔斯多夫，伯恩哈德自己的农舍就在那儿。十年来，他一直在准备写一部关于他最喜爱的作曲家门德尔松的研究，资料堆积如山，却连第一句都写不出来。",
   "Mendelssohn", "门德尔松", WDE + "Beton_(Roman)"),
]
append("at", E, "12-06: excerpts for books that had none (German originals with our English and Chinese; scene notes), all draft")
for e in E[:5]: print("--", e["id"]); print(e["text_orig"][:300])
