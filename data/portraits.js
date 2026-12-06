// A literary portrait for each country, shown at the top of the country's page (js/app.js introPortrait), under the
// line that counts its books. A country without an entry simply has no portrait yet.
//   emblem   a landmark of the country, painted for this atlas in sepia wash: SVG shapes in a 200 x 230 box, kept in
//            data/emblems/<code>.js and fetched when the country's page opens (here only its version, for the cache;
//            tools/split_emblems.py moves a newly written drawing out of this file), shown
//            pale behind the text and running off the sheet. No outlines: the building is modelled as blocks seen
//            in gentle perspective from low down, each face one patch whose strength says whether the light
//            reaches it (lit faces are bare paper), with windows and openings as darker patches; nearer patches
//            hide farther ones, and every patch is laid a little off true, as by hand. The light comes from the
//            right. Three groups, each with its own filter (index.html): what is in the light, flat and crisp
//            (#ink-lit); what is in shade, painted wet, its windows and accents melting into the wash
//            (#ink-shade); and what is far off or let go (#ink-wash). Optional: uk, us, fr (2026-11-30), ru, jp, cn (2026-12-01: St Basil's, a
//            five-storey pagoda with Fuji, the Hall of Prayer at the Temple of Heaven); batch 1 (2026-12-01 night):
//            de the Brandenburg Gate, it the Colosseum, es the Giralda, ca the Château Frontenac, pl St Mary's in Kraków,
//            ie the round tower at Glendalough, gr the Parthenon, at St Stephen's, cz the Old Town Bridge Tower,
//            pt the Tower of Belém; batch 2 (2026-12-01): ch the Matterhorn, au the Sydney Opera House, br Christ the
//            Redeemer on Corcovado, eg the Sphinx before Khafre's pyramid, dk Kronborg, ar the Obelisco, no Borgund stave church,
//            se Stockholm City Hall, tr Hagia Sophia, nz the lighthouse at Cape Reinga
//            batch 3 (2026-12-01 evening): ua St Sophia's Cathedral and its bell tower in Kyiv, nl canal houses in
//            Amsterdam, be the Belfry of Bruges, pe Machu Picchu and Huayna Picchu, cl the Torres del Paine, za Table
//            Mountain, hu the Parliament in Budapest, fi Helsinki Cathedral, co the Torre del Reloj in Cartagena, ng Zuma
//            Rock; batch 4 (2026-12-01 night): ee Tallinn Town Hall, ro the Romanian Athenaeum, uy the Palacio Salvo,
//            lt Gediminas Tower, is Hallgrímskirkja, hr Minčeta Tower on the walls of Dubrovnik, dz the Casbah of
//            Algiers, by Mir Castle, ma the Koutoubia, lv St Peter's in Riga; batch 5 (2026-12-01 night): ke Mount Kenya
//            with an acacia, bg Rila Monastery, ba the Mehmed Paša Sokolović Bridge at Višegrad, md Soroca Fortress,
//            si Lake Bled, rs the clock tower of Petrovaradin, bo a reed boat on Lake Titicaca, sk Spiš Castle,
//            cy St Nicholas in Famagusta, lu the cliffs of Luxembourg's old town; batch 6 (2026-12-01 night): al Gjirokastër,
//            ve Angel Falls, py the Jesuit ruins of Trinidad, me Njegoš's mausoleum on Lovćen, mk St John at Kaneo,
//            Ohrid, mt Valletta from the Grand Harbour; batch 7 (2026-12-05): il Masada, in the Taj Mahal, jm the Blue
//            Mountains, kr Sungnyemun, mx El Castillo at Chichén Itzá, iq the spiral minaret of Samarra, cu El Morro
//            and its lighthouse, id Borobudur, bd Ahsan Manzil, ir Persepolis, jo the Treasury at Petra, ks the Masmak
//            fortress, pk the Badshahi Mosque, sn the House of Slaves on Gorée, vn Khuê Văn Các at the Temple of
//            Literature, ge Gergeti Trinity Church under Kazbek, mm the Shwedagon, ph Mayon, ps the Church of the
//            Nativity, sy the Citadel of Aleppo; batch 8 (2026-12-05): tt Stollmeyer's Castle, am Khor Virap under Ararat,
//            kz the Mausoleum of Khoja Ahmed Yasawi, th Wat Arun, ws a fale by the lagoon, af the empty niche at Bamiyan,
//            cr Arenal, do the Alcázar de Colón, et Bete Giyorgis at Lalibela, gl an iceberg off Ilulissat, gt the Arch of
//            Santa Catalina in Antigua, lb the six columns at Baalbek, my the Sultan Abdul Samad Building, np Boudhanath,
//            uz the Sher-Dor Madrasa, zw the Conical Tower at Great Zimbabwe, ao the Kalandula Falls, az the Maiden Tower,
//            ci the Basilica of Our Lady of Peace, cm the peaks at Rhumsiki; batch 9 (2026-12-05): gh Cape Coast Castle,
//            tz Kilimanjaro, ni the Cathedral of León, lk Sigiriya, sd the pyramids of Meroë, tn the amphitheatre of El Jem,
//            ly the Arch of Septimius Severus at Leptis Magna, kg the Burana Tower, ye Dar al-Hajar, sg shophouses on the
//            Singapore River, ug the Kasubi Tombs, mz Maputo railway station, mw Mount Mulanje, sv the Cathedral of Santa
//            Ana, so the old lighthouse of Mogadishu, mg the Avenue of the Baobabs, zm the Victoria Falls Bridge, gn the
//            Fouta Djallon, cv the fort over Cidade Velha, tm the Mausoleum of Sultan Sanjar at Merv; batch 10 (2026-12-05):
//            lc the Pitons, bb the Morgan Lewis windmill, ag the boat-house pillars at English Harbour, ht the Citadelle
//            Laferrière, sl the Cotton Tree in Freetown (as it stood until 2023), om Nizwa Fort, kw the Kuwait Towers, cg the
//            Basilica of Sainte-Anne in Brazzaville, ml the Great Mosque of Djenné, rw the King's Palace at Nyanza, ls Qiloane
//            and rondavels, bw a baobab on the Makgadikgadi, mu Le Morne Brabant, dm Scotts Head, kn Brimstone Hill, bz El
//            Castillo at Xunantunich, kh Angkor Wat, tl a Fataluku sacred house, gq Annobón from the sea, bj the Royal Palaces
//            of Abomey; batch 11 (2026-12-05): la Pha That Luang, tj the Hisor gate, hn the fort at Omoa, na Deadvlei,
//            ae wind towers on Dubai Creek, bt Taktsang, kp the crater lake of Paektu, pg a haus tambaran on the Sepik, fj a
//            bure, sb an artificial island in Lau Lagoon, lr the Ducor Hotel, to the Haʻamonga ʻa Maui, bi Lake Tanganyika at
//            Bujumbura, ne the Agadez minaret, bf the Sindou Peaks, cf Dzanga Bai, mr the Chinguetti minaret, gw the Governor's
//            Palace at Bolama, km the Old Friday Mosque at Moroni, li Vaduz Castle, ad Sant Joan de Caselles, sz beehive huts
//            under Sibebe, vc Fort Charlotte
//            (batches 1 and 2 redrawn 2026-12-01 late, larger and in fuller detail, to the standard of uk; the
//            Matterhorn, the Opera House, Christ the Redeemer and all of batch 3 redrawn again that evening, the reader having
//            found them flat: buildings modelled as blocks in perspective again, shaded sides and far things back on the
//            wet and wash layers; some take their light from the left)
//   writers  four writers, by the name their books carry in data/<code>/books.js: each becomes a link to the writer's
//            page
//   book     the signature book: the id of a book on the map of this country
//   title    optional (en, zh): the name shown when the signature book is a whole work kept on the map volume by
//            volume; the link still opens the book above (France: In Search of Lost Time, opening Swann's Way)
//   style    what its literature is known for, in a few words (en, zh); written by hand, draft wording
// Batch 1 (2026-12-01): de it es ca pl ie gr at cz pt, by the same rule (tools/selection/verify/src_1201/portraits_batch1_1201.txt).
// Batch 2 (2026-12-01): ch au br eg dk ar no se tr nz (src_1201/portraits_batch2_1201.txt).
// Batch 3 (2026-12-01): ua nl be pe cl za hu fi co ng (src_1201/portraits_batch3_1201.txt).
// Batch 4 (2026-12-01): ee ro uy lt is hr dz by ma lv (src_1201/portraits_batch4_1201.txt).
// Batch 5 (2026-12-01): ke bg ba md si rs bo sk cy lu, on the maps as they are (src_1201/portraits_batch5_1201.txt).
// Batch 6 (2026-12-01): al ve py me mk mt, one writer each (src_1201/portraits_batch6_1201.txt).
// Batch 7 (2026-12-05): il in jm kr mx iq cu id bd ir jo ks pk sn vn ge mm ph ps sy, by the same rule (src_1205/portraits_batch7_1205.txt).
// Batch 8 (2026-12-05): tt am kz th ws af cr do et gl gt lb my np uz zw ao az ci cm, by the same rule (src_1205/portraits_batch8_1205.txt).
// Batch 9 (2026-12-05): gh tz ni lk sd tn ly kg ye sg ug mz mw sv so mg zm gn cv tm, by the same rule (src_1205/portraits_batch9_1205.txt).
// Batch 10 (2026-12-05): lc bb ag ht sl om kw cg ml rw ls bw mu dm kn bz kh tl gq bj, by the same rule (src_1205/portraits_batch10_1205.txt).
// Batch 11 (2026-12-05): la tj hn na ae bt kp pg fj sb lr to bi ne bf cf mr gw km li ad sz vc, one writer each but ae (src_1205/portraits_batch11_1205.txt).
// THIRD VERSION, 2026-11-30 night (docs/selection-rubric.md section 13 has the rule in full): the writers are one
// to an era over four eras, by the site's author list, with the reader's decisions where she made one; the book is
// chosen apart from the writers, by comparing five lists (tools/selection/verify/src_1130/signature_books_1130.txt).
// The notes below describe the second version and are kept for the record.
// The book and the writers are not picked by taste (docs/selection-rubric.md section 13; the reader's decisions of
// 2026-11-30). The four writers are the country's most representative, spread over its history:
//   eras     each country's history in three eras, at its own breaks (uk, fr: 1800, 1914; us: 1865, 1914; ru: 1840,
//            1917; jp: 1868, 1945; cn: 1912, 1949). A writer's era is the year of their best-ranked book on the
//            site's list for the country.
//   writers  in each era, the writer ranked highest on thegreatestbooks.org's list of the greatest authors (a writer's
//            whole body of work, from the same several hundred lists); then the fourth place goes to the highest-
//            ranked writer left, from any era. The site's author list leaves out some old masters (Murasaki
//            Shikibu, Wu Cheng'en, Cao Xueqin...): such a writer counts by their best book on the country's list,
//            ahead of every ranked writer whose best book is lower there. Only writers with a book on the country's
//            map, and only the country's own (Nabokov counts as American).
//            Shown in the order of their eras.
//   book     the best-ranked book, on the all-time list, of those four writers. A volume stands for the whole work it
//            belongs to.
// A book counts as on the country's map when a place or a line of that country points at it, even if its record is
// kept with another country (The Stranger, in data/dz, is on France's map through Camus's grave). A book of the
// lists found missing from the map is added to the map, not skipped.
// Each entry's "ranks" comment gives what was read on 2026-11-30 (tools/selection/verify/src_1130/: tgb_authors_1130.txt
// for the writers, tgb_portraits_1130.txt for the books). The site moves a little over time: re-read it, in a real
// browser (a plain fetch returned an old copy built from 282 lists), before changing an entry.
// tools/build_index.js checks that the writers and the book are on the country's map (build_countries.py, --check).
window.RA_PORTRAITS = {
  uk: {
    emblem: "127b531d0a",
    // ranks: third version (11-30 night, agreed by the reader): one writer an era, four eras (before 1800, 1800-1900, 1900-1945, since 1945), by the author list: Shakespeare 4, Dickens 2, Woolf 5, Orwell 13 (Nineteen Eighty-Four, 1949). Book: Nineteen Eighty-Four, the reader's choice among the three the five lists leave close (with Hamlet and Pride and Prejudice)
    writers: ["William Shakespeare", "Charles Dickens", "Virginia Woolf", "George Orwell"],
    book: "nineteen-eighty-four",
    style: { en: "Elizabethan drama · Romantic poetry · the Victorian novel", zh: "伊丽莎白时代戏剧 · 浪漫主义诗歌 · 维多利亚小说" },
  },
  us: {
    emblem: "a9fa987367",
    // ranks: third version (proposal): Melville 21, Henry James 17, Faulkner 3, Hemingway 8 (unchanged). Book: The Great Gatsby over Moby-Dick. The two world panels (Bokklubben, BBC) have only Moby-Dick; the aggregate (3 against 6), the writers' poll (7 against 12), American readers (PBS 2018: 15 against 46) and college English syllabuses favour Gatsby (signature_books_1130.txt)
    writers: ["Herman Melville", "Henry James", "William Faulkner", "Ernest Hemingway"],
    book: "great-gatsby",
    style: { en: "Transcendentalism · the Great American Novel · Southern Gothic", zh: "超验主义 · “伟大的美国小说” · 南方哥特" },
  },
  fr: {
    emblem: "89e48ea749",
    // ranks: third version (proposal): Voltaire 78, Hugo 37 (the reader's choice for the 19th century, over Flaubert 18), Proust 23, Camus 15. Book: In Search of Lost Time 2 all-time, on the map volume by volume (Swann's Way is its first)
    writers: ["Voltaire", "Victor Hugo", "Marcel Proust", "Albert Camus"],
    book: "fr-swanns-way",
    title: { en: "In Search of Lost Time", zh: "追忆似水年华" },
    style: { en: "Classical theatre · the realist novel · Symbolist poetry", zh: "古典主义戏剧 · 现实主义小说 · 象征主义诗歌" },
  },
  ru: {
    emblem: "9edecda744",
    // ranks: authors: Pushkin 125 (before 1840), Dostoevsky 1 (1840-1917), Bulgakov 66 (since 1917, ahead of Solzhenitsyn 100); fourth Tolstoy 6. Book: Crime and Punishment, the reader's choice among the three Russian books the five lists leave close (War and Peace 13.7, Crime and Punishment 17.7, Anna Karenina 18.7 average rank; signature_books_1130.txt)
    writers: ["Alexander Pushkin", "Fyodor Dostoevsky", "Leo Tolstoy", "Mikhail Bulgakov"],
    book: "crime-and-punishment",
    style: { en: "Golden Age poetry · the great realist novel · the Silver Age", zh: "黄金时代诗歌 · 现实主义长篇小说 · 白银时代" },
  },
  jp: {
    emblem: "c0e3d65415",
    // ranks: third version (proposal): Murasaki (classical), Soseki 846 (editorial choice for 1868-1945, over Tanizaki 511), Kawabata 163, Murakami 237 (the reader's choice for the present day, over Mishima 213). Book: The Tale of Genji
    writers: ["Murasaki Shikibu", "Natsume Soseki", "Yasunari Kawabata", "Haruki Murakami"],
    book: "tale-of-genji",
    style: { en: "Court tales (monogatari) · haiku · the I-novel", zh: "物语文学 · 俳句 · 私小说" },
  },
  cn: {
    emblem: "ca9170b8f8",
    // ranks: third version (proposal): the four highest on the author list, Lu Xun 278, Lao She 360, Mo Yan 931, Eileen Chang 1249, in order of time (the reader: the classical novelists read oddly as 'writers'). Book: Dream of the Red Chamber, the reader's choice over Journey to the West
    writers: ["Lu Xun", "Lao She", "Eileen Chang", "Mo Yan"],
    book: "dream-of-the-red-chamber",
    style: { en: "Tang poetry · the classic novels · the New Literature of May Fourth", zh: "唐诗 · 明清小说 · 五四新文学" },
  },
  de: {
    emblem: "e022f76a0b",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Goethe 33, Fontane 204, Thomas Mann 11, Grass 109. Book: Faust (5 on the German list, after The Magic Mountain, The Tin Drum, All Quiet on the Western Front and Buddenbrooks; Bokklubben has it), the reader's choice 12-01
    writers: ["Johann Wolfgang von Goethe", "Theodor Fontane", "Thomas Mann", "Günter Grass"],
    book: "faust",
    style: { en: "Weimar Classicism · Romanticism · the novel of ideas", zh: "魏玛古典主义 · 浪漫主义 · 思想小说" },
  },
  it: {
    emblem: "dc70c136c4",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Dante 59, Manzoni 572, Pirandello 241, Calvino 63. Book: The Divine Comedy, 1 on the Italian list
    writers: ["Dante Alighieri", "Alessandro Manzoni", "Luigi Pirandello", "Italo Calvino"],
    book: "divine-comedy",
    style: { en: "the Florentine Trecento · the Renaissance epic · the postwar novel", zh: "佛罗伦萨十四世纪文学 · 文艺复兴史诗 · 战后小说" },
  },
  es: {
    emblem: "c1c40c0932",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Cervantes 67, Pérez Galdós 318, García Lorca 141, Marías 367. Book: Don Quixote, 1 on the Spanish list
    writers: ["Miguel de Cervantes", "Benito Pérez Galdós", "Federico García Lorca", "Javier Marías"],
    book: "don-quixote",
    style: { en: "the Golden Age · the realist novel · the Generation of '27", zh: "黄金世纪 · 现实主义小说 · 二七年一代" },
  },
  ca: {
    emblem: "de10ec9520",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Montgomery 177, Munro 243, Atwood 137, Ondaatje 516. Book: Anne of Green Gables (2 on the Canadian list, after The Handmaid's Tale), as proposed and approved 12-01
    writers: ["L. M. Montgomery", "Alice Munro", "Margaret Atwood", "Michael Ondaatje"],
    book: "anne-of-green-gables",
    style: { en: "small-town fiction · the short story · Southern Ontario Gothic", zh: "小镇小说 · 短篇小说 · 南安大略哥特" },
  },
  pl: {
    emblem: "093209ce5f",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Kochanowski and Mickiewicz are not on the author list (top 2000), the old masters by their place in the canon; Gombrowicz 223, Lem 325 (ahead of Miłosz 407; Solaris is 1 on the Polish list). Book: Pan Tadeusz, the national epic (19 on the Polish list), as proposed and approved 12-01
    writers: ["Jan Kochanowski", "Adam Mickiewicz", "Witold Gombrowicz", "Stanisław Lem"],
    book: "pl-pan-tadeusz",
    style: { en: "Renaissance verse · Romantic poetry · the grotesque and science fiction", zh: "文艺复兴诗歌 · 浪漫主义诗歌 · 荒诞与科幻" },
  },
  ie: {
    emblem: "80f5c4f805",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Swift 74, Wilde 71, Joyce 9, Beckett 28. Book: Ulysses, 1 on the Irish list
    writers: ["Jonathan Swift", "Oscar Wilde", "James Joyce", "Samuel Beckett"],
    book: "ulysses",
    style: { en: "satire · the Irish Revival · modernism and the absurd", zh: "讽刺文学 · 爱尔兰文艺复兴 · 现代主义与荒诞派" },
  },
  gr: {
    emblem: "836e4da7d8",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Homer 25, Sophocles 26, Cavafy not on the author list (his Poems are 22 on the Greek list), Kazantzakis 124. Book: The Odyssey, 1 on the Greek list
    writers: ["Homer", "Sophocles", "C. P. Cavafy", "Nikos Kazantzakis"],
    book: "odyssey",
    style: { en: "epic · tragedy · modern poetry", zh: "史诗 · 悲剧 · 现代诗" },
  },
  at: {
    emblem: "2833e2aba1",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Stifter 635, Zweig 140, Musil 142, Bernhard 231. Book: The Man Without Qualities, 1 on the Austrian list
    writers: ["Adalbert Stifter", "Stefan Zweig", "Robert Musil", "Thomas Bernhard"],
    book: "at-mann-ohne-eigenschaften",
    style: { en: "Biedermeier prose · Viennese modernism · the postwar anti-Heimat novel", zh: "毕德麦雅散文 · 维也纳现代派 · 战后“反乡土”小说" },
  },
  cz: {
    emblem: "71450acae5",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Comenius and Němcová are not on the author list (top 2000), the old masters by their place in the canon; Kafka 7, Kundera 127. Book: The Trial, 1 on the Czech list
    writers: ["John Amos Comenius", "Božena Němcová", "Franz Kafka", "Milan Kundera"],
    book: "cz-prozess",
    style: { en: "the National Revival · Prague modernism · the novel of ideas", zh: "民族复兴 · 布拉格现代派 · 思想小说" },
  },
  pt: {
    emblem: "16aae785ab",
    // ranks: batch 1 (12-01, approved by the reader): author list read 12-01 in a browser (759 lists): Camões not on the author list (The Lusiads are 2 on the Portuguese list), Eça de Queirós 316, Pessoa 171, Saramago 314. Book: The Book of Disquiet, 1 on the Portuguese list
    writers: ["Luís de Camões", "Eça de Queirós", "Fernando Pessoa", "José Saramago"],
    book: "pt-disquiet",
    style: { en: "the epic of the Discoveries · the realist novel · Pessoa's heteronyms", zh: "大航海史诗 · 现实主义小说 · 佩索阿的“异名”" },
  },
  ch: {
    emblem: "ae619bf624",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Rousseau 85, Keller 509, Walser 343, Frisch 228 (Dürrenmatt 301 the alternative). Book: Heidi, 7 on the Swiss list, the reader's choice on 12-01 over I'm Not Stiller (1)
    writers: ["Jean-Jacques Rousseau", "Gottfried Keller", "Robert Walser", "Max Frisch"],
    book: "heidi",
    style: { en: "Enlightenment Geneva · the Swiss realist novella · the postwar novel of identity", zh: "启蒙时代的日内瓦 · 瑞士现实主义中篇 · 战后身份小说" },
  },
  au: {
    emblem: "a01a1e3d79",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Marcus Clarke not on the author list (19th-century colonial classic), Henry Handel Richardson 514, Patrick White 219, Peter Carey 542. Book: The Tree of Man, 2 on the Australian list and the highest on the map (1 is Stead's The Man Who Loved Children)
    writers: ["Marcus Clarke", "Henry Handel Richardson", "Patrick White", "Peter Carey"],
    book: "tree-of-man",
    style: { en: "the convict novel · bush writing · the modernist epic of the land", zh: "流放犯小说 · 丛林文学 · 土地的现代主义史诗" },
  },
  br: {
    emblem: "e3024faae4",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Machado de Assis 285, Mário de Andrade 632, Jorge Amado 425, Clarice Lispector 215 (Guimarães Rosa 621 stands through the book). Book: The Devil to Pay in the Backlands, 1 on the Brazilian list, in the Bokklubben library
    writers: ["Machado de Assis", "Mário de Andrade", "Jorge Amado", "Clarice Lispector"],
    book: "the-devil-to-pay-in-the-backlands",
    style: { en: "Machado's ironic realism · Modernismo · the novel of the sertão", zh: "马沙多的反讽现实主义 · 现代主义运动 · 腹地小说" },
  },
  eg: {
    emblem: "714d589915",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Taha Hussein and Tawfiq al-Hakim not on the author list (the founders of modern Arabic prose and drama), Naguib Mahfouz 200, Nawal El Saadawi 709. Book: Midaq Alley, 1 on the Egyptian list (The Cairo Trilogy 2, Children of Gebelawi 3 and in Bokklubben)
    writers: ["Taha Hussein", "Tawfiq al-Hakim", "Naguib Mahfouz", "Nawal El Saadawi"],
    book: "midaq-alley",
    style: { en: "the Arab literary renaissance (Nahda) · modern Arabic drama · the Cairo novel", zh: "阿拉伯文学复兴 · 现代阿拉伯戏剧 · 开罗小说" },
  },
  dk: {
    emblem: "811b116b27",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Holberg not on the author list (the founder of Danish comedy), Andersen 167, Karen Blixen 297 (as Isak Dinesen), Tove Ditlevsen 531; Kierkegaard left out as a philosopher. Book: Andersen's Fairy Tales, 1 on the Danish list and in Bokklubben, on the map tale by tale (The Little Mermaid opens it)
    writers: ["Ludvig Holberg", "Hans Christian Andersen", "Karen Blixen", "Tove Ditlevsen"],
    book: "little-mermaid",
    title: { en: "Fairy Tales", zh: "安徒生童话" },
    style: { en: "the fairy tale · the Modern Breakthrough · the Copenhagen memoir", zh: "童话 · “现代突破”文学 · 哥本哈根回忆录" },
  },
  ar: {
    emblem: "b1c765d41f",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Sarmiento not on the author list (Facundo 5 on the Argentine list, ahead of Martín Fierro 15), Borges 30, Cortázar 256, Puig 628. Book: Ficciones, 1 on the Argentine list, in Bokklubben
    writers: ["Domingo Faustino Sarmiento", "Jorge Luis Borges", "Julio Cortázar", "Manuel Puig"],
    book: "ficciones",
    style: { en: "gaucho literature · the fantastic short story · the Boom", zh: "高乔文学 · 幻想短篇 · 拉美“文学爆炸”" },
  },
  no: {
    emblem: "b02a2a0797",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Ibsen 176, Hamsun 94, Undset 594, Knausgård 957 (Fosse 1174). Book: Hunger, 1 on the Norwegian list, in Bokklubben (A Doll's House 3, also there)
    writers: ["Henrik Ibsen", "Knut Hamsun", "Sigrid Undset", "Karl Ove Knausgård"],
    book: "hunger",
    style: { en: "the modern drama · the psychological novel · autofiction", zh: "现代戏剧 · 心理小说 · 自我虚构" },
  },
  se: {
    emblem: "6434648268",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Strindberg 172, Lagerlöf 187, Martinson 590, Lindgren 129 (Lagerkvist 406 is not yet on the map). Book: Pippi Longstocking, 1 on the Swedish list, in Bokklubben
    writers: ["August Strindberg", "Selma Lagerlöf", "Harry Martinson", "Astrid Lindgren"],
    book: "pippi-longstocking",
    style: { en: "naturalist drama · the saga of Värmland · children's books", zh: "自然主义戏剧 · 韦姆兰传奇 · 童书" },
  },
  tr: {
    emblem: "933a8663ed",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): only Pamuk 460 is on the author list; the others by the Turkish list: Sabahattin Ali (Madonna in a Fur Coat 21), Tanpınar (A Mind at Peace 12), Yaşar Kemal (Memed, My Hawk 1). Book: Memed, My Hawk, 1 on the Turkish list (My Name Is Red 2)
    writers: ["Sabahattin Ali", "Ahmet Hamdi Tanpınar", "Yaşar Kemal", "Orhan Pamuk"],
    book: "memed-my-hawk",
    style: { en: "the village novel · Istanbul modernism · the Ottoman past retold", zh: "乡村小说 · 伊斯坦布尔现代主义 · 重述奥斯曼往昔" },
  },
  nz: {
    emblem: "2437676abb",
    // ranks: batch 2 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Mansfield 539, Frame 588, Keri Hulme not on the author list (The Bone People 1 on the list), Ihimaera 1372 (Catton 1584). Book: The Bone People, 1 on the New Zealand list
    writers: ["Katherine Mansfield", "Janet Frame", "Keri Hulme", "Witi Ihimaera"],
    book: "the-bone-people",
    style: { en: "the modern short story · Māori writing · the South Island novel", zh: "现代短篇小说 · 毛利文学 · 南岛小说" },
  },
  ua: {
    emblem: "5f30a4379b",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Kotliarevsky, Shevchenko, Pidmohylny, Kurkov are not on the author list; the Ukrainian list is thin (its first, Babel's Odessa Stories, is 1251 overall) and counts Gogol (57) and Babel (348) by birthplace, but they wrote in Russian and count as Russian (tools/selection/ua.md; rule of 12-01). Chosen by standing: Kotliarevsky's Eneida (1798) opens modern Ukrainian literature, Shevchenko is the national poet, Pidmohylny the novelist of the 1920s, Kurkov (3 on the list). Book: Shevchenko's Kobzar, the reader's choice (the map holds its Testament)
    writers: ["Ivan Kotliarevsky", "Taras Shevchenko", "Valerian Pidmohylny", "Andrey Kurkov"],
    book: "zapovit",
    title: { en: "Kobzar", zh: "科布扎歌手" },
    style: { en: "the burlesque epic · Romantic national poetry · the Executed Renaissance · the post-Soviet novel", zh: "滑稽史诗 · 浪漫主义民族诗歌 · “被处决的文艺复兴” · 后苏联小说" },
  },
  nl: {
    emblem: "d88321542a",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Vondel 361 (before 1800), Couperus 263 and Multatuli 479 (1800-1945; the fourth place goes to Multatuli, the highest left), W.F. Hermans 455 (after 1945; Reve 663, Mulisch 722). Anne Frank is not on the author list. Book: The Diary of a Young Girl, 1 on the Dutch list (117 overall), ahead of Max Havelaar (4)
    writers: ["Joost van den Vondel", "Multatuli", "Louis Couperus", "Willem Frederik Hermans"],
    book: "diary-of-anne-frank",
    style: { en: "Golden Age drama · the realist novel · the postwar Big Three", zh: "黄金时代戏剧 · 写实小说 · 战后“三巨头”" },
  },
  be: {
    emblem: "e966838ac3",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Of Reynaert the Fox (c. 1250, Willem) and Conscience (The Lion of Flanders, 5 on the Belgian list) are not on the author list; Elsschot 220, Claus 532 (Boon 1299). Simenon 303, Yourcenar 144, Hergé 464 and Maeterlinck 1454 have no book on Belgium's map. Book: Cheese, 1 on the Belgian list
    writers: ["Willem die Madocke maecte", "Hendrik Conscience", "Willem Elsschot", "Hugo Claus"],
    book: "kaas",
    style: { en: "the medieval beast epic · Flemish Romanticism · the modern Flemish novel", zh: "中世纪动物史诗 · 弗拉芒浪漫主义 · 现代弗拉芒小说" },
  },
  pe: {
    emblem: "1d414475a3",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Palma (Tradiciones peruanas) not on the author list; César Vallejo 400 (his poems added 12-01, add_gaps_1201g.py); Arguedas not on the author list (Deep Rivers 5 on the Peruvian list), chosen over Bryce Echenique 1285 by standing; Vargas Llosa 164. Book: The Time of the Hero, 2 on the Peruvian list (the first, The Feast of the Goat, is set in the Dominican Republic)
    writers: ["Ricardo Palma", "César Vallejo", "José María Arguedas", "Mario Vargas Llosa"],
    book: "the-time-of-the-hero",
    style: { en: "the tradición · the avant-garde poem · indigenismo · the Boom", zh: "“传说”体 · 先锋诗歌 · 土著主义 · 拉美文学爆炸" },
  },
  cl: {
    emblem: "ea31dd9f33",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Mistral not on the author list (Desolation, 1922; Nobel 1945); Neruda 190, Allende 326, Bolaño 295 (Donoso 1473). Book: The House of the Spirits, 2 on the Chilean list (the first, 2666, is set in Mexico)
    writers: ["Gabriela Mistral", "Pablo Neruda", "Isabel Allende", "Roberto Bolaño"],
    book: "the-house-of-the-spirits",
    style: { en: "Nobel poetry · the post-Boom novel · writing after the dictatorship", zh: "诺贝尔奖诗歌 · 后爆炸小说 · 独裁之后的写作" },
  },
  za: {
    emblem: "94d1955b2b",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Schreiner (The Story of an African Farm, 7 on the South African list) and Mofolo (Chaka, 6) are not on the author list; Gordimer 373, Coetzee 155. Paton (Cry, the Beloved Country, 2) is not on the author list and shares Gordimer's era. Book: Disgrace, 1 on the South African list (Bokklubben has Life & Times of Michael K)
    writers: ["Olive Schreiner", "Thomas Mofolo", "Nadine Gordimer", "J. M. Coetzee"],
    book: "disgrace",
    style: { en: "the colonial farm novel · African-language classics · the novel against apartheid", zh: "殖民地农庄小说 · 非洲语言经典 · 反种族隔离小说" },
  },
  hu: {
    emblem: "dce7af8a85",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Petőfi not on the author list; Gárdonyi 757 (Jókai 854), Márai 733 (Embers added 12-01), Krasznahorkai 667 (Kertész 933). Book: Fatelessness, 1 on the Hungarian list
    writers: ["Sándor Petőfi", "Géza Gárdonyi", "Sándor Márai", "László Krasznahorkai"],
    book: "fatelessness",
    style: { en: "Romantic national poetry · the historical novel · the Holocaust novel · the endless sentence", zh: "浪漫主义民族诗歌 · 历史小说 · 大屠杀小说 · 无尽长句" },
  },
  fi: {
    emblem: "49fa6f7880",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Lönnrot (Kalevala, 1 on the Finnish list), Kivi (Seven Brothers, 6) and Sillanpää (Meek Heritage, 16; Nobel 1939) are not on the author list; Tove Jansson 354 (Väinö Linna 1207, same era). Book: Kalevala, 1 on the Finnish list
    writers: ["Elias Lönnrot", "Aleksis Kivi", "F. E. Sillanpää", "Tove Jansson"],
    book: "kalevala",
    style: { en: "the folk epic · the first Finnish novel · the Moomins", zh: "民间史诗 · 第一部芬兰语小说 · 姆明" },
  },
  co: {
    emblem: "ffd148019b",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Isaacs (María) and Rivera (The Vortex, 13 on the Colombian list) are not on the author list; García Márquez 27, Fernando Vallejo 1467 (Mutis 1895 has no book on the map). Book: One Hundred Years of Solitude, 1 on the Colombian list (4 overall)
    writers: ["Jorge Isaacs", "José Eustasio Rivera", "Gabriel García Márquez", "Fernando Vallejo"],
    book: "one-hundred-years-of-solitude",
    style: { en: "the Romantic novel · the novel of the jungle · magical realism · the novel of violence", zh: "浪漫主义小说 · 丛林小说 · 魔幻现实主义 · 暴力小说" },
  },
  ng: {
    emblem: "7bfa6841aa",
    // ranks: batch 3 (12-01, approved by the reader with the proposed choices): author list read 12-01 in a browser (759 lists): Achebe 99, Soyinka 712, Emecheta 1097 (the fourth place, the highest left; Okri 1517; Tutuola not on the author list), Adichie 503. Book: Things Fall Apart, 1 on the Nigerian list (60 overall)
    writers: ["Chinua Achebe", "Wole Soyinka", "Buchi Emecheta", "Chimamanda Ngozi Adichie"],
    book: "things-fall-apart",
    style: { en: "the African novel in English · Yoruba drama · the Biafran war novel", zh: "英语非洲小说 · 约鲁巴戏剧 · 比夫拉战争小说" },
  },
  ee: {
    emblem: "d8cb486ba6",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Kreutzwald (Kalevipoeg), Tammsaare and Kivirähk are not on the author list; Jaan Kross 1651. Book: Truth and Justice, chosen by the reader (12-01) as Estonia's national novel; it is not on the site's Estonian list, where The Czar's Madman is 1
    writers: ["Friedrich Reinhold Kreutzwald", "A. H. Tammsaare", "Jaan Kross", "Andrus Kivirähk"],
    book: "tode-ja-oigus",
    style: { en: "the national epic · the farm novel · the historical novel · the folk-tale satire", zh: "民族史诗 · 农庄小说 · 历史小说 · 民间故事讽刺" },
  },
  ro: {
    emblem: "1474169f31",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Eminescu is not on the author list; Sadoveanu 439 (Rebreanu 697, same era), Preda 755, Cărtărescu 710. Book: Ion, 10 on the Romanian list (Barefoot, 1, is not on the map)
    writers: ["Mihai Eminescu", "Mihail Sadoveanu", "Marin Preda", "Mircea Cărtărescu"],
    book: "rebreanu-ion",
    style: { en: "Romantic poetry · the novel of the village · dreamlike Bucharest", zh: "浪漫主义诗歌 · 乡村小说 · 梦幻的布加勒斯特" },
  },
  uy: {
    emblem: "77a30686af",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Quiroga and Levrero are not on the author list; Onetti 1286, Galeano 1514 (Benedetti, same era, not on it). Book: The Shipyard, 1 on the Uruguayan list
    writers: ["Horacio Quiroga", "Juan Carlos Onetti", "Eduardo Galeano", "Mario Levrero"],
    book: "el-astillero",
    style: { en: "the jungle tale · the novel of Santa María · the memory of a continent", zh: "丛林故事 · 圣玛丽亚小说 · 一个大陆的记忆" },
  },
  lt: {
    emblem: "b1b3bb2f9e",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): no Lithuanian writer is on the author list; by standing: Mykolaitis-Putinas (In the Shadow of the Altars), Sruoga, Gavelis, Sabaliauskaitė. Book: Forest of the Gods, 7 on the Lithuanian list (the higher ones are not on the map)
    writers: ["Vincas Mykolaitis-Putinas", "Balys Sruoga", "Ričardas Gavelis", "Kristina Sabaliauskaitė"],
    book: "dievu-miskas",
    style: { en: "the novel of conscience · the camp memoir as grotesque · Vilnius in the family chronicle", zh: "良心小说 · 怪诞的集中营回忆 · 家族编年史里的维尔纽斯" },
  },
  is: {
    emblem: "4f5e4f06a4",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Snorri, Gunnarsson and Arnaldur Indriðason are not on the author list; Laxness 230. Book: Independent People, 1 on the Icelandic list
    writers: ["Snorri Sturluson", "Gunnar Gunnarsson", "Halldór Laxness", "Arnaldur Indriðason"],
    book: "independent-people",
    style: { en: "the sagas · the novel of the farm · Nordic noir", zh: "萨迦 · 农庄小说 · 北欧黑色小说" },
  },
  hr: {
    emblem: "de34fde3b4",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Ujević and Marinković are not on the author list; Krleža 1266, Ugrešić 1141. Book: On the Edge of Reason, 1 on the Croatian list
    writers: ["Tin Ujević", "Miroslav Krleža", "Ranko Marinković", "Dubravka Ugrešić"],
    book: "na-rubu-pameti",
    style: { en: "modern verse · the Zagreb novel · the literature of exile", zh: "现代诗 · 萨格勒布小说 · 流亡文学" },
  },
  dz: {
    emblem: "e483fc961a",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Augustine 368 (counted here, by the atlas's Algerian list, as a writer of ancient Numidia; Camus counts as French), Dib not on the author list, Kateb Yacine 1710, Djebar 1356. Book: La Grande Maison, 1 on the Algerian list
    writers: ["Augustine of Hippo", "Mohammed Dib", "Kateb Yacine", "Assia Djebar"],
    book: "la-grande-maison",
    style: { en: "the first autobiography · the Algerian novel in French · women's voices", zh: "第一部自传 · 法语阿尔及利亚小说 · 女性的声音" },
  },
  by: {
    emblem: "5506c2aa9f",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): no Belarusian writer of fiction or verse is on the author list (Alexievich, 1 and 2 on the Belarusian list, writes non-fiction, which is not on the map); by standing: Bahuševič, Kolas, Karatkievič, Bykaŭ. Book: The New Land, Kolas's long poem, on the map though not on the site's list
    writers: ["Francišak Bahuševič", "Jakub Kolas", "Uladzimir Karatkievič", "Vasil Bykaŭ"],
    book: "novaja-ziamlia",
    style: { en: "the poet of the village · the historical romance · the war novella", zh: "乡村诗人 · 历史传奇 · 战争中篇" },
  },
  ma: {
    emblem: "d7dd83563d",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): Sefrioui, Chraïbi and Choukri are not on the author list; Ben Jelloun 1761. Book: The Sacred Night, 1 on the Moroccan list (Prix Goncourt 1987)
    writers: ["Ahmed Sefrioui", "Driss Chraïbi", "Mohamed Choukri", "Tahar Ben Jelloun"],
    book: "sacred-night",
    style: { en: "the childhood of Fez · the revolt against the father · Tangier from below", zh: "非斯的童年 · 对父亲的反叛 · 底层的丹吉尔" },
  },
  lv: {
    emblem: "ebfa33e775",
    // ranks: batch 4 (12-01, approved by the reader; Estonia's book her choice): author list read 12-01 in a browser (759 lists): no Latvian writer is on the author list; by standing: Skalbe, Grīns, Ziedonis, Belševica. Book: Epiphanies, by the same writer as Every Day Burns, 1 on the Latvian list (which holds three books, and has that one not on the map)
    writers: ["Kārlis Skalbe", "Aleksandrs Grīns", "Imants Ziedonis", "Vizma Belševica"],
    book: "epifanijas",
    style: { en: "the fairy tale · the historical novel · the prose poem · the childhood in Riga", zh: "童话 · 历史小说 · 散文诗 · 里加的童年" },
  },
  ke: {
    emblem: "6495f7f20a",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Ngũgĩ 414; Macgoye and Ogola are not on the author list (Blixen, Markham and Obama, also on the map, are not Kenyan). Book: A Grain of Wheat, 2 on the Kenyan list (1, Wizard of the Crow, is not on the map)
    writers: ["Ngũgĩ wa Thiong'o", "Marjorie Oludhe Macgoye", "Margaret A. Ogola"],
    book: "grain-of-wheat",
    style: { en: "the novel of the Emergency and independence · women's lives across the century", zh: "紧急状态与独立的小说 · 一个世纪里的女性" },
  },
  bg: {
    emblem: "799f2377f2",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Dimov 1574, Gospodinov 1841; Vazov and Konstantinov are not on the author list (Canetti 205 wrote in German and counts as German). Book: Under the Yoke, 3 on the Bulgarian list (1 and 2 are Canetti's)
    writers: ["Ivan Vazov", "Aleko Konstantinov", "Dimitar Dimov", "Georgi Gospodinov"],
    book: "under-the-yoke",
    style: { en: "the uprising against the Ottomans · the satire of Bay Ganyo · the tobacco novel · the clinic of the past", zh: "反抗奥斯曼的起义 · 巴伊·加尼奥的讽刺 · 烟草小说 · 往昔诊所" },
  },
  ba: {
    emblem: "3d7a276e83",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Andrić 714; Selimović and Jergović are not on the author list (the Bosnian table counts all three as native). Book: The Bridge on the Drina, 1 on the Bosnian list
    writers: ["Ivo Andrić", "Meša Selimović", "Miljenko Jergović"],
    book: "bridge-on-the-drina",
    style: { en: "the chronicle of a bridge · the dervish's confession · the Sarajevo family saga", zh: "一座桥的编年史 · 德尔维什的自白 · 萨拉热窝家族史" },
  },
  md: {
    emblem: "7b01959c75",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): no Moldovan writer is on the author list, and the Moldovan list has no book on the map; by the table (Unimedia poll): Vasilache 1, Beșleagă 2, Druță 3 (Goma 4 left out), Busuioc for the years after 1991. Book: The Burden of Our Kindness, the highest score in the Moldovan table
    writers: ["Vasile Vasilache", "Vladimir Beșleagă", "Ion Druță", "Aureliu Busuioc"],
    book: "povara-bunatatii-noastre",
    style: { en: "the village novel · Bessarabia in the twentieth century", zh: "乡村小说 · 二十世纪的比萨拉比亚" },
  },
  si: {
    emblem: "81836a1699",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): no Slovene writer is on the author list, and the Slovenian list has no book on the map (Alamut 1, A Day in Spring 2). Book: The Tenth Brother, the first novel in Slovene, level in the Slovenian table with I Saw Her That Night
    writers: ["Josip Jurčič", "Ivan Tavčar", "Drago Jančar"],
    book: "deseti-brat",
    style: { en: "the first Slovene novel · the chronicle of the Visoko farm · the war and its silences", zh: "第一部斯洛文尼亚语长篇 · 维索科农庄的编年史 · 战争与沉默" },
  },
  rs: {
    emblem: "6ebcf6b440",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Tišma 1811; Pavić, the two Ćosićes and Petrović are not on the author list (Kiš 728 has no book on the map). Writers: Tišma for 1945–90, Petrović after 1990, Pavić 2 on the Serbian list, Dobrica Ćosić by the table. Book: Dictionary of the Khazars, 2 on the Serbian list (1 is Kiš)
    writers: ["Dobrica Ćosić", "Aleksandar Tišma", "Milorad Pavić", "Goran Petrović"],
    book: "dictionary-of-the-khazars",
    style: { en: "the peasant epic · Novi Sad in the war · the novel as a lexicon", zh: "农民史诗 · 战争中的诺维萨德 · 辞典体小说" },
  },
  bo: {
    emblem: "e1f1e8e811",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): no Bolivian writer is on the author list, and the Bolivian list's one book is not on the map. Book: Juan de la Rosa, first in the Bolivian table (level with Race of Bronze and La Chaskañawi)
    writers: ["Nataniel Aguirre", "Alcides Arguedas", "Carlos Medinaceli"],
    book: "juan-de-la-rosa",
    title: { en: "Juan de la Rosa", zh: "胡安·德拉罗萨" },
    style: { en: "the novel of independence · the indigenista novel of Lake Titicaca · the provincial novel", zh: "独立战争小说 · 的的喀喀湖畔的印第安主义小说 · 外省小说" },
  },
  sk: {
    emblem: "ce15859932",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): no Slovak writer on the map is on the author list, and the Slovak list has no book on the map. Book: Slovak Folk Tales, first in the Slovak table ('my favourite book' poll, 1)
    writers: ["Pavol Dobšinský", "Ľubo Dobrovoda"],
    book: "prostonarodne-slovenske-povesti",
    style: { en: "the folk tale · a family seen by a small boy", zh: "民间故事 · 小男孩眼里的一家人" },
  },
  cy: {
    emblem: "933ce1b3e5",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Charalambides is not on the author list; the site has no Cypriot list. Book: Famagusta Regina, the one Cypriot book on the map
    writers: ["Kyriakos Charalambides"],
    book: "ammochostos-vasilevousa",
    title: { en: "Famagusta Regina", zh: "法马古斯塔女王" },
    style: { en: "poetry of the lost city", zh: "失去的城市的诗" },
  },
  lu: {
    emblem: "fdada7bbd6",
    // ranks: batch 5 (12-01, approved by the reader with the proposed choices; the maps as they are, fewer than four writers where the map has not four): author list read 12-01 in a browser (759 lists): Hoscheit and Forgiarini are not on the author list; the site has no Luxembourgish list. Book: Perl oder Pica, first in the Luxembourg table (level with Amok)
    writers: ["Jhemp Hoscheit", "Tullio Forgiarini"],
    book: "perl-oder-pica",
    style: { en: "the novel in Luxembourgish", zh: "卢森堡语小说" },
  },
  al: {
    emblem: "dee8600a49",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Kadare 398. Book: The General of the Dead Army, 1 on the Albanian list
    writers: ["Ismail Kadare"],
    book: "general-of-the-dead-army",
    style: { en: "myth and history under the dictatorship", zh: "独裁年代的神话与历史" },
  },
  ve: {
    emblem: "2612e75067",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Gallegos is not on the author list. Book: Doña Bárbara, 1 on the Venezuelan list
    writers: ["Rómulo Gallegos"],
    book: "dona-barbara",
    style: { en: "the novel of the llanos", zh: "平原小说" },
  },
  py: {
    emblem: "af58a183bb",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Roa Bastos is not on the author list. Book: I the Supreme, 2 on the Paraguayan list (1, Vigilia del Almirante, is not on the map)
    writers: ["Augusto Roa Bastos"],
    book: "i-the-supreme",
    style: { en: "the dictator novel", zh: "独裁者小说" },
  },
  me: {
    emblem: "4d21eb3523",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Njegoš is not on the author list; the Montenegrin list has no book on the map. Book: The Mountain Wreath
    writers: ["Petar II Petrović-Njegoš"],
    book: "gorski-vijenac",
    style: { en: "the epic in verse", zh: "诗体史诗" },
  },
  mk: {
    emblem: "1971b23055",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Andreevski is not on the author list; the Macedonian list has no book on the map. Book: Couch Grass
    writers: ["Petre M. Andreevski"],
    book: "pirej",
    style: { en: "the village novel of the war years", zh: "战争年代的乡村小说" },
  },
  mt: {
    emblem: "eaf8cbe667",
    // ranks: batch 6 (12-01, approved by the reader; one native writer on the map, so one writer and that writer's book): author list and national lists read 12-01 in a browser (759 lists), src_1201/portraits_batch6_1201.txt: Dun Karm is not on the author list; the site has no Maltese list. Book: his poems
    writers: ["Dun Karm Psaila"],
    book: "dun-karm-poems",
    style: { en: "poetry in Maltese", zh: "马耳他语诗歌" },
  },
  il: {
    emblem: "98ea164abd",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Agnon 344, Oz 480, Grossman 1015; Habiby (Arabic, Haifa) not on the author list, for 1948-80. Book: Only Yesterday, 2 on the Israeli list (1, the Book of Job, is not on the map)
    writers: ["S. Y. Agnon", "Emile Habiby", "Amos Oz", "David Grossman"],
    book: "only-yesterday-agnon",
    style: { en: "the revival of Hebrew prose · Arabic satire from Haifa · the family novel of Jerusalem and war", zh: "希伯来语散文的复兴 · 海法的阿拉伯语讽刺小说 · 耶路撒冷与战争的家族小说" },
  },
  in: {
    emblem: "b945362c09",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: one writer an era: Vyasa (not on the author list; Mahabharata 2 on the Indian list, 312 overall), Tagore 347, Narayan 458, Rushdie 106 (counts for India, born in Bombay; Roy 593 the same era). Book: Midnight's Children, 1 on the Indian list (58 overall)
    writers: ["Vyasa", "Rabindranath Tagore", "R. K. Narayan", "Salman Rushdie"],
    book: "midnights-children",
    style: { en: "the Sanskrit epics · the Bengal Renaissance · the Indian novel in English", zh: "梵语史诗 · 孟加拉文艺复兴 · 印度英语小说" },
  },
  jm: {
    emblem: "ac0a91f6c9",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Marlon James 1100; the others not on the author list, by the selection table (the National Library's top-10 vote), one a decade: Salkey (1964), Palmer (1966-74), Thelwell (1980). Book: A Brief History of Seven Killings, 1 on the Jamaican list
    writers: ["Andrew Salkey", "C. Everard Palmer", "Michael Thelwell", "Marlon James"],
    book: "a-brief-history-of-seven-killings",
    style: { en: "children's adventure classics · the Kingston novel of the reggae years · the Booker-winning chronicle of Kingston", zh: "儿童冒险经典 · 雷鬼年代的金斯敦小说 · 获布克奖的金斯敦编年史" },
  },
  kr: {
    emblem: "c6ae9dabcc",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Han Kang 769; Pak Kyong-ni 4 on the Korean list (Land); the colonial and industrial eras by the selection table's critics' poll: Yi Sang (4th, 1936), Cho Se-hui (1st, 1978). Book: The Vegetarian, 1 on the Korean list
    writers: ["Yi Sang", "Cho Se-hui", "Pak Kyong-ni", "Han Kang"],
    book: "the-vegetarian-han-kang",
    style: { en: "colonial-era modernism · the literature of the industrial age · the epic family saga · the novel of violence and the body", zh: "殖民时期的现代主义 · 工业化时代的文学 · 家族史诗 · 暴力与身体的小说" },
  },
  mx: {
    emblem: "0f49771e35",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Rulfo 267, Fuentes 426, Paz 482; the Revolution by Azuela (The Underdogs, 6 on the Mexican list; Esquivel, 5, is not on the author list either and her era has Fuentes). Book: Pedro Páramo, 1 on the Mexican list (144 overall)
    writers: ["Mariano Azuela", "Juan Rulfo", "Octavio Paz", "Carlos Fuentes"],
    book: "pedro-paramo",
    style: { en: "the novel of the Revolution · Rulfo's Comala · Paz's poetry and essays · the Boom", zh: "革命小说 · 鲁尔福的科马拉 · 帕斯的诗与随笔 · 文学爆炸" },
  },
  iq: {
    emblem: "1bcbb4df29",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Iraqi writer on the author list; by the Iraqi list and the selection table, by era: al-Rubaie (1972), Jabra (1978), al-Takarli (1980), Saadawi (2013). Book: Frankenstein in Baghdad, 1 on the Iraqi list (Gilgamesh, 254 overall, is anonymous and on no national list)
    writers: ["Abdul Rahman Majeed al-Rubaie", "Jabra Ibrahim Jabra", "Fuad al-Takarli", "Ahmed Saadawi"],
    book: "frankenstein-in-baghdad",
    style: { en: "the novel of the south · the Baghdad of exiles and intellectuals · the novel of the war years", zh: "南方小说 · 流亡者与知识分子的巴格达 · 战争年代的小说" },
  },
  cu: {
    emblem: "baac1f230d",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Carpentier 234, Cabrera Infante 704; Martí for the nineteenth century (the selection table's first list, 2nd and 6th), Padura after 1990 (8 on the Cuban list). Book: Three Trapped Tigers, 2 on the Cuban list (1, The Kingdom of This World, is not on the map)
    writers: ["José Martí", "Alejo Carpentier", "Guillermo Cabrera Infante", "Leonardo Padura"],
    book: "tres-tristes-tigres",
    style: { en: "Martí's verse · the marvellous real · the Havana of the night · the detective novel of Havana", zh: "马蒂的诗 · 神奇的现实 · 哈瓦那之夜 · 哈瓦那侦探小说" },
  },
  id: {
    emblem: "81f108446a",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Indonesian writer on the author list; by the Indonesian list: Kurniawan 1, Pramoedya 2, Chudori 9; Ayu Utami by the selection table (Saman, three kinds of evidence). Book: Beauty Is a Wound, 1 on the Indonesian list (This Earth of Mankind 2, 25 places lower)
    writers: ["Pramoedya Ananta Toer", "Ayu Utami", "Eka Kurniawan", "Leila S. Chudori"],
    book: "cantik-itu-luka",
    style: { en: "the Buru Quartet of the colonial Indies · the Reformasi novel · magical realism of Java · the novel of the disappeared", zh: "殖民时代东印度的布鲁四部曲 · 改革时代小说 · 爪哇的魔幻现实主义 · 失踪者的小说" },
  },
  bd: {
    emblem: "dcd8c75d5c",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Bangladeshi writer on the author list; the three native writers on the map (Tagore counts for India): Rokeya 1 and Nasrin 2 on the Bangladeshi list, Waliullah by the table. Book: Sultana's Dream, 1 on the Bangladeshi list
    writers: ["Rokeya Sakhawat Hossain", "Syed Waliullah", "Taslima Nasrin"],
    book: "sultanas-dream",
    style: { en: "the feminist utopia · the village novel of faith and power · the novel of communal violence", zh: "女性主义乌托邦 · 信仰与权力的乡村小说 · 教派暴力的小说" },
  },
  ir: {
    emblem: "bd570c9d12",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Saadi 1446; Ferdowsi (Shahnameh 2 on the Iranian list), Hedayat (The Blind Owl 1), Daneshvar (Savushun 4), one an era. Book: The Blind Owl, 1 on the Iranian list (580 overall; the Shahnameh 1055)
    writers: ["Ferdowsi", "Saadi", "Sadegh Hedayat", "Simin Daneshvar"],
    book: "the-blind-owl",
    style: { en: "the Persian epic · classical lyric and moral verse · the modern Persian novel", zh: "波斯史诗 · 古典抒情诗与箴言诗 · 现代波斯语小说" },
  },
  jo: {
    emblem: "48005d9417",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Jordanian writer on the author list; Halasa 1 and Razzaz 2 on the Jordanian list, Sboul (1968) and Barjas (2020) by the table. Book: Sultana, 1 on the Jordanian list
    writers: ["Tayseer Sboul", "Mu'nis al-Razzaz", "Ghalib Halasa", "Jalal Barjas"],
    book: "sultana-halasa",
    style: { en: "the novel after 1967 · the political novel of Amman · village and city in the modern Arabic novel", zh: "1967 年之后的小说 · 安曼的政治小说 · 现代阿拉伯小说里的乡村与城市" },
  },
  ks: {
    emblem: "c7f9ff4f4d",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Saudi writer on the author list and no Saudi list (the page is empty); by the selection table: Munif (counts for Saudi Arabia, not Jordan), Abdo Khal, Raja Alem, Alwan. Book: Cities of Salt, the best-placed on the map (9147 overall)
    writers: ["Abdul Rahman Munif", "Abdo Khal", "Raja Alem", "Mohammed Hasan Alwan"],
    book: "cities-of-salt",
    style: { en: "the novel of oil · Jeddah and Mecca in the new Saudi novel · the Sufi life retold", zh: "石油小说 · 新沙特小说里的吉达与麦加 · 重述苏非的一生" },
  },
  pk: {
    emblem: "29ba25f298",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Pakistani writer on the author list; Manto 3 and Intizar Husain 8 on the Pakistani list; Abdullah Hussain (Adamjee Prize) and Bano Qudsia by the table, one an era. Book: Toba Tek Singh, 3 on the Pakistani list (1 and 2 are not on the map)
    writers: ["Saadat Hasan Manto", "Abdullah Hussain", "Intizar Husain", "Bano Qudsia"],
    book: "toba-tek-singh",
    style: { en: "the stories of Partition · the epic Urdu novel · the novel of memory and migration", zh: "分治小说 · 乌尔都语史诗长篇 · 记忆与迁徙的小说" },
  },
  sn: {
    emblem: "c137735a7c",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Sembène 1049, Senghor 1956; Bâ (3 on the Senegalese list) and Sarr (4) for the later eras (Kane, 2, is Sembène's era). Book: God's Bits of Wood, 1 on the Senegalese list (747 overall)
    writers: ["Léopold Sédar Senghor", "Ousmane Sembène", "Mariama Bâ", "Mohamed Mbougar Sarr"],
    book: "gods-bits-of-wood",
    style: { en: "Négritude poetry · the novel of the railway strike · the letter novel of women's lives · the Goncourt-winning literary quest", zh: "黑人性诗歌 · 铁路罢工小说 · 女性生活的书信体小说 · 获龚古尔奖的文学追寻" },
  },
  vn: {
    emblem: "b95fefa1d8",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Vietnamese writer on the author list; the four native writers on the map, one an era: Nguyễn Du, Vũ Trọng Phụng, Nguyên Hồng, Bảo Ninh (1 on the Vietnamese list). Book: The Sorrow of War, 1 on the Vietnamese list (The Tale of Kiều is on no list)
    writers: ["Nguyễn Du", "Vũ Trọng Phụng", "Nguyên Hồng", "Bảo Ninh"],
    book: "sorrow-of-war",
    style: { en: "the verse tale of Kiều · Hanoi satire of the 1930s · the realism of the poor · the novel of the American war", zh: "翘传诗体小说 · 1930 年代的河内讽刺小说 · 底层现实主义 · 抗美战争小说" },
  },
  ge: {
    emblem: "18fafe1db2",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Georgian writer on the author list; the Georgian list's only book on the map is Haratischwili's (written in German); the four Georgian-language writers on the map, one an era. Book: The Knight in the Panther's Skin, the national epic, as no Georgian-language book on the list is on the map
    writers: ["Shota Rustaveli", "Vazha-Pshavela", "Konstantine Gamsakhurdia", "Chabua Amirejibi"],
    book: "knight-in-the-panthers-skin",
    style: { en: "the medieval epic · mountain poetry · the historical novel · the outlaw saga", zh: "中世纪史诗 · 山地诗歌 · 历史小说 · 绿林传奇" },
  },
  mm: {
    emblem: "995317ef56",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: one native writer on the map (Ma Ma Lay, not on the author list; the site has no Burmese list), so one writer and that writer's book
    writers: ["Journal Kyaw Ma Ma Lay"],
    book: "not-out-of-hate",
    style: { en: "the modern Burmese novel", zh: "缅甸现代小说" },
  },
  ph: {
    emblem: "6502e19af5",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Filipino writer on the author list; by the Filipino list and the table, one an era: Balagtas (the school canon), Rizal 1, Bulosan 10, Bautista 3-4. Book: Noli Me Tángere, 1 on the Filipino list
    writers: ["Francisco Balagtas", "José Rizal", "Carlos Bulosan", "Lualhati Bautista"],
    book: "noli-me-tangere",
    style: { en: "the metrical romance in Tagalog · Rizal's novels of reform · the migrant's America · the novel of martial law", zh: "他加禄语韵文传奇 · 黎刹的改革小说 · 移民眼中的美国 · 戒严时期的小说" },
  },
  ps: {
    emblem: "8340d8a411",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: Darwish 1905; Khalifeh (14 on the Palestinian list), Barghouti (7, another book), Khandaqji by the table (Arabic Booker 2024), one an era. Book: Passage to the Plaza, the best-placed on the map (14 on the Palestinian list; Darwish's In the Presence of Absence, 3, is not on the map)
    writers: ["Mahmoud Darwish", "Sahar Khalifeh", "Mourid Barghouti", "Basim Khandaqji"],
    book: "passage-to-the-plaza",
    style: { en: "the poetry of resistance · the novel of the intifada · the memoir of return", zh: "抵抗诗歌 · 起义小说 · 归乡回忆录" },
  },
  sy: {
    emblem: "6b068668b5",
    // ranks: batch 7 (12-05; the reader asked 12-05 for the countries still without a portrait, made as batches 3-6): author list and national lists read 12-05 in a browser (759 lists), src_1205/portraits_batch7_1205.txt: no Syrian writer on the author list; by the Syrian list, one an era: Mina 2, Haidar 3, al-Rahib 6, Khalifa 14. Book: The Sail and the Storm, 2 on the Syrian list (1, Adunis's poems, is not on the map)
    writers: ["Hanna Mina", "Haidar Haidar", "Hani al-Rahib", "Khaled Khalifa"],
    book: "the-sail-and-the-storm",
    style: { en: "the novel of the sea · the novel of exile · the Aleppo family saga", zh: "海洋小说 · 流亡小说 · 阿勒颇家族史" },
  },
  tt: {
    emblem: "6d986602ac",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Naipaul 174; Selvon (The Lonely Londoners 3 on the Trinidadian list), Lovelace (Salt 12, another book), Roffey by the table, one an era. Book: A House for Mr Biswas, 1 on the Trinidadian list (215 overall)
    writers: ["Sam Selvon", "V. S. Naipaul", "Earl Lovelace", "Monique Roffey"],
    book: "a-house-for-mr-biswas",
    style: { en: "the London of the Windrush years · Naipaul's Trinidad · Carnival and the yard · a Caribbean myth retold", zh: "温德拉什一代的伦敦 · 奈保尔的特立尼达 · 狂欢节与大杂院 · 重述加勒比神话" },
  },
  am: {
    emblem: "26f6c43485",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Armenian writer on the author list; Abgaryan 2 on the Armenian list (she writes in Russian; counted here, as she is on no other portrait); the earlier eras by the table, one an era: Abovian (1841), Tumanyan (1890), Charents (1926). Book: Three Apples Fell from the Sky, 2 on the Armenian list (1 is not on the map)
    writers: ["Khachatur Abovian", "Hovhannes Tumanyan", "Yeghishe Charents", "Narine Abgaryan"],
    book: "three-apples-fell-from-the-sky",
    style: { en: "the first modern Armenian novel · Tumanyan's village poems · the revolutionary verse of Charents · the mountain village saga", zh: "第一部现代亚美尼亚小说 · 图曼尼扬的乡村诗篇 · 恰连茨的革命诗 · 山村传奇" },
  },
  kz: {
    emblem: "f8c136e04b",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Kazakh writer on the author list; the Kazakh list's one book (Shayakhmetov) is not on the map; Auezov is the one Kazakh writer on the map, so one writer and his book
    writers: ["Mukhtar Auezov"],
    book: "path-of-abai",
    style: { en: "the epic novel of the steppe", zh: "草原史诗长篇" },
  },
  th: {
    emblem: "39f4f308cc",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Thai writer on the author list and the Thai list is empty; the two Thai writers on the map by the table. Book: A Child of the Northeast, the table's best (5 points; Four Reigns 3)
    writers: ["Kukrit Pramoj", "Kampoon Boontawee"],
    book: "luk-isan",
    style: { en: "the court novel of four reigns · village life in Isan", zh: "四朝宫廷小说 · 伊桑的乡村生活" },
  },
  ws: {
    emblem: "7c44b835c9",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Wendt, not on the author list, is the one Samoan writer on the map (the site has no Samoan list), so one writer and his book
    writers: ["Albert Wendt"],
    book: "leaves-of-the-banyan-tree",
    style: { en: "the Samoan novel of village and change", zh: "萨摩亚的乡村与变迁小说" },
  },
  af: {
    emblem: "73ce0c9556",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Hosseini 945, the one Afghan writer on the map (Babur counts for Uzbekistan). Book: The Kite Runner, 1 on the Afghan list (884 overall)
    writers: ["Khaled Hosseini"],
    book: "the-kite-runner",
    style: { en: "the novel of Kabul, exile and return", zh: "喀布尔、流亡与归来的小说" },
  },
  cr: {
    emblem: "83469bdc1d",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Costa Rican writer on the author list; the Costa Rican list's one book (Naranjo) is not on the map; the three on the map by the table, one an era: Fallas (1941), León Sánchez (1963), Contreras Castro (1993). Book: Única Looking at the Sea, the table's best (1 point; the others 0)
    writers: ["Carlos Luis Fallas", "José León Sánchez", "Fernando Contreras Castro"],
    book: "unica-mirando-al-mar",
    style: { en: "the banana plantation novel · the prison island · the city dump", zh: "香蕉种植园小说 · 监狱岛 · 城市垃圾场" },
  },
  do: {
    emblem: "098d926073",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Díaz 724, Alvarez 937, the two Dominican writers on the map. Book: The Brief Wondrous Life of Oscar Wao, 1 on the Dominican list (385 overall)
    writers: ["Julia Alvarez", "Junot Díaz"],
    book: "oscar-wao",
    style: { en: "the sisters of the Trujillo years · the immigrant family · the diaspora epic", zh: "特鲁希略时代的姐妹 · 移民家庭 · 离散史诗" },
  },
  et: {
    emblem: "b603789e1c",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Ethiopian writer on the author list; the Ethiopian list's one book (Zera Yacob) is not on the map; Haddis Alemayehu and Mengiste by the table. Book: Love to the Grave, the table's best (2 points; The Shadow King 1)
    writers: ["Haddis Alemayehu", "Maaza Mengiste"],
    book: "love-to-the-grave",
    style: { en: "the Amharic novel of love and class · the war against Italy", zh: "阿姆哈拉语的爱情与阶级小说 · 抗意战争" },
  },
  gl: {
    emblem: "6e96c3f042",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Korneliussen, not on the author list, is the one Greenlandic writer on the map. Book: Flower Valley, 1 on the Greenlandic list
    writers: ["Niviaq Korneliussen"],
    book: "flower-valley",
    style: { en: "young Nuuk, love and loss", zh: "年轻的努克，爱与失去" },
  },
  gt: {
    emblem: "4115fe606a",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Asturias 1137; Milla y Vidaurre for the nineteenth century by the table. Book: Mister President, 1 on the Guatemalan list (1225 overall)
    writers: ["José Milla y Vidaurre", "Miguel Ángel Asturias"],
    book: "el-senor-presidente",
    style: { en: "the colonial historical novel · the dictator novel and Maya myth", zh: "殖民时代的历史小说 · 独裁者小说与玛雅神话" },
  },
  lb: {
    emblem: "4ba88ace88",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Gibran 731; Baalbaki 11, Khoury 14, al-Shaykh 15 on the Lebanese list, one an era. Book: The Prophet, 1 on the Lebanese list (509 overall)
    writers: ["Kahlil Gibran", "Layla Baalbaki", "Hanan al-Shaykh", "Elias Khoury"],
    book: "the-prophet-gibran",
    style: { en: "the prose poetry of the Mahjar · a young woman's revolt · the novels of the civil war", zh: "旅美派散文诗 · 年轻女性的反叛 · 内战小说" },
  },
  my: {
    emblem: "05a074cc38",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Malaysian writer on the author list; Tan Twan Eng 7 and 8 on the Malaysian list, Li Zishu (in Chinese) by the table. Book: The Garden of Evening Mists, 7 on the Malaysian list (1-6 are not on the map)
    writers: ["Tan Twan Eng", "Li Zishu"],
    book: "garden-of-evening-mists",
    style: { en: "Penang and the Cameron Highlands after the war · the Ipoh of the Malaysian Chinese", zh: "战后的槟城与金马伦高原 · 马华文学里的怡保" },
  },
  np: {
    emblem: "0d31815fbb",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Nepali writer on the author list and the Nepali list is empty; Devkota and Parijat by the table. Book: Blue Mimosa, the table's best (2 points; Muna Madan 0)
    writers: ["Laxmi Prasad Devkota", "Parijat"],
    book: "blue-mimosa",
    style: { en: "the Nepali verse tale of migration · the modern Kathmandu novel", zh: "尼泊尔语迁徙叙事诗 · 现代加德满都小说" },
  },
  uz: {
    emblem: "24769861ad",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Uzbek writer on the author list and no book on the Uzbek list is on the map; Babur (counted here, not for Afghanistan, by his Chagatai) and Qodiriy by the table. Book: Bygone Days, the first Uzbek novel (both 0 points on the table; the Baburnama's page is under Afghanistan)
    writers: ["Babur", "Abdulla Qodiriy"],
    book: "bygone-days",
    style: { en: "the memoir of a Timurid prince · the first Uzbek novel", zh: "帖木儿王子的回忆录 · 第一部乌兹别克语长篇" },
  },
  zw: {
    emblem: "77f13037b5",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Dangarembga 1332; Marechera 2, Hove 3, Vera 5 on the Zimbabwean list, one an era. Book: Nervous Conditions, 1 on the Zimbabwean list (722 overall)
    writers: ["Dambudzo Marechera", "Tsitsi Dangarembga", "Chenjerai Hove", "Yvonne Vera"],
    book: "nervous-conditions",
    style: { en: "the fierce prose of the township · girlhood and colonial schooling · the war of liberation · Bulawayo in the 1940s", zh: "镇区里的激烈文体 · 少女与殖民教育 · 解放战争 · 1940 年代的布拉瓦约" },
  },
  ao: {
    emblem: "384bcdddbf",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Agualusa 1975; Pepetela by the Angolan list (3, another book; Mayombe is not on it). Book: A General Theory of Oblivion, 1 on the Angolan list
    writers: ["Pepetela", "José Eduardo Agualusa"],
    book: "general-theory-of-oblivion",
    style: { en: "the guerrilla novel of the forest · Luanda behind a wall", zh: "丛林游击小说 · 墙后的罗安达" },
  },
  az: {
    emblem: "a3932ba78d",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: no Azerbaijani writer on the author list; Kurban Said 1 on the Azerbaijani list; Nizami and Banine by the table. None wrote in Azerbaijani (Persian, German, French); counted here, as none is on another portrait. Book: Ali and Nino, 1 on the Azerbaijani list
    writers: ["Nizami Ganjavi", "Kurban Said", "Banine"],
    book: "ali-and-nino",
    style: { en: "the Persian romance of Ganja · Baku between East and West · an oil baron's daughter", zh: "甘贾的波斯语爱情叙事诗 · 东西方之间的巴库 · 石油大亨的女儿" },
  },
  ci: {
    emblem: "216e85bbed",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Kourouma 1959; Dadié by the table (Climbié, often called the first Ivorian novel); the Ivorian list is empty. Book: The Suns of Independence (5093 overall; Climbié is not ranked)
    writers: ["Bernard Binlin Dadié", "Ahmadou Kourouma"],
    book: "suns-of-independence",
    style: { en: "the colonial schoolboy · the fall of a Malinké prince", zh: "殖民地的学童 · 马林克王族的没落" },
  },
  cm: {
    emblem: "503f2d573b",
    // ranks: batch 8 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch8_1205.txt: Beti and Oyono (both 1956) not on the author list, by the table; Mbue 2 on the Cameroonian list. Book: Behold the Dreamers, 2 on the Cameroonian list (1 is not on the map)
    writers: ["Mongo Beti", "Ferdinand Oyono", "Imbolo Mbue"],
    book: "behold-the-dreamers",
    style: { en: "the satire of the mission · the houseboy's diary · the immigrant's New York", zh: "教会讽刺小说 · 仆人的日记 · 移民的纽约" },
  },
  gh: {
    emblem: "5127ec1c7c",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: Aidoo 1450; Armah 1 and Gyasi 2 on the Ghanaian list, one an era. Book: The Beautyful Ones Are Not Yet Born, 1 on the Ghanaian list
    writers: ["Ayi Kwei Armah", "Ama Ata Aidoo", "Yaa Gyasi"],
    book: "the-beautyful-ones-are-not-yet-born",
    style: { en: "the novel of disillusion after independence · women's lives in modern Accra · a family saga from the slave forts", zh: "独立后的幻灭小说 · 现代阿克拉的女性生活 · 从奴隶堡开始的家族传奇" },
  },
  tz: {
    emblem: "337f083f30",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Tanzanian writer on the author list; Shaaban Robert 1 on the Tanzanian list, Gurnah 2 (another book). Book: Utenzi wa Vita vya Uhuru, 1 on the Tanzanian list
    writers: ["Shaaban Robert", "Abdulrazak Gurnah"],
    book: "utenzi-wa-vita-vya-uhuru",
    style: { en: "the father of Swahili poetry and prose · the Nobel novelist of the coast and the caravans", zh: "斯瓦希里语诗文之父 · 海岸与商队的诺贝尔奖小说家" },
  },
  ni: {
    emblem: "25997a1f85",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Nicaraguan writer on the author list; Darío 1 on the Nicaraguan list (his poems, another book); Cardenal and Ramírez by the table, one an era. Book: Margarita, How Beautiful the Sea, the table's best (2 points; the others 0), as no book on the list is on the map
    writers: ["Rubén Darío", "Ernesto Cardenal", "Sergio Ramírez"],
    book: "margarita-esta-linda-la-mar",
    style: { en: "Darío and modernismo · the poetry of Solentiname · the novel of León and the Somozas", zh: "达里奥与现代主义 · 索伦蒂纳梅的诗 · 莱昂与索摩查家族的小说" },
  },
  lk: {
    emblem: "865ccc61f1",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Sri Lankan writer on the author list; Karunatilaka 3 on the Sri Lankan list; Wickramasinghe (in Sinhala) by the table (Ondaatje counts for Canada). Book: The Seven Moons of Maali Almeida, 3 on the Sri Lankan list (1 and 2 are not on the map)
    writers: ["Martin Wickramasinghe", "Shehan Karunatilaka"],
    book: "the-seven-moons-of-maali-almeida",
    style: { en: "the Sinhala village novel of a changing age · a ghost story of the civil war", zh: "时代变迁中的僧伽罗乡村小说 · 内战时期的幽灵故事" },
  },
  sd: {
    emblem: "df534a0d55",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Sudanese writer on the author list; Tayeb Salih 1 on the Sudanese list, Ziada by the table. Book: Season of Migration to the North, 1 on the Sudanese list
    writers: ["Tayeb Salih", "Hammour Ziada"],
    book: "season-of-migration-to-the-north",
    style: { en: "the Nile village and the colonial encounter · the Mahdist years", zh: "尼罗河畔的村庄与殖民遭遇 · 马赫迪时代" },
  },
  tn: {
    emblem: "41060f6e75",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Tunisian writer on the author list; Messadi 1 on the Tunisian list; Memmi (in French; counted here, as he is on no other portrait) and Mabkhout by the table, one an era. Book: Thus Spoke Abu Huraira, 1 on the Tunisian list
    writers: ["Mahmoud Messadi", "Albert Memmi", "Shukri Mabkhout"],
    book: "thus-spoke-abu-huraira",
    style: { en: "the philosophical Arabic tale · a Jewish boyhood in colonial Tunis · the novel of the Bourguiba years", zh: "阿拉伯语哲理寓言 · 殖民时代突尼斯的犹太童年 · 布尔吉巴时代的小说" },
  },
  ly: {
    emblem: "c842a2f855",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: Matar 1594; al-Koni 2 on the Libyan list (another book), Alnaas by the table, one an era. Book: The Return, 1 on the Libyan list
    writers: ["Ibrahim al-Koni", "Hisham Matar", "Mohammed Alnaas"],
    book: "the-return-matar",
    style: { en: "the desert novel of the Tuareg · the memoir of a son searching for his father · a village kitchen and its shame", zh: "图阿雷格人的沙漠小说 · 儿子寻父的回忆录 · 乡村厨房与羞耻" },
  },
  kg: {
    emblem: "26ed25a85d",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: Aitmatov 974, the one Kyrgyz writer on the map (Manas is anonymous). Book: Jamilia, 1 on the Kyrgyz list
    writers: ["Chingiz Aitmatov"],
    book: "jamilia",
    style: { en: "love and war in the Kyrgyz village", zh: "吉尔吉斯山村里的爱情与战争" },
  },
  ye: {
    emblem: "7ea1df0e1b",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Yemeni writer on the author list; Dammaj 1 and Abdul-Wali 2 on the Yemeni list, al-Ahdal by the table, one an era. Book: The Hostage, 1 on the Yemeni list
    writers: ["Mohammad Abdul-Wali", "Zayd Mutee' Dammaj", "Wajdi al-Ahdal"],
    book: "the-hostage-dammaj",
    style: { en: "the novel of migrants and revolution · the imam's palace through a hostage's eyes · the satire of the new Sana'a", zh: "移民与革命的小说 · 人质眼中的伊玛目宫廷 · 新萨那的讽刺小说" },
  },
  sg: {
    emblem: "20e4370661",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Singaporean writer on the author list and no book on the Singaporean list is on the map; the three on the map by the table, one an era. Book: If We Dream Too Long, the table's best (8 points, tied with Fistful of Colours; Goodreads 529 to 118)
    writers: ["Goh Poh Seng", "Suchen Christine Lim", "Jeremy Tiang"],
    book: "if-we-dream-too-long",
    style: { en: "a school-leaver of the 1960s · the Great World amusement park · the Emergency years", zh: "1960 年代的中学毕业生 · 大世界游艺场 · 紧急状态年代" },
  },
  ug: {
    emblem: "a2a5caa308",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: Okot p'Bitek 1187; Makumbi 5 on the Ugandan list. Book: Song of Lawino, 1 on the Ugandan list
    writers: ["Okot p'Bitek", "Jennifer Nansubuga Makumbi"],
    book: "song-of-lawino",
    style: { en: "the Acholi song of a wife's lament · a Ganda family curse across the centuries", zh: "阿乔利妻子的哀歌 · 跨越数百年的干达家族诅咒" },
  },
  mz: {
    emblem: "88484d041e",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Mozambican writer on the author list; Honwana 1 and Couto 5 on the Mozambican list, Chiziane by the table, one an era. Book: We Killed Mangy-Dog, 1 on the Mozambican list
    writers: ["Luís Bernardo Honwana", "Mia Couto", "Paulina Chiziane"],
    book: "we-killed-mangy-dog",
    style: { en: "the stories of the colonial years · the war novel of dreams and the road · polygamy in Maputo", zh: "殖民年代的短篇 · 梦与路的战争小说 · 马普托的一夫多妻" },
  },
  mw: {
    emblem: "cdec7a70c8",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Malawian writer on the author list; Kamkwamba 1 on the Malawian list (his memoir is written with Bryan Mealer, so the name shows both); Kayira and Mapanje by the table, one an era. Book: The Boy Who Harnessed the Wind, 1 on the Malawian list
    writers: ["Legson Kayira", "Jack Mapanje", "William Kamkwamba and Bryan Mealer"],
    book: "boy-who-harnessed-the-wind",
    style: { en: "the long walk north to school · the poetry of the Banda years · the boy who built a windmill", zh: "向北徒步求学的漫长旅程 · 班达时代的诗 · 造风车的少年" },
  },
  sv: {
    emblem: "a4156d673e",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Salvadoran writer on the author list and the Salvadoran list's one book (Martínez) is not on the map; the three on the map by the table, one an era (Castellanos Moya grew up in El Salvador). Book: Solito, the table's best (1 point; the others 0)
    writers: ["Manlio Argueta", "Horacio Castellanos Moya", "Javier Zamora"],
    book: "solito-zamora",
    style: { en: "the peasant novel of the civil war · a rant against San Salvador · a child's journey north", zh: "内战时期的农民小说 · 对圣萨尔瓦多的痛骂 · 孩子北上的旅程" },
  },
  so: {
    emblem: "5d88af9100",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Somali writer on the author list; Farah 1 on the Somali list; Hirsi Ali (counted here, as she is on no other portrait) and Nadifa Mohamed by the table, one an era. Book: Maps, 1 on the Somali list
    writers: ["Nuruddin Farah", "Ayaan Hirsi Ali", "Nadifa Mohamed"],
    book: "maps-farah",
    style: { en: "the novel of the Ogaden war · a memoir of flight and dissent · Hargeisa on the eve of civil war", zh: "欧加登战争小说 · 出走与异见的回忆录 · 内战前夕的哈尔格萨" },
  },
  mg: {
    emblem: "c155c367c3",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Malagasy writer on the author list and the Malagasy list is empty; the two on the map by the table. Book: Beyond the Rice Fields (0 points each; Goodreads 468 to 16)
    writers: ["Jean-Joseph Rabearivelo", "Naivo"],
    book: "beyond-the-rice-fields",
    style: { en: "the national poet's dream verse · the Merina kingdom in the age of the missionaries", zh: "国民诗人的梦之诗 · 传教士时代的梅里纳王国" },
  },
  zm: {
    emblem: "72780e41a7",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Zambian writer on the author list; Serpell 1 on the Zambian list, Banda-Aaku by the table. Book: The Old Drift, 1 on the Zambian list
    writers: ["Ellen Banda-Aaku", "Namwali Serpell"],
    book: "old-drift-serpell",
    style: { en: "a girl's Lusaka · the many-generation saga of the Zambezi", zh: "女孩眼中的卢萨卡 · 赞比西河畔的多代传奇" },
  },
  gn: {
    emblem: "bda14c749b",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Guinean writer on the author list; Camara Laye 1 on the Guinean list, Monénembo by the table. Book: The African Child, 1 on the Guinean list
    writers: ["Camara Laye", "Tierno Monénembo"],
    book: "the-african-child",
    style: { en: "a childhood among the Malinké · a Frenchman in the Fouta Djallon", zh: "马林克人中的童年 · 富塔贾隆的法国人" },
  },
  cv: {
    emblem: "08780f494b",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Cape Verdean writer on the author list; Almeida 1 on the Cape Verdean list, Lopes by the table. Book: The Last Will and Testament of Senhor da Silva Araújo, 1 on the Cape Verdean list
    writers: ["Baltasar Lopes", "Germano Almeida"],
    book: "the-last-will-and-testament-of-senhor-da-silva-araujo",
    style: { en: "the founding novel of Cape Verdean literature · the comic will of a Mindelo merchant", zh: "佛得角文学的奠基小说 · 明德卢商人的滑稽遗嘱" },
  },
  tm: {
    emblem: "19a529bef3",
    // ranks: batch 9 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch9_1205.txt: no Turkmen writer on the author list and the Turkmen list's one book (Esenov) is not on the map; Magtymguly and Welsapar by the table (Platonov counts for Russia). Book: The Tale of Aypi (0 points each; Goodreads 248 to 7)
    writers: ["Magtymguly", "Ak Welsapar"],
    book: "tale-of-aypi",
    style: { en: "the poet of the Turkmen tribes · a fishing village on the Caspian", zh: "土库曼诸部落的诗人 · 里海边的渔村" },
  },
  lc: {
    emblem: "154d413bf5",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Walcott 1062, the one writer from the country on the map, so one writer and that writer's book. Omeros is 1 on the Saint Lucian list
    writers: ["Derek Walcott"],
    book: "omeros",
    style: { en: "the Caribbean epic in Homer's wake", zh: "追随荷马的加勒比史诗" },
  },
  bb: {
    emblem: "210f71bc93",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Lamming (not on the author list), the one writer from the country on the map, so one writer and that writer's book. In the Castle of My Skin is 2 on the Barbadian list (1 is not on the map)
    writers: ["George Lamming"],
    book: "in-the-castle-of-my-skin",
    style: { en: "a village boyhood at the end of empire", zh: "帝国落幕时的乡村童年" },
  },
  ag: {
    emblem: "938cc1b4d5",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Kincaid 999, the one writer from the country on the map, so one writer and that writer's book. Annie John is 1 on the Antiguan list
    writers: ["Jamaica Kincaid"],
    book: "annie-john",
    style: { en: "a girl growing up in St John's", zh: "在圣约翰斯长大的女孩" },
  },
  ht: {
    emblem: "4d373872f0",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Danticat 1628, the one writer from the country on the map, so one writer and that writer's book (Carpentier counts for Cuba, Greene for England). Brother, I'm Dying is 1 on the Haitian list
    writers: ["Edwidge Danticat"],
    book: "brother-im-dying",
    style: { en: "the family memoir between Port-au-Prince and Miami", zh: "太子港与迈阿密之间的家族回忆录" },
  },
  sl: {
    emblem: "3e4e6551cc",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: no Sierra Leonean writer on the author list; Beah 1 on the Sierra Leonean list, Forna by the table. Book: A Long Way Gone, 1 on the Sierra Leonean list
    writers: ["Ishmael Beah", "Aminatta Forna"],
    book: "a-long-way-gone",
    style: { en: "the memoir of a child soldier · love and memory after the war in Freetown", zh: "童兵回忆录 · 战后弗里敦的爱与记忆" },
  },
  om: {
    emblem: "b42f6a16fa",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Alharthi (not on the author list), the one writer from the country on the map, so one writer and that writer's book. Celestial Bodies is 1 on the Omani list
    writers: ["Jokha Alharthi"],
    book: "celestial-bodies",
    style: { en: "three sisters and the changing Oman", zh: "三姐妹与变迁中的阿曼" },
  },
  kw: {
    emblem: "2d7412bb78",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Alsanousi (not on the author list), the one writer from the country on the map, so one writer and that writer's book (Kanafani counts for Palestine). No book on the Kuwaiti list is on the map; The Bamboo Stalk is the table's best
    writers: ["Saud Alsanousi"],
    book: "bamboo-stalk",
    style: { en: "a son of two countries in Kuwait City", zh: "科威特城里一个两国之子" },
  },
  cg: {
    emblem: "cd3379d18b",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Mabanckou (not on the author list; 5 on the Congolese list with another book), the one writer from the country on the map, so one writer and that writer's book. Black Moses is the table's best
    writers: ["Alain Mabanckou"],
    book: "black-moses",
    style: { en: "the orphan of Pointe-Noire", zh: "黑角的孤儿" },
  },
  ml: {
    emblem: "4979dc6e02",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Hampâté Bâ (not on the author list), the one writer from the country on the map, so one writer and that writer's book (Sembène counts for Senegal, Condé for Guadeloupe). No book on the Malian list is on the map; The Fortunes of Wangrin is the table's best
    writers: ["Amadou Hampâté Bâ"],
    book: "fortunes-of-wangrin",
    style: { en: "the trickster interpreter of French West Africa", zh: "法属西非的狡黠译员" },
  },
  rw: {
    emblem: "8495180a7b",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Mukasonga (not on the author list; counted here, as she is on no other portrait), the one writer from the country on the map, so one writer and that writer's book. The Rwandan list is empty; Cockroaches is the table's best native book
    writers: ["Scholastique Mukasonga"],
    book: "cockroaches-mukasonga",
    style: { en: "a Tutsi family's memoir before the genocide", zh: "种族灭绝之前一个图西家庭的回忆录" },
  },
  ls: {
    emblem: "53071f6e7d",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Mofolo (not on the author list), the one writer from the country on the map, so one writer and that writer's book (his Chaka is on the South African map). The site has no Basotho list; Pitseng is his book on the Lesotho map
    writers: ["Thomas Mofolo"],
    book: "pitseng",
    style: { en: "the first novels in Sesotho", zh: "最早的塞索托语小说" },
  },
  bw: {
    emblem: "db33950dd2",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Bessie Head 1071 (counted here, as she is on no other portrait), the one writer from the country on the map, so one writer and that writer's book. A Question of Power is 1 on the Botswanan list
    writers: ["Bessie Head"],
    book: "question-of-power",
    style: { en: "the village of Serowe and a mind under siege", zh: "塞罗韦村与被围困的心灵" },
  },
  mu: {
    emblem: "6affb5e78a",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Le Clézio 1190 (French and Mauritian; counted here, as he is on no other portrait), Appanah by the table. No book on the Mauritian list is on the map; The Last Brother is the table's best (0 points each; Goodreads 2007 to 1462)
    writers: ["J. M. G. Le Clézio", "Nathacha Appanah"],
    book: "the-last-brother",
    style: { en: "the treasure hunt on Rodrigues · the Jewish refugees held on Mauritius", zh: "罗德里格斯岛的寻宝 · 被关在毛里求斯的犹太难民" },
  },
  dm: {
    emblem: "b137932506",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Rhys 147 (born in Roseau; counted here, as she is on no other portrait), the one writer from the country on the map, so one writer and that writer's book. The site has no Dominica list (the page falls back to the all-time list); Wide Sargasso Sea has its Massacre scene on the Dominica map
    writers: ["Jean Rhys"],
    book: "wide-sargasso-sea",
    style: { en: "the first Mrs Rochester's Caribbean", zh: "第一位罗切斯特夫人的加勒比" },
  },
  kn: {
    emblem: "adf74b8810",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Caryl Phillips (born in Basseterre; counted here, as he is on no other portrait), the one writer from the country on the map, so one writer and that writer's book. The site has no Kittitian list
    writers: ["Caryl Phillips"],
    book: "a-state-of-independence",
    style: { en: "a homecoming at independence", zh: "独立之时的归乡" },
  },
  bz: {
    emblem: "7aa2611511",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Edgell (not on the author list), the one writer from the country on the map, so one writer and that writer's book. Beka Lamb is 1 on the Belizean list
    writers: ["Zee Edgell"],
    book: "beka-lamb",
    style: { en: "a girl in Belize City on the road to independence", zh: "走向独立时伯利兹城的女孩" },
  },
  kh: {
    emblem: "a9681d0afc",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Loung Ung (not on the author list), the one writer from the country on the map, so one writer and that writer's book (Malraux and Duras count for France). First They Killed My Father is the table's best
    writers: ["Loung Ung"],
    book: "first-they-killed-my-father",
    style: { en: "a childhood under the Khmer Rouge", zh: "红色高棉治下的童年" },
  },
  tl: {
    emblem: "89eaa08965",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Cardoso (not on the author list), the one writer from the country on the map, so one writer and that writer's book. The Crossing is his book on the map
    writers: ["Luís Cardoso"],
    book: "the-crossing-cardoso",
    style: { en: "a memoir of Timor under the Portuguese and after", zh: "葡属时期及其后的帝汶回忆录" },
  },
  gq: {
    emblem: "1fa6eb77ba",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Ávila Laurel (not on the author list), the one writer from the country on the map, so one writer and that writer's book. By Night the Mountain Burns is his book on the map
    writers: ["Juan Tomás Ávila Laurel"],
    book: "by-night-the-mountain-burns",
    style: { en: "a childhood on the island of Annobón", zh: "安诺本岛上的童年" },
  },
  bj: {
    emblem: "8a3d49125f",
    // ranks: batch 10 (12-05; the reader asked 12-05 to carry on with the countries still without a portrait): author list and national lists read 12-05 in a browser, src_1205/portraits_batch10_1205.txt: Hazoumé (not on the author list), the one writer from the country on the map, so one writer and that writer's book (Chatwin counts for England). Doguicimi is his book on the map
    writers: ["Paul Hazoumé"],
    book: "doguicimi",
    style: { en: "the historical novel of the kingdom of Dahomey", zh: "达荷美王国的历史小说" },
  },
  la: {
    emblem: "569ccf6da5",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Pang Kham: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Pang Kham"],
    book: "sang-sinxay",
    style: { en: "the Lao epic of the hero Sinxay", zh: "老挝英雄信赛史诗" },
  },
  tj: {
    emblem: "84d4a78f63",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Rudaki: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (born near Panjakent; counted here, as he is on no other portrait; Volos counts for Russia)
    writers: ["Rudaki"],
    book: "rudaki-poems",
    style: { en: "the father of Persian poetry", zh: "波斯诗歌之父" },
  },
  hn: {
    emblem: "cc3f175c2f",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Ramón Amaya Amador: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Ramón Amaya Amador"],
    book: "prision-verde",
    style: { en: "the banana plantation novel of the north coast", zh: "北海岸的香蕉种植园小说" },
  },
  na: {
    emblem: "d685a9ff87",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Neshani Andreas: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Neshani Andreas"],
    book: "purple-violet-oshaantu",
    style: { en: "village women's lives in the north", zh: "北方村庄的女性生活" },
  },
  ae: {
    emblem: "784c24cec9",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: not on the author list and the Emirati list's one book (Abu Al-Rish) is not on the map; Gargash and Unnikrishnan (grew up in Abu Dhabi; counted here, as he is on no other portrait) by the table. Book: Temporary People (0 points each; Goodreads 1096 to 863)
    writers: ["Maha Gargash", "Deepak Unnikrishnan"],
    book: "temporary-people",
    style: { en: "a pearl-diving village in the 1950s · the guest workers of the Gulf", zh: "1950 年代的采珠村 · 海湾的外来劳工" },
  },
  bt: {
    emblem: "3d4f96f40c",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Kunzang Choden: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Kunzang Choden"],
    book: "circle-of-karma",
    style: { en: "a woman's journey through Bhutan and India", zh: "一个女子穿行于不丹与印度" },
  },
  kp: {
    emblem: "aebe0fd303",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Hyeonseo Lee: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (Hwang Sok-yong counts for South Korea)
    writers: ["Hyeonseo Lee"],
    book: "girl-with-seven-names",
    style: { en: "the memoir of an escape from the North", zh: "逃离朝鲜的回忆录" },
  },
  pg: {
    emblem: "cacc4803d8",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Vincent Eri: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Vincent Eri"],
    book: "crocodile-eri",
    style: { en: "the first novel by a Papua New Guinean", zh: "第一部巴布亚新几内亚人写的小说" },
  },
  fj: {
    emblem: "a375e94934",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Satendra Nandan: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Satendra Nandan"],
    book: "wounded-sea-nandan",
    style: { en: "an Indo-Fijian boyhood and the coups", zh: "印度裔斐济人的童年与政变" },
  },
  sb: {
    emblem: "12a34b41a7",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: John Saunana: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["John Saunana"],
    book: "the-alternative-saunana",
    style: { en: "the first Solomon Islands novel", zh: "第一部所罗门群岛小说" },
  },
  lr: {
    emblem: "65e9b4d064",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Helene Cooper: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (Liberian-American; counted here, as she is on no other portrait)
    writers: ["Helene Cooper"],
    book: "the-house-at-sugar-beach",
    style: { en: "a Monrovia childhood and the coup of 1980", zh: "蒙罗维亚的童年与 1980 年政变" },
  },
  to: {
    emblem: "f4fad09083",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Epeli Hauʻofa: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (Tongan, born in Papua; counted here)
    writers: ["Epeli Hauʻofa"],
    book: "tales-of-the-tikongs",
    style: { en: "a satire of a small Pacific kingdom", zh: "南太平洋小王国的讽刺故事" },
  },
  bi: {
    emblem: "d350f629a1",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Gaël Faye: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (French and Rwandan, born in Bujumbura; counted here, as he is on no other portrait)
    writers: ["Gaël Faye"],
    book: "small-country",
    style: { en: "a childhood in Bujumbura before the war", zh: "战前布琼布拉的童年" },
  },
  ne: {
    emblem: "1fef0468c8",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Abdoulaye Mamani: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Abdoulaye Mamani"],
    book: "sarraounia",
    style: { en: "the queen who stood against a French column", zh: "抵抗法国纵队的女王" },
  },
  bf: {
    emblem: "ec52f41b20",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Nazi Boni: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Nazi Boni"],
    book: "crepuscule-des-temps-anciens",
    style: { en: "the first Burkinabé novel, the Bwa world before the colony", zh: "第一部布基纳法索小说，殖民前的布瓦人世界" },
  },
  cf: {
    emblem: "d630a8949a",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Étienne Goyémidé: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (Maran counts for French Guiana, not here)
    writers: ["Étienne Goyémidé"],
    book: "le-silence-de-la-foret",
    style: { en: "a schools inspector who goes to live with the forest people", zh: "走进森林民族生活的督学" },
  },
  mr: {
    emblem: "bcb437929a",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Mbarek Ould Beyrouk: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Mbarek Ould Beyrouk"],
    book: "the-desert-and-the-drum",
    style: { en: "a nomad girl's flight from the desert", zh: "游牧少女逃离沙漠" },
  },
  gw: {
    emblem: "f2a798178f",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Abdulai Sila: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Abdulai Sila"],
    book: "the-ultimate-tragedy",
    style: { en: "a servant girl in colonial Bissau", zh: "殖民时期比绍的女佣" },
  },
  km: {
    emblem: "4ab18edd94",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Ali Zamir: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Ali Zamir"],
    book: "a-girl-called-eel",
    style: { en: "a girl's one-sentence monologue in Anjouan", zh: "昂儒昂岛一个女孩一句到底的独白" },
  },
  li: {
    emblem: "a5abc2cefe",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Benjamin Quaderer: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Benjamin Quaderer"],
    book: "fur-immer-die-alpen",
    style: { en: "the con man behind the bank-data affair", zh: "银行数据风波背后的骗子" },
  },
  ad: {
    emblem: "9ca4f8bb39",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Antoni Morell: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Antoni Morell"],
    book: "boris-i-rei-dandorra",
    style: { en: "the adventurer who made himself king of Andorra", zh: "自封为安道尔国王的冒险家" },
  },
  sz: {
    emblem: "975fffc5b6",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: Sarah Mkhonza: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book
    writers: ["Sarah Mkhonza"],
    book: "weeding-the-flowerbeds",
    style: { en: "a memoir of school and dissent in Eswatini", zh: "斯威士兰的求学与异见回忆录" },
  },
  vc: {
    emblem: "07e109ccfc",
    // ranks: batch 11 (12-05; the reader asked 12-05 for the countries that have a writer of their own on the map): author list and national lists read 12-05 in a browser, src_1205/portraits_batch11_1205.txt: H. Nigel Thomas: not on the author list and no book of the national list is on the map; the one writer from the country on the map, so one writer and that writer's book (born in St Vincent, writes in Canada; counted here, as he is on no other portrait)
    writers: ["H. Nigel Thomas"],
    book: "spirits-in-the-dark",
    style: { en: "faith and selfhood on a Caribbean island", zh: "加勒比岛上的信仰与自我" },
  },
};
