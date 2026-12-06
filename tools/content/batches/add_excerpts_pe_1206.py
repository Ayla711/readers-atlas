"""12-06: excerpts for the books pinned to Peruvian places that had none (the rest of the world after Europe). Palma and
Vallejo: a passage cut from Project Gutenberg or Spanish Wikisource, with our own English and Chinese. Books in
copyright: a scene note in our own words, checked against Wikipedia. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_pe_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("pe")
WSE = "https://es.wikisource.org/wiki/"
sources({"trilce": WSE + "Trilce", "poemas-humanos": WSE + "Poemas_humanos",
         "spain-take-this-chalice": WSE + "Espa%C3%B1a,_aparta_de_m%C3%AD_este_c%C3%A1liz_(1939)"})
E = [
 G("pe-palma-x1", "tradiciones-peruanas", ["pe-palma-house"], "'The Countess's Powders', opening", "《伯爵夫人的药粉》开头",
   "Project Gutenberg 21282, Tradiciones peruanas",
   P("pg", "21282", "En una tarde de junio de 1631", "salmos y preces."), "las iglesias de Lima",
   "One afternoon in June 1631 all the bells of all the churches of Lima were tolling for mournful rogations, and the monks of the four religious orders then in the city, gathered in full choir, were chanting psalms and prayers.",
   "the churches of Lima",
   "1631 年 6 月的一个下午，利马所有教堂的钟都在为祈祷消灾而哀鸣，当时城里四个修会的修士们齐聚唱诗席，唱着圣诗和祷文。",
   "利马所有教堂"),
 G("pe-trilce-x1", "trilce", ["pe-santiago-de-chuco"], "Poem III, lines 1–4", "第三首，第 1—4 行", "Spanish Wikisource, Trilce/III",
   V("wses", "trilce3", "Las personas mayores", 4), "el ciego Santiago",
   "The grown-ups,\nwhat time will they be back?\nBlind Santiago strikes six,\nand it is already very dark.",
   "Blind Santiago strikes six",
   "大人们\n什么时候才回来？\n瞎子圣地亚哥敲了六点，\n天已经很黑了。",
   "瞎子圣地亚哥敲了六点"),
 G("pe-piedra-x1", "poemas-humanos", ["pe-santiago-de-chuco"], "'Black stone on a white stone', lines 1–2", "《白石上的黑石》，第 1—2 行",
   "Spanish Wikisource, Piedra negra sobre una piedra blanca",
   V("wses", "piedra", "Me moriré en París", 2), "Me moriré en París",
   "I will die in Paris in a downpour,\non a day I already remember.",
   "I will die in Paris",
   "我将在巴黎死去，在一场大雨里，\n在我已经记得的某一天。",
   "我将在巴黎死去"),
 G("pe-espana-x1", "spain-take-this-chalice", ["pe-santiago-de-chuco"], "Poem XV, opening", "第十五首开头",
   "Spanish Wikisource, España, aparta de mí este cáliz",
   V("wses", "espana", "Niños del mundo", 3), "si cae España",
   "Children of the world,\nif Spain falls (I mean, it's just a manner of speaking),\nif she falls",
   "if Spain falls",
   "世界的孩子们，\n如果西班牙倒下——我是说，只是打个比方——\n如果她倒下",
   "如果西班牙倒下"),

 S("pe-julia-s1", "aunt-julia", ["pe-vargas-llosa-house"],
   "Lima in the 1950s: Marito, an eighteen-year-old student and would-be writer who writes news bulletins at Radio Panamericana, falls for Julia, a divorcee of thirty-two who has come to stay with his relatives. The story is drawn from Vargas Llosa's own life.",
   "五十年代的利马：十八岁的大学生马里托想当作家，在泛美电台写新闻稿；他爱上了来亲戚家暂住、离过婚的三十二岁的胡利娅。故事取材于巴尔加斯·略萨自己的经历。",
   "Radio Panamericana", "泛美电台", W + "Aunt_Julia_and_the_Scriptwriter"),
 S("pe-hablador-s1", "the-storyteller-vargas-llosa", ["pe-vargas-llosa-house"],
   "Saúl Zuratas, a university student in Lima, leaves the city behind and becomes a 'storyteller' for the Machiguenga people of the Amazon. The novel turns on the argument over Peru's native peoples: leave them alone on their lands, or protect them through missionaries and the state.",
   "利马的大学生萨乌尔·苏拉塔斯离开城市，成了亚马孙地区马奇根加人的“说书人”。小说围绕着一个争论展开：秘鲁的原住民，应当让他们留在自己的土地上不受打扰，还是该由传教士和政府出面保护。",
   "Machiguenga", "马奇根加人", W + "The_Storyteller_(Vargas_Llosa_novel)"),
 S("pe-pantoja-s1", "captain-pantoja", ["pe-iquitos"],
   "Captain Pantaleón Pantoja, a model officer with no vices, is ordered against his principles to organise a service of 'visitors' for the soldiers stationed in the Amazon; he takes the mission on with total efficiency and keeps it secret from his wife Pochita. A short comic novel (1973).",
   "模范军官、毫无恶习的潘塔莱昂·潘托哈上尉，违背自己的原则，奉命为驻守亚马孙的士兵组织一支“劳军女郎”队；他以十足的效率把任务办好，还瞒着妻子波奇塔。一部篇幅不长的喜剧小说（1973）。",
   "Pantaleón Pantoja", "潘塔莱昂·潘托哈", W + "Captain_Pantoja_and_the_Special_Service"),
 S("pe-abril-s1", "red-april", ["pe-ayacucho"],
   "During the presidential elections and Holy Week of 2000, the associate district prosecutor Félix Chacaltana Saldívar investigates a series of murders said to be the work of a resurgent Shining Path, in a country still marked by the war of the 1980s and 90s. It won the Alfaguara Prize in 2006.",
   "2000 年总统大选和圣周期间，副地区检察官费利克斯·查卡尔塔纳·萨尔迪瓦尔调查一连串据说是“光辉道路”卷土重来所犯的谋杀案；这个国家仍然带着八九十年代那场战争留下的伤痕。小说获 2006 年阿尔法瓜拉奖。",
   "Holy Week", "圣周", W + "Red_April"),
]
append("pe", E, "12-06 excerpts")
