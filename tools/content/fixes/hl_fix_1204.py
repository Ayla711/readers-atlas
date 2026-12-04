"""2026-12-04 highlight fix.

Bug: on a place page the highlighted words of a line were often a character
or a theme, not the place (e.g. Basti at Lahore highlighted "Rupnagar").
Rule: when the pinned place's own name appears in both text_en and text_zh,
it goes first in highlight_en / highlight_zh. Existing highlights are kept
(in-book names such as Jefferson stay), except pk-bs-1 where the user asked
for Lahore instead of Rupnagar. Pairs were vetted by hand; mismatched
en/zh pairs were left out.

Usage: python3 tools/content/fixes/hl_fix_1204.py .
"""
import json, re, sys
ROOT = sys.argv[1] if len(sys.argv) > 1 else "."
FIX = {
 "ar": {
  "ar-ete-s1": [
   "Buenos Aires",
   "布宜诺斯艾利斯",
   "prepend"
  ]
 },
 "be": {
  "be-sorrow-s1": [
   "Kortrijk",
   "科特赖克",
   "prepend"
  ]
 },
 "ca": {
  "fp-s1": [
   "Weston",
   "韦斯顿",
   "prepend"
  ],
  "rib-s1": [
   "Lakefield",
   "莱克菲尔德",
   "prepend"
  ],
  "kw-s1": [
   "Ucluelet",
   "尤克卢利特",
   "prepend"
  ],
  "orenda-s1": [
   "Sainte-Marie among the Hurons",
   "休伦人中的圣玛丽",
   "prepend"
  ]
 },
 "cl": {
  "cl-pau-s1": [
   "Santiago",
   "圣地亚哥",
   "prepend"
  ]
 },
 "cn": {
  "cn-mn-s1": [
   "Shanghai",
   "上海",
   "prepend"
  ],
  "cn-hf-s1": [
   "Shanghai",
   "上海",
   "prepend"
  ]
 },
 "cu": {
  "cu-sl-1": [
   "Havana",
   "哈瓦那",
   "prepend"
  ],
  "cu-pa-1": [
   "Havana",
   "哈瓦那",
   "prepend"
  ],
  "cu-nv-1": [
   "Havana",
   "哈瓦那",
   "prepend"
  ]
 },
 "es": {
  "dq-s2": [
   "El Toboso",
   "托博索",
   "prepend"
  ],
  "pla-s1": [
   "Moguer",
   "莫格尔",
   "prepend"
  ],
  "col-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "jar-s1": [
   "Jarama",
   "哈拉马河",
   "prepend"
  ],
  "cda-s1": [
   "Salamanca",
   "萨拉曼卡",
   "prepend"
  ],
  "sav-s1": [
   "Barcelona",
   "巴塞罗那",
   "prepend"
  ],
  "cdp-s1": [
   "Barcelona",
   "巴塞罗那",
   "prepend"
  ],
  "tdc-s1": [
   "Barcelona",
   "巴塞罗那",
   "prepend"
  ],
  "mds-s1": [
   "Barcelona",
   "巴塞罗那",
   "prepend"
  ],
  "jet-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "cht-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "meb-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "gci-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "chl-s1": [
   "Madrid",
   "马德里",
   "prepend"
  ],
  "pat-s1": [
   "San Sebastián",
   "圣塞巴斯蒂安",
   "prepend"
  ],
  "lef-s1": [
   "Barcelona",
   "巴塞罗那",
   "prepend"
  ],
  "sar-es-s1": [
   "Pamplona",
   "潘普洛纳",
   "prepend"
  ]
 },
 "et": {
  "et-cs-1": [
   "Addis Ababa",
   "亚的斯亚贝巴",
   "prepend"
  ],
  "et-sk-1": [
   "Addis Ababa",
   "亚的斯亚贝巴",
   "prepend"
  ]
 },
 "gr": {
  "beggar-s1": [
   "Kravara",
   "克拉瓦拉",
   "prepend"
  ],
  "tomb-s1": [
   "Lesbos",
   "莱斯博斯岛",
   "prepend"
  ],
  "schoolmistress-s1": [
   "Mytilene",
   "米蒂利尼",
   "prepend"
  ],
  "seferis-s1": [
   "Asine",
   "阿西尼",
   "prepend"
  ],
  "chimera-s1": [
   "Ermoupoli",
   "埃尔穆波利",
   "prepend"
  ],
  "smalltown-s1": [
   "Ioannina",
   "约阿尼纳",
   "prepend"
  ],
  "ismail-s1": [
   "Crete",
   "克里特",
   "prepend"
  ],
  "england-s1": [
   "Andros",
   "安德罗斯岛",
   "prepend"
  ],
  "thread-s1": [
   "Thessaloniki",
   "塞萨洛尼基",
   "prepend"
  ],
  "family-s1": [
   "Corfu",
   "科孚岛",
   "prepend"
  ],
  "mani-s1": [
   "Kardamyli",
   "卡尔达米利",
   "prepend"
  ],
  "corelli-s1": [
   "Kefalonia",
   "凯法利尼亚岛",
   "prepend"
  ],
  "king-s1": [
   "Knossos",
   "克诺索斯",
   "prepend"
  ],
  "clyt-s1": [
   "Mycenae",
   "迈锡尼",
   "prepend"
  ],
  "hadrian-s1": [
   "Athens",
   "雅典",
   "prepend"
  ]
 },
 "ie": {
  "melmoth-s1": [
   "Dublin",
   "都柏林",
   "prepend"
  ],
  "yeats-s4": [
   "Drumcliff churchyard",
   "鼓崖教堂墓地",
   "prepend"
  ],
  "playboy-s1": [
   "Inis Meáin",
   "伊尼什曼岛",
   "prepend"
  ],
  "station-s1": [
   "Lough Derg",
   "德格湖",
   "prepend"
  ],
  "fools-s1": [
   "County Cork",
   "科克郡",
   "prepend"
  ],
  "ashes-s1": [
   "Limerick",
   "利默里克",
   "prepend"
  ],
  "scripture-s1": [
   "Sligo",
   "斯莱戈",
   "prepend"
  ],
  "brooklyn-s1": [
   "Enniscorthy",
   "恩尼斯科西",
   "prepend"
  ],
  "longisland-s1": [
   "Enniscorthy",
   "恩尼斯科西",
   "prepend"
  ],
  "gathering-s1": [
   "Dublin",
   "都柏林",
   "prepend"
  ],
  "heresies-s1": [
   "Cork",
   "科克",
   "prepend"
  ],
  "solar-s1": [
   "Louisburgh",
   "路易斯堡",
   "prepend"
  ],
  "furies-s1": [
   "Goleen",
   "戈林",
   "prepend"
  ],
  "foster-s1": [
   "Clonegal",
   "克洛尼格尔",
   "prepend"
  ],
  "wind-s1": [
   "Dromahair",
   "德罗马黑尔",
   "prepend"
  ]
 },
 "il": {
  "il-oy-1": [
   "Jaffa",
   "雅法",
   "prepend"
  ],
  "il-vs-1": [
   "Rosh Pinna",
   "罗什平纳",
   "prepend"
  ]
 },
 "in": {
  "in-wt-1": [
   "Gurgaon",
   "古尔冈",
   "prepend"
  ],
  "in-il-1": [
   "Kalimpong",
   "噶伦堡",
   "prepend"
  ],
  "in-sl-1": [
   "Calcutta",
   "加尔各答",
   "prepend"
  ]
 },
 "ir": {
  "ir-bo-1": [
   "Rayy",
   "雷伊",
   "prepend"
  ],
  "ir-sa-1": [
   "Shiraz",
   "设拉子",
   "prepend"
  ]
 },
 "it": {
  "it-asp-1": [
   "Venice",
   "威尼斯",
   "prepend"
  ]
 },
 "jp": {
  "sonezaki-s1": [
   "Tsuyu no Tenjin",
   "露天神社",
   "prepend"
  ],
  "naomi-s1": [
   "Kaminarimon",
   "雷门",
   "prepend"
  ],
  "izu-s1": [
   "Izu",
   "伊豆",
   "prepend"
  ],
  "spring-s1": [
   "Nara",
   "奈良",
   "prepend"
  ],
  "kasha-s1": [
   "Utsunomiya",
   "宇都宫",
   "prepend"
  ],
  "midnight-s1": [
   "Osaka",
   "大阪",
   "prepend"
  ],
  "geisha-s1": [
   "Gion",
   "祇园",
   "prepend"
  ],
  "zoet-s1": [
   "Dejima",
   "出岛",
   "prepend"
  ],
  "tade-s1": [
   "Osaka",
   "大阪",
   "prepend"
  ]
 },
 "kg": {
  "kg-mn-1": [
   "Manas Ordo",
   "玛纳斯陵园",
   "prepend"
  ]
 },
 "kr": {
  "kr-sq-1": [
   "Seoul",
   "首尔",
   "prepend"
  ],
  "kr-ve-1": [
   "Seoul",
   "首尔",
   "prepend"
  ],
  "kr-dw-1": [
   "Seoul",
   "首尔",
   "prepend"
  ],
  "kr-ms-1": [
   "Gunsan",
   "群山",
   "prepend"
  ]
 },
 "lb": {
  "lb-sz-1": [
   "Beirut",
   "贝鲁特",
   "prepend"
  ],
  "lb-il-1": [
   "Beirut",
   "贝鲁特",
   "prepend"
  ]
 },
 "mx": {
  "mx-ps-1": [
   "Mexico City",
   "墨西哥城",
   "prepend"
  ]
 },
 "pk": {
  "pk-kb-1": [
   "Karachi",
   "卡拉奇",
   "prepend"
  ],
  "pk-bs-1": [
   "Lahore",
   "拉合尔",
   "replace"
  ]
 },
 "ru": {
  "mm-s3": [
   "Moscow",
   "莫斯科",
   "prepend"
  ]
 },
 "sn": {
  "sn-sl-1": [
   "Dakar",
   "达喀尔",
   "prepend"
  ],
  "sn-ba-1": [
   "Niodior",
   "尼奥迪奥尔",
   "prepend"
  ]
 },
 "us": {
  "aslaydying-s1": [
   "Oxford",
   "牛津",
   "prepend"
  ],
  "lightaugust-s1": [
   "Oxford",
   "牛津",
   "prepend"
  ],
  "deliverance-s1": [
   "Georgia",
   "佐治亚",
   "prepend"
  ],
  "mainstreet-q1": [
   "Minnesota",
   "明尼苏达",
   "prepend"
  ],
  "nativeson-s1": [
   "Chicago",
   "芝加哥",
   "prepend"
  ],
  "outsiders-s1": [
   "Tulsa",
   "塔尔萨",
   "prepend"
  ],
  "housekeeping-s1": [
   "Idaho",
   "爱达荷",
   "prepend"
  ],
  "absalom-s1": [
   "Oxford",
   "牛津",
   "prepend"
  ],
  "catch22-us-s1": [
   "Denver",
   "丹佛",
   "prepend"
  ]
 },
 "uz": {
  "uz-cw-1": [
   "Tashkent",
   "塔什干",
   "prepend"
  ]
 },
 "vn": {
  "vn-sw-1": [
   "Hanoi",
   "河内",
   "prepend"
  ],
  "vn-dl-1": [
   "Hanoi",
   "河内",
   "prepend"
  ],
  "vn-bv-1": [
   "Haiphong",
   "海防",
   "prepend"
  ]
 }
}

def field(line, f):
    m = re.search(r"\b" + f + r": (\[[^\]]*\])", line)
    return m, (json.loads(m.group(1)) if m else None)

def text(line, f):
    m = re.search(r"\b" + f + r': ("(?:[^"\\]|\\.)*")', line)
    return json.loads(m.group(1))

n = 0
for cc, fixes in FIX.items():
    p = f"{ROOT}/data/{cc}/lines.js"
    rows = open(p, encoding="utf-8").read().split("\n")
    for i, line in enumerate(rows):
        m = re.search(r'\bid: "([^"]+)"', line)
        if not m or m.group(1) not in fixes:
            continue
        en, zh, mode = fixes[m.group(1)]
        assert en in text(line, "text_en") and zh in text(line, "text_zh"), m.group(1)
        for f, w in (("highlight_en", en), ("highlight_zh", zh)):
            mm, cur = field(line, f)
            new = [w] if mode == "replace" else [w] + [c for c in cur if c != w]
            line = line[:mm.start(1)] + json.dumps(new, ensure_ascii=False) + line[mm.end(1):]
        rows[i] = line
        n += 1
    open(p, "w", encoding="utf-8").write("\n".join(rows))
print("fixed", n, "lines in", len(FIX), "countries")
