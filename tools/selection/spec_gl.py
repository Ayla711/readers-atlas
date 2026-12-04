EX='破例收（12-02 用户定：没有本国名单的国家统一破例收公认的经典，不再逐国问；12-04 用户补充：剩下的国家都尽量补上，没有合适的书选 2–3 本也可以）'
SPEC=dict(cc="gl",
name="格陵兰",date="2026-12-04",
sources={
'A':'没有找到格陵兰本地的评选名单，A 空着',
'B':'格陵兰课本书目 12-04 没有去读，B 空着',
'C':'北欧理事会文学奖（北欧最高的文学奖，按 C 计 2 分）',
'D':'thegreatestbooks.org“以格陵兰为背景”条目（/the-greatest/greenland/books，12-04 现场读，总排名看各书页面标题）；前 500 → 2，前 2000 → 1',
'E':'Goodreads 评分人数（自动补全接口，作者相符的最大一条，12-04）',
},
size_note='规则 v2：两项证据或进 A 名单前 10 就够格。格陵兰第一次评（12-04 用户定：剩下的国家都尽量补上，格陵兰和蒙古先做）。没有找到本地评选名单。背景在格陵兰、够两项证据的只有赫格《斯米拉小姐的雪感》（D 835、Goodreads 5.4 万），它已在 data/dk（哥本哈根）；书里格陵兰的部分在虚构的岛屿 Gela Alta，没有能核实的真实地点，所以这次不加地点。按 12-02 的规则破例收 4 部：《红色埃里克萨迦》（布拉塔赫利兹）、金·莱内《永恒峡湾的先知》（2013 北欧理事会文学奖，永恒峡湾）、科尔内柳森《HOMO sapienne》（英译 Last Night in Nuuk，努克）和《花谷》（2021 北欧理事会文学奖，塔西拉克）',
rows=[
("Smilla's Sense of Snow",'Peter Høeg',"丹麦作家（库里已有）",{'D': 1, 'E': 2},'不算新书：已在 data/dk；格陵兰部分在虚构岛屿，不加地点','D 835；Goodreads 53,770'),
('The Saga of Erik the Red','佚名',"冰岛萨迦（古诺尔斯语）",{},EX,'Goodreads 1,239；布拉塔赫利兹'),
('The Prophets of Eternal Fjord','Kim Leine',"丹麦—挪威作家",{'C': 2},EX,'2013 北欧理事会文学奖；thegreatestbooks 格陵兰第 10（总排名在 17336 之后）；Goodreads 3,685；永恒峡湾'),
('Last Night in Nuuk','Niviaq Korneliussen',"本地（格陵兰语写作）",{},EX,'2015 北欧理事会文学奖提名（提名不算）；Goodreads 5,292；努克'),
('Flower Valley','Niviaq Korneliussen',"本地（格陵兰语写作）",{'C': 2},EX,'2021 北欧理事会文学奖；Goodreads 4,874；塔西拉克'),
('Apoutsiak, le petit flocon de neige','Paul-Émile Victor',"法国作家（儿童绘本）",{},'','D 4793；绘本，不收'),
('This Cold Heaven','Gretel Ehrlich',"美国作家（纪实）",{},'','D 8269；非虚构，不收'),
('Kalak','Kim Leine',"丹麦—挪威作家（自传体小说）",{},'','Goodreads 1,190；只有一项都没有'),
])
