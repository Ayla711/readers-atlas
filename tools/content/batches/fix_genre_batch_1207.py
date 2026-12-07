"""12-07 follow-up to add_genre_batch_1207.py: The Last Temptation of Christ moved from Jerusalem (only the film puts the money changers scene there) to Antibes, where the novel took its final form; the Raven and Court Green photos replaced. Run from the app dir."""
import json, os, re, sys
sys.path.insert(0, "tools/content"); import batchlib as b
APP = os.getcwd(); M = "12-07: Last Temptation moved from Jerusalem to Antibes (tools/content/batches/fix_genre_batch_1207.py)"
FS = "https://fr.wikipedia.org/wiki/La_Derni%C3%A8re_Tentation_du_Christ_(roman) ('Le roman prend sa forme finale à Antibes en 1950-1951, ville où l'auteur a écrit la majeure partie de ses romans les plus connus'); https://fr.wikipedia.org/wiki/Nikos_Kazantzakis ('démissionne de ce poste en 1948 et s'installe à Antibes')"
# 1. drop the Jerusalem scene note
p = "data/il/lines.js"; s = open(p, encoding="utf-8").read()
s2 = re.sub(r'  \{ id: "il-lt-1".*\n', "", s); assert s2 != s; open(p, "w", encoding="utf-8").write(s2)
# 2. Antibes place + scene note
b.init(APP, "", "fr", "2026-12-07")
place = b.PIL("fr-antibes", "Antibes", "昂蒂布", 43.5808, 7.1239, "Antibes", "https://en.wikipedia.org/wiki/Antibes (coordinates)",
  "Old town of Antibes on the Côte d'Azur. Nikos Kazantzakis settled here in 1948, after leaving his UNESCO post, and wrote most of his best-known novels in the town; The Last Temptation of Christ took its final form here in 1950–51. The pin marks the town",
  "蓝色海岸上的昂蒂布老城。1948 年卡赞扎基斯辞去联合国教科文组织的职务，在这里定居，他最有名的几部小说大多写于此地；《基督的最后诱惑》1950 至 1951 年在这里定稿。图钉标在城里",
  ["the-last-temptation"], city=True, fact_source=FS)
b.append(b.data("places.js"), [place], M)
line = b.S("fr-lt-1", "the-last-temptation", "fr-antibes", "The novel as a whole", "全书",
  "Kazantzakis's novel follows Jesus through the last months of his ministry, a man full of doubt who struggles with fear, pride and lust, up to his arrest, trial and crucifixion; dying on the cross, he is shown a vision of an ordinary life married to Mary Magdalene, and turns it down. A first version was written on the island of Aegina in 1942 as The Memoirs of Christ. Kazantzakis settled in Antibes in 1948, and it was here, in 1950–51, that the novel took its final form; most of his best-known novels were written in this town",
  "卡赞扎基斯的这部小说跟着耶稣走过传道的最后几个月：他满怀疑虑，与恐惧、骄傲和情欲搏斗，直到被捕、受审、钉上十字架；临死时他看见一个幻象，自己和抹大拉的马利亚成婚，过上普通人的一生，最终他拒绝了这最后的诱惑。小说初稿 1942 年写于埃伊纳岛，题为《基督回忆录》。1948 年卡赞扎基斯在昂蒂布定居，1950 至 1951 年就在这里给小说定稿；他最有名的几部小说大多写于这座小城",
  ["Antibes", "took its final form"], ["昂蒂布", "定稿"], FS)
b.append(b.data("lines.js"), [line], M)
# 3. remove the two weak photos so new ones can be attached
for pid, cc in (("us-poe-brennan-farmhouse", "us"), ("uk-court-green", "uk")):
    p = f"data/{cc}/places.js"; s = open(p, encoding="utf-8").read()
    s2 = re.sub(r'(\{ id: "' + pid + r'".*?), photo: \{[^{}]*\}', r"\1", s); assert s2 != s, pid
    open(p, "w", encoding="utf-8").write(s2)
cr = open("docs/photo-credits.md", encoding="utf-8").read()
for f in ("File:EdgarAllanPoe_84th.jpg", "File:St_Peter%27s_Church", "File:St_Peter's_Church"):
    cr = "\n".join(l for l in cr.split("\n") if f not in l)
open("docs/photo-credits.md", "w", encoding="utf-8").write(cr)
print("ok")
