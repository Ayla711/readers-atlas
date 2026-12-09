"""12-08: books taken off big-city pins they were only loosely tied to (docs/city-pin-audit-1208.md, group A; the owner's
rule: no big-city pin unless the book's content or its author has a clear or deep tie to the city).
Moved to a place of the author's: Eichendorff's Taugenichts (Vienna -> Łubowice, his birthplace), Walcott's Dream on
Monkey Mountain (Toronto -> Gros Islet, St Lucia), Naipaul's An Area of Darkness (Delhi -> Lion House, Chaguanas),
Adichie's We Should All Be Feminists (London -> Nsukka). Removed: Alice's line on London, Catch-22's line on Denver
(both books keep their other pins). Kept, with the tie now written into the place note: Fever Dream on Buenos Aires,
The Sacred Wood and The City & the City on London, The Varieties of Religious Experience on Edinburgh, July's People
on Johannesburg. Facts from the English Wikipedia pages named below, fetched 12-08.
Usage: python3 -I fix_city_pins_1208.py <app_dir>"""
import json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b
APP = sys.argv[1]; W = "https://en.wikipedia.org/wiki/"
M = "12-08: off the big-city pins (tools/content/batches/fix_city_pins_1208.py)"

def take(cc, lid):
    p = f"{APP}/data/{cc}/lines.js"; s = open(p, encoding="utf-8").read()
    m = re.search(r'^  \{ id: "' + re.escape(lid) + r'".*\n', s, re.M); assert m, lid
    open(p, "w", encoding="utf-8").write(s[:m.start()] + s[m.end():]); return m.group(0)
def field(rec, k):
    m = re.search(r'\b' + k + r': "((?:[^"\\]|\\.)*)"', rec); assert m, k; return json.loads('"' + m.group(1) + '"')

moves = [  # (old cc, old id, new cc, new id, book, new place, [(old, new) en], [(old, new) zh], hl_en, hl_zh, extra source)
 ("at", "at-taugenichts-1", "pl", "pl-taugenichts-1", "pl-lubowice",
  ("The pin is", None), ("图钉标在故事出发和归来的维也纳", "这部小说挂在艾兴多夫的出生地武博维采"), ["Łubowice"], ["武博维采"], W + "Joseph_Freiherr_von_Eichendorff"),
 ("ca", "ca-dream-on-monkey-mountain-1", "lc", "lc-dream-on-monkey-mountain-1", "lc-gros-islet",
  None, None, ["St Lucia"], ["圣卢西亚"], W + "Derek_Walcott"),
 ("in", "in-area-of-darkness-1", "tt", "tt-area-of-darkness-1", "tt-lion-house",
  None, None, ["Chaguanas"], ["查瓜纳斯"], W + "An_Area_of_Darkness ('Naipaul's reckoning with his ancestral homeland')"),
 ("uk", "uk-wsabf-1", "ng", "ng-wsabf-1", "ng-nsukka",
  None, None, ["Nsukka"], ["恩苏卡"], W + "Chimamanda_Ngozi_Adichie")]
tails = {"pl-taugenichts-1": (" It is pinned on Łubowice, where Eichendorff was born", ""),
         "lc-dream-on-monkey-mountain-1": (" It is pinned on St Lucia, Walcott's own island, and not on the city where it was first staged", "。这部戏挂在沃尔科特自己的岛圣卢西亚，而不是首演的那座城市"),
         "tt-area-of-darkness-1": (" The book is Naipaul's reckoning with his ancestral homeland; it is pinned on his family's house at Chaguanas in Trinidad, and not on any one of the Indian cities he passed through", "。这本书是奈保尔同祖先故土的一次清算；这里把它挂在特立尼达查瓜纳斯他家族的房子上，而不是他途经的某一座印度城市"),
         "ng-wsabf-1": (" It is pinned on Nsukka, the university town where Adichie grew up, and not on the city where the talk was given", "。这篇文字挂在阿迪契长大的大学城恩苏卡，而不是演讲所在的那座城市")}
