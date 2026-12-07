# 读者地图 · 作者覆盖审计（Audit 02 当代世界文学 / Audit 03 哲学与思想类文学）

审计日期：2026-12-07。只读审计：没有改动、删除或新增任何数据记录。

---

## 0. 审计方法与范围

### 0.1 数据的实际结构

| 层 | 位置 | 说明 |
|---|---|---|
| 正式书目 | `data/<国家代码>/books.js`，203 个开放国家 | 每国加载哪些文件，以 `data/countries.js` 里的 `data` 列表为准。南美 12 国（ar br cl co pe uy ec ve bo py gy sr）共用 `data/sa/books.js`。合计 2551 本书、1769 位作者。 |
| 地点 | `data/<cc>/places.js` | 书经 `book_ids` 挂在地点上。 |
| 摘录 | `data/<cc>/lines.js` | 书经 `book_id` 挂在摘录上。 |
| 候选与取舍记录 | `tools/selection/<cc>.json`，184 国 | 每国评过的候选书都在里面，共 2894 行，每行写明「保留／新增／不收／用户定不收／不算／没有真实地点」等决定。 |
| 选书规则 | `docs/selection-rubric.md` | 来源分 A/B/C/D/E 五类，按证据项判定够不够格，另有名额和体裁规定。 |

### 0.2 匹配方法

1. **建索引**：按每个国家实际加载的文件，重建全库书目，并计算每本书能否「到达」。能到达指书至少挂在一个地点上，或至少有一条摘录。
2. **作者匹配**：每位作者带一组别名，包括英文名、去变音符拼法、原文名、常见中文译名和笔名。匹配时去掉变音符和标点，与 `author`、`author_orig`、`author_zh` 三个字段逐一比对。
3. **防误判**：
   - 先按姓氏模糊检索，命中的结果逐条人工核对。例如 Smith、Miller、James、Wallace 命中的全是别的作家，全部排除。
   - 再对没匹配上的作者，用全名和中文名在全部 books/places/lines 文件里做全文检索。命中的都只是顺带提及，作者本人没有书目记录。例如萨义德出现在一条埃及摘录的注释里，沃斯通克拉夫特出现在雪莱墓地的地点说明里。
4. **候选记录**：对照 `tools/selection/*.json`，区分两种情况：评过但按规则没收；从来没进过候选表。
5. **代表作**：
   - Audit 03 用名单里给出的代表作；Audit 02 名单没给，由审计方为每人选 1–4 部公认代表作。
   - 书名匹配 `title`、`title_zh`、`title_orig` 和 `aliases` 四个字段，只算该作者本人名下的书。

### 0.3 状态定义（按本库实际情况落地）

| 状态 | 判定 |
|---|---|
| FOUND | 有可到达的书目记录，且至少收了一部所列代表作。 |
| FOUND_WITH_ALIAS | 同上，但库里用的是别名，例如 Saadi Shirazi 在库里写作 Saadi。 |
| FOUND_BUT_INCOMPLETE | 作者已收，但所列代表作一部都没收。 |
| PRESENT_BUT_FILTERED | 有两种情况：(a) 书目记录存在，但没挂地点、没有摘录，地图和书页都到不了；(b) 进过 `tools/selection` 候选表，因证据项不够或该国名额收窄而没收。 |
| OUT_OF_SCOPE | 候选表里明确按范围规则排除：「没有真实地点」「不算本国」「纪实报道，不是文学作品」。 |
| MISSING | 全部数据文件和候选表里都没有这位作者。 |
| AMBIGUOUS | 本次为 0。所有模糊命中都已人工确认为别人。 |

### 0.4 限制，须先说明

- **无法与上一轮 120 人合并去重**：上一轮审计的名单不在仓库里，所以下面的「累计」只覆盖本次 309 人（本次两份名单之间没有重名）。
- **14 个早期国家没有候选记录**：uk cn fr de it es ru jp ie gr pt at cz pl，以及 pr fo pf im aq，在 `tools/selection/` 里都没有候选表。它们的书是按国别名单前 25 名等方式选的，记录在 `selection-rubric.md` 第 13 节和各 `add_*.py` 脚本里。这些国家的作家缺失时，无法判断是「评过没收」还是「从没评过」，一律记 MISSING。
- **Audit 02 的代表作由审计方选定**，因此「首要代表作覆盖率」带有主观成分，仅供参考。
- **本次只核对作者和书名**，没有核对摘录内容和地点的准确性。

---

## 4.1 总体覆盖

「匹配作者」包括 FOUND、FOUND_WITH_ALIAS、FOUND_BUT_INCOMPLETE 三种，后两种另列。

| 范围 | 检查人数 | 匹配作者 | 其中别名 | 其中不完整 | 疑似/存疑 | PRESENT_BUT_FILTERED | 规则排除（OUT_OF_SCOPE） | MISSING | 原始覆盖率 | 按范围调整后覆盖率 | 代表作覆盖率① | 首要代表作覆盖率② |
|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Audit 02 | 160 | 100 | 0 | 3 | 0 | 19 | 4 | 37 | 62.5% | 64.1% | 97% | 88% |
| Audit 03 P1 | 107 | 54 | 1 | 1 | 0 | 5 | 1 | 47 | 50.5% | 50.9% | 98% | 89% |
| Audit 03 P2 | 42 | 3 | 0 | 1 | 0 | 0 | 0 | 39 | 7.1% | 7.1% | 67% | 33% |
| **本次累计** | **309** | **157** | 1 | 5 | 0 | 24 | 5 | 123 | **50.8%** | **51.6%** | 97% | 87% |

- 按范围调整后覆盖率 = 匹配作者 ÷（检查人数 − 规则排除人数）。
- ① 代表作覆盖率：已收作者中，至少收了一部所列代表作的比例。
- ② 首要代表作覆盖率：已收作者中，名单上第一部代表作也收了的比例。

**要点**：
- **作者一旦收入，代表作基本都在**（97%）。问题不在作品，在作者本身没进来。
- **Audit 02 没收的 60 人里，23 人其实已在库里或评过**：1 人是孤立记录（Barnes），18 人评过没收，4 人按规则排除。另外 37 人从未被评过。
- **Audit 03 P1 的缺口集中在非虚构**：古典哲学、随笔、批评、宗教思想。

---

## 4.2 作者级结果

完整 309 行明细见文末附录。下面先列有问题的条目。

### Audit 02 · MISSING（37 人，从未进入任何候选表）

- **英国、爱尔兰**：Sarah Waters, Jeanette Winterson, Ali Smith, Douglas Stuart, Susanna Clarke
- **美国、加拿大**：Paul Auster, David Foster Wallace, Hanya Yanagihara, Ocean Vuong, Ted Chiang, N. K. Jemisin
- **西欧、南欧**：Patrick Modiano, Édouard Louis, Lucas Rijneveld
- **北欧**：Olga Ravn, Dorthe Nors
- **东欧、俄罗斯**：Péter Nádas, Lyudmila Ulitskaya, Andrzej Sapkowski
- **拉美**：Valeria Luiselli
- **撒哈拉以南非洲**：Ayọ̀bámi Adébáyọ̀, Chigozie Obioma, Damon Galgut
- **中文**：阎连科, 苏童, 残雪, 毕飞宇, 吴明益, 杨双子
- **日本、东南亚**：吉本芭娜娜, 小川洋子, 村田沙耶香, 川上未映子, 川上弘美, Nguyễn Phan Quế Mai, Tash Aw, Nguyễn Ngọc Tư

### Audit 02 · PRESENT_BUT_FILTERED（19 人）

- **孤立记录**：Julian Barnes《终结的感觉》在 `data/uk/books.js`（`sense-of-an-ending`），但没有地点、没有摘录，地图和书页都到不了。同类的还有 Iris Murdoch（Audit 03）。全库这样的书共 6 本（见 4.5 第 8 条）。**12-07 更正与处理**：初稿写成 16 本，是因为只在书所在的国家里找地点；其中 10 本挂在别国地图上，例如《午夜之子》在印度和孟加拉，并非孤立。《终结的感觉》已在 12-07 挂上布里斯托尔港（`tools/content/batches/fix_orphans_1207.py`）。
- **评过没收**：Marie NDiaye, Fredrik Backman, Sofi Oksanen, Serhiy Zhadan, Samanta Schweblin, César Aira, Fernanda Melchor, Marjane Satrapi, Azar Nafisi, Shahrnush Parsipur, Adania Shibli, NoViolet Bulawayo, Leila Aboulela, Geetanjali Shree, Mohsin Hamid, Hamid Ismailov, Cho Nam-joo, Shin Kyung-sook。原因是证据项不够，或该国「每国 5–10 本」等名额收窄，具体决定见附录 Evidence 栏。

### Audit 02 · OUT_OF_SCOPE（4 人，按现行规则排除）

| 作者 | 排除理由 | 出处 |
|---|---|---|
| Jonathan Franzen | 《纠正》没有真实地点 | `tools/selection/us.json` |
| Anne Carson | 没有真实地点 | `ca.json` |
| Sjón | 《蓝狐》没有真实地点 | `is.json` |
| Kamila Shamsie | 《家火》主要在伦敦，巴基斯坦境内没有可确认的地点 | `pk.json` |

### Audit 02 · FOUND_BUT_INCOMPLETE（3 人）

| 作者 | 已收 | 没收的代表作 |
|---|---|---|
| David Mitchell | 《雅各布·德佐特的千秋》 | 《云图》 |
| Yann Martel | 《葡萄牙的高山》 | 《少年派的奇幻漂流》：印度、加拿大都评过，都没收 |
| Edwidge Danticat | 回忆录《兄弟，我快死了》 | 小说《呼吸、眼睛、记忆》《骨之收获》：评过，不收 |

### Audit 02 · 作者已收但首要代表作没收

Neil Gaiman（缺 Neverwhere）、Don DeLillo（缺《白噪音》，因没有真实地点不收）、Michel Houellebecq（缺《基本粒子》）、Herta Müller（缺《呼吸秋千》）、Jo Nesbø（缺《雪人》）、Elif Shafak（缺《伊斯坦布尔孤儿》）、David Grossman（缺《到大地尽头》，评过不收）、Alain Mabanckou（缺《碎杯》，评过不收）、Scholastique Mukasonga（缺《尼罗河圣母》，评过不收）。

### Audit 03 · MISSING（P1 共 47 人）

| 小类 | P1 作者 |
|---|---|
| 03A | Ionesco, Genet, Cioran |
| 03B | Marcus Aurelius, Seneca, Cicero, Lucretius, Boethius, Thomas More, Francis Bacon, Pascal |
| 03C | Montesquieu, Schopenhauer, Emerson, J. S. Mill, Walter Benjamin, Santayana, Russell |
| 03D | Sontag, Barthes, Said, Fanon, bell hooks, Audre Lorde, Solnit, John Berger, Ortega y Gasset, Steiner, Maggie Nelson, Olivia Laing |
| 03E | 庄子, 林语堂, 道元, 冈仓天心, 寂天, 阿罗频多, Ibn Tufail, Ibn Khaldun, Césaire, Glissant |
| 03F | Pirsig, de Botton, Fromm, Frankl, Yalom, Philip K. Dick, 一行禅师 |

P2 缺失 39 人，见附录。

### Audit 03 · 其他状态

- **PRESENT_BUT_FILTERED**：
  - Iris Murdoch《大海啊大海》：孤立记录。
  - Mary Wollstonecraft：《瑞典挪威丹麦书简》在 dk、no 两国都评过，没收。
  - Muhammad Iqbal：`pk.json` 只有 A1 一项证据。
  - Attar《百鸟朝凤》：`ir.json` 评过，没收。
  - Paul Celan：`ua.json` 评过，没收。
