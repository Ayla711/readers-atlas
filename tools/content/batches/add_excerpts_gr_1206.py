"""12-06: excerpts for the books pinned to Greek places that had none (all of Europe in one go): lines cut from Greek
Wikisource (ancient Greek), with our own English and Chinese. All draft.
Run from the repo root: python3 -I tools/content/batches/add_excerpts_gr_1206.py"""
import os, re, sys
sys.path.insert(0, os.path.join(os.getcwd(), "tools/content")); from excerpt_kit import *
init("gr")
WSG = "https://el.wikisource.org/wiki/"
sources({"electra-sophocles": WSG + "%CE%97%CE%BB%CE%AD%CE%BA%CF%84%CF%81%CE%B1_(%CE%A3%CE%BF%CF%86%CE%BF%CE%BA%CE%BB%CE%AE)",
         "the-persians": WSG + "%CE%A0%CE%AD%CF%81%CF%83%CE%B1%CE%B9",
         "philoctetes": WSG + "%CE%A6%CE%B9%CE%BB%CE%BF%CE%BA%CF%84%CE%AE%CF%84%CE%B7%CF%82",
         "works-and-days": WSG + "%CE%88%CF%81%CE%B3%CE%B1_%CE%BA%CE%B1%CE%B9_%CE%B7%CE%BC%CE%AD%CF%81%CE%B1%CE%B9"})
lead = lambda t: re.sub(r"(?m)^\d+\s+", "", t)   # the edition's line numbers at the start of a line
E = [
 G("gr-electra-x1", "electra-sophocles", ["gr-mycenae"], "Prologue, lines 8–10 (the Old Man to Orestes)", "开场，第 8—10 行（老仆对俄瑞斯忒斯说）",
   "Greek Wikisource, Ἠλέκτρα",
   V("wsel", "elektra", "Ἥρας ὁ κλεινὸς ναός", 3), "Μυκήνας τὰς πολυχρύσους",
   "…the famous temple of Hera; and where we have come,\nyou may say you see Mycenae, rich in gold,\nand this house of the sons of Pelops, rich in death,",
   "Mycenae, rich in gold",
   "……赫拉那座有名的神庙；而我们来到的地方，\n你可以说，你看见的就是多金的迈锡尼，\n就是珀罗普斯子孙这座死人无数的宫殿，",
   "多金的迈锡尼"),
 G("gr-persians-x1", "the-persians", ["gr-salamis"], "The Messenger, lines 402–405", "报信人，第 402—405 行",
   "Greek Wikisource, Πέρσαι",
   lead(V("wsel", "persai", "πολλὴν βοήν", 4)), "ὦ παῖδες Ἑλλήνων",
   "a great shout: 'Sons of the Greeks, go on,\nset your fatherland free, set free\nyour children, your wives, the seats of your fathers' gods\nand the tombs of your ancestors: now the fight is for everything.'",
   "Sons of the Greeks",
   "一片震天的呼喊：“希腊的儿子们，冲啊，\n解放你们的祖国，解放\n你们的孩子、妻子，祖先诸神的殿堂，\n还有先人的坟墓：此刻的战斗，为的是一切。”",
   "希腊的儿子们"),
 G("gr-philoctetes-x1", "philoctetes", ["gr-lemnos"], "Opening, lines 1–2 (Odysseus)", "开头第 1—2 行（奥德修斯）",
   "Greek Wikisource, Φιλοκτήτης",
   V("wsel", "philo", "ἀκτὴ μὲν ἥδε", 2), "Λήμνου",
   "This is the shore of the sea-girt land\nof Lemnos, untrodden by men and uninhabited,",
   "Lemnos",
   "这里就是四面环海的利姆诺斯\n岛的海岸，无人踏足，也无人居住，",
   "利姆诺斯"),
 G("gr-erga-x1", "works-and-days", ["gr-ascra"], "Lines 639–640 (Hesiod's father)", "第 639—640 行（赫西俄德的父亲）",
   "Greek Wikisource, Ἔργα καὶ ἡμέραι",
   V("wsel", "erga", "νάσσατο δ᾽ ἄγχ᾽ Ἑλικῶνος", 2), "Ἄσκρῃ",
   "and he settled near Helicon in a wretched village,\nAscra, bad in winter, hard in summer, good at no time.",
   "Ascra",
   "他在赫利孔山旁一个可怜的村子里住下，\n就是阿斯克拉——冬天糟，夏天苦，没有一时是好的。",
   "阿斯克拉"),
]
append("gr", E, "12-06 excerpts")
