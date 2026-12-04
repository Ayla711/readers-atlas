EX='破例收（12-02 用户定：没有本国名单的国家统一破例收公认的经典，不再逐国问；12-04 用户补充：剩下的国家都尽量补上，没有合适的书选 2–3 本也可以）'
SPEC=dict(cc="mn",
name="蒙古国",date="2026-12-04",
sources={
'A':'没有找到蒙古国本国的评选名单，A 空着',
'B':'蒙古国课本书目 12-04 没有去读，B 空着',
'C':'没有计入的奖项',
'D':'thegreatestbooks.org“以蒙古为背景”条目（/the-greatest/mongolia/books，12-04 现场读）；前 500 → 2，前 2000 → 1',
'E':'Goodreads 评分人数（自动补全接口，作者相符的最大一条，12-04）',
},
size_note='规则 v2：两项证据或进 A 名单前 10 就够格。蒙古国第一次评（12-04 用户定：剩下的国家都尽量补上，每国 2–3 本也可以）。没有找到本国评选名单，背景在蒙古的书也没有一本有两项证据。按 12-02 的规则破例收公认的经典 2 部：《蒙古秘史》（最古老的蒙古文学作品，不儿罕山）、奥森多夫斯基《兽、人与神》（库伦）。库里已有的村上春树《奇鸟行状录》（data/jp）在哈拉哈河加地点。伊古尔登《草原之狼》Goodreads 3.9 万，只有一项，也算不上经典；姜戎《狼图腾》写的是中国内蒙古，不放在这里',
rows=[
('The Secret History of the Mongols','佚名',"本国（中古蒙古语）",{},EX,'D 17337（Paul Kahn 改写本）；不儿罕山'),
('Beasts, Men and Gods','Ferdynand Ossendowski',"波兰作家（回忆录）",{},EX,'D 15658；库伦（乌兰巴托）'),
('The Wind-Up Bird Chronicle','Haruki Murakami',"日本作家（库里已有）",{'E': 2},'不算新书：已在 data/jp，这次加哈拉哈河地点','Goodreads 329,021'),
('Wolf of the Plains','Conn Iggulden',"英国作家",{'E': 1},'','Goodreads 39,629；只有一项'),
('The Blue Sky','Galsan Tschinag',"本国（德语写作）",{},'','Goodreads 1,020'),
('Hearing Birds Fly','Louisa Waugh',"英国作家（游记）",{},'','Goodreads 655'),
('Wolf Totem','Jiang Rong',"中国作家",{},'','Goodreads 5,207；写的是中国内蒙古，不放在这里'),
])
