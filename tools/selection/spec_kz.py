EX='破例收（12-02 用户定：没有本国名单的国家统一破例收公认的经典，不再逐国问；12-04 用户补充：剩下的国家都尽量补上，没有合适的书选 2–3 本也可以）'
SPEC=dict(cc="kz",
name="哈萨克斯坦",date="2026-12-04",
sources={
'A':'没有找到哈萨克斯坦本国的评选名单，A 空着',
'B':'哈萨克斯坦课本书目 12-04 没有去读，B 空着',
'C':'列宁奖（按 C 计 2 分）',
'D':'thegreatestbooks.org“以哈萨克斯坦为背景”条目（/the-greatest/kazakhstan/books，12-04 现场读，总排名看各书页面标题）；前 500 → 2，前 2000 → 1',
'E':'Goodreads 评分人数（自动补全接口，作者相符的最大一条，12-04）',
},
size_note='规则 v2：两项证据或进 A 名单前 10 就够格。哈萨克斯坦第一次评（12-04 用户定：剩下的国家都尽量补上，每国 2–3 本也可以）。没有找到本国评选名单，背景在哈萨克斯坦的书也没有一本有两项证据。按 12-02 的规则破例收 3 部：阿乌埃佐夫《阿拜之路》（1959 列宁奖，日代拜）、艾特玛托夫《一日长于百年》（D 3534，托列塔姆是博兰雷—布兰内会让站的原型）、东布罗夫斯基《无用之物系》（D 4670，阿拉木图）。库里已有的两本在这里加地点：索尔仁尼琴《伊万·杰尼索维奇的一天》（埃基巴斯图兹营地是原型）、陀思妥耶夫斯基《死屋手记》（塞米伊纪念馆，朝圣地）',
rows=[
('One Day in the Life of Ivan Denisovich','Aleksandr Solzhenitsyn',"俄国作家（库里已有）",{'E': 2},'不算新书：已在 data/ru，这次加埃基巴斯图兹（原型）','Goodreads 130,215'),
('Notes from the House of the Dead','Fyodor Dostoevsky',"俄国作家（库里已有）",{},'不算新书：已在 data/ru，这次加塞米伊纪念馆（朝圣地）','在塞米巴拉金斯克动笔'),
('The Path of Abai','Mukhtar Auezov',"本国（哈萨克语）",{'C': 2},EX,'1959 列宁奖（1948 斯大林奖，第一、二卷）；Goodreads 没有找到；日代拜'),
('The Day Lasts More Than a Hundred Years','Chingiz Aitmatov',"吉尔吉斯作家（俄语）",{},EX,'D 3534；Goodreads 9,159；托列塔姆'),
('The Faculty of Useless Knowledge','Yury Dombrovsky',"俄国作家（流放阿拉木图）",{},EX,'D 4670；Goodreads 439；阿拉木图'),
("Uncle's Dream",'Fyodor Dostoevsky',"俄国作家",{},'','Goodreads 5,520；故事在俄国外省，不放这里'),
('The Keeper of Antiquities','Yury Dombrovsky',"俄国作家",{},'','Goodreads 251；同一作者已收《无用之物系》'),
('The Silent Steppe','Mukhamet Shayakhmetov',"本国（回忆录）",{},'','D 榜上第 4（总排名没读）；Goodreads 223；只有一项都没有'),
])
