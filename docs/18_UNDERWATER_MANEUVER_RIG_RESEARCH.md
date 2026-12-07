# Penguen su altı hareketleri, kaçış manevraları ve rig planı
Tarih: 2026-12-07. Durum: PLAN, kullanıcı araştırmanın ve önceki yanıtın tamamının saklanmasını istedi. Owner: physics/art/animation/network. Bağımlılıklar: 02_CHARACTER_PHYSICS, 06_OCEAN, 07_AI, 11_MOBILE_UI, 13_ARCHITECTURE, 14_PERFORMANCE. Uygulama P06/P07, rig hazırlığı karakter modelleme sırasında.
## Önceki araştırma ve planın tam metinsel kaydı
Penguenler su altında yalnızca kanatlarını çırparak yön değiştirmiyor. Boyunlarını, gövdelerini, kuyruklarını ve perdeli ayaklarını da koordineli şekilde kullanıyorlar.
Dolayısıyla Blender'da sadece kanatları hareket eden, gövdesi tamamen sert bir penguen yaparsak gerçekçi kaçış manevraları elde edemeyiz.

### 1. Gerçek penguen nasıl dönüş yapıyor?
2022 yılında Journal of Experimental Biology dergisinde yayımlanan üç boyutlu hareket analizinde Gentoo penguenlerinin dönüş mekanizması incelenmiş.
Araştırmada şu davranışlar gözlemlenmiş:
- Penguen gövdesini yana yatırıyor ve karnını dönüşün iç tarafına yöneltiyor.
- Sağ ve sol kanat farklı açılarda hareket ediyor.
- Kanatların yukarı vuruşu yön değiştirmeye yardımcı oluyor.
- Aşağı vuruş ise ileri doğru yeniden hızlanmasını sağlıyor.
- Kanat çırpmadan süzülerek de dönüş yapabiliyor.
Bu, iki kanadın animasyonunu her zaman birbirinin aynısı yapmamamız gerektiği anlamına geliyor.

### 2. Keskin kaçış manevraları
1985 yılında Humboldt penguenleri üzerinde yapılan yüksek hızlı kamera analizinde, en keskin beş dönüşün ortalama dönüş yarıçapı sadece 14 santimetre, yani vücut uzunluklarının %24'ü olarak ölçülmüş.
Bu dönüşlerde gövde esnemesi, gaga, kuyruk, ayaklar ve kanatlar birlikte kullanılmış.
Temsili üstten rota: ileri yüzme → kavis başlangıcı → keskin dönüş → yeni yön. Gerçek hareket kaydının birebir kopyası değildir.
Bu ölçüm imparator penguenine değil, Humboldt penguenine ait. Ancak oyunumuzda ne kadar çevik bir hareket sistemi tasarlayabileceğimize dair iyi bir referans.

### 3. Ani hızlanma ve buz üzerine sıçrama
İmparator penguenlerinin yatay yüzme ve dalış hızları yaklaşık 2 m/s civarındayken, hızlı yükselme sırasında yaklaşık 5,3 m/s ortalama hız gözlemlenmiş.
Araştırmacılar, tüylerin arasındaki havanın kabarcıklar halinde salınarak su direncini azaltabileceğini öne sürüyor. Bu mekanizmanın açıklaması bilimsel bir hipotezdir.
Oyunumuzda bunu buzun üzerine sıçrama, son anda foktan kurtulma ve kısa süreli hızlanma mekaniğine dönüştürebiliriz.

### 4. Vücut bölgeleri nasıl hareket ediyor?
| Bölge | Su altındaki görevi |
|---|---|
| Boyun | Yönelme, hedefe uzanma |
| Baş | Av takibi ve çevre kontrolü |
| Omurga | Kontrollü gövde bükülmesi |
| Omuz | Kanat çırpma ve döndürme |
| Kanat | İtiş, yön değiştirme ve sınırlı esneme |
| Perdeli ayaklar | Dümen görevi ve frenleme |
| Kuyruk | Yön kontrolüne yardımcı olma |

2021 yılındaki bir araştırma, kanatların yüzme sırasında sınırlı biçimde bükülmesinin itiş performansına katkı sağladığını da gösteriyor. Kanatları tamamen sert birer plaka olarak tasarlamamalıyız.