- **OUT_OF_SCOPE**：Hannah Arendt《耶路撒冷的艾希曼》。`il.json` 写明「纪实报道，不是文学作品」。
- **FOUND_WITH_ALIAS**：Saadi Shirazi，库里写作 Saadi。
- **FOUND_BUT_INCOMPLETE**：
  - Mary Oliver：只收了诗集 *New and Selected Poems*，名单列的随笔 *Upstream*、*Devotions* 没收。
  - Oliver Sacks：只收了《色盲岛》。
- **首要代表作没收**：
  - Aristotle：缺《诗学》，只有《尼各马可伦理学》。
  - Kundera：缺《小说的艺术》。
  - Didion：缺《向伯利恒跋涉》。
  - T. S. Eliot：缺《圣林》。
  - Sebald：缺《土星之环》。
  - Kazantzakis：缺《基督最后的诱惑》。

---

## 4.3 分地区覆盖

### Audit 02

| 地区 | 人数 | 匹配 | 不完整 | 评过没收 | 规则排除 | MISSING | 原始覆盖率 | 调整后覆盖率 | 首要代表作 |
|---|---|---|---|---|---|---|---|---|---|
| Australia, NZ & Pacific | 6 | 6 | 0 | 0 | 0 | 0 | 100% | 100% | 100% |
| Western & Southern Europe | 16 | 12 | 0 | 1 | 0 | 3 | 75% | 75% | 83% |
| UK & Ireland | 20 | 14 | 1 | 1 | 0 | 5 | 70% | 70% | 86% |
| Latin America & Caribbean | 13 | 9 | 1 | 3 | 0 | 1 | 69% | 69% | 89% |
| Eastern Europe & Russia | 12 | 8 | 0 | 1 | 0 | 3 | 67% | 67% | 100% |
| Middle East & North Africa | 12 | 8 | 0 | 4 | 0 | 0 | 67% | 67% | 75% |
| US & Canada | 22 | 14 | 1 | 0 | 2 | 6 | 64% | 70% | 86% |
| South & Central Asia | 11 | 7 | 0 | 3 | 1 | 0 | 64% | 70% | 100% |
| Sub-Saharan Africa | 12 | 7 | 0 | 2 | 0 | 3 | 58% | 58% | 71% |
| Nordic | 10 | 5 | 0 | 2 | 1 | 2 | 50% | 56% | 80% |
| **Chinese-language** | 10 | 4 | 0 | 0 | 0 | 6 | **40%** | 40% | 100% |
| **Japan, Korea & SE Asia** | 16 | 6 | 0 | 2 | 0 | 8 | **38%** | 38% | 100% |

**系统性偏低的地区**：

1. **中文与日本当代文学最弱**，两组 26 人里有 14 人从未被评过。这两个大国在库里书不少（cn 96 本，jp 84 本），但 1980 年以后的书很少：cn 83 本有年份的书里只有 26 本，jp 75 本里只有 14 本。两国都没有候选表，选书靠国别经典名单前 25 名，天然偏向经典。另外库里没有单独的台湾地图（台湾地点在 cn 地图下），台湾当代作家吴明益、杨双子都没进来。
2. **中东和南亚是「评过没收」最集中的地方**。伊朗 Satrapi、Nafisi、Parsipur，巴基斯坦 Hamid，印度 Shree 都在候选表里，决定都是「不收」，即凑不够两项证据。这几国本国没有可用的 A 类名单，外国读者熟悉的当代书很难拿到第二项证据。另外，新开国家每国只收 5–10 本，伊朗、巴基斯坦各收 7 本，印度收 8 本。
3. **东南亚、韩国是小名额国家**：kr 10 本，vn 6 本，id 7 本，my 4 本。韩国候选表里《82 年生的金智英》《请照顾好我妈妈》都是「不收」。
4. **北欧的当代畅销书和实验文学都没进来**：Backman 没收，Oksanen 因爱沙尼亚只收前 10 名而没收，Sjón 因没有真实地点被排除。
5. **英美的缺口在类型文学和新世代**：Chiang、Jemisin、Clarke 是幻想和科幻作家，Vuong、Yanagihara、Stuart 是近十年的获奖作家。美国新书只收「三项以上证据」（11-28 用户定），把近年作品卡在门外。

### Audit 03（按小类）

| 小类 | P1 人数 | P1 匹配 | P1 覆盖率 | P2 人数 | P2 匹配 | P2 覆盖率 |
|---|---|---|---|---|---|---|
| 03A 存在主义、荒诞派 | 18 | 14 | 78% | 2 | 0 | 0% |
| 03F 当代哲理小说、回忆录 | 26 | 18 | 69% | 4 | 1 | 25% |
| 03B 古典哲学与人文主义 | 14 | 6 | 43% | 2 | 1 | 50% |
| 03E 非西方哲学与宗教写作 | 19 | 7 | 37% | 16 | 0 | 0% |
| 03C 启蒙到现代哲学 | 12 | 4 | 33% | 8 | 1 | 13% |
| 03D 批评、理论与思想随笔 | 18 | 5 | 28% | 10 | 0 | 0% |

**03E 按传统看**：

| 传统 | 匹配情况 | 覆盖率 |
|---|---|---|
| 波斯 | 2/3：海亚姆、萨迪 | 较好 |
| 中国 | 3/9：孔子、老子、孟子 | 33% |
| 印度 | 1/7：甘地 | 14% |
| 日本 | 0/4 | 0% |
| 阿拉伯、伊斯兰、犹太、安达卢斯 | 0/6 | 0% |
| 加勒比法语 | 0/2：Césaire、Glissant | 0% |

---

## 4.4 分文学类别覆盖

| 类别 | 样本 | 匹配 | 覆盖率 | 缺口（未匹配的作者） |
|---|---|---|---|---|
| Crime & detective fiction | 6 | 6 | 100% | —（但 Nesbø 缺《雪人》） |
| Indigenous literature | 3 | 3 | 100% | —（样本太少，只有 Erdrich, Ihimaera, Wendt） |
| Modern literature (c.1880–1980) | 32 | 26 | 81% | Ionesco, Genet, Philip K. Dick, Celan, 林语堂, Santayana |
| Philosophical fiction | 24 | 18 | 75% | Montesquieu, Santayana, Murdoch, Pirsig, Yalom, Ibn Tufail |
| Existentialist / absurdist | 20 | 14 | 70% | Ionesco, Genet, Murdoch, Cioran, Buber, Marcel |
| Science fiction & fantasy | 19 | 13 | 68% | Clarke, Chiang, Jemisin, Sapkowski, Philip K. Dick, Ravn |
| Memoir & autobiography | 18 | 12 | 67% | Mill, Frankl, Satrapi, Nafisi, Jung, Winterson |
| Contemporary literature | 160 | 100 | 63% | 见 4.2 |
| Postcolonial literature | 29 | 17 | 59% | Adébáyọ̀, Obioma, Bulawayo, Aboulela, Hamid, Shamsie, Fanon, Said, Césaire, Glissant, Mbembe, Tash Aw |
| Poetry & drama | 20 | 11 | 55% | Ionesco, Genet, Celan, Carson, Attar, Iqbal, Aurobindo, Césaire, Vuong |
| **Classical literature (pre-1600)** | 34 | 12 | **35%** | 罗马斯多葛三家, Cicero, Lucretius, Boethius, More, Bacon, Pascal, 庄子, 荀子, 韩非, 道元, 龙树, 寂天, Attar, Ibn Tufail, Ibn Khaldun, Ghazali, Avicenna, Averroes, Maimonides |
| **Literary essays** | 26 | 7 | **27%** | Bacon, Emerson, Benjamin, Sontag, Barthes, Berger, Solnit, Nelson, Laing, Ortega, de Botton, Cioran, Schopenhauer, Russell, 林语堂, 冈仓天心, Carson, hooks, Lorde |
| **Spiritual & religious literature** | 20 | 5 | **25%** | Boethius, Pascal, Buber, 道元, 寂天, 龙树, Vivekananda, Krishnamurti, Aurobindo, 铃木大拙, 一行禅师, Attar, Ghazali, Maimonides, 庄子 |
| **Literary criticism & theory** | 15 | 1 | **7%** | 只有 T. S. Eliot 以诗人身份收入，其余全缺 |

类别是审计方按作者主要身份手工归的，一人可归多类。「古典」只统计 Audit 03 里的古代作者；上一轮 120 人里的荷马、但丁等不在此列。

---

## 4.5 根因分析

逐条对照实际实现核查。**本库没有使用 Wikidata，也没有任何「职业」字段或职业过滤**：`tools/` 下搜不到 wikidata、P106、occupation。所以「哲学家、批评家被职业分类误排除」这一假设在本库不成立。真正起作用的是下面几条明文规则。

| # | 根因 | 是否成立 | 证据 | 影响对象 |
|---|---|---|---|---|
| 1 | **体裁规则：只补小说、戏剧、诗歌** | ✅ 成立，是 Audit 03 的首要原因 | `docs/selection-rubric.md` 第 13 节：「12-01 用户定：先只补小说、戏剧、诗歌（哲学、历史、社科、回忆录、格言集不补）」。波兰《被禁锢的头脑》因「论文」没补；白俄罗斯条注明「阿列克谢耶维奇写非虚构，不在地图上」。 | 03B/03C/03D/03E 的绝大多数缺失；Frankl, Fromm, de Botton, Harari 等 |
| 2 | **「纪实报道不是文学作品」** | ✅ 成立 | `il.json`：阿伦特《耶路撒冷的艾希曼》「纪实报道，不是文学作品（同沙特表《巨塔杀机》的处理）」；卢旺达、瑙鲁、布隆迪各条同样排除纪实。 | 思想随笔、报道文学 |
| 3 | **必须有本国真实地点**（地理平台的核心约束） | ✅ 成立 | 候选表里按「没有真实地点」排除的有 133 行。Franzen《纠正》、DeLillo《白噪音》、Sjón《蓝狐》、Carson、Shamsie《家火》都因此出局。哲学著作大多没有可挂的地点。 | 抽象、寓言、实验性作品；纯思想著作 |
| 4 | **每国名额：5–10 本，以及逐国收窄** | ✅ 成立 | 12-01 用户定新开国家每国 5–10 本。候选表里「用户定不收」（名额、收窄）共 256 行。例如韩国「按名次取到 10 本」，印度「取有确切地点、得分最高的 7 本」，爱沙尼亚只收前 10，白俄罗斯只收前 10 里的文学作品。 | Oksanen《炼狱》、Martel《少年派》（印度）、阿列克谢耶维奇《二手时间》《战争中没有女性》（白俄罗斯）、黄晳暎《张吉山》 |
| 5 | **证据门槛：两项证据；美国新书三项** | ✅ 成立，是「评过没收」的主因 | 规则第 3 节；美国「新书只收三项以上证据的」（11-28）。候选表里因证据不够「不收」的有 1066 行。没有本国 A 类名单的国家，当代书很难凑到第二项证据。 | Satrapi, Nafisi, Hamid, Shree, Cho Nam-joo, Shin Kyung-sook, Schweblin, Melchor, Bulawayo, Han Kang《少年来了》；未评过的近十年新书（Vuong, Yanagihara） |
| 6 | **来源偏差：A 类按本国经典名单** | ✅ 成立 | 来源是本国机构、媒体的经典投票，加课程和本国奖项（规则第 1 节）。这类名单偏旧、偏小说，很少收批评和随笔。规则第 10 节自己也承认「阿拉伯语的三份名单只收小说」。 | 当代作家、随笔、批评 |
| 7 | **大国早期选书没有候选记录，按国别前 25 名补** | ✅ 成立 | uk cn fr de it es ru jp 等 14 国没有 `tools/selection` 表；补书范围是「国别名单前 25 名」（第 13 节）。前 25 名基本是经典。 | 中文、日本、英国当代作家 |
| 8 | **孤立记录：有书目、没地点、没摘录** | ✅ 成立，属于数据完整性问题 | 全库 6 本（12-07 更正：初稿误算为 16 本，另外 10 本挂在别国的地点或摘录上，例如《午夜之子》在 in、bd，《带小狗的女人》在 ua，能看到）：Barnes《终结的感觉》、Murdoch《大海啊大海》、Rushdie《撒旦诗篇》、Bonnett《没有名字的东西》、Onetti《造船厂》（`the-shipyard` 与已挂地点的 `el-astillero` 重复）、济列《亲爱的骨头》（11-26 用户定不挂地点）。12-07 已全部处理：Barnes 挂布里斯托尔港，Rushdie 挂伦敦，Murdoch 挂牛津查尔伯里路 30 号故居（新地点），Bonnett 挂波哥大安第斯大学（新地点），重复的 `the-shipyard` 已删除，济列按 11-26 的决定不动（`tools/content/batches/fix_orphans_1207.py`、`fix_orphans_1207b.py`）。地图靠地点和摘录找书；搜索框能搜到书名，但打开书页没有内容。 | 已入库、但用户看不到的书 |
| 9 | **地图划分：台湾没有单独地图** | ⚠ 部分成立 | 台湾地点放在 cn 地图下，cn 选书没有用台湾的书单。 | 吴明益、杨双子 |
| 10 | 英语偏向 | ⚠ 部分成立 | 原文语言：英语 919 本，占 36%；中文 98 本，日文 76 本，阿拉伯文 71 本。但译本覆盖总体不差，Audit 02 里已收的拉美、东欧作家多数是译本。英语偏向主要体现在 D 类和 E 类证据（thegreatestbooks、Goodreads 人数）对译本不利。 | 小语种当代作家 |
| 11 | 别名、音译处理缺失 | ❌ 基本不成立 | 书目有 `author_orig`、`author_zh`、`aliases`；本次只有萨迪一例需要别名，且已正确匹配。 | — |
| 12 | 去重错误 | ❌ 未发现 | 同一书 id 跨国共用正常（如《局外人》在 dz）；没发现同一作者被拆成两条。 | — |
| 13 | 前端显示过滤 | ⚠ 仅限第 8 条 | 前端不按书目字段过滤；只要国家开放（203/203 都开放），书就会进入该国的搜索索引。唯一看不到的是孤立记录。 | — |
| 14 | 年代或出版日期限制 | ❌ 规则层面没有 | 规则不设年代线；偏旧是来源（第 6、7 条）造成的。 | — |

