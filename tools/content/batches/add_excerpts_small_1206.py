"""12-06: excerpts for the last European countries with a book or two still without one (Estonia, Bosnia, Belarus,
Switzerland, Lithuania, Latvia; all of Europe in one go). The Belarusian Fife: a passage cut from Belarusian Wikisource,
with our own English and Chinese. The Kitten's Mill (no text here) and the books in copyright: a scene note in our own
words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_small_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
WET, WHR, WLT, WLV = ("https://%s.wikipedia.org/wiki/" % h for h in ("et", "hr", "lt", "lv"))
B = {}
init("ee")
B["ee"] = [
 S("ee-kooparahvas-s1", "kooparahvas", ["ee-tallinn"],
   "Mihkel Mutt's novel Kooparahvas läheb ajalukku ('The cave people go down in history'), known in English as The Cavemen Chronicle, appeared in 2012 and won the Virumaa literary award in 2013.",
   "米赫克尔·穆特的小说《洞穴人走进历史》，英译名《洞穴人编年史》，2012 年出版，2013 年获维鲁马文学奖。",
   "The Cavemen Chronicle", "洞穴人编年史", W + "Mihkel_Mutt"),
 S("ee-lasnamae-s1", "lasnamae-lunastaja", ["ee-tallinn"],
   "Tallinn, mostly Lasnamäe, around 1997, at the time of the first economic crisis: Natalja Filippovna, a Russian woman of a little over forty-five, raises her teenage daughter Sofia alone, and her life is turned upside down when she is laid off from an electronics factory. The critic Märt Väljataga called it a rare attempt at a Christian novel.",
   "1997 年前后、第一次经济危机时的塔林，主要在拉斯纳迈：四十五岁出头的俄罗斯女人娜塔利娅·菲利波夫娜独自带着十几岁的女儿索菲娅过日子，被电子厂裁员后，生活一下子天翻地覆。评论家马尔特·韦利亚塔加称它是一次难得的写基督教小说的尝试。",
   "Lasnamäe", "拉斯纳迈", WET + "Lasnam%C3%A4e_lunastaja"),
 S("ee-martens-s1", "professor-martensi-arasoit", ["ee-parnu"],
   "On a train journey from his home town of Pärnu to St Petersburg, Friedrich Fromhold Martens, born in Pärnu in 1845, the great expert in international law who represented Russia at the Hague Peace Conference of 1899, looks back over his life, and over the 'double' he discovers in Georg Friedrich Martens.",
   "1845 年生于派尔努的弗里德里希·弗罗姆霍尔德·马滕斯是国际法的权威，曾代表俄国出席 1899 年的海牙和平会议。在从故乡派尔努开往圣彼得堡的火车上，他回顾自己的一生，也回想起他发现的那个“替身”——格奥尔格·弗里德里希·马滕斯。",
   "train journey", "火车上", W + "Professor_Martens%27_Departure"),
]
B["ba"] = [
 S("ba-dvori-s1", "dvori-od-oraha", ["ba-sarajevo"],
   "Told in reverse chronological order, a saga of the family of Regina Delavale, born Sikirić, from the Austro-Hungarian occupation of Bosnia and Herzegovina in 1878 to the wars of the 1990s, painting the upheavals of the twentieth century through the lives of some forty members of the Delavale and Sikirić families.",
   "小说按倒叙写成，是雷吉娜·德拉瓦莱（娘家姓西基里奇）一家的家族史诗，从 1878 年奥匈帝国占领波黑一直写到二十世纪九十年代的战争，借德拉瓦莱和西基里奇两家四十来口人的命运，画出二十世纪的种种动荡。",
   "reverse chronological order", "倒叙", WHR + "Miljenko_Jergovi%C4%87"),
 S("ba-rod-s1", "rod-jergovic", ["ba-sarajevo"],
   "Jergović's novels turn on the members of his own family and their histories; Rod (2013) is one of them. Russell Scott Valentino's English translation, Kin (2021), won AATSEEL's prize for the best prose translation into English in 2023.",
   "耶尔戈维奇的小说写的都是他自己的家人和他们的历史，《族》（2013）就是其中一部。罗素·斯科特·瓦伦蒂诺的英译本《亲族》（2021）获得 2023 年美国斯拉夫与东欧语言教师协会的最佳散文英译奖。",
   "his own family", "自己的家人", W + "Miljenko_Jergovi%C4%87"),
]
B["by"] = [
 G("by-dudka-x1", "dudka-bielaruskaja", ["by-kusliany"], "Preface", "序言", "Belarusian Wikisource, Dudka białaruskaja (1891), Pradmowa",
   P("wsbe", "pradmowa", "Nia pakidajcież", "adieża duszy."), "mowy naszaj biełaruskaj",
   "Do not abandon our Belarusian language, lest you die! People are known by their speech or by their clothes, by what each one wears; and so speech, language, is the clothing of the soul.",
   "our Belarusian language",
   "不要丢掉我们的白俄罗斯语言，免得你们死去！认人，要么凭说话，要么凭穿着，看各人穿什么；所以说话、语言，就是灵魂的衣裳。",
   "我们的白俄罗斯语言"),
]
B["ch"] = [
 S("ch-aleph-s1", "el-aleph", ["ch-cimetiere-rois"],
   "Borges's collection of 1949, most of its stories fantasies, in his own words, on themes such as identity and immortality; the title story describes the Aleph, a point in space that holds all other spaces at once.",
   "博尔赫斯 1949 年的小说集，按他自己的说法，大多属于幻想文学，写的是身份、不朽之类的主题。同名小说写“阿莱夫”——空间中的一个点，同时包含着其他所有的空间。",
   "a point in space", "空间中的一个点", W + "The_Aleph_and_Other_Stories"),
]
B["lt"] = [
 S("lt-ragana-s1", "ragana-ir-lietus", ["lt-antakalnis"],
   "Three intertwined stories, a woman of today's passion for a priest, a medieval witch and Mary Magdalene, in Ivanauskaitė's most scandalous novel (1993). When it first came out it was banned from sale in Lithuania for two weeks, said not to fit the nation's ethical norms.",
   "伊万纳乌斯凯特最惹争议的小说（1993）把三条故事线紧紧交织在一起：一个当代女人对一位神父的激情，一个中世纪女巫的故事，还有抹大拉的马利亚的故事。初版问世时，它在立陶宛被禁售两个星期，理由是不符合民族的道德规范。",
   "banned from sale", "禁售", WLT + "Ragana_ir_lietus"),
]
B["lv"] = [
 S("lv-kakisa-s1", "kakisa-dzirnavas", ["lv-saulrieti"],
   "Skalbe's best-loved literary fairy tale, from the collection Winter Tales (1913), which he wrote in prison; Roze Stiebra made it into an animated film in 1993. In the 2014 'Big Read' it was voted Latvian readers' favourite book.",
   "斯卡尔贝最受喜爱的文学童话，收在他狱中写成的童话集《冬天的童话》（1913）里；1993 年，罗泽·斯蒂布拉把它拍成了动画片。在 2014 年的“大阅读”评选中，它被拉脱维亚读者选为最受欢迎的书。",
   "Winter Tales", "冬天的童话", WLV + "K%C4%81rlis_Skalbe"),
]
for cc, E in B.items():
    init(cc); append(cc, E, "12-06 excerpts")