for occ, oid, ncc, nid, place, en_sub, zh_sub, hen, hzh, src in moves:
    rec = take(occ, oid)
    en, zh = field(rec, "text_en").rstrip().rstrip("."), field(rec, "text_zh").rstrip().rstrip("。")
    if nid == "pl-taugenichts-1":
        en = re.sub(r"\s*The pin is[^.]*$", "", en).rstrip().rstrip("."); zh = zh.replace("图钉标在故事出发和归来的维也纳", "这部小说挂在艾兴多夫的出生地武博维采").rstrip("。")
        assert "武博维采" in zh, zh[-60:]
        en += "." + tails[nid][0]
    else:
        en += "." + tails[nid][0]; zh += tails[nid][1]
    b.init(APP, "", ncc, "2026-12-08")
    b.append(b.data("lines.js"), [b.S(nid, field(rec, "book_id"), place, field(rec, "location"), field(rec, "location_zh"), en, zh, hen, hzh, field(rec, "fact_source") + " ; " + src)], M)

take("uk", "alice-2"); take("us", "catch22-us-s1")

notes = {  # place id -> (file cc, add_en, add_zh)
 "ar-buenos-aires": ("Samanta Schweblin was born in Buenos Aires in 1978 and now lives in Berlin; her Fever Dream (2014) is set in the Argentine countryside and is pinned on her own city", "萨曼塔·施维伯林 1978 年生在布宜诺斯艾利斯，现居柏林；她的《营救距离》（2014）写的是阿根廷乡间，这里挂在她自己的城市"),
 "london": ("T. S. Eliot moved to the United Kingdom in 1914, settled and worked here, and from 1917 was at Lloyds Bank in London; The Sacred Wood (1920) belongs to those years. China Miéville was brought up in Willesden and has lived in London since early childhood; the two cities of his The City & the City are invented, so the novel is pinned on his own", "T. S. 艾略特 1914 年来到英国，在这里定居、工作，1917 年起在伦敦的劳埃德银行任职，《圣林》（1920）就写于这些年。柴纳·米耶维在威尔斯登长大，从小住在伦敦；《城与城》里的两座城都是虚构的，所以挂在他自己的城市"),
 "edinburgh": ("William James's The Varieties of Religious Experience is made of the Gifford Lectures on natural theology that he delivered at the University of Edinburgh between 1901 and 1902", "威廉·詹姆斯的《宗教经验种种》，就是他 1901 至 1902 年在爱丁堡大学讲的吉福德自然神学讲座整理成的书"),
 "za-johannesburg": ("Gordimer was born near Springs, a mining town outside Johannesburg, and died in Johannesburg", "戈迪默生在约翰内斯堡城外的矿镇斯普林斯附近，在约翰内斯堡去世")}
for pid, (aen, azh) in notes.items():
    hits = [f for f in sorted(os.listdir(f"{APP}/data")) if os.path.exists(f"{APP}/data/{f}/places.js") and f'{{ id: "{pid}"' in open(f"{APP}/data/{f}/places.js", encoding="utf-8").read()]
    assert len(hits) == 1, (pid, hits)
    path = f"{APP}/data/{hits[0]}/places.js"; s = open(path, encoding="utf-8").read()
    m = re.search(r'^  \{ id: "' + re.escape(pid) + r'".*$', s, re.M); rec = m.group(0)
    for k, sent, sep, stop in (("note", azh, "。", "。"), ("note_en", aen, ". ", ".")):
        mm = re.search(r'\b' + k + r': "((?:[^"\\]|\\.)*)"', rec); assert mm, (pid, k)
        cur = json.loads('"' + mm.group(1) + '"').rstrip().rstrip(stop)
        rec = rec[:mm.start(1)] + json.dumps(cur + sep + sent, ensure_ascii=False)[1:-1] + rec[mm.end(1):]
    open(path, "w", encoding="utf-8").write(s[:m.start()] + rec + s[m.end():])
print("4 moved, 2 removed, 4 notes extended")