**结论**：
- **Audit 03 的缺口是有意的编辑边界**，不是数据事故。规则明文规定哲学、社科、回忆录、格言集不补，纪实报道不算文学，而且每本书必须挂在真实地点上。
- **Audit 02 的缺口有三个来源**：
  - 大国按经典名单前 25 名选书，当代作家进不来（中、日、英）；
  - 新开国家每国 5–10 本的名额（中东、南亚、韩国、东南亚）；
  - 美国新书三项证据门槛。
- 这三条都是规则，可以调整。

---

## 4.6 建议

只提方向，不改数据。每条都注明解决方式，分为：来源调整、规则调整、数据结构改进、定点补录。

### Priority 1：范围之内的重要遗漏

| 建议 | 为什么 | 解决方式 |
|---|---|---|
| ~~处理 6 本孤立记录~~ **12-07 已完成** | 已经入库、已经选定，但用户看不到 | 见 4.5 第 8 条 |
| 给 cn、jp、uk 补一轮当代作家评审，单列「1980 年以后」 | 当代覆盖最低的两组（40%、38%）都在这里；三国没有候选表，缺口无法追溯 | 来源调整：加当代名单（茅盾文学奖、芥川奖和本屋大赏、布克奖短名单、NYT 21 世纪 100 本），按 v2 规则补建 `tools/selection/{cn,jp,uk}.json` |
| 文学作品重新过一遍 | 都是文学作品，不受体裁规则限制，只是没被评过 | 定点补录：Ionesco《犀牛》、Genet、Celan、Césaire《还乡笔记》、Philip K. Dick、Ibn Tufail《哈义·本·叶格赞》（小说体）、Montesquieu《波斯人信札》、Santayana《最后的清教徒》、林语堂《京华烟云》（北京有确切地点） |
| 补已收作者缺的头号代表作 | 作者在、头号作品不在，读者会觉得是错 | 定点补录：《云图》《少年派的奇幻漂流》《白噪音》（如能找到真实地点）、《基本粒子》《呼吸秋千》《雪人》《伊斯坦布尔孤儿》 |

### Priority 2：重要扩充

| 建议 | 为什么 | 解决方式 |
|---|---|---|
| 给没有本国 A 类名单的国家补一条当代证据通道 | 「评过、证据不够、没收」的当代作者集中在中东、南亚、东亚、东南亚（Satrapi, Nafisi, Hamid, Shree, Cho Nam-joo, Shin Kyung-sook, Han Kang《少年来了》）。这些国家没有本国名单，第二项证据只能靠英语世界的榜单和 Goodreads | 规则调整：见下一行的国际奖项通道；名额收窄造成的个案（Oksanen、《少年派》）请用户逐本看 |
| 台湾单独评一次 | 吴明益、杨双子（2024 美国国家图书奖翻译文学奖）都没有进入评审的渠道 | 来源调整：在 cn 下加台湾书单（台湾文学奖、金鼎奖），不必改地图 |
| 为当代作品开一条证据通道 | 「三项证据」和 Goodreads 人数门槛对近十年的书和译本不利（Vuong, Yanagihara, Stuart, Obioma, Adébáyọ̀, Galgut） | 规则调整：布克、国际布克、诺贝尔、龚古尔、芥川奖得主或短名单，单独算一项 A 类证据 |
| 幻想、科幻作家定点评审 | Clarke（英国乡间、威尼斯）、Sapkowski（虚构大陆，可挂作家故里）、Chiang、Jemisin（虚构世界）的作品多数挂不到真实地点 | 定点补录：只收有真实地点的作品，其余按现行规则记「没有真实地点」，留下记录 |
| 把规则里隐含的「体裁范围」写成显式字段 | 现在体裁只出现在第 13 节的一句话里；以后若放开随笔，需要能按体裁筛选和统计 | 数据结构改进：books 加 `genre` 字段（novel、drama、poetry、essay、memoir、philosophy、sacred），以后统计和前端筛选都用得上 |

### Priority 3：可选的跨学科扩充（看编辑方向）

| 建议 | 说明 | 解决方式 |
|---|---|---|
| 开一类「有地点的思想随笔、回忆录」 | 很多 P1 随笔其实有明确地点：Thoreau（瓦尔登湖，已收）、Emerson（康科德）、Benjamin（柏林童年）、Didion（加州）、Solnit、Laing（纽约）、Orwell（加泰罗尼亚，已收）、Montaigne（已收）、冈仓天心（五浦六角堂）、Lin Yutang。它们和「必须有真实地点」的核心约束并不冲突 | 规则调整：把 12-01 的「哲学、回忆录不补」改成「有真实地点、有文学性的随笔和回忆录可以补」；需要用户决定 |
| 古典哲学和宗教经典按「朝圣地」挂 | 地图已有 pilgrimage 地点类型，例如斯宾诺莎《伦理学》就挂在他的故居。Marcus Aurelius、Seneca、Boethius（帕维亚）、道元（永平寺）、寂天（那烂陀）、Ibn Khaldun（突尼斯故居）都能找到可核实的纪念地 | 定点补录：只收作家故居和纪念地确切的条目 |
| 纯理论著作（Foucault, Derrida, Kant, Hegel, Heidegger 等）维持不收 | 这些作者没有文学作品，也没有和地点相关的读法，收入会让平台偏成「思想家百科」，和第 6 节「以文学为中心」的定位不符 | 不处理；建议在 `coverage-decisions.json` 或选书规则里写明「不收」及理由，以后审计可以直接识别为 OUT_OF_SCOPE |

---

## 附录 A：作者级完整明细（309 行）

- 表中 ⚠ 表示该作品有书目记录，但没有地点、没有摘录（孤立记录）。
- Missing Works 只列英文书名，原文书名重复的条目已去掉。
- Evidence 栏给出数据文件和书目 id，或候选表文件和当时的决定。

