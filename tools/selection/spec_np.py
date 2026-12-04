EX='破例收（12-02 用户定：没有本国名单的国家统一破例收公认的经典，不再逐国问；12-04 用户补充：剩下的国家都尽量补上，没有合适的书选 2–3 本也可以）'
SPEC=dict(cc="np",
name="尼泊尔",date="2026-12-04",
sources={
'A':'没有找到尼泊尔本国的评选名单，A 空着',
'B':'尼泊尔课本书目 12-04 没有去读，B 空着',
'C':'美国国家图书奖、马丹奖（尼泊尔最高的文学奖）各按 C 计 2 分',
'D':'thegreatestbooks.org“以尼泊尔为背景”条目（/the-greatest/nepal/books，12-04 现场读，总排名看各书页面标题）；前 500 → 2，前 2000 → 1',
'E':'Goodreads 评分人数（自动补全接口，作者相符的最大一条，12-04）',
},
size_note='规则 v2：两项证据或进 A 名单前 10 就够格。尼泊尔第一次评（12-04 用户定：剩下的国家都尽量补上，每国 2–3 本也可以）。没有找到本国评选名单。马修森《雪豹》够格（国家图书奖、D 1184、Goodreads 2.2 万）。按 12-02 的规则另破例收 3 部：埃尔佐格《安纳布尔纳峰》（D 7646、Goodreads 1.1 万，登山文学经典）、德夫科塔《穆纳与马丹》、帕里贾特《合欢花》（1965 马丹奖）。克拉考尔《进入空气稀薄地带》是新闻纪实，不收；麦考密克《被卖掉的女孩》只有一项（Goodreads 7.1 万），故事大半在印度',
rows=[
('The Snow Leopard','Peter Matthiessen',"美国作家（游记）",{'C': 2, 'D': 1, 'E': 1},'够格','国家图书奖；D 1184；Goodreads 21,871；雪寺'),
('Annapurna','Maurice Herzog',"法国作家（登山回忆录）",{'E': 1},EX,'D 7646；Goodreads 10,982；安纳布尔纳峰'),
('Muna Madan','Laxmi Prasad Devkota',"本国（尼泊尔语）",{},EX,'Goodreads 1,977；加德满都'),
('Blue Mimosa','Parijat',"本国（尼泊尔语）",{'C': 2},EX,'1965 马丹奖；Goodreads 1,581；加德满都'),
('Into Thin Air','Jon Krakauer',"美国作家（新闻纪实）",{},'','D 2388；纪实报道，不收'),
('Sold','Patricia McCormick',"美国作家",{'E': 1},'','D 8505；Goodreads 71,431；只有一项，故事大半在印度'),
('Palpasa Café','Narayan Wagle',"本国",{'C': 2},'','2005 马丹奖；Goodreads 3,005；这次没有收，可以以后补'),
('Karnali Blues','Buddhisagar',"本国",{},'','Goodreads 2,565'),
])