### 5. Blender'daki modelimizin kemik yapısı
Önerilen temel rig: oyun iskeleti, anatomik kemiklerin birebir kopyası değildir. Kuyruk ve kese yardımcı kemikleri ayrıca eklenir.
- Omurga: 3 kemik.
- Boyun: 2 kemik.
- Baş: 1 kemik.
- Kanatlar: Her birinde 3 kemik.
- Kuyruk: 2 kemik.
- Bacaklar ve ayaklar: Her birinde 3 kemik.
- Alt gaga: 1 kemik.
- Kuluçka kesesi: 3 yardımcı kemik ve Shape Key.
- Root ve pelvis: 2 kemik.

Toplamda yaklaşık 26 kemiklik bir başlangıç rig'i. Gözler ve parmaklar için gerekirse ekleme yaparız.
Temsili rig hiyerarşisi:
```mermaid
graph TD
Root --> Pelvis
Pelvis --> Spine1 --> Spine2 --> Spine3 --> Neck1 --> Neck2 --> Head --> Jaw
Spine3 --> WingL1 --> WingL2 --> WingL3
Spine3 --> WingR1 --> WingR2 --> WingR3
Pelvis --> Tail1 --> Tail2
Pelvis --> LegL1 --> LegL2 --> FootL
Pelvis --> LegR1 --> LegR2 --> FootR
Pelvis --> PouchL
Pelvis --> PouchC
Pelvis --> PouchR
```

### 6. Oyuna ekleyeceğimiz manevralar
| Manevra | Açıklama / önceki şemaların metinsel karşılığı |
|---|---|
| Sharp Turn — Keskin dönüş | Gövde yana yatar, kanatlar farklı hareket eder ve rota hızla değişir. İleri rota kavisle yeni yöne döner. |
| Zigzag Dodge — Zigzag kaçış | Art arda sağ ve sol manevralarla yırtıcının saldırısından sıyrılma. S biçiminde rota. |
| Dive Dodge — Ani dalış | Baş aşağı yönelir, gövde takip eder ve penguen saldırı hattının altına iner. Yatay rotadan aşağı eğim. |
| Ice Exit — Buz üzerine sıçrama | Su altında hız kazanarak yüzeyden çıkma ve buz üzerine atlama. Yükselen ve su yüzeyini aşan yay. |
| Hydro Brake — Su altında frenleme | Kanat ve ayak açılarını değiştirerek hızlı yavaşlama. İleri rota giderek yavaşlar. |

Bunlar gerçek davranışlardan esinlenen oyun mekanikleri olacak; süreleri, dönüş açıları ve hızları oyun testlerinde ayarlanacak.
Godot'ta hazır animasyonlarla prosedürel kemik hareketlerini birleştirebiliriz. Böylece oyuncunun joystick hareketine göre gövde anlık olarak eğilir, kanatlar asimetrik çalışır ve her kaçış aynı animasyonun tekrarından ibaret olmaz. Tam akışkan simülasyonu yapmamıza da gerek kalmaz.

### 7. Şu anki modelimizi değiştirmeli miyiz?
Henüz hayır. Mevcut 956 üçgenlik gövdemizi koruyalım.
Gövde halkalarımız kemiklerle bükülmeye uygun bir başlangıç sağlıyor. Ancak gerçek esneme kalitesini Weight Paint ve animasyon testinden sonra anlayacağız.
Özellikle kanatları modellerken omuz, orta bölüm ve uç arasında yeterli topoloji bırakacağız. Bütün penguene Subdivision uygulamak yerine yalnızca deformasyon sırasında sorun çıkan bölgeleri yoğunlaştıracağız.
Karada sakar, okyanusta savaş uçağı gibi çevik bir penguen istiyoruz. İki hareket sistemi arasındaki bu fark oyunun en tatmin edici özelliklerinden biri olabilir.