| Audit | Author | Region / Literary Tradition | Priority | Status | Existing Record ID | Matched Name | Representative Works Found | Missing Works | Evidence | Notes |
|---|---|---|---|---|---|---|---|---|---|---|
| 02 | Kazuo Ishiguro | UK & Ireland | — | FOUND | remains-of-the-day, never-let-me-go, a-pale-view-of-hills | Kazuo Ishiguro | The Remains of the Day; Never Let Me Go | An Artist of the Floating World | data/uk/books.js, data/jp/books.js: remains-of-the-day, never-let-me-go, a-pale-view-of-hills |  |
| 02 | Ian McEwan | UK & Ireland | — | FOUND | atonement | Ian McEwan | Atonement | On Chesil Beach; Saturday | data/uk/books.js: atonement |  |
| 02 | Julian Barnes | UK & Ireland | — | PRESENT_BUT_FILTERED（12-07 已修，挂布里斯托尔港） | sense-of-an-ending | Julian Barnes | The Sense of an Ending ⚠ | Flaubert's Parrot; Arthur & George | data/uk/books.js: sense-of-an-ending（书目在，但没有地点、没有引文，地图和书页都到不了） | 书目已建但没挂地点、没有摘录，地图和书页都看不到（孤立记录） |
| 02 | Hilary Mantel | UK & Ireland | — | FOUND | wolf-hall, bring-up-the-bodies | Hilary Mantel | Wolf Hall; Bring Up the Bodies | — | data/uk/books.js: wolf-hall, bring-up-the-bodies |  |
| 02 | Zadie Smith | UK & Ireland | — | FOUND | white-teeth | Zadie Smith | White Teeth | NW; On Beauty | data/uk/books.js: white-teeth |  |
| 02 | Sarah Waters | UK & Ireland | — | MISSING | — | — | — | Fingersmith; Tipping the Velvet; The Night Watch | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Jeanette Winterson | UK & Ireland | — | MISSING | — | — | — | Oranges Are Not the Only Fruit; Written on the Body | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | A. S. Byatt | UK & Ireland | — | FOUND | possession-byatt | A. S. Byatt | Possession | — | data/uk/books.js: possession-byatt |  |
| 02 | David Mitchell | UK & Ireland | — | FOUND_BUT_INCOMPLETE | jacob-de-zoet | David Mitchell | — | Cloud Atlas; Black Swan Green; The Bone Clocks | data/jp/books.js: jacob-de-zoet | 作者已收，但所列代表作一部都没收 |
| 02 | Ali Smith | UK & Ireland | — | MISSING | — | — | — | How to Be Both; Autumn | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Sally Rooney | UK & Ireland | — | FOUND | normal-people | Sally Rooney | Normal People | Conversations with Friends | data/ie/books.js: normal-people |  |
| 02 | Claire Keegan | UK & Ireland | — | FOUND | small-things, foster | Claire Keegan | Small Things Like These; Foster | — | data/ie/books.js: small-things, foster |  |
| 02 | Colm Tóibín | UK & Ireland | — | FOUND | brooklyn, long-island | Colm Tóibín | Brooklyn | The Master | data/ie/books.js: brooklyn, long-island |  |
| 02 | Maggie O'Farrell | UK & Ireland | — | FOUND | hamnet | Maggie O'Farrell | Hamnet | — | data/uk/books.js: hamnet |  |
| 02 | Douglas Stuart | UK & Ireland | — | MISSING | — | — | — | Shuggie Bain | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Susanna Clarke | UK & Ireland | — | MISSING | — | — | — | Jonathan Strange & Mr Norrell; Piranesi | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Neil Gaiman | UK & Ireland | — | FOUND | american-gods | Neil Gaiman | American Gods | Neverwhere; The Ocean at the End of the Lane; Good Omens | data/us/books.js: american-gods | 首要代表作没收 |
| 02 | Terry Pratchett | UK & Ireland | — | FOUND | good-omens | Terry Pratchett | Good Omens | Guards! Guards!; Small Gods | data/uk/books.js: good-omens |  |
| 02 | Philip Pullman | UK & Ireland | — | FOUND | northern-lights, amber-spyglass | Philip Pullman | Northern Lights; The Golden Compass | The Subtle Knife | data/uk/books.js: northern-lights, amber-spyglass |  |
| 02 | J. K. Rowling | UK & Ireland | — | FOUND | harry-potter-1, harry-potter-2, harry-potter-3, harry-potter-4, harry-potter-5, harry-potter-6, harry-potter-7 | J. K. Rowling | Harry Potter and the Philosopher's Stone; Harry Potter | — | data/uk/books.js: harry-potter-1, harry-potter-2, harry-potter-3, harry-potter-4, harry-potter-5, harry-potter-6, harry-potter-7 |  |
| 02 | Donna Tartt | US & Canada | — | FOUND | secret-history, goldfinch | Donna Tartt | The Secret History; The Goldfinch | — | data/us/books.js: secret-history, goldfinch |  |
| 02 | Cormac McCarthy | US & Canada | — | FOUND | all-pretty-horses, the-road, no-country, blood-meridian | Cormac McCarthy | The Road; Blood Meridian; No Country for Old Men; All the Pretty Horses | — | data/us/books.js: all-pretty-horses, the-road, no-country, blood-meridian |  |
| 02 | Paul Auster | US & Canada | — | MISSING | — | — | — | The New York Trilogy; Moon Palace | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Don DeLillo | US & Canada | — | FOUND | underworld-delillo | Don DeLillo | Underworld | White Noise | data/us/books.js: underworld-delillo | 首要代表作没收 |
| 02 | David Foster Wallace | US & Canada | — | MISSING | — | — | — | Infinite Jest | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Jonathan Franzen | US & Canada | — | OUT_OF_SCOPE | — | — | — | The Corrections; Freedom | tools/selection/us.json「The Corrections」：用户定不收：没有真实地点可挂（11-29 逐本看后定） | 按现行规则排除：没有本国真实地点，或不算文学作品 |
| 02 | Jeffrey Eugenides | US & Canada | — | FOUND | middlesex | Jeffrey Eugenides | Middlesex | The Virgin Suicides | data/us/books.js: middlesex |  |
| 02 | Richard Powers | US & Canada | — | FOUND | overstory | Richard Powers | The Overstory | — | data/us/books.js: overstory |  |
| 02 | Colson Whitehead | US & Canada | — | FOUND | underground-railroad, nickel-boys | Colson Whitehead | The Underground Railroad; The Nickel Boys | — | data/us/books.js: underground-railroad, nickel-boys |  |
| 02 | Anthony Doerr | US & Canada | — | FOUND | fr-all-the-light | Anthony Doerr | All the Light We Cannot See | — | data/fr/books.js: fr-all-the-light |  |
| 02 | Hanya Yanagihara | US & Canada | — | MISSING | — | — | — | A Little Life | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Ocean Vuong | US & Canada | — | MISSING | — | — | — | On Earth We're Briefly Gorgeous | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Louise Erdrich | US & Canada | — | FOUND | love-medicine, round-house | Louise Erdrich | Love Medicine; The Round House | The Night Watchman | data/us/books.js: love-medicine, round-house |  |
| 02 | Barbara Kingsolver | US & Canada | — | FOUND | demon-copperhead, bean-trees, the-poisonwood-bible | Barbara Kingsolver | The Poisonwood Bible; Demon Copperhead | — | data/us/books.js, data/cd/books.js: demon-copperhead, bean-trees, the-poisonwood-bible |  |
| 02 | Madeline Miller | US & Canada | — | FOUND | song-of-achilles, circe | Madeline Miller | The Song of Achilles; Circe | — | data/gr/books.js: song-of-achilles, circe |  |
| 02 | Ted Chiang | US & Canada | — | MISSING | — | — | — | Story of Your Life | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | N. K. Jemisin | US & Canada | — | MISSING | — | — | — | The Fifth Season | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | George R. R. Martin | US & Canada | — | FOUND | a-game-of-thrones | George R. R. Martin | A Game of Thrones | — | data/uk/books.js: a-game-of-thrones |  |
| 02 | Stephen King | US & Canada | — | FOUND | us-shawshank, stand-king, shining | Stephen King | The Shining; The Stand | It; Carrie | data/us/books.js: us-shawshank, stand-king, shining |  |
| 02 | Emily St. John Mandel | US & Canada | — | FOUND | station-eleven | Emily St. John Mandel | Station Eleven | — | data/ca/books.js: station-eleven |  |
| 02 | Yann Martel | US & Canada | — | FOUND_BUT_INCOMPLETE | pt-high-mountains | Yann Martel | — | Life of Pi | data/pt/books.js: pt-high-mountains | 作者已收，但所列代表作一部都没收 |
| 02 | Anne Carson | US & Canada | — | OUT_OF_SCOPE | — | — | — | Autobiography of Red; Glass, Irony and God; Nox | tools/selection/ca.json「The Beauty of the Husband」：没有真实地点 | 按现行规则排除：没有本国真实地点，或不算文学作品 |
| 02 | Annie Ernaux | Western & Southern Europe | — | FOUND | fr-the-years, fr-a-mans-place | Annie Ernaux | The Years; Les Années; A Man's Place; La Place | Happening | data/fr/books.js: fr-the-years, fr-a-mans-place |  |
| 02 | Michel Houellebecq | Western & Southern Europe | — | FOUND | fr-map-and-territory, platform-houellebecq | Michel Houellebecq | The Map and the Territory | Atomised; Submission | data/fr/books.js, data/th/books.js: fr-map-and-territory, platform-houellebecq | 首要代表作没收 |
| 02 | Patrick Modiano | Western & Southern Europe | — | MISSING | — | — | — | Missing Person; Dora Bruder | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Édouard Louis | Western & Southern Europe | — | MISSING | — | — | — | The End of Eddy | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Marie NDiaye | Western & Southern Europe | — | PRESENT_BUT_FILTERED | — | — | — | Three Strong Women | tools/selection/sn.json「Three Strong Women」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Daniel Kehlmann | Western & Southern Europe | — | FOUND | measuring-the-world, tyll | Daniel Kehlmann | Measuring the World; Die Vermessung der Welt; Tyll | — | data/de/books.js: measuring-the-world, tyll |  |
| 02 | Jenny Erpenbeck | Western & Southern Europe | — | FOUND | visitation | Jenny Erpenbeck | Kairos; Visitation | Go, Went, Gone | data/de/books.js: visitation |  |
| 02 | Bernhard Schlink | Western & Southern Europe | — | FOUND | the-reader | Bernhard Schlink | The Reader; Der Vorleser | — | data/de/books.js: the-reader |  |
| 02 | Herta Müller | Western & Southern Europe | — | FOUND | land-of-green-plums | Herta Müller | The Land of Green Plums | The Hunger Angel | data/ro/books.js: land-of-green-plums | 首要代表作没收 |
| 02 | Elfriede Jelinek | Western & Southern Europe | — | FOUND | at-klavierspielerin | Elfriede Jelinek | The Piano Teacher; Die Klavierspielerin | — | data/at/books.js: at-klavierspielerin |  |
| 02 | Elena Ferrante | Western & Southern Europe | — | FOUND | my-brilliant-friend, the-story-of-the-lost-child | Elena Ferrante | My Brilliant Friend; L'amica geniale | — | data/it/books.js: my-brilliant-friend, the-story-of-the-lost-child |  |
| 02 | Umberto Eco | Western & Southern Europe | — | FOUND | the-name-of-the-rose | Umberto Eco | The Name of the Rose; Il nome della rosa | Foucault's Pendulum | data/it/books.js: the-name-of-the-rose |  |
| 02 | Javier Marías | Western & Southern Europe | — | FOUND | corazon-tan-blanco, manana-en-la-batalla | Javier Marías | A Heart So White; Corazón tan blanco; Tomorrow in the Battle | — | data/es/books.js: corazon-tan-blanco, manana-en-la-batalla |  |
| 02 | Carlos Ruiz Zafón | Western & Southern Europe | — | FOUND | sombra-del-viento | Carlos Ruiz Zafón | The Shadow of the Wind; La sombra del viento | — | data/es/books.js: sombra-del-viento |  |
| 02 | António Lobo Antunes | Western & Southern Europe | — | FOUND | pt-manual-dos-inquisidores, pt-cus-de-judas, pt-regresso-caravelas, pt-fado-alexandrino, pt-tratado-paixoes | António Lobo Antunes | The Land at the End of the World; Os Cus de Judas | Act of the Damned | data/pt/books.js: pt-manual-dos-inquisidores, pt-cus-de-judas, pt-regresso-caravelas, pt-fado-alexandrino, pt-tratado-paixoes |  |
| 02 | Lucas Rijneveld | Western & Southern Europe | — | MISSING | — | — | — | The Discomfort of Evening | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Jon Fosse | Nordic | — | FOUND | septology | Jon Fosse | Septology | Morning and Evening; Boathouse; Melancholia | data/no/books.js: septology |  |
| 02 | Karl Ove Knausgård | Nordic | — | FOUND | my-struggle | Karl Ove Knausgård | My Struggle; Min kamp | — | data/no/books.js: my-struggle |  |
| 02 | Jo Nesbø | Nordic | — | FOUND | the-redbreast | Jo Nesbø | The Redbreast | The Snowman | data/no/books.js: the-redbreast | 首要代表作没收 |
| 02 | Fredrik Backman | Nordic | — | PRESENT_BUT_FILTERED | — | — | — | A Man Called Ove; Beartown | tools/selection/se.json「A Man Called Ove」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Stieg Larsson | Nordic | — | FOUND | girl-with-the-dragon-tattoo | Stieg Larsson | The Girl with the Dragon Tattoo; Millennium | — | data/se/books.js: girl-with-the-dragon-tattoo |  |
| 02 | Henning Mankell | Nordic | — | FOUND | faceless-killers | Henning Mankell | Faceless Killers; Wallander | — | data/se/books.js: faceless-killers |  |
| 02 | Olga Ravn | Nordic | — | MISSING | — | — | — | The Employees | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Dorthe Nors | Nordic | — | MISSING | — | — | — | Mirror, Shoulder, Signal; Karate Chop | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Sofi Oksanen | Nordic | — | PRESENT_BUT_FILTERED | — | — | — | Purge | tools/selection/ee.json「Purge (Puhastus)」：用户定不收：爱沙尼亚只收 2026 年国家图书馆调查的前 10 名（11-25）；tools/selection/ee.json「When the Doves Disappeared」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Sjón | Nordic | — | OUT_OF_SCOPE | — | — | — | The Blue Fox; Moonstone | tools/selection/is.json「The Blue Fox」：不收（没有真实地点） | 按现行规则排除：没有本国真实地点，或不算文学作品 |
| 02 | Svetlana Alexievich | Eastern Europe & Russia | — | FOUND | voices-from-chernobyl | Svetlana Alexievich | Voices from Chernobyl; Chernobyl Prayer | The Unwomanly Face of War; Secondhand Time | data/ua/books.js: voices-from-chernobyl |  |
| 02 | László Krasznahorkai | Eastern Europe & Russia | — | FOUND | satantango, baron-wenckheims-homecoming | László Krasznahorkai | Satantango; Sátántangó | The Melancholy of Resistance | data/hu/books.js: satantango, baron-wenckheims-homecoming |  |
| 02 | Péter Nádas | Eastern Europe & Russia | — | MISSING | — | — | — | A Book of Memories; Parallel Stories | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Mircea Cărtărescu | Eastern Europe & Russia | — | FOUND | nostalgia-cartarescu, solenoid-cartarescu, orbitor | Mircea Cărtărescu | Solenoid; Blinding | — | data/ro/books.js: nostalgia-cartarescu, solenoid-cartarescu, orbitor |  |
| 02 | Georgi Gospodinov | Eastern Europe & Russia | — | FOUND | time-shelter | Georgi Gospodinov | Time Shelter | The Physics of Sorrow | data/bg/books.js: time-shelter |  |
| 02 | Dubravka Ugrešić | Eastern Europe & Russia | — | FOUND | ministarstvo-boli, lisica-ugresic, muzej-bezuvjetne-predaje | Dubravka Ugrešić | The Museum of Unconditional Surrender; The Ministry of Pain | Baba Yaga Laid an Egg | data/nl/books.js, data/hr/books.js: ministarstvo-boli, lisica-ugresic, muzej-bezuvjetne-predaje |  |
| 02 | Serhiy Zhadan | Eastern Europe & Russia | — | PRESENT_BUT_FILTERED | — | — | — | Voroshilovgrad; The Orphanage; Mesopotamia | tools/selection/ua.json「Boarding School (Internat)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Lyudmila Ulitskaya | Eastern Europe & Russia | — | MISSING | — | — | — | The Big Green Tent; Medea and Her Children; Daniel Stein, Interpreter | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Victor Pelevin | Eastern Europe & Russia | — | FOUND | chapaev-and-void | Victor Pelevin | Chapaev and Void | Omon Ra | data/ru/books.js: chapaev-and-void |  |
| 02 | Andrzej Sapkowski | Eastern Europe & Russia | — | MISSING | — | — | — | The Witcher; The Last Wish | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Nino Haratischwili | Eastern Europe & Russia | — | FOUND | the-eighth-life | Nino Haratischwili | The Eighth Life | — | data/ge/books.js: the-eighth-life |  |
| 02 | Narine Abgaryan | Eastern Europe & Russia | — | FOUND | three-apples-fell-from-the-sky | Narine Abgaryan | Three Apples Fell from the Sky | — | data/am/books.js: three-apples-fell-from-the-sky |  |
| 02 | Roberto Bolaño | Latin America & Caribbean | — | FOUND | 2666, savage-detectives, distant-star, putas-asesinas | Roberto Bolaño | 2666; The Savage Detectives | By Night in Chile | data/es/books.js, data/sa/books.js: 2666, savage-detectives, distant-star, putas-asesinas |  |
| 02 | Isabel Allende | Latin America & Caribbean | — | FOUND | the-house-of-the-spirits, paula-allende, of-love-and-shadows | Isabel Allende | The House of the Spirits; La casa de los espíritus | — | data/sa/books.js: the-house-of-the-spirits, paula-allende, of-love-and-shadows |  |
| 02 | Samanta Schweblin | Latin America & Caribbean | — | PRESENT_BUT_FILTERED | — | — | — | Fever Dream; Little Eyes | tools/selection/ar.json「Distancia de rescate (Fever Dream)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Mariana Enríquez | Latin America & Caribbean | — | FOUND | our-share-of-night, things-we-lost-in-the-fire | Mariana Enríquez | Our Share of Night; Things We Lost in the Fire | — | data/sa/books.js: our-share-of-night, things-we-lost-in-the-fire |  |
| 02 | César Aira | Latin America & Caribbean | — | PRESENT_BUT_FILTERED | — | — | — | An Episode in the Life of a Landscape Painter; How I Became a Nun; Ghosts | tools/selection/ar.json「Los fantasmas」：不收；tools/selection/ar.json「Cumpleaños」：不收；tools/selection/ar.json「Una novela china」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Valeria Luiselli | Latin America & Caribbean | — | MISSING | — | — | — | Lost Children Archive; Faces in the Crowd; The Story of My Teeth | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Fernanda Melchor | Latin America & Caribbean | — | PRESENT_BUT_FILTERED | — | — | — | Hurricane Season | tools/selection/mx.json「Hurricane Season (Temporada de huracanes)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Juan Gabriel Vásquez | Latin America & Caribbean | — | FOUND | the-sound-of-things-falling | Juan Gabriel Vásquez | The Sound of Things Falling; El ruido de las cosas al caer | — | data/sa/books.js: the-sound-of-things-falling |  |
| 02 | Paulo Coelho | Latin America & Caribbean | — | FOUND | the-alchemist, veronika-decides-to-die | Paulo Coelho | The Alchemist; O Alquimista | — | data/ma/books.js, data/si/books.js: the-alchemist, veronika-decides-to-die |  |
| 02 | Itamar Vieira Junior | Latin America & Caribbean | — | FOUND | crooked-plow | Itamar Vieira Junior | Crooked Plow; Torto Arado | — | data/sa/books.js: crooked-plow |  |
| 02 | Marlon James | Latin America & Caribbean | — | FOUND | a-brief-history-of-seven-killings | Marlon James | A Brief History of Seven Killings | — | data/jm/books.js: a-brief-history-of-seven-killings |  |
| 02 | Edwidge Danticat | Latin America & Caribbean | — | FOUND_BUT_INCOMPLETE | brother-im-dying | Edwidge Danticat | — | Breath, Eyes, Memory; The Farming of Bones; Krik? Krak! | data/ht/books.js: brother-im-dying | 作者已收，但所列代表作一部都没收 |
| 02 | Maryse Condé | Latin America & Caribbean | — | FOUND | segu-conde | Maryse Condé | Segu | I, Tituba; Windward Heights; Crossing the Mangrove | data/ml/books.js: segu-conde |  |
| 02 | Elif Shafak | Middle East & North Africa | — | FOUND | forty-rules-of-love, island-of-missing-trees | Elif Shafak | The Forty Rules of Love | The Bastard of Istanbul; 10 Minutes 38 Seconds in This Strange World | data/tr/books.js, data/cy/books.js: forty-rules-of-love, island-of-missing-trees | 首要代表作没收 |
| 02 | Marjane Satrapi | Middle East & North Africa | — | PRESENT_BUT_FILTERED | — | — | — | Persepolis | tools/selection/ir.json「Persepolis」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Azar Nafisi | Middle East & North Africa | — | PRESENT_BUT_FILTERED | — | — | — | Reading Lolita in Tehran | tools/selection/ir.json「Reading Lolita in Tehran」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Shahrnush Parsipur | Middle East & North Africa | — | PRESENT_BUT_FILTERED | — | — | — | Women Without Men; Touba and the Meaning of Night | tools/selection/ir.json「Women Without Men (زنان بدون مردان)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | David Grossman | Middle East & North Africa | — | FOUND | a-horse-walks-into-a-bar | David Grossman | A Horse Walks into a Bar | To the End of the Land; See Under: Love | data/il/books.js: a-horse-walks-into-a-bar | 首要代表作没收 |
| 02 | Amos Oz | Middle East & North Africa | — | FOUND | tale-of-love-and-darkness | Amos Oz | A Tale of Love and Darkness | My Michael; Judas | data/il/books.js: tale-of-love-and-darkness |  |
| 02 | Adania Shibli | Middle East & North Africa | — | PRESENT_BUT_FILTERED | — | — | — | Minor Detail | tools/selection/ps.json「Minor Detail (تفصيل ثانوي)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Hisham Matar | Middle East & North Africa | — | FOUND | the-return-matar | Hisham Matar | The Return | In the Country of Men | data/ly/books.js: the-return-matar |  |
| 02 | Ahmed Saadawi | Middle East & North Africa | — | FOUND | frankenstein-in-baghdad | Ahmed Saadawi | Frankenstein in Baghdad | — | data/iq/books.js: frankenstein-in-baghdad |  |
| 02 | Jokha Alharthi | Middle East & North Africa | — | FOUND | celestial-bodies | Jokha Alharthi | Celestial Bodies | — | data/om/books.js: celestial-bodies |  |
| 02 | Alaa Al Aswany | Middle East & North Africa | — | FOUND | yacoubian-building | Alaa Al Aswany | The Yacoubian Building | — | data/eg/books.js: yacoubian-building |  |
| 02 | Assia Djebar | Middle East & North Africa | — | FOUND | fantasia-algerian-cavalcade | Assia Djebar | Fantasia: An Algerian Cavalcade; L'Amour, la fantasia | Women of Algiers in Their Apartment | data/dz/books.js: fantasia-algerian-cavalcade |  |
| 02 | Chimamanda Ngozi Adichie | Sub-Saharan Africa | — | FOUND | half-of-a-yellow-sun, purple-hibiscus, americanah | Chimamanda Ngozi Adichie | Half of a Yellow Sun; Americanah; Purple Hibiscus | — | data/ng/books.js: half-of-a-yellow-sun, purple-hibiscus, americanah |  |
| 02 | Ben Okri | Sub-Saharan Africa | — | FOUND | the-famished-road | Ben Okri | The Famished Road | — | data/ng/books.js: the-famished-road |  |
| 02 | Ayọ̀bámi Adébáyọ̀ | Sub-Saharan Africa | — | MISSING | — | — | — | Stay With Me | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Chigozie Obioma | Sub-Saharan Africa | — | MISSING | — | — | — | The Fishermen; An Orchestra of Minorities | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Yaa Gyasi | Sub-Saharan Africa | — | FOUND | homegoing | Yaa Gyasi | Homegoing | — | data/gh/books.js: homegoing |  |
| 02 | NoViolet Bulawayo | Sub-Saharan Africa | — | PRESENT_BUT_FILTERED | — | — | — | We Need New Names; Glory | tools/selection/zw.json「We Need New Names」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Leila Aboulela | Sub-Saharan Africa | — | PRESENT_BUT_FILTERED | — | — | — | The Translator; Minaret; River Spirit | tools/selection/sd.json「The Translator」：不收；tools/selection/sd.json「Minaret」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Nuruddin Farah | Sub-Saharan Africa | — | FOUND | maps-farah | Nuruddin Farah | Maps | From a Crooked Rib; Links | data/so/books.js: maps-farah |  |
| 02 | Damon Galgut | Sub-Saharan Africa | — | MISSING | — | — | — | The Promise; The Good Doctor | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表 |
| 02 | Alain Mabanckou | Sub-Saharan Africa | — | FOUND | black-moses | Alain Mabanckou | Black Moses | Broken Glass; Memoirs of a Porcupine | data/cg/books.js: black-moses | 首要代表作没收 |
| 02 | Scholastique Mukasonga | Sub-Saharan Africa | — | FOUND | cockroaches-mukasonga | Scholastique Mukasonga | Cockroaches | Our Lady of the Nile | data/rw/books.js: cockroaches-mukasonga | 首要代表作没收 |
| 02 | José Eduardo Agualusa | Sub-Saharan Africa | — | FOUND | general-theory-of-oblivion | José Eduardo Agualusa | A General Theory of Oblivion | The Book of Chameleons | data/ao/books.js: general-theory-of-oblivion |  |
| 02 | Arundhati Roy | South & Central Asia | — | FOUND | god-of-small-things | Arundhati Roy | The God of Small Things | — | data/in/books.js: god-of-small-things |  |
| 02 | Amitav Ghosh | South & Central Asia | — | FOUND | the-shadow-lines, the-glass-palace | Amitav Ghosh | The Shadow Lines | The Hungry Tide; Sea of Poppies | data/in/books.js, data/mm/books.js: the-shadow-lines, the-glass-palace |  |
| 02 | Jhumpa Lahiri | South & Central Asia | — | FOUND | interpreter-of-maladies | Jhumpa Lahiri | Interpreter of Maladies | The Namesake; The Lowland | data/us/books.js: interpreter-of-maladies |  |
| 02 | Kiran Desai | South & Central Asia | — | FOUND | the-inheritance-of-loss | Kiran Desai | The Inheritance of Loss | — | data/in/books.js: the-inheritance-of-loss |  |
| 02 | Aravind Adiga | South & Central Asia | — | FOUND | the-white-tiger-adiga | Aravind Adiga | The White Tiger | — | data/in/books.js: the-white-tiger-adiga |  |
| 02 | Geetanjali Shree | South & Central Asia | — | PRESENT_BUT_FILTERED | — | — | — | Tomb of Sand | tools/selection/in.json「Tomb of Sand」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Mohsin Hamid | South & Central Asia | — | PRESENT_BUT_FILTERED | — | — | — | The Reluctant Fundamentalist; Exit West; Moth Smoke | tools/selection/pk.json「Exit West」：不收；tools/selection/pk.json「The Reluctant Fundamentalist」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Kamila Shamsie | South & Central Asia | — | OUT_OF_SCOPE | — | — | — | Home Fire; Burnt Shadows; Kartography | tools/selection/pk.json「Home Fire」：这一轮不算：故事主要在伦敦，没有巴基斯坦境内能确认的地点 | 按现行规则排除：没有本国真实地点，或不算文学作品 |
| 02 | Shehan Karunatilaka | South & Central Asia | — | FOUND | the-seven-moons-of-maali-almeida | Shehan Karunatilaka | The Seven Moons of Maali Almeida | Chinaman | data/lk/books.js: the-seven-moons-of-maali-almeida |  |
| 02 | Hamid Ismailov | South & Central Asia | — | PRESENT_BUT_FILTERED | — | — | — | The Devils' Dance; The Railway; The Underground | tools/selection/uz.json「Of Strangers and Bees」：不收；tools/selection/uz.json「The Devils' Dance」：不收；tools/selection/uz.json「The Railway」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Chingiz Aitmatov | South & Central Asia | — | FOUND | jamilia, the-white-steamship, day-lasts-more-than-a-hundred-years | Chingiz Aitmatov | Jamilia; The Day Lasts More Than a Hundred Years; The White Ship | — | data/kg/books.js, data/kz/books.js: jamilia, the-white-steamship, day-lasts-more-than-a-hundred-years |  |
| 02 | Mo Yan | Chinese-language | — | FOUND | life-and-death, frog, red-sorghum | Mo Yan | Red Sorghum; Life and Death Are Wearing Me Out; Frog | Big Breasts and Wide Hips | data/cn/books.js: life-and-death, frog, red-sorghum |  |
| 02 | Yu Hua | Chinese-language | — | FOUND | to-live | Yu Hua | To Live | Chronicle of a Blood Merchant; Brothers | data/cn/books.js: to-live |  |
| 02 | Yan Lianke | Chinese-language | — | MISSING | — | — | — | Dream of Ding Village; Lenin's Kisses; The Four Books | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Su Tong | Chinese-language | — | MISSING | — | — | — | Wives and Concubines; Rice; Yellow Earth | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Liu Cixin | Chinese-language | — | FOUND | three-body | Liu Cixin | The Three-Body Problem | The Wandering Earth | data/cn/books.js: three-body |  |
| 02 | Can Xue | Chinese-language | — | MISSING | — | — | — | Dialogues in Paradise; Five Spice Street; Frontier; Love in the New Millennium | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Wang Anyi | Chinese-language | — | FOUND | song-of-everlasting-sorrow-novel, heavenly-fragrance | Wang Anyi | The Song of Everlasting Sorrow | — | data/cn/books.js: song-of-everlasting-sorrow-novel, heavenly-fragrance |  |
| 02 | Bi Feiyu | Chinese-language | — | MISSING | — | — | — | Massage; Three Sisters; The Moon Opera | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Wu Ming-yi | Chinese-language | — | MISSING | — | — | — | The Stolen Bicycle; The Man with the Compound Eyes; The Illusionist on the Skywalk | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Yáng Shuāng-zǐ | Chinese-language | — | MISSING | — | — | — | Taiwan Travelogue | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Haruki Murakami | Japan, Korea & SE Asia | — | FOUND | hard-boiled-wonderland, wind-up-bird, 1q84, kafka-on-the-shore, norwegian-wood | Haruki Murakami | Norwegian Wood; Kafka on the Shore; 1Q84; The Wind-Up Bird Chronicle; Hard-Boiled Wonderland | — | data/jp/books.js: hard-boiled-wonderland, wind-up-bird, 1q84, kafka-on-the-shore, norwegian-wood |  |
| 02 | Kenzaburō Ōe | Japan, Korea & SE Asia | — | FOUND | personal-matter, silent-cry | Kenzaburo Oe | A Personal Matter; The Silent Cry | Hiroshima Notes | data/jp/books.js: personal-matter, silent-cry |  |
| 02 | Banana Yoshimoto | Japan, Korea & SE Asia | — | MISSING | — | — | — | Kitchen | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Yōko Ogawa | Japan, Korea & SE Asia | — | MISSING | — | — | — | The Housekeeper and the Professor; The Memory Police | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Sayaka Murata | Japan, Korea & SE Asia | — | MISSING | — | — | — | Convenience Store Woman | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Mieko Kawakami | Japan, Korea & SE Asia | — | MISSING | — | — | — | Breasts and Eggs; 夏物语; Heaven | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Keigo Higashino | Japan, Korea & SE Asia | — | FOUND | journey-under-the-midnight-sun, suspect-x | Keigo Higashino | The Devotion of Suspect X; Journey Under the Midnight Sun | The Miracles of the Namiya General Store | data/jp/books.js: journey-under-the-midnight-sun, suspect-x |  |
| 02 | Hiromi Kawakami | Japan, Korea & SE Asia | — | MISSING | — | — | — | Strange Weather in Tokyo; The Nakano Thrift Shop | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Cho Nam-joo | Japan, Korea & SE Asia | — | PRESENT_BUT_FILTERED | — | — | — | Kim Jiyoung, Born 1982 | tools/selection/kr.json「Kim Jiyoung, Born 1982 (82년생 김지영)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Hwang Sok-yong | Japan, Korea & SE Asia | — | FOUND | the-guest-hwang | Hwang Sok-yong | The Guest | The Shadow of Arms; Mister Han; Princess Bari; At Dusk | data/kp/books.js: the-guest-hwang |  |
| 02 | Shin Kyung-sook | Japan, Korea & SE Asia | — | PRESENT_BUT_FILTERED | — | — | — | Please Look After Mom; The Girl Who Wrote Loneliness | tools/selection/kr.json「Please Look After Mom (엄마를 부탁해)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 02 | Viet Thanh Nguyen | Japan, Korea & SE Asia | — | FOUND | the-sympathizer | Viet Thanh Nguyen | The Sympathizer | — | data/us/books.js: the-sympathizer |  |
| 02 | Nguyễn Phan Quế Mai | Japan, Korea & SE Asia | — | MISSING | — | — | — | The Mountains Sing; Dust Child | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Eka Kurniawan | Japan, Korea & SE Asia | — | FOUND | cantik-itu-luka | Eka Kurniawan | Beauty Is a Wound; Cantik itu luka | Man Tiger | data/id/books.js: cantik-itu-luka |  |
| 02 | Tash Aw | Japan, Korea & SE Asia | — | MISSING | — | — | — | The Harmony Silk Factory; Five Star Billionaire; We, the Survivors | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Nguyễn Ngọc Tư | Japan, Korea & SE Asia | — | MISSING | — | — | — | Endless Field | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 从未进入候选表（该国没有候选取舍记录，无法判断是否评过） |
| 02 | Peter Carey | Australia, NZ & Pacific | — | FOUND | oscar-and-lucinda, true-history-kelly-gang | Peter Carey | Oscar and Lucinda; True History of the Kelly Gang | — | data/au/books.js: oscar-and-lucinda, true-history-kelly-gang |  |
| 02 | Richard Flanagan | Australia, NZ & Pacific | — | FOUND | narrow-road-deep-north | Richard Flanagan | The Narrow Road to the Deep North | Gould's Book of Fish | data/au/books.js: narrow-road-deep-north |  |
| 02 | Tim Winton | Australia, NZ & Pacific | — | FOUND | cloudstreet, breath-winton, dirt-music | Tim Winton | Cloudstreet; Breath; Dirt Music | — | data/au/books.js: cloudstreet, breath-winton, dirt-music |  |
| 02 | Eleanor Catton | Australia, NZ & Pacific | — | FOUND | the-luminaries | Eleanor Catton | The Luminaries | Birnam Wood | data/nz/books.js: the-luminaries |  |
| 02 | Witi Ihimaera | Australia, NZ & Pacific | — | FOUND | the-whale-rider, pounamu-pounamu, tangi | Witi Ihimaera | The Whale Rider | — | data/nz/books.js: the-whale-rider, pounamu-pounamu, tangi |  |
| 02 | Albert Wendt | Australia, NZ & Pacific | — | FOUND | leaves-of-the-banyan-tree | Albert Wendt | Leaves of the Banyan Tree | Sons for the Return Home; Pouliuli | data/ws/books.js: leaves-of-the-banyan-tree |  |
| 03 | Simone de Beauvoir | France | P1 | FOUND | fr-second-sex | Simone de Beauvoir | The Second Sex | The Mandarins | data/fr/books.js: fr-second-sex |  |
| 03 | Jean-Paul Sartre | France | P1 | FOUND | fr-nausea | Jean-Paul Sartre | Nausea; La Nausée | No Exit | data/fr/books.js: fr-nausea |  |
| 03 | Friedrich Nietzsche | Germany | P1 | FOUND | thus-spoke-zarathustra | Friedrich Nietzsche | Thus Spoke Zarathustra | — | data/de/books.js: thus-spoke-zarathustra |  |
| 03 | Søren Kierkegaard | Denmark | P1 | FOUND | either-or | Søren Kierkegaard | Either/Or | Fear and Trembling | data/dk/books.js: either-or |  |
| 03 | Fyodor Dostoevsky | Russia | P1 | FOUND | notes-from-underground, crime-and-punishment, the-idiot, brothers-karamazov, house-of-the-dead, demons | Fyodor Dostoevsky | Notes from Underground; The Brothers Karamazov | — | data/ru/books.js: notes-from-underground, crime-and-punishment, the-idiot, brothers-karamazov, house-of-the-dead, demons |  |
| 03 | Leo Tolstoy | Russia | P1 | FOUND | war-and-peace, anna-karenina, resurrection-tolstoy, death-of-ivan-ilyich | Leo Tolstoy | The Death of Ivan Ilyich | A Confession | data/ru/books.js: war-and-peace, anna-karenina, resurrection-tolstoy, death-of-ivan-ilyich |  |
| 03 | Samuel Beckett | Ireland/France | P1 | FOUND | murphy, krapp, waiting-for-godot, molloy, malone-dies, the-unnamable | Samuel Beckett | Waiting for Godot | — | data/ie/books.js: murphy, krapp, waiting-for-godot, molloy, malone-dies, the-unnamable |  |
| 03 | Eugène Ionesco | France/Romania | P1 | MISSING | — | — | — | Rhinoceros | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | André Gide | France | P1 | FOUND | fr-counterfeiters, the-immoralist, travels-in-the-congo | André Gide | The Immoralist; L'Immoraliste | — | data/fr/books.js, data/dz/books.js, data/cg/books.js: fr-counterfeiters, the-immoralist, travels-in-the-congo |  |
| 03 | Jean Genet | France | P1 | MISSING | — | — | — | Our Lady of the Flowers | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | André Malraux | France | P1 | FOUND | fr-mans-fate, royal-way | André Malraux | Man's Fate; La Condition humaine | — | data/fr/books.js, data/kh/books.js: fr-mans-fate, royal-way |  |
| 03 | Miguel de Unamuno | Spain | P1 | FOUND | niebla, san-manuel-bueno | Miguel de Unamuno | Mist; Niebla | The Tragic Sense of Life | data/es/books.js: niebla, san-manuel-bueno |  |
| 03 | Iris Murdoch | UK & Ireland | P1 | PRESENT_BUT_FILTERED（12-07 已修，挂牛津故居） | sea-the-sea | Iris Murdoch | The Sea, the Sea ⚠ | — | data/uk/books.js: sea-the-sea（书目在，但没有地点、没有引文，地图和书页都到不了） | 书目已建但没挂地点、没有摘录，地图和书页都看不到（孤立记录） |
| 03 | E. M. Cioran | Romania | P1 | MISSING | — | — | — | A Short History of Decay | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Hermann Broch | Austria | P1 | FOUND | death-of-virgil | Hermann Broch | The Death of Virgil | — | data/it/books.js: death-of-virgil |  |
| 03 | Luigi Pirandello | Italy | P1 | FOUND | the-late-mattia-pascal, six-characters-in-search-of-an-author, one-no-one-and-one-hundred-thousand | Luigi Pirandello | Six Characters in Search of an Author; The Late Mattia Pascal | — | data/it/books.js: the-late-mattia-pascal, six-characters-in-search-of-an-author, one-no-one-and-one-hundred-thousand |  |
| 03 | Nikos Kazantzakis | Greece | P1 | FOUND | zorba, freedom-or-death | Nikos Kazantzakis | Zorba the Greek | The Last Temptation of Christ | data/gr/books.js: zorba, freedom-or-death | 首要代表作没收 |
| 03 | Albert Camus | France/Algeria | P1 | FOUND | the-fall-camus, the-stranger, the-plague | Albert Camus | The Stranger; The Outsider; L'Étranger; The Plague | The Myth of Sisyphus | data/nl/books.js, data/dz/books.js: the-fall-camus, the-stranger, the-plague |  |
| 03 | Martin Buber | Israel/Austria | P2 | MISSING | — | — | — | I and Thou | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Gabriel Marcel | France | P2 | MISSING | — | — | — | The Mystery of Being | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Plato | Greece | P1 | FOUND | socrates, symposium, republic | Plato | The Republic; Symposium | — | data/gr/books.js: socrates, symposium, republic |  |
| 03 | Aristotle | Greece | P2 | FOUND | ethics | Aristotle | Nicomachean Ethics | Poetics | data/gr/books.js: ethics | 首要代表作没收 |
| 03 | Marcus Aurelius | Italy (Rome) | P1 | MISSING | — | — | — | Meditations | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Seneca | Italy (Rome) | P1 | MISSING | — | — | — | Letters from a Stoic | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Epictetus | Greece/Rome | P2 | MISSING | — | — | — | Discourses; Enchiridion | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Cicero | Italy (Rome) | P1 | MISSING | — | — | — | On Friendship; On Duties | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Plutarch | Greece | P1 | FOUND | plutarch | Plutarch | Parallel Lives | Moralia | data/gr/books.js: plutarch |  |
| 03 | Lucretius | Italy (Rome) | P1 | MISSING | — | — | — | On the Nature of Things | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Augustine of Hippo | North Africa (Algeria/Tunisia) | P1 | FOUND | confessions-augustine | Augustine of Hippo | Confessions | — | data/dz/books.js: confessions-augustine |  |
| 03 | Boethius | Italy | P1 | MISSING | — | — | — | The Consolation of Philosophy | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Michel de Montaigne | France | P1 | FOUND | fr-essays | Michel de Montaigne | Essays; Essais | — | data/fr/books.js: fr-essays |  |
| 03 | Desiderius Erasmus | Netherlands | P1 | FOUND | praise-of-folly | Desiderius Erasmus | In Praise of Folly | — | data/ch/books.js: praise-of-folly |  |
| 03 | Thomas More | UK & Ireland | P1 | MISSING | — | — | — | Utopia | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Niccolò Machiavelli | Italy | P1 | FOUND | letter-to-vettori | Niccolò Machiavelli | The Prince | — | data/it/books.js: letter-to-vettori |  |
| 03 | Francis Bacon | UK & Ireland | P1 | MISSING | — | — | — | Essays; New Atlantis | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Blaise Pascal | France | P1 | MISSING | — | — | — | Pensées | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Voltaire | France | P1 | FOUND | fr-candide, candide | Voltaire | Candide | — | data/fr/books.js, data/sa/books.js: fr-candide, candide |  |
| 03 | Jean-Jacques Rousseau | France/Switzerland | P1 | FOUND | fr-confessions, julie-new-heloise | Jean-Jacques Rousseau | Confessions; Julie, or the New Heloise | Émile | data/fr/books.js, data/ch/books.js: fr-confessions, julie-new-heloise |  |
| 03 | Denis Diderot | France | P1 | FOUND | fr-jacques-the-fatalist | Denis Diderot | Jacques the Fatalist | Rameau's Nephew | data/fr/books.js: fr-jacques-the-fatalist |  |
| 03 | Montesquieu | France | P1 | MISSING | — | — | — | Persian Letters | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Mary Wollstonecraft | UK & Ireland | P1 | PRESENT_BUT_FILTERED | — | — | — | A Vindication of the Rights of Woman | tools/selection/dk.json「Letters Written in Sweden, Norway, and Denmark」：不收；tools/selection/no.json「Letters Written in Sweden, Norway, and Denmark」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 03 | Arthur Schopenhauer | Germany | P1 | MISSING | — | — | — | Essays and Aphorisms; The World as Will and Representation | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Ralph Waldo Emerson | US & Canada | P1 | MISSING | — | — | — | Self-Reliance; Nature | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Henry David Thoreau | US & Canada | P1 | FOUND | walden | Henry David Thoreau | Walden | Civil Disobedience | data/us/books.js: walden |  |
| 03 | John Stuart Mill | UK & Ireland | P1 | MISSING | — | — | — | On Liberty; Autobiography | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Walter Benjamin | Germany | P1 | MISSING | — | — | — | Illuminations; Berlin Childhood around 1900; The Arcades Project | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | George Santayana | US/Spain | P1 | MISSING | — | — | — | The Last Puritan | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Bertrand Russell | UK & Ireland | P1 | MISSING | — | — | — | The Conquest of Happiness | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Baruch Spinoza | Netherlands | P2 | FOUND | ethics-spinoza | Baruch Spinoza | Ethics | — | data/nl/books.js: ethics-spinoza |  |
| 03 | Immanuel Kant | Germany | P2 | MISSING | — | — | — | Critique of Judgment | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | G. W. F. Hegel | Germany | P2 | MISSING | — | — | — | Phenomenology of Spirit | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Ludwig Wittgenstein | Austria | P2 | MISSING | — | — | — | Philosophical Investigations | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Martin Heidegger | Germany | P2 | MISSING | — | — | — | Poetry, Language, Thought | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Henri Bergson | France | P2 | MISSING | — | — | — | Creative Evolution | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | William James | US & Canada | P2 | MISSING | — | — | — | The Varieties of Religious Experience | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Maurice Merleau-Ponty | France | P2 | MISSING | — | — | — | Sense and Non-Sense | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Susan Sontag | US & Canada | P1 | MISSING | — | — | — | Against Interpretation; On Photography | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Roland Barthes | France | P1 | MISSING | — | — | — | Mythologies; A Lover's Discourse | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Hannah Arendt | Germany/US | P1 | OUT_OF_SCOPE | — | — | — | Eichmann in Jerusalem; The Human Condition | tools/selection/il.json「Eichmann in Jerusalem」：不算：纪实报道，不是文学作品（同沙特表《巨塔杀机》的处理） | 按现行规则排除：没有本国真实地点，或不算文学作品 |
| 03 | Edward Said | Palestine/US | P1 | MISSING | — | — | — | Orientalism; Out of Place | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Frantz Fanon | Martinique/Algeria | P1 | MISSING | — | — | — | Black Skin, White Masks; The Wretched of the Earth | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | W. E. B. Du Bois | US & Canada | P1 | FOUND | souls-black-folk | W. E. B. Du Bois | The Souls of Black Folk | — | data/us/books.js: souls-black-folk |  |
| 03 | bell hooks | US & Canada | P1 | MISSING | — | — | — | All About Love; Teaching to Transgress | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Audre Lorde | US & Canada | P1 | MISSING | — | — | — | Sister Outsider; Zami | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Rebecca Solnit | US & Canada | P1 | MISSING | — | — | — | A Field Guide to Getting Lost; Wanderlust | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | John Berger | UK & Ireland | P1 | MISSING | — | — | — | Ways of Seeing; G. | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | George Orwell | UK & Ireland | P1 | FOUND | nineteen-eighty-four, animal-farm, homage-to-catalonia, burmese-days, shooting-an-elephant | George Orwell | Homage to Catalonia | Essays; Down and Out in Paris and London; The Road to Wigan Pier | data/uk/books.js, data/es/books.js, data/mm/books.js: nineteen-eighty-four, animal-farm, homage-to-catalonia, burmese-days, shooting-an-elephant |  |
| 03 | Joan Didion | US & Canada | P1 | FOUND | year-magical-thinking | Joan Didion | The Year of Magical Thinking | Slouching Towards Bethlehem | data/us/books.js: year-magical-thinking | 首要代表作没收 |
| 03 | T. S. Eliot | UK & Ireland | P1 | FOUND | the-waste-land | T. S. Eliot | The Waste Land | The Sacred Wood | data/uk/books.js: the-waste-land | 首要代表作没收 |
| 03 | José Ortega y Gasset | Spain | P1 | MISSING | — | — | — | The Revolt of the Masses | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Octavio Paz | Mexico | P1 | FOUND | piedra-de-sol, labyrinth-of-solitude | Octavio Paz | The Labyrinth of Solitude | — | data/mx/books.js: piedra-de-sol, labyrinth-of-solitude |  |
| 03 | George Steiner | France/UK/US | P1 | MISSING | — | — | — | After Babel | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Maggie Nelson | US & Canada | P1 | MISSING | — | — | — | The Argonauts; Bluets | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Olivia Laing | UK & Ireland | P1 | MISSING | — | — | — | The Lonely City; To the River | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Michel Foucault | France | P2 | MISSING | — | — | — | The Order of Things | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Jacques Derrida | France | P2 | MISSING | — | — | — | Of Grammatology | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Gilles Deleuze | France | P2 | MISSING | — | — | — | Proust and Signs | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Judith Butler | US & Canada | P2 | MISSING | — | — | — | Gender Trouble | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Julia Kristeva | France/Bulgaria | P2 | MISSING | — | — | — | Powers of Horror | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Mikhail Bakhtin | Russia | P2 | MISSING | — | — | — | Problems of Dostoevsky's Poetics | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Theodor W. Adorno | Germany | P2 | MISSING | — | — | — | Minima Moralia | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Herbert Marcuse | Germany/US | P2 | MISSING | — | — | — | Eros and Civilization | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Byung-Chul Han | Korea/Germany | P2 | MISSING | — | — | — | The Burnout Society | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Martha Nussbaum | US & Canada | P2 | MISSING | — | — | — | Love's Knowledge | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Confucius | Chinese | P1 | FOUND | analects | Confucius | Analects | — | data/cn/books.js: analects |  |
| 03 | Laozi | Chinese | P1 | FOUND | tao-te-ching | Laozi | Tao Te Ching; Daodejing | — | data/cn/books.js: tao-te-ching |  |
| 03 | Zhuangzi | Chinese | P1 | MISSING | — | — | — | Zhuangzi | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Mencius | Chinese | P1 | FOUND | mencius | Mencius | Mencius | — | data/cn/books.js: mencius |  |
| 03 | Xunzi | Chinese | P2 | MISSING | — | — | — | Xunzi | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Han Fei | Chinese | P2 | MISSING | — | — | — | Han Feizi | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Wang Yangming | Chinese | P2 | MISSING | — | — | — | Instructions for Practical Living | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Lin Yutang | Chinese / Anglophone | P1 | MISSING | — | — | — | The Importance of Living; Moment in Peking | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Liang Shuming | Chinese | P2 | MISSING | — | — | — | Eastern and Western Cultures and Their Philosophies | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | D. T. Suzuki | Japanese | P2 | MISSING | — | — | — | Essays in Zen Buddhism | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Dōgen | Japanese | P1 | MISSING | — | — | — | Shōbōgenzō | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Kitarō Nishida | Japanese | P2 | MISSING | — | — | — | An Inquiry into the Good | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Kakuzō Okakura | Japanese | P1 | MISSING | — | — | — | The Book of Tea | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Nāgārjuna | Indian Buddhist | P2 | MISSING | — | — | — | Fundamental Verses on the Middle Way | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Śāntideva | Indian Buddhist | P1 | MISSING | — | — | — | The Way of the Bodhisattva | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Swami Vivekananda | Indian | P2 | MISSING | — | — | — | Raja Yoga | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Jiddu Krishnamurti | Indian | P2 | MISSING | — | — | — | Freedom from the Known | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Sri Aurobindo | Indian | P1 | MISSING | — | — | — | Savitri; The Life Divine | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Mahatma Gandhi | Indian | P1 | FOUND | experiments-with-truth | Mahatma Gandhi | The Story of My Experiments with Truth | Hind Swaraj | data/za/books.js: experiments-with-truth |  |
| 03 | B. R. Ambedkar | Indian | P2 | MISSING | — | — | — | Annihilation of Caste | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Muhammad Iqbal | South Asian / Persian and Urdu | P1 | PRESENT_BUT_FILTERED | — | — | — | The Secrets of the Self | tools/selection/pk.json「Kulliyat-i-Iqbal」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 03 | Omar Khayyam | Persian | P1 | FOUND | rubaiyat-khayyam | Omar Khayyam | Rubáiyát; Rubaiyat | — | data/ir/books.js: rubaiyat-khayyam |  |
| 03 | Saadi Shirazi | Persian | P1 | FOUND_WITH_ALIAS | gulistan | Saadi | Gulistan | Bustan | data/ir/books.js: gulistan | 库里用的名字是 Saadi |
| 03 | Attar of Nishapur | Persian | P1 | PRESENT_BUT_FILTERED | — | — | — | The Conference of the Birds | tools/selection/ir.json「The Conference of the Birds (منطق‌الطیر)」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 03 | Ibn Tufail | Arabic / Andalusian | P1 | MISSING | — | — | — | Hayy ibn Yaqzan | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Ibn Khaldun | Arabic / North African | P1 | MISSING | — | — | — | Muqaddimah | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Al-Ghazali | Islamic / Persian | P2 | MISSING | — | — | — | Deliverance from Error | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Avicenna | Islamic / Persian | P2 | MISSING | — | — | — | The Book of Healing | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Averroes | Arabic / Andalusian | P2 | MISSING | — | — | — | The Decisive Treatise | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Maimonides | Jewish / Andalusian | P2 | MISSING | — | — | — | The Guide for the Perplexed | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Léopold Sédar Senghor | Senegalese / Francophone | P1 | FOUND | chants-dombre | Léopold Sédar Senghor | Chants d'ombre | Black Woman | data/sn/books.js: chants-dombre |  |
| 03 | Aimé Césaire | Martinican / Francophone | P1 | MISSING | — | — | — | Discourse on Colonialism; Notebook of a Return to the Native Land | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Édouard Glissant | Martinican / Francophone | P1 | MISSING | — | — | — | Poetics of Relation | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Achille Mbembe | Cameroonian | P2 | MISSING | — | — | — | On the Postcolony | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Kwame Anthony Appiah | Ghanaian / British-American | P2 | MISSING | — | — | — | Cosmopolitanism | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 非虚构／哲学类；12-01 规则只补小说、戏剧、诗歌 |
| 03 | Milan Kundera | Czech/France | P1 | FOUND | cz-zert, cz-kniha-smichu, cz-nesnesitelna-lehkost | Milan Kundera | The Unbearable Lightness of Being | The Art of the Novel | data/cz/books.js: cz-zert, cz-kniha-smichu, cz-nesnesitelna-lehkost | 首要代表作没收 |
| 03 | Robert M. Pirsig | US & Canada | P1 | MISSING | — | — | — | Zen and the Art of Motorcycle Maintenance | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Jostein Gaarder | Nordic | P1 | FOUND | sophies-world | Jostein Gaarder | Sophie's World | — | data/no/books.js: sophies-world |  |
| 03 | Alain de Botton | UK & Ireland | P1 | MISSING | — | — | — | The Consolations of Philosophy; The Art of Travel | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Erich Fromm | Germany/US | P1 | MISSING | — | — | — | The Art of Loving | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Viktor Frankl | Austria | P1 | MISSING | — | — | — | Man's Search for Meaning | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Irvin D. Yalom | US & Canada | P1 | MISSING | — | — | — | When Nietzsche Wept | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Hermann Hesse | Germany/Switzerland | P1 | FOUND | beneath-the-wheel, steppenwolf, narcissus-and-goldmund, glass-bead-game, siddhartha | Hermann Hesse | Siddhartha; The Glass Bead Game; Steppenwolf | — | data/de/books.js, data/ch/books.js: beneath-the-wheel, steppenwolf, narcissus-and-goldmund, glass-bead-game, siddhartha |  |
| 03 | José Saramago | Portugal | P1 | FOUND | pt-levantado-do-chao, pt-memorial-do-convento, pt-ricardo-reis, pt-pequenas-memorias, pt-ensaio-cegueira, pt-cerco-de-lisboa, pt-jangada-de-pedra, pt-todos-os-nomes, pt-caim | José Saramago | Blindness; The Year of the Death of Ricardo Reis | The Cave | data/pt/books.js: pt-levantado-do-chao, pt-memorial-do-convento, pt-ricardo-reis, pt-pequenas-memorias, pt-ensaio-cegueira, pt-cerco-de-lisboa, pt-jangada-de-pedra, pt-todos-os-nomes, pt-caim |  |
| 03 | Jorge Luis Borges | Argentina | P1 | FOUND | el-aleph, ficciones, dreamtigers | Jorge Luis Borges | Ficciones; The Aleph | Other Inquisitions | data/sa/books.js: el-aleph, ficciones, dreamtigers |  |
| 03 | Italo Calvino | Italy | P1 | FOUND | the-baron-in-the-trees, marcovaldo, invisible-cities, if-on-a-winters-night | Italo Calvino | Invisible Cities | Six Memos for the Next Millennium | data/it/books.js: the-baron-in-the-trees, marcovaldo, invisible-cities, if-on-a-winters-night |  |
| 03 | Stanisław Lem | Poland | P1 | FOUND | pl-solaris | Stanisław Lem | Solaris | — | data/pl/books.js: pl-solaris |  |
| 03 | Philip K. Dick | US & Canada | P1 | MISSING | — | — | — | Do Androids Dream of Electric Sheep? | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Kurt Vonnegut | US & Canada | P1 | FOUND | slaughterhouse, slaughterhouse-five | Kurt Vonnegut | Slaughterhouse-Five | Cat's Cradle | data/us/books.js, data/de/books.js: slaughterhouse, slaughterhouse-five |  |
| 03 | Aldous Huxley | UK & Ireland | P1 | FOUND | brave-new-world | Aldous Huxley | Brave New World | The Doors of Perception | data/uk/books.js: brave-new-world |  |
| 03 | Primo Levi | Italy | P1 | FOUND | if-this-is-a-man, the-truce | Primo Levi | If This Is a Man; Survival in Auschwitz | The Drowned and the Saved; The Periodic Table | data/it/books.js: if-this-is-a-man, the-truce |  |
| 03 | Paul Celan | Romania/France | P1 | PRESENT_BUT_FILTERED | — | — | — | Selected Poems | tools/selection/ua.json「Poems」：不收 | 评过但没收：证据项不够或超出该国名额 |
| 03 | Clarice Lispector | Brazil | P1 | FOUND | the-hour-of-the-star, family-ties, passion-according-to-gh, near-to-the-wild-heart, a-hen-lispector | Clarice Lispector | The Passion According to G.H.; The Hour of the Star | — | data/sa/books.js: the-hour-of-the-star, family-ties, passion-according-to-gh, near-to-the-wild-heart, a-hen-lispector |  |
| 03 | Fernando Pessoa | Portugal | P1 | FOUND | pt-mensagem, pt-pessoa-poems, pt-disquiet, pt-guardador-rebanhos | Fernando Pessoa | The Book of Disquiet; 不安之书 | — | data/pt/books.js: pt-mensagem, pt-pessoa-poems, pt-disquiet, pt-guardador-rebanhos |  |
| 03 | W. G. Sebald | Germany/UK | P1 | FOUND | vertigo-sebald, cz-austerlitz | W. G. Sebald | Austerlitz | The Rings of Saturn | data/de/books.js, data/cz/books.js: vertigo-sebald, cz-austerlitz | 首要代表作没收 |
| 03 | Olga Tokarczuk | Poland | P1 | FOUND | pl-dom-dzienny, pl-plug, pl-empuzjon, pl-bieguni | Olga Tokarczuk | Flights; Drive Your Plow Over the Bones of the Dead | The Books of Jacob; Primeval and Other Times | data/pl/books.js: pl-dom-dzienny, pl-plug, pl-empuzjon, pl-bieguni |  |
| 03 | Han Kang | Korea | P1 | FOUND | the-vegetarian-han-kang | Han Kang | The Vegetarian | The White Book; Human Acts | data/kr/books.js: the-vegetarian-han-kang |  |
| 03 | Mary Oliver | US & Canada | P1 | FOUND_BUT_INCOMPLETE | oliver-poems | Mary Oliver | — | Upstream; Devotions | data/us/books.js: oliver-poems | 作者已收，但所列代表作一部都没收 |
| 03 | Annie Dillard | US & Canada | P1 | FOUND | pilgrim-tinker-creek | Annie Dillard | Pilgrim at Tinker Creek | — | data/us/books.js: pilgrim-tinker-creek |  |
| 03 | Thich Nhat Hanh | Vietnam | P1 | MISSING | — | — | — | The Miracle of Mindfulness | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Kahlil Gibran | Lebanon | P1 | FOUND | the-prophet-gibran | Kahlil Gibran | The Prophet | — | data/lb/books.js: the-prophet-gibran |  |
| 03 | Carlo Rovelli | Italy | P2 | MISSING | — | — | — | The Order of Time | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Oliver Sacks | UK & Ireland | P2 | FOUND_BUT_INCOMPLETE | island-of-the-colorblind | Oliver Sacks | — | The Man Who Mistook His Wife for a Hat | data/fm/books.js: island-of-the-colorblind | 作者已收，但所列代表作一部都没收 |
| 03 | Yuval Noah Harari | Israel | P2 | MISSING | — | — | — | Sapiens | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
| 03 | Carl Jung | Switzerland | P2 | MISSING | — | — | — | Memories, Dreams, Reflections | 全部 books.js（含 data/sa 共用表）、places.js、lines.js 及 tools/selection/*.json 均无此作者记录 | 文学作品，但从未进入任何国家的候选表 |
