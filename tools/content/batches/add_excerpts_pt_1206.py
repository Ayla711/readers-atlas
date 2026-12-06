"""12-06: excerpts for the books pinned to Portuguese places that had none (all of Europe in one go). Pessoa's Keeper
of Sheep: lines cut from Portuguese Wikisource, with our own English and Chinese. The rest are in copyright: a scene
note in our own words, checked against Wikipedia (the three Lobo Antunes notes stay with what Wikipedia says about the
books, which is little). All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_pt_1206.py"""
import os, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("pt")
WPT = "https://pt.wikipedia.org/wiki/"
sources({"pt-guardador-rebanhos": "https://pt.wikisource.org/wiki/O_Guardador_de_Rebanhos"})
LA = W + "Ant%C3%B3nio_Lobo_Antunes"
E = [
 G("pt-guardador-x1", "pt-guardador-rebanhos", ["pt-casa-pessoa"], "Poem XX, 'O Tejo é mais belo…'", "第二十首《特茹河更美……》",
   "Portuguese Wikisource, O Tejo é mais belo",
   V("wspt", "tejo", "O Tejo desce de Espanha", 8), "o rio da minha aldeia",
   "The Tagus comes down from Spain\nand the Tagus enters the sea in Portugal.\nEveryone knows that.\nBut few know which is the river of my village\nand where it goes\nand where it comes from.\nAnd so, because it belongs to fewer people,\nthe river of my village is freer and greater.",
   "the river of my village",
   "特茹河从西班牙流下来，\n特茹河在葡萄牙入海。\n这谁都知道。\n可很少有人知道我村里那条河叫什么，\n它流向哪里，\n又从哪里来。\n所以，正因为它属于更少的人，\n我村里的那条河更自由，也更大。",
   "我村里的那条河"),

 S("pt-cegueira-s1", "pt-ensaio-cegueira", ["pt-casa-bicos"],
   "An unexplained epidemic of blindness strikes almost everyone in an unnamed city, and society quickly breaks down. A handful of nameless people, among them an eye doctor and his patients, are quarantined in a filthy, overcrowded asylum; only the doctor's wife can still see. The Nobel committee named it when Saramago won the prize in 1998.",
   "一种原因不明的失明症几乎席卷了一座无名城市里的每一个人，社会秩序迅速崩塌。几个没有名字的人——其中有一位眼科医生和他的病人——被隔离在一所肮脏拥挤的旧精神病院里；只有医生的妻子还看得见。1998 年萨拉马戈获诺贝尔奖时，评委会特别提到了这部小说。",
   "the doctor's wife", "医生的妻子", W + "Blindness_(novel)"),
 S("pt-cerco-s1", "pt-cerco-de-lisboa", ["pt-casa-bicos"],
   "Raimundo Silva, a meticulous Lisbon proofreader rushed to finish a history of the 1147 siege, slips the word 'not' into one sentence, so that the Crusaders now refuse to help the Portuguese king take Lisbon from the Moors. His new supervisor, Maria Sara, urges him to write that other history himself.",
   "里斯本一位一丝不苟的校对员莱蒙多·席尔瓦被催着赶完一部讲 1147 年里斯本之围的史书，他在一句话里偷偷加了个“不”字，于是十字军就没有帮葡萄牙国王从摩尔人手里夺下里斯本。他的新上司玛丽亚·萨拉鼓励他亲手写出这另一段历史。",
   "'not'", "“不”字", W + "The_History_of_the_Siege_of_Lisbon"),
 S("pt-jangada-s1", "pt-jangada-de-pedra", ["pt-casa-bicos"],
   "The Iberian Peninsula breaks off from the rest of Europe and floats free into the Atlantic. While bureaucrats around the world scramble to cope, five people from across Portugal and Spain are drawn together and travel through the peninsula as it drifts.",
   "伊比利亚半岛从欧洲大陆断开，漂进了大西洋。全世界的官僚手忙脚乱地应付，而来自葡萄牙和西班牙各地的五个人却越走越近，在这块漂流的陆地上一起旅行。",
   "floats free into the Atlantic", "漂进了大西洋", W + "The_Stone_Raft"),
 S("pt-nomes-s1", "pt-todos-os-nomes", ["pt-casa-bicos"],
   "Senhor José, a fifty-year-old clerk at the Central Registry of Births, Marriages and Deaths in an unnamed city, and the only character given a name, slips in at night to steal the cards of famous people, takes the card of an unknown woman by mistake, and sets out to find her.",
   "若泽先生五十岁上下，在一座无名城市的出生、婚姻和死亡中央登记处当小职员，也是书里唯一有名字的人。他夜里溜进档案馆，想偷名人的登记卡，却错拿了一张陌生女人的卡片，于是开始去找她。",
   "an unknown woman", "陌生女人", W + "All_the_Names"),
 S("pt-caim-s1", "pt-caim", ["pt-casa-bicos"],
   "Saramago's last novel (2009) turns from the Gospels to the Hebrew Bible: Cain wanders through stories of the Old Testament, watching them unfold, and his hatred of God grows with each one.",
   "萨拉马戈的最后一部小说（2009），从福音书转向希伯来圣经：该隐在旧约的一个个故事里游荡，亲眼看着它们发生，对上帝的恨也一次比一次深。",
   "hatred of God", "对上帝的恨", W + "Cain_(novel)"),
 S("pt-sophia-s1", "pt-sophia-poems", ["pt-graca"],
   "From her first book, Poesia (1944), Sophia's poems keep returning to the sea; since 2005 some of them have been set out for visitors to read in the rest areas of the Lisbon Oceanarium. She died in Lisbon on 2 July 2004, and in 2014 parliament voted unanimously to move her remains to the National Pantheon.",
   "从第一本诗集《诗》（1944）起，索菲娅的诗就一再回到大海；2005 年以来，她的一些诗被放在里斯本海洋馆的休息区，供游人阅读。她 2004 年 7 月 2 日在里斯本去世；2014 年，葡萄牙议会一致决定把她的遗骸迁入国家先贤祠。",
   "the sea", "大海", W + "Sophia_de_Mello_Breyner_Andresen"),
 S("pt-naus-s1", "pt-regresso-caravelas", ["pt-miguel-bombarda"],
   "As Naus (1988), which Wikipedia counts among Lobo Antunes's most important novels, came out three years after he left psychiatry here for writing; Gregory Rabassa's English translation, The Return of the Caravels, followed in 2003.",
   "《船》（1988）被维基百科列为洛博·安图内斯最重要的小说之一，出版时他离开这里的精神科、专心写作已经三年；格雷戈里·拉巴萨的英译本《卡拉维尔船的归来》2003 年问世。",
   "most important novels", "最重要的小说", LA),
 S("pt-fado-s1", "pt-fado-alexandrino", ["pt-miguel-bombarda"],
   "Lobo Antunes published Fado Alexandrino in 1983, while he was still practising psychiatry, mainly at the Miguel Bombarda hospital; it is one of the novels Wikipedia names as his most important. Gregory Rabassa translated it into English in 1990.",
   "洛博·安图内斯 1983 年出版《亚历山大体法朵》，那时他还在行医，主要就在米格尔·邦巴尔达医院做精神科医生；维基百科把它列为他最重要的小说之一。1990 年格雷戈里·拉巴萨把它译成了英文。",
   "still practising psychiatry", "还在行医", LA),
 S("pt-tratado-s1", "pt-tratado-paixoes", ["pt-miguel-bombarda"],
   "Lobo Antunes's novel of 1990, published five years after he left medicine and the Miguel Bombarda hospital to give himself to literature. He went on to write more than twenty novels, translated into more than thirty languages.",
   "洛博·安图内斯 1990 年的小说，出版于他离开医学、离开米格尔·邦巴尔达医院专心写作五年之后。他一生写了二十多部小说，被译成三十多种语言。",
   "five years after", "五年之后", LA),
 S("pt-sinais-s1", "pt-sinais-de-fogo", ["pt-figueira-da-foz"],
   "Jorge de Sena's autobiographical novel, left unfinished and published in 1979, the year after his death. Its narrator, Jorge, just out of adolescence and a new university student, lodges in his uncle's house; the story moves between Lisbon and Figueira da Foz in the 1930s, alongside the Spanish Civil War, and two Spanish republicans are in hiding.",
   "若热·德·塞纳的自传体小说，没有写完，1979 年、也就是他去世后第二年出版。叙述者若热刚走出少年时代，是个新入学的大学生，借住在叔叔家里；故事在三十年代的里斯本和菲格拉达福什之间展开，与西班牙内战同时发生，书中还有两个躲藏起来的西班牙共和派人士。",
   "Spanish Civil War", "西班牙内战", WPT + "Sinais_de_Fogo"),
]
append("pt", E, "12-06 excerpts")