## Doğrulanabilir bilimsel kaynaklar ve ayrımlar
- Harada vd. (2022), Kinematic and hydrodynamic analyses of turning manoeuvres in penguins: body banking and wing upstroke generate centripetal force. https://pubmed.ncbi.nlm.nih.gov/36408785/ ; https://doi.org/10.1242/jeb.244124 . Gentoo; outward banking, karın iç tarafa dönük; yukarı vuruşta ventral kuvvet merkezcil kuvvet olarak kullanılır. Kanat vuruşu ve bank açısı hareket modeline girdi, imparator için ölçülmüş parametre değildir.
- Hui (1985), Maneuverability of the Humboldt penguin (Spheniscus humboldti) during swimming. https://pubs.usgs.gov/publication/1007505 ; https://doi.org/10.1139/z85-318 . En keskin beş dönüş ortalama 0.14 m, 0.24 gövde uzunluğu; kanat vuruşu, gaga, ayak, kuyruk, gövde esnemesi. Maksimum dönüş hızı 10.05 rad/s; oyun hızı olarak doğrudan alınmaz.
- Davenport vd. (2011), Drag reduction by air release promotes fast ascent in jumping emperor penguins—a novel hypothesis. https://orbit.dtu.dk/en/publications/drag-reduction-by-air-release-promotes-fast-ascent-in-jumping-emp/ . Yatay/iniş ~2 m/s; sıçrama öncesi yükselme 5.3 ± 1.01 m/s. Hava yağlaması hipotezdir, kanıtlanmış kesin mekanizma diye sunulmaz.
- Harada vd. (2021), Kinematics and hydrodynamics analyses of swimming penguins: wing bending improves propulsion performance. https://pubmed.ncbi.nlm.nih.gov/34553753/ ; https://doi.org/10.1242/jeb.242140 . Kanat esnekliği ve itiş analizi; ileri yüzüşte iki vuruş fazı da ileri ivmelenme üretebilir. Önceki açıklamadaki aşağı vuruşun hızlandırması, yukarı vuruşun asla itiş üretmediği anlamına gelmez.
- Ayak/kuyruk frenleme, boyun ve omurga işlevlerinin tabloda verilen dağılımı oyun tasarımına yönelik yorumdur; her biri için imparator penguenine özgü nicel doğrulama yapılmış değildir.
- Önceki rig sayımı düzeltmesi: listelenen kalemlerin toplamı 25 değil, 26'dır (3+2+1+6+2+6+1+3+2=26). Rig sayısı hedef değil, deformasyon testiyle kesinleşir.

## Video referansları
- BBC Earth, Can this daring penguin outrun a leopard seal TWICE? https://www.youtube.com/watch?v=rZvbUGxNJbM
- BBC America, Leopard Seal Vs. Penguin (aynı belgesel). https://www.youtube.com/watch?v=c3L9-ZmDg8s
- Wildlife Conservation Society, erkek Gentoo üzerine takılan kamera; sardalya avında dalış ve kıvraklık (fok kovalamacası değil): https://newsroom.wcs.org/News-Releases/articleType/ArticleView/articleId/17134/categoryId/168/Penguin-Takes-Astounding-Selfie-Video-of-its-Diving-and-Feeding-Activity-English-and-Spanish.aspx
- Adélie penguen kamerası avlanma: https://www.theguardian.com/science/video/2013/jan/21/penguin-cam-hunting-antarctica-video
- Journeys with Emperors, Weddell foku ve imparator pengueni su altı takip örneği; sayfa arama sonucunda bulundu, video oynatma doğrulanmadı: https://www.chicagomanual.com/sites/kooyman-mastro/index.html
- Gerçek penguene takılmış kameradan leopar foku kovalamacası doğrulanmadı. Video referansları inceleme içindir; medya kopyalanmaz.

## Agentic engineering görevleri (öneri, henüz kod/ölçüm yok)
- RIG-01: 956 tris gövde baseline, modelin gerçek dosyasını al, kemik isimleri/hiyerarşisi ve deformasyon bölgeleri. Boyun, omurga, kanat, kese weight paint; dönüş, yüzme ve yumurta taşıma test pozu. Tüm modele subdivision yok; yalnızca gerekirse lokal yoğunlaştırma. Rig ve glTF dışa aktarım doğrulaması.
- P06-M01: kontrollü 3B yüzme, momentum, su direnci, kaldırma kuvveti; hız/ivme, bank/pitch/yaw ayrı tuning. Sınırlı kuvvet, NaN koruması.
- P06-M02: beş manevranın input ve durum geçişleri; otomatik teleport değil, sürekli fizik rotası. Asimetrik kanat animasyonu, prosedürel gövde/baş/ayak/kuyruk; Godot AnimationTree/Skeleton3D çözümü spike.
- P07-M01: fok AI pusu, takip, yön değiştirme, saldırı ve vazgeçme; kaçış oyuncu becerisine bağlı, co-op ağ otoritesi korunur.
- QA-M01: aynı rota/cihazda dönüş yarıçapı, hız, fren mesafesi, animasyon deformasyonu, input gecikmesi, kare süreleri ve iki istemci senkronizasyonu; 60 FPS hedefi, gerçek cihaz kanıtı gerekli. Gerçek tür değerleri sadece referans; oynanış eşikleri testle seçilir. NOT_MEASURED.
- Önceki yanıtın görsel şemaları burada metinsel karşılıkları ve rig Mermaid diyagramı ile arşivlendi; özgün sohbet SVG/harici fotoğrafları dosyaya kopyalanmadı.
