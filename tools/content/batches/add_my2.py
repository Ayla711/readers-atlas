"""12-04: Malaysia, second pack. The reader pointed out Li Zishu's 流俗地 (Liu Su Di, 2020), a Malaysian Chinese novel
widely read in the Chinese-speaking world in recent years. Malaysia has no national list, so like the first pack it
is taken as a recognised classic (the 12-02 rule): Yazhou Zhoukan's ten best books of 2020, the Shanhua biennial
fiction prize (2023), 9.2 on Douban. Its city of 锡都 (the Tin City) is fictional and modelled on Ipoh, the author's
home town, so the place is a real-life model.
Usage: python3 -I tools/content/batches/add_my2.py <app_dir> tools/content/batches/coords/add_my2.json"""
import glob, json, os, re, sys
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import batchlib as b

APP, CO = sys.argv[1], json.load(open(sys.argv[2], encoding="utf-8"))
DATE = "2026-12-04"
EXT = set()
def C(pid):
    c = CO[pid]; return c["lat"], c["lon"], c["st"], c["su"]
def ids_in(path): return set(re.findall(r'\{ id: "([^"]+)"', open(path, encoding="utf-8").read()))
b.init(APP, "", "my", DATE)
W = "https://en.wikipedia.org/wiki/"

books = [
    dict(id="liu-su-di", title="Liu Su Di", title_zh="流俗地", title_orig="流俗地", author="Li Zishu", author_zh="黎紫书",
         year="2020", orig_lang="zh", public_domain=False, source_url=None,
         aliases=["流俗地", "Liusudi", "Li Zi Shu", "Gu Yinxia", "古银霞", "锡都", "楼上楼"]),
]

places = [
    b.PROTO("my-ipoh", "Ipoh", "怡保", *C("my-ipoh"),
        "Capital of Perak in the Kinta Valley, which grew rich from the 19th century on tin mining and drew tens of thousands of Chinese immigrants; it is still a centre of Malaysian Chinese life, alongside Malay and Indian communities. It is the home town of Li Zishu and the model for 锡都, the Tin City, of her novel 流俗地 (Liu Su Di, 2020), first published in the Chinese literary journal Shanhua and widely read across the Chinese-speaking world: it was among Yazhou Zhoukan's ten best books of 2020 and won the Shanhua biennial fiction prize in 2023. Malaysia has no national list, so it is taken as a recognised classic. The photo shows a bridge in Ipoh's old town. The pin is the city",
        "霹雳州首府，位于近打河谷；19 世纪以来靠锡矿致富，吸引了成千上万的华人移民，至今仍是马来西亚华人的重镇，也有马来人和印度人社区。这里是黎紫书的家乡，也是她的长篇小说《流俗地》（2020）里“锡都”的原型。这部小说先在中国文学期刊《山花》刊出，在整个华文世界广受欢迎：它入选《亚洲周刊》2020 年十大好书，2023 年获山花文学双年奖小说奖。马来西亚没有本国名单，所以作为公认的经典破例收入。照片是怡保老城的一座桥。图钉标在城里"),
]

lines = [
    b.S("my-liusudi-1", "liu-su-di", "my-ipoh", "The novel as a whole", "全书",
        "In the Tin City, an old mining town of the Malaysian north, the tenants of a tall block of flats nicknamed the Building on Building live their small lives. At the centre is Gu Yinxia, born blind, a clever, sensitive girl who weaves baskets at home but longs to be part of the world outside, and who grows up in the block with her two childhood friends. Her father drives a taxi, and through him she becomes a dispatcher at a radio-taxi company, famous for her sweet voice and her memory: she knows every street and address in the city by heart. Moving back and forth over some fifty years, the novel follows the families around her, mostly working people of the Chinese community among their Malay and Indian neighbours, through their struggles, partings and losses. Late in the story Yinxia meets her old teacher Gu Youguang again, and his care brings her a warmth she has never known.",
        "在马来西亚北部的老矿城“锡都”，一栋被叫作“楼上楼”的高层组屋里，住户们过着各自的小日子。故事的中心是天生失明的古银霞：她聪慧、敏感，在家编织箩筐，却渴望走进外面的世界；她和两个从小一起长大的伙伴在这栋楼里长大。父亲开出租车，她因此进了一家电召德士公司当接线员，以甜美的声音和惊人的记忆出名——城里每一条街、每一个地址她都记得。小说在大约五十年的时光里来回穿梭，写她身边那些家庭，大多是华人社区里的劳动者，与马来人、印度人邻里相处，挣扎求生，悲欢离合。故事后段，银霞重逢当年的老师顾有光，他的关爱让她得到前所未有的温暖。",
        ["Tin City"], ["锡都"], "https://www.chinawriter.com.cn/n1/2023/0829/c403994-40065960.html ; https://www.chinawriter.com.cn/n1/2023/1122/c429168-40123202.html ; https://ejournal.upsi.edu.my/index.php/ERUDITE/article/download/3503/2334 ; https://www.thenewslens.com/article/134359 ; https://paper.people.com.cn/hwbwap/html/2023-09/07/content_26015612.htm"),
]

allb = set()
for f in glob.glob(os.path.join(APP, "data", "*", "books.js")): allb |= ids_in(f)
assert EXT <= allb, EXT - allb
assert not {x["id"] for x in books} & allb
assert not {p["id"] for p in places} & ids_in(b.data("places.js")) and {p["id"] for p in places} == set(CO)
assert not {l["id"] for l in lines} & ids_in(b.data("lines.js"))
for l in lines: assert l["book_id"] in {x["id"] for x in books} | EXT and l["place_ids"][0] in set(CO), l["id"]
assert {l["book_id"] for l in lines} == {x["id"] for x in books} | EXT

if __name__ == "__main__":
    M = "12-04: second pack, Li Zishu's Liu Su Di at Ipoh, added at the reader's suggestion (tools/content/batches/add_my2.py)"
    b.append(b.data("books.js"), books, M); b.append(b.data("places.js"), places, M); b.append(b.data("lines.js"), lines, M)
    print(len(books), "books,", len(places), "places,", len(lines), "lines")
