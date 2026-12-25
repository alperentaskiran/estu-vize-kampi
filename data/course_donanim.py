"""BTP239 — Bilgisayar Donanımı: bilgisayarın tanımı, tarihçesi, sınıflandırılması, sayı sistemleri;
kasa, güç kaynağı ve UPS; anakart (form faktörü, yonga seti, veri yolları, portlar, IRQ/DMA);
işlemci (bileşenler, Von Neumann / Harvard, CISC / RISC, komut döngüsü, işlemci özellikleri, adresleme, yollar, pipeline, soğutma);
bellek düzeni (hiyerarşi, önbellek, SRAM/DRAM ve DDR nesilleri) ve bellekler (RAM zamanlama, parite/ECC, kalıcı RAM, ROM ailesi, sanal bellek).

Kaynaklar: BTP239_Hafta01.pdf, btp239_h1_donusumler.pdf (font kodlaması bozuk; slaytlar görsel olarak okundu),
BTP239_Hafta02.pdf, BTP239_Hafta03.pdf, btp239_Islemci.pdf, btp239_islemci_farklı_ozellikler.pdf,
btp239_bellek_duzeni.pdf, BTP239_Bellekler.pdf (görsel slaytlar ayrıca okundu).
Final dönemi eklemeleri: BTP239_Disk_Arabirimleri_RAID_NAS.pdf.
"""

COURSE = {
    "id": "donanim",
    "name": "BTP239 · Bilgisayar Donanımı",
    "short": "BTP239",
    "icon": "🧮",
    "color": "#a78bfa",
    "teacher": "",
    "sources": ["BTP239_Hafta01.pdf", "btp239_h1_donusumler.pdf", "BTP239_Hafta02.pdf", "BTP239_Hafta03.pdf",
                "btp239_Islemci.pdf", "btp239_islemci_farklı_ozellikler.pdf", "btp239_bellek_duzeni.pdf", "BTP239_Bellekler.pdf",
                "BTP239_Disk_Arabirimleri_RAID_NAS.pdf"],
    "weeks": [
        {
            "id": "dn-h1",
            "title": "1. Hafta — Bilgisayarın Tanımı, Tarihçesi ve Sınıflandırılması",
            "sources": ["BTP239_Hafta01.pdf"],
            "summary": """
**Bilgisayar:** veriyi alan, işleyen, saklayan ve sonuç üreten elektronik cihaz; komutları (programları) otomatik yerine getirir.
**Girdi → İşlem → Çıktı → Saklama** döngüsüyle çalışır; saat sinyaliyle senkronize, **ikili (0/1)** sistem üzerine kurulu.
Temel özellikleri: hız, doğruluk, saklama kapasitesi, otomasyon. **Kendi başına karar vermez.**

* **Veri:** işlenmemiş ham bilgi (sayı, metin, görüntü, ses) — örn. sınıftaki notlar · **Bilgi:** işlenmiş, anlam kazanmış veri — "Sınıfın ortalaması 72"
* **Donanım:** fiziksel, aşınır/bozulur/değiştirilir · **Yazılım:** komutlar bütünü, kopyalanır/güncellenir
* Temel bileşenler: CPU (beyin), RAM (geçici çalışma alanı), HDD/SSD (kalıcı), anakart, **PSU** (güç kaynağı), G/Ç birimleri
* Avantajlar: hız, doğruluk, saklama, otomasyon, iletişim, ekonomiklik · Sınırlılıklar: programsız çalışamaz, sezgi/etik yok, elektriğe bağımlı,
  arızaya/siber saldırıya açık, **GIGO ilkesi (Garbage In, Garbage Out — çöp girerse çöp çıkar)**

**Tarihçe:**
* **Abaküs** (MÖ 3000) — bilinen ilk hesap aracı, boncuklarla toplama/çıkarma, mekanik ve elle
* **1642 Blaise Pascal – Pascaline:** dişlilerle çalışan ilk mekanik hesap makinesi, **sadece toplama-çıkarma**
* **1671 Leibniz Çarkı:** **çarpma ve bölme** de yapabiliyordu; ikili sayı sistemi üzerine çalıştı
* **1837 Babbage – Analitik Makine:** delikli kartla programlanabilir ilk tasarım (ALU, bellek, G/Ç öngörülüyordu); **Ada Lovelace** ilk algoritmalar → "dünyanın ilk programcısı"
* **1890 Hollerith:** delikli kartlarla nüfus sayımı **8 yıldan 1 yıla** indi → IBM; delikli kartlar 1970'lere kadar kullanıldı
* **1941 Konrad Zuse – Z3** (Almanya): ilk programlanabilir **elektromekanik** bilgisayar, **röle** kullandı
* **1944 Howard Aiken – MARK I** (ABD): 17 m, 4,5 ton, saniyede ~3 toplama
* **1945 ENIAC:** ilk genel amaçlı elektronik bilgisayar; **17.468 vakum tüpü**, ~27 ton, 167 m², saniyede 5.000 toplama, ~150 kW; balistik hesaplar
* **1945 John von Neumann – saklı program kavramı:** program da veri gibi bellekte tutulur; **EDVAC (1951)** ilk saklı programlı bilgisayar;
  **5 birim: Giriş, Çıkış, Bellek, ALU, Kontrol Birimi**; bugünkü bilgisayarlar hâlâ bu mimariyi kullanır

**Kuşaklar:** 1. (1940–56) vakum tüpü, makine dili, delikli kart; ENIAC, EDVAC, UNIVAC · 2. (1956–63) transistör, COBOL/FORTRAN; IBM 1401, IBM 7090 ·
3. (1964–71) entegre devre, **işletim sistemleri ortaya çıktı**, klavye/monitör standart; IBM System/360, PDP-8 ·
4. (1971–günümüz) mikroişlemci; **Intel 4004 ilk ticari mikroişlemci**, 1981 IBM PC, 1984 Apple Macintosh, GUI/fare/internet ·
5. (günümüz–) yapay zekâ, **kuantum (qubit)**, biyo/DNA bilgisayarlar (araştırma aşamasında).
Enerji/hız: 1. kuşak oda boyutu, 150 kW, 5.000 işlem/s · 2. dolap, 10 kW, 100.000 · 3. masa, 1 kW, 1.000.000 · 4. el boyutu, 50 W, milyarlarca.

**Moore Yasası** (Gordon Moore, 1965, Intel kurucularından): çip üzerindeki transistör sayısı **her 2 yılda ikiye katlanır**; 50+ yıl geçerli kaldı, artık fiziksel sınırlara (5 nm altı) yaklaşıldı.

**Türkiye'de bilgisayar:** **1960 Karayolları Genel Müdürlüğü** (ilk bilgisayar) · 1964 DİE · 1970'ler üniversiteler · 1980'ler PC · **1993 TÜBİTAK öncülüğünde internet** · 2000'ler evler/okullar · 2010'lar mobil.

**Sınıflandırma:**
* **Büyüklük/kapasite:** Süper (en hızlı, paralel binlerce işlemci; hava tahmini, nükleer simülasyon, YZ eğitimi; *Frontier, Fugaku, Summit*) ·
  **Mainframe** (bankalar, sigorta, devlet; binlerce kullanıcı, 7/24; *IBM z Series, Fujitsu BS2000*) · Mini (orta ölçek, departman sunucusu; yerini bulut aldı) ·
  Mikro/kişisel (tek kullanıcı; masaüstü, dizüstü, tablet, telefon) · **Gömülü** (mikrodenetleyici, tek iş; çamaşır makinesi, mikrodalga, otomobil ECU, ATM)
* **Kullanım amacı:** genel amaçlı (yazılım yükleyerek işlev değişir) / özel amaçlı (ATM, navigasyon, tıbbi görüntüleme; yazılımı genelde değiştirilemez)
* **Veri işleme:** **Analog** (sürekli fiziksel büyüklük — termometre, eski uçak göstergesi) · **Dijital** (0/1, günümüz) · **Hibrit** (yoğun bakım monitörü, bazı simülatörler)
* **Fiziksel yapı:** masaüstü, dizüstü, tablet, akıllı telefon, sunucu, iş istasyonu. Aynı bilgisayar birden fazla gruba girebilir.
""",
            "concepts": [
                ("GIGO", "Garbage In, Garbage Out — yanlış girdi yanlış çıktı üretir."),
                ("Saklı program", "von Neumann: program da veri gibi bellekte tutulur (EDVAC, 1951)."),
                ("Moore Yasası", "Transistör sayısı her 2 yılda ikiye katlanır (1965)."),
                ("Mainframe", "Bankalarda binlerce kullanıcıya 7/24 hizmet veren ana çerçeve bilgisayar."),
                ("Gömülü sistem", "Başka cihazın içinde, tek işe adanmış, mikrodenetleyicili bilgisayar."),
                ("Hibrit bilgisayar", "Analog + dijital; yoğun bakım monitörü."),
            ],
            "must": [
                "Pascaline 1642 (toplama-çıkarma) vs Leibniz 1671 (çarpma-bölme)",
                "Z3 1941 röle · MARK I 1944 · ENIAC 1945 (17.468 tüp)",
                "Von Neumann: saklı program, EDVAC 1951, 5 birim",
                "Kuşak ↔ teknoloji ↔ örnek eşleştirmesi",
                "Moore Yasası = 2 yılda 2 kat",
                "Türkiye: 1960 Karayolları, 1993 internet",
                "Süper / mainframe / mini / mikro / gömülü örnekleri; analog-dijital-hibrit örnekleri",
            ],
            "cheat": [
                {"title": "Sınıflandırma kriterleri", "columns": ["Kriter", "Gruplar", "Örnek"], "rows": [
                    ["Büyüklük", "Süper · Mainframe · Mini · Mikro · Gömülü", "Fugaku · IBM z · departman sunucusu · laptop · ECU"],
                    ["Amaç", "Genel · Özel", "Ofis PC · ATM"], ["Veri işleme", "Analog · Dijital · Hibrit", "Termometre · PC · yoğun bakım monitörü"],
                    ["Fiziksel yapı", "Masaüstü · dizüstü · tablet · telefon · sunucu · iş istasyonu", "—"]]},
                {"title": "Kuşak karşılaştırma", "columns": ["Kuşak", "Boyut / Enerji", "Hız"], "rows": [
                    ["1", "Oda / 150 kW", "5.000 işlem/s"], ["2", "Dolap / 10 kW", "100.000 işlem/s"], ["3", "Masa / 1 kW", "1.000.000 işlem/s"],
                    ["4", "El / 50 W", "Milyarlarca işlem/s"], ["5", "Çip (potansiyel)", "Kuantum üstünlüğü"]]},
            ],
            "images": [],
            "templates": [],
        },
        {
            "id": "dn-h1b",
            "title": "1. Hafta (Ek) — Sayı Sistemleri ve Dönüşümler",
            "sources": ["btp239_h1_donusumler.pdf"],
            "summary": """
**Bilgisayar:** aritmetik (+, −, ×, ÷), mantıksal (<, >, =, VE, VEYA, ÖZEL-VEYA) işlemler; hızlı, hatasız; donanım + yazılım.
Örnek: klavyede **F** → ASCII (onluk) **70** → ikilik **1000110**.

**ASCII** (American Standard Code for Information Interchange): alfabetik/sayısal olmayan bilgiyi temsil eder. Standart tablo **0–127**, genişletilmiş **128–255**.

**Sayı sistemleri:** İkilik (2) · Sekizlik/Oktal (8: 0–7) · Onluk/Desimal (10) · Onaltılık/Heksadesimal (16: 0–9, A=10 … F=15).
**BIT** = BInary digiT, en küçük bellek birimi. **4 bit = 1 Nibble**, **8 bit = 1 Byte**, 1 KB = 1024 B = 2¹⁰ B, 1 MB = 2²⁰, 1 GB = 2³⁰, 1 TB = 2⁴⁰, PB 2⁵⁰, EB 2⁶⁰, ZB 2⁷⁰, YB 2⁸⁰.
Basamak ağırlıkları 2ⁿ⁻¹ … 2¹, 2⁰. En soldaki **MSB** (Most Significant Bit), en sağdaki **LSB** (Least Significant Bit).

**Yöntemler:**
1. **X tabanı → Onluk:** her basamak × taban^konum, topla. (10101)₂ = 16+0+4+0+1 = **21** · (403)₈ = 4·64+0+3 = **259** · (B03)₁₆ = 11·256+0+3 = **2819**
2. **Onluk → X tabanı:** sürekli tabana böl, kalanları **aşağıdan yukarı** (son bölüm MSB) oku. 37 → (100101)₂ · 67 → (103)₈ · 97 → (61)₁₆
3. **Sekizlik ↔ İkilik:** her basamak **3 bit**. (723)₈ = 111 010 011 · (100 101 011 110)₂ = (4536)₈ (sağdan 3'lü grupla, solu 0 ile tamamla)
4. **Onaltılık ↔ İkilik:** her basamak **4 bit**. (BE04)₁₆ = 1011 1110 0000 0100 · (11 1101 0101 1111)₂ → 0011 1101 0101 1111 = **(3D5F)₁₆**

**Slaytlardaki boş örneklerin çözümleri:** (110110)₂ = **54** · 192 = (11000000)₂ = (300)₈ = (C0)₁₆ · (24301)₈ = **10433** · (4056)₈ = (100000101110)₂ ·
(01111000011101110)₂ = (170356)₈ · (FA1B)₁₆ = **64027** · (C75F2)₁₆ = (11000111010111110010)₂ · (1000000010100011)₂ = **(80A3)₁₆**.

**Örnek sorular:** "Bilgisayar Donanımı" (boşluk dahil **19 karakter**) → ASCII'de karakter başına 1 bayt → **19 bayt = 152 bit**.
132 → 1 bayt yeter (0–255) · 67256 → 2 bayt yetmez (en çok 65535) → **3 bayt**.
""",
            "concepts": [
                ("Nibble", "4 bit."), ("Byte", "8 bit; bir karakteri temsil eder (ASCII)."),
                ("MSB / LSB", "En değerli (en sol) / en az değerli (en sağ) bit."),
                ("ASCII", "Standart 0–127, genişletilmiş 128–255 kod tablosu."),
                ("Oktal ↔ ikilik", "Her sekizlik basamak 3 bit."), ("Hex ↔ ikilik", "Her onaltılık basamak 4 bit."),
            ],
            "must": [
                "Bölme yönteminde kalanlar aşağıdan yukarı okunur (ilk kalan LSB)",
                "Oktal 3 bit, hex 4 bit grupla — sağdan başla, solu 0 ile doldur",
                "1 KB = 1024 B = 2¹⁰ B; 4 bit = nibble",
                "'F' = 70 = 1000110",
                "Kaç bayt? 1 bayt ≤ 255, 2 bayt ≤ 65535, 3 bayt ≤ 16.777.215",
            ],
            "cheat": [
                {"title": "Hızlı dönüşüm tablosu", "columns": ["Onluk", "İkilik", "Oktal", "Hex"], "rows": [
                    [str(i), format(i, "04b"), format(i, "o"), format(i, "X")] for i in range(16)]},
                {"title": "Birimler", "columns": ["Birim", "Değer"], "rows": [
                    ["Nibble", "4 bit"], ["Byte", "8 bit"], ["KB", "2¹⁰ B = 1024 B"], ["MB", "2²⁰ B"], ["GB", "2³⁰ B"], ["TB", "2⁴⁰ B"],
                    ["PB", "2⁵⁰ B"], ["EB", "2⁶⁰ B"], ["ZB", "2⁷⁰ B"], ["YB", "2⁸⁰ B"]]},
            ],
            "images": [],
            "templates": ["c_taban_donusum"],
        },
        {
            "id": "dn-h2",
            "title": "2. Hafta — Donanımın Tanımı ve Yapısı, Kasa, Güç Kaynağı (PSU) ve UPS",
            "sources": ["BTP239_Hafta02.pdf"],
            "summary": """
**Donanım:** bilgisayarı oluşturan **fiziksel parçaların tümü** — elle tutulur, gözle görülür. **İç donanım:** kasanın içindekiler · **Dış donanım:** kasanın dışındakiler.
**Yazılım:** bilgisayarı belirli işlevleri yerine getirmek üzere yöneten **kodlanmış komutlar dizisi**; donanıma "ne yapacağını" söyler; diğer adı **program**. Türleri: **uygulama** ve **sistem** yazılımları.
**Bilgisayar = Donanım + Yazılım.** Donanım bileşenleri: CPU · Giriş, Çıkış, Depolama birimleri · RAM, Kontrol Birimi, Aritmetik ve Mantıksal İşlem Birimi (ALU).
Şema: Donanım → **Ana birimler** (HDD, RAM, işlemci, ekran kartı, anakart, power supply) + **Çevre birimleri** (girdi / çıktı) · Yazılım → işletim sistemi (Windows, DOS, Unix, Linux, MacOS) + diğer (oyun, ofis, antivirüs…).

**CPU (işlemci):** en önemli parça, "bilgisayarın beyni". Üç temel işlem: **1)** ALU ile matematiksel ve mantıksal işlemler **2)** bellekteki verilerin yerlerini değiştirme **3)** komutlara göre hareket ve yeni görev başlatma.
İşlemci kodları **16'lık (heksadesimal)** yapıdadır → **makine kodu**; her işlemcide ayrı tanımlıdır. Program = işlemcide tanımlı kodların belirli bir mantıkla sıralanmasıyla oluşan komut blokları.
**Akıllı donanım:** kendine has işlemcisi olan donanım → ana işlemcinin yükünü hafifletir, zaman kazandırır.

**Giriş birimleri:** klavye, fare, (dokunmatik) ekran, disket/CD/DVD-ROM, tarayıcı, mikrofon, modem · **Çıkış:** ekran, yazıcı, **çizici (plotter)**, hoparlör, disket/CD/DVD ·
**Depolama:** sabit disk, disket, CD/DVD-ROM, flash disk (USB bellek), hafıza kartı, taşınabilir HDD.

**Kasa:** parçaları bir arada tutan metal/plastik kutu; **tozdan, darbeden ve elektromanyetik parazitten** korur.
İyi kasa: **genişletilebilirlik, sessiz çalışma, standartlara uyum ve kalite, montaj-bakım kolaylığı, yaralanmalara karşı önlem**.
Sınıflandırma: yerleşime göre (dikey/yatay) · büyüklüğe göre (full, mid, mini) · kullanım amacına göre (masaüstü, sunucu, rack-mount).
* **Full-tower:** dikey, **en büyük** PC kasası, **60–90 cm**, küçük sunucularda; ATX + MicroATX; en az 3, bazen 5 sabit disk yeri; yerde durması uygun.
* **Mid-tower:** dikey, orta boy, **50–60 cm**; ATX + MicroATX; esnek tasarım → **en sık tercih edilen**; full-tower'dan az sürücü bölmesi.
* **Mini-tower:** dikey, mid-tower'dan alçak ama biraz geniş; **MicroATX**; **terfi (upgrade) için iyi değil**, iç soğutması en düşük.
* **Masaüstü (desktop):** **yatay**, üzerine ekran konur, yer tasarrufu; gelişme kapasitesi kısıtlı; terfi planlanmayan hazır PC'ler.
* **Slim:** hem dikey hem yatay; genelde mid-tower büyüklüğünde; ince, şık, modern.
* **Sunucu kasası:** çok sayıda bölme ve genişleme yuvası, büyük, dikdörtgen değil **kare** biçimli.
* **Rack-mount:** büyük şirketlerde çok sayıda sunucu düşey rafta; boy **U (unit)** ile: **1U = 1,75 inç** (4U = 4 × 1,75 = **7 inç**); genişlik **her zaman 19 inç (48,3 cm)**.

**Sürücü bölmeleri:** harici (kasa dışından erişilir: disket, CD/DVD-ROM) ve dâhili (kasa açılır: sabit disk). İki boy: **3½ inç** (harici → disket, dâhili → **sabit disk**) ve
**5¼ inç** (eski 5¼ disket sürücülerinden kalma; bugün **CD/DVD-ROM optik sürücüler** için; 3½ HDD takmak için özel kafesler var).

**Güç kaynağı (PSU):** aslında güç *üretmez*; **gerilim düşürücü transformatör** gibi çalışır → **220 V AC**'yi düşük voltajlı **DC**'ye çevirir: **12 V, 5 V, 3,3 V**.
Tipler: **AT** (eski, anakartta **P8/P9**) · **ATX** (modern, tek **P1**; ATX, MicroATX, FlexATX). Ortak özellikler: güç bağlantısı (priz), anakart gücü, çevre birimi konnektörleri, **fan** (PSU'yu ve kasayı soğutur).
Kaliteyi belirleyen iki özellik: **güç değeri (Watt)** ve **konnektör tipi**. Piyasada **250–1800 W**; sıradan kullanıcıya **en az 400–500 W** güvenli.
Tipik değerler: AGP kart 20–30 W · PCI kart 5 W · Ethernet 4 W · RAM 25–30 W · disket 5 W · CD-ROM 10–25 W · HDD 5200 rpm 5–11 W · HDD 7200 rpm 5–15 W ·
Dual Core 65–100 W · Core 2 Quad 95–150 W · anakart 20–30 W.
**Yetersiz güç belirtileri:** POST tamamlanamaz (POST ekranında kalır) · POST biter ama OS yüklenmez · OS yüklenir ama yük binince **sürekli yeniden başlar**.

**Konnektörler:** anakarta → **P8/P9** (AT; **siyah kablolar yan yana** takılır, aksi hâlde **anakart yanabilir**; çıkıntı ters takmayı önler) ve **P1** (ATX; 5 V ve 12 V'a ek **3,3 V**; **20 pin → yeni sistemlerde 24 pin**).
Çevre birimlerine → **Molex** (5/12 V aygıtlar; çentikli, sertçe itilir; **sarı 12 V, kırmızı 5 V, siyah toprak**) · **SATA** (SATA diskler; **15 pin, L şekli**; yoksa Molex-SATA dönüştürücü) ·
**Mini** (3½ disket sürücü standardı; ters takıp bozmak kolay).

**UPS (kesintisiz güç kaynağı):** şebekedeki çöküntü, yükselme, ani değişim, harmonik gibi dalgalanmalara karşı korur **ve** kesinti sırasında enerji üreterek sistemin devamlılığını sağlar.
**3 bileşen:** **Akü** (kesintide besler) · **Dönüştürücü / İnvertör** (akünün **DC**'sini **AC**'ye çevirir) · **Şarj ünitesi** (220 V **AC**'yi akünün depolayacağı **DC**'ye çevirir).
Karakteristikler: **VA değeri** (sağlayabileceği en fazla güç; invertör kapasitesine ve nominal AC voltaja bağlı) · **çalışma (yedekleme) süresi** (bağlı cihazların çektiği güç, ortam sıcaklığı, şarj düzeyi, dönüşüm verimi) ·
**çıkış dalga şekli** (çoğunlukla sinüzoidal) · durum lambaları (normal / aşırı yük / aküde) · aşırı yük koruması (veya sadece sigorta) · **devreye girme zamanı 2–4 ms** (uzun olan tercih edilmez).
Alırken: topraklı priz, geniş voltaj aralığı, otomatik voltaj regülasyonu, aşırı yük ve kısa devre koruması, **cold start** (elektrik yokken aküden başlatma), anahtarlama süresi ~2 ms.
""",
            "concepts": [
                ("İç / dış donanım", "Kasanın içindeki / dışındaki fiziksel bileşenler."),
                ("Makine kodu", "İşlemciye özgü, heksadesimal yapıdaki komut kodları."),
                ("Akıllı donanım", "Kendi işlemcisi olan, ana CPU'nun yükünü hafifleten donanım."),
                ("1U", "Rack-mount kasa yükseklik birimi = 1,75 inç; genişlik 19 inç."),
                ("PSU", "220 V AC'yi 12 V, 5 V, 3,3 V DC'ye çeviren güç kaynağı."),
                ("P1", "ATX anakart güç konnektörü; 20 → 24 pin, 3,3 V hattı da içerir."),
                ("İnvertör", "UPS'te akünün DC gerilimini AC'ye çeviren dönüştürücü."),
                ("VA değeri", "UPS'in sağlayabileceği en fazla güç."),
            ],
            "must": [
                "Yazılımın diğer adı: program · türleri: uygulama + sistem",
                "CPU'nun 3 işlemi: ALU işlemleri, bellekte veri taşıma, komuta göre görev başlatma",
                "Makine kodu heksadesimal ve işlemciye özgü · akıllı donanım = kendi işlemcisi var",
                "Full 60–90 cm (en büyük) · Mid 50–60 cm (en yaygın) · Mini MicroATX (terfiye uygun değil)",
                "Rack: 1U = 1,75 inç, 4U = 7 inç, genişlik her zaman 19 inç (48,3 cm)",
                "3½ inç → HDD (dâhili) / disket (harici) · 5¼ inç → CD/DVD-ROM",
                "PSU: 220 V AC → 12 V / 5 V / 3,3 V DC · AT = P8/P9, ATX = P1 (24 pin)",
                "P8/P9: siyah kablolar yan yana, yoksa anakart yanar",
                "Molex: sarı 12 V, kırmızı 5 V, siyah toprak · SATA güç 15 pin, L şekli",
                "Yetersiz güç: POST'ta kalma, OS yüklenememe, sürekli reset · en az 400–500 W",
                "UPS = akü + invertör (DC→AC) + şarj ünitesi (AC→DC) · devreye girme 2–4 ms",
            ],
            "cheat": [
                {"title": "Kasa türleri", "columns": ["Kasa", "Yerleşim", "Boyut / anakart", "Not"], "rows": [
                    ["Full-tower", "Dikey", "60–90 cm · ATX, MicroATX", "En büyük; küçük sunucular; 3–5 HDD yeri"],
                    ["Mid-tower", "Dikey", "50–60 cm · ATX, MicroATX", "En sık tercih edilen"],
                    ["Mini-tower", "Dikey", "Mid'den alçak · MicroATX", "Terfiye uygun değil, soğutma en düşük"],
                    ["Masaüstü", "Yatay", "Üstüne ekran konur", "Gelişme kapasitesi kısıtlı"],
                    ["Slim", "Dikey / yatay", "≈ mid-tower", "İnce, şık, yer tasarrufu"],
                    ["Sunucu", "—", "Büyük, kare biçim", "Çok bölme ve genişleme yuvası"],
                    ["Rack-mount", "Raf", "1U = 1,75 inç, 19 inç genişlik", "Büyük şirket veri merkezleri"]]},
                {"title": "Güç konnektörleri", "columns": ["Konnektör", "Nereye?", "Özellik"], "rows": [
                    ["P8/P9", "AT anakart", "Siyah kablolar yan yana; ters takılırsa anakart yanar"],
                    ["P1", "ATX anakart", "20 → 24 pin; 3,3 V + 5 V + 12 V"],
                    ["Molex", "5/12 V aygıtlar", "Sarı 12 V · kırmızı 5 V · siyah toprak"],
                    ["SATA", "SATA sabit disk", "15 pin, L şekli; Molex-SATA dönüştürücü var"],
                    ["Mini", "3½ disket sürücü", "Ters takıp bozmak kolay"]]},
                {"title": "Tipik güç gereksinimleri", "columns": ["Donanım", "Güç"], "rows": [
                    ["AGP kart", "20–30 W"], ["PCI kart", "5 W"], ["Ethernet kartı", "4 W"], ["RAM", "25–30 W"], ["Disket sürücü", "5 W"],
                    ["CD-ROM", "10–25 W"], ["HDD 5200 rpm", "5–11 W"], ["HDD 7200 rpm", "5–15 W"], ["Dual Core", "65–100 W"],
                    ["Core 2 Quad", "95–150 W"], ["Anakart", "20–30 W"]]},
                {"title": "UPS", "columns": ["Bileşen / özellik", "Açıklama"], "rows": [
                    ["Akü", "Kesintide sistemi besler"], ["Dönüştürücü (invertör)", "DC → AC"], ["Şarj ünitesi", "220 V AC → DC (aküyü doldurur)"],
                    ["VA değeri", "Sağlayabileceği en fazla güç"], ["Çalışma süresi", "Yük, sıcaklık, şarj düzeyi, verim"],
                    ["Dalga şekli", "Çoğunlukla sinüzoidal"], ["Devreye girme", "2–4 ms (alırken ~2 ms)"], ["Cold start", "Elektrik yokken aküden açılabilme"]]},
            ],
            "images": [("dn_bilgisayar_bilesenleri.jpg", "Bilgisayar ve bileşenleri: donanım (ana birimler, çevre birimleri) ve yazılım (BTP239_Hafta02 s.12)")],
            "templates": ["c_watt_hesabi"],
        },
        {
            "id": "dn-h3",
            "title": "3. Hafta — Anakart: Form Faktörü, Yonga Seti, Veri Yolları, Portlar, IRQ ve DMA",
            "sources": ["BTP239_Hafta03.pdf"],
            "summary": """
**Anakart üzerindekiler (s.2):** PCI, PCI-E ve **PCI-E 16x (ekran kartı)** yuvaları · giriş/çıkış portları · **12 V güç bağlantısı** · **işlemci soketi** · **kuzey köprüsü** · **RAM slotları** ·
**anakart güç kablosu soketi** · disket sürücü bağlantısı · **güney köprüsü** · IDE ve SATA girişleri · kasa ön panel bağlantıları · **BIOS pili**.

**Form faktörü:** anakartın fiziksel yapısı, boyutu, şekli; soket ve slotların dizilimi, sayısı, yerleşimi, **montaj delik sayısı**.

| Form faktörü | Boyut (mm) | En fazla slot |
|---|---|---|
| **ATX** | 305×244 | 7 |
| **Micro ATX** | 244×244 | 4 |
| Flex ATX | 229×191 | 3 |
| BTX | 325×266 | 7 |
| Micro BTX | 264×267 | 4 |
| **Mini-ITX** | 170×170 | 1 |
| Nano-ITX | 120×120 | 1 |
| **Pico-ITX** | 100×72 | – |

Montaj noktaları: **Mini-ITX → C, F, H, J** · MicroATX → B, C, F, H, J, L, M, R, S · ATX → A, C, F, G, H, J, K, L, M.
C, F, H, J üçünde de ortak → **küçük kart, büyük kasaya** takılabilir.

**Yonga seti (chipset):** anakart performansını belirler; anakarttaki **en büyük iki çipten biri**; birimler arası veri alışverişini yönetir; desteklenen **işlemci tipi, bellek tipi ve boyutu, çevre birimleri**ni belirler.
Eski sistemlerde iki parça: **Kuzey köprüsü (Northbridge)** — CPU'ya **FSB (Front Side Bus)** ile bağlı; **RAM** ve **PCI Express x16** (ekran kartı) gibi hızlı birimler.
**Güney köprüsü (Southbridge)** — kuzeye **DMI (Direct Media Interface)** ile bağlı; **S-ATA, USB, IDE, PCI, PCIe x1, HD-Audio, Super I/O (LPC), BIOS (flash, SPI), System Management Bus** gibi yavaş birimler.
Yeni sistemler: **tek yongalı sistem**.

**Veri yolları (BUS):** **adres yolu** (işlemciden birimlere tek yönlü; hangi adres?) ve **veri yolu** (çift yönlü; veri taşır) + kontrol hatları (MWTC, MRDC, IOWC, IORC); ROM, RAM, klavye, yazıcı bu yollara bağlı.
**Genişleme yuvaları:**
* **ISA** (Industry Standard Architecture) — **ilk** veri yolu, **siyah** yuvalar, **8 ve 16 bit**, artık üretilmiyor.
* **PCI** (Peripheral Component Interconnect) — **beyaz** yuvalar, **32 ve 64 bit**, ISA'dan büyük yuva, **tak-çalıştır**, **33 / 66 MHz**; LAN, SCSI, USB kartları.
* **AGP** (Advanced Graphics Port) — ekran kartı; **paralel**, **32 bit**; **1x, 2x, 4x, 8x**, **her çarpan 266 MB/s** (8x ≈ 2128 MB/s); **0,8 V, 1,5 V, 3,3 V**; yerini PCIe'ye bıraktı.
* **PCIe** (PCI Express) — **seri**; **her hat tek yön için 250 MB/s** (PCIe 1.x); **x16 = 4 GB/s**; PCI'daki **paylaşımlı** yol yerine **ayrı (noktadan noktaya) yollar**; **x1, x4, x8, x16** slotlar; PCI'dan çok daha hızlı.
  Nesiller ~her 3 yılda bant genişliğini ikiye katlar: PCIe 1.0 (2003, 2,5 GT/s) · 2.0 (2007, 5) · 3.0 (2010, 8, 128b/130b) · 4.0 (2017, 16) · 5.0 (2019, 32) · 6.0 (2021, 64 GT/s, PAM-4).

**USB:** evrensel seri veri yolu, **tak-çalıştır**, harici birimler. **USB 2.0 port siyah**; A/B tipi **4 pin**, mini/mikro **5 pin**. **USB 3.0 port mavi**, **9 pin**.

| USB | İsim | Yıl | Hız | Güç | Konnektör |
|---|---|---|---|---|---|
| 1.1 | – | 1998 | 12 Mbps | 150 mA, 5 V, 0,75 W | A, B |
| **2.0** | **High Speed** | 2000 | **480 Mbps** | 500 mA, 5 V, 2,5 W | A, B |
| **3.0** | **SuperSpeed** | 2008 | **5 Gbps** | 1,5 A, 5 V, 7,5 W | A, B |
| 3.1 | SuperSpeed+ | 2013 | 10 Gbps | 5/12/20 V, 100 W | **C** |
| 3.2 | SuperSpeed+ | 2017 | 20 Gbps | 5 A, 20 V, 100 W | C |
| **4.0** | SuperSpeed+ | 2019 | **40 Gbps** | 5 A, 20 V, 100 W | C |

**Arka panel portları:** PS/2 klavye (mor) ve fare (yeşil) · VGA/D-sub · DVI-I · HDMI · IEEE 1394a (FireWire) · optik S/PDIF çıkış · eSATA · USB 2.0 / 3.0 · **RJ-45 Gigabit LAN** · analog ses.

**Anakart seçimi:** **soket tipi** (LGA 1366, LGA 2066, **AM4 1331 pin**, **TR4 4094 pin**) · **FSB hızı** · bellek desteği · slot tipi ve sayısı · tümleşik kartlar · **disk arayüzü (SATA / IDE-PATA)**.
**Ek özellikler:** aşırı gerilim, aşırı ısınma, elektrik kesilmesi, statik elektrik, nem korumaları · **ikili BIOS** · üzerinde hazır sistemler · overclock kolaylığı · donanım arıza göstergeleri ·
USB ile hızlı/kapalıyken şarj · akıllı güç yönetimi · kolay BIOS yedekleme · otomatik performans optimizasyonu.

**IRQ (kesme istekleri):** **0–15, 16 hat**; bir aygıt **tek** IRQ kullanır; iki aygıt aynı IRQ'yu kullanırsa **IRQ çakışması → sistem kilitlenebilir**.
**IRQ 0 sistem saati** · **1 klavye** · 2 programlanabilir (COM3/COM4, modem) · 3 COM2 · 4 COM1 · 5 ses kartı (LPT2) · **6 disket denetleyicisi** · **7 LPT1** (ilk paralel port) ·
**8 gerçek zamanlı saat (RTC)** · 9–11 serbest (ağ, ses, SCSI, PCI) · **12 PS/2 fare** · **13 FPU (matematik işlemci)** · **14 birinci IDE** · **15 ikinci IDE**.
**DMA kanalları:** aygıtların **doğrudan bellek** ile veri alışverişi yaptığı yollar (CPU'yu meşgul etmeden); **8 kanal, 0–7**; ses kartı, disket, yazıcı portu, ağ kartı.
""",
            "concepts": [
                ("Form faktörü", "Anakartın boyutu, şekli, slot/soket dizilimi ve montaj delikleri."),
                ("Yonga seti", "Birimler arası veri trafiğini yöneten, desteklenen CPU/RAM'i belirleyen çip(ler)."),
                ("Kuzey köprüsü", "CPU (FSB), RAM ve PCIe x16 gibi hızlı birimler."),
                ("Güney köprüsü", "SATA, USB, PCI, ses, BIOS gibi yavaş birimler; kuzeye DMI ile bağlı."),
                ("PCIe hattı", "Seri, ayrı yol; tek yönde 250 MB/s; x16 = 4 GB/s."),
                ("IRQ", "Aygıtın CPU'dan dikkat istediği kesme hattı (0–15)."),
                ("DMA", "CPU'ya uğramadan doğrudan bellek erişimi; 8 kanal (0–7)."),
            ],
            "must": [
                "ATX 305×244 (7 slot) · Micro ATX 244×244 (4) · Mini-ITX 170×170 (1) · en küçük Pico-ITX 100×72",
                "Mini-ITX montaj noktaları C, F, H, J — ATX ve MicroATX'te de var",
                "Kuzey: CPU-FSB, RAM, PCIe x16 · Güney: SATA, USB, PCI, ses, BIOS (DMI ile bağlı)",
                "ISA: ilk, siyah, 8/16 bit · PCI: beyaz, 32/64 bit, 33/66 MHz, tak-çalıştır",
                "AGP: paralel, 32 bit, çarpan başına 266 MB/s, 0,8/1,5/3,3 V",
                "PCIe: seri, hat başına 250 MB/s, x16 = 4 GB/s, ayrı yollar",
                "USB 2.0 siyah 4 pin 480 Mbps · USB 3.0 mavi 9 pin 5 Gbps · USB 4.0 40 Gbps",
                "AM4 1331 pin · TR4 4094 pin",
                "16 IRQ (0–15): 0 saat, 1 klavye, 6 disket, 8 RTC, 12 PS/2 fare, 13 FPU, 14/15 IDE",
                "IRQ çakışması → kilitlenme · DMA 8 kanal (0–7)",
            ],
            "cheat": [
                {"title": "Form faktörleri", "columns": ["Form faktörü", "Boyut (mm)", "En fazla slot", "Montaj noktaları"], "rows": [
                    ["ATX", "305×244", "7", "A, C, F, G, H, J, K, L, M"], ["Micro ATX", "244×244", "4", "B, C, F, H, J, L, M, R, S"],
                    ["Flex ATX", "229×191", "3", "—"], ["BTX", "325×266", "7", "—"], ["Micro BTX", "264×267", "4", "—"],
                    ["Mini-ITX", "170×170", "1", "C, F, H, J"], ["Nano-ITX", "120×120", "1", "—"], ["Pico-ITX", "100×72", "–", "—"]]},
                {"title": "Genişleme yuvaları", "columns": ["Yuva", "Renk / iletişim", "Genişlik", "Hız"], "rows": [
                    ["ISA", "Siyah", "8 / 16 bit", "İlk veri yolu, artık yok"], ["PCI", "Beyaz, paylaşımlı", "32 / 64 bit", "33 / 66 MHz, tak-çalıştır"],
                    ["AGP", "Paralel", "32 bit", "Çarpan × 266 MB/s (1x–8x)"], ["PCIe", "Seri, ayrı yollar", "x1, x4, x8, x16", "Hat başına 250 MB/s; x16 = 4 GB/s"]]},
                {"title": "IRQ tablosu", "columns": ["IRQ", "Aygıt"], "rows": [
                    ["0", "Sistem saati"], ["1", "Klavye"], ["2", "Programlanabilir (COM3/4, modem)"], ["3", "COM2"], ["4", "COM1"], ["5", "Ses kartı / LPT2"],
                    ["6", "Disket denetleyicisi"], ["7", "LPT1 (paralel port)"], ["8", "Gerçek zamanlı saat"], ["9–11", "Serbest (ağ, ses, SCSI, PCI)"],
                    ["12", "PS/2 fare"], ["13", "FPU (matematik işlemci)"], ["14", "Birinci IDE"], ["15", "İkinci IDE"]]},
                {"title": "Kuzey ve güney köprüsü", "columns": ["Köprü", "Bağlı birimler"], "rows": [
                    ["Kuzey (Northbridge)", "CPU (FSB), RAM, PCI Express x16"],
                    ["Güney (Southbridge)", "S-ATA, USB, IDE, PCI, PCIe x1, HD-Audio, Super I/O, BIOS (flash), SMBus"]]},
            ],
            "images": [("dn_anakart.jpg", "Anakart üzerindeki bileşenler (BTP239_Hafta03 s.2)"),
                       ("dn_form_faktoru.jpg", "Form faktörü boyutları ve en fazla slot sayısı (s.4)"),
                       ("dn_kuzey_guney.jpg", "Kuzey-güney köprüsü mimarisi (s.10)"),
                       ("dn_usb_tablo.jpg", "USB sürümleri: hız, güç ve konnektör (s.22)"),
                       ("dn_portlar.jpg", "Anakart arka panel portları (s.23)")],
            "templates": ["c_bant_genisligi"],
        },
        {
            "id": "dn-h4",
            "title": "4. Hafta — İşlemci (CPU): Bileşenler, Mimariler (Von Neumann / Harvard, CISC / RISC), Komut Döngüsü",
            "sources": ["btp239_Islemci.pdf"],
            "summary": """
**İşlemci (CPU):** bilgisayarın **beyni**; kendisine verilen komutları yerine getirir, **transistörlerden** oluşur.
Aritmetik, mantık ve karar verme işlemlerini yapar; **ikilik kodları yürütür**. İşlemcinin anladığı ikilik kod kümesine **komut kümesi (instruction set)** denir.
**Blok diyagram:** CPU içinde **içsel bellek, kontrol birimi, aritmetik-mantık birimi**; dışında birincil/ikincil bellek ve giriş/çıkış aygıtları.
**Temel işlemler:** 1) **atama** · 2) **aritmetiksel ve mantıksal** · 3) **dallanma ve kontrol** işlemleri.
Farklı işlemci örnekleri: Intel Core, AMD (Ryzen, Phenom), Qualcomm Snapdragon, Samsung Exynos, NVIDIA.

**İşlemci bileşenleri:**
* **ALU (Aritmetik Mantık Birimi):** işlemcideki **tüm aritmetiksel ve mantıksal** işlemler.
* **Program Sayacı (PC – Program Counter):** RAM'de **sıradaki işlenecek komutun adresini** tutan yazmaç.
* **Kod Kaydedicisi (IR – Instruction Register):** RAM'den işletilmek üzere **getirilen kodun geçici olarak tutulduğu** yer.
* **Kod Çözücü (Instruction Decoder):** kodu parametrelerinden ayrıştırıp ALU için anlamlı hâle getirir (mantık kapılarından oluşan devre).
* **Yazmaçlar / Kaydediciler (Registers):** verilerin işlem sırasında **geçici** saklandığı hafıza; boyutu **işlemci veri uzunluğu kadar** (32/64 bit).
* **Bayraklar (Flags):** ALU'daki işlem sonucuna göre değer alan **1 bitlik** (0/1) göstergeler — **sıfır, işaret, elde, taşma** vb.
  Örn. çıkarma sonucu 0 ise **sıfır bayrağı = 1**.
* Şemadaki diğer parçalar: **komut önbelleği**, **hafıza (veri) önbelleği**, adres hattı, veri hattı, kontrol hattı, RAM bağlantısı.

#### Hafıza organizasyonuna göre mimariler
**Von Neumann (Tümleşik Tek Bellek):**
* İşlem birimi bellekten ayrılmıştır; **komut ve veri için aynı bellek** (ve aynı yol) kullanılır.
* Veri iletişimi komut iletişimini **beklemek zorundadır**; yolların hızı işlemciye yetişemez → **darboğaz (bottleneck)**.
* Komut ve veri aynı bellekte sıralı olduğu için **karışma ihtimali** yüksektir.
* Çözüm: **önbellek (cache)** — komut ve veriler işlem birimine yakın, **ayrı önbelleklerde** tutularak darboğaz azaltılır.
* Kullanım: **kişisel bilgisayar** işlemcileri.

**Harvard (Yalıtılmış Çift Bellek):**
* **Komutlar ve veriler ayrı belleklerde** saklanır → Von Neumann'a göre **daha hızlı ve daha güvenli**.
* Kullanım: **performansın ve güvenliğin önemli olduğu** sistemler, **mikrodenetleyiciler**.

#### Komut işleme tekniğine göre mimariler
**CISC (Complex Instruction Set Computers — Karmaşık Komut Kümesi):**
* **Çok sayıda** komut, **her eylem için bir komut**; karmaşık komutlar ve karmaşık adresleme yöntemleri.
* **Bellek gereksinimini en aza indirir**, **programlamayı ve derleyicinin işini kolaylaştırır**; makine dili üst seviye dile yaklaşır.
* "**Donanım yazılımdan hızlıdır**" prensibi; komutlar **mikro-kod** ile çalıştırılır (makine komutları → mikro-kod çevrimi → mikro komutlar → mikro komut çalıştırma), **mikrokomutlu denetim birimi** ve kod çözücü.
* Dezavantajlar: işlemci karmaşıklığı artar, performans düşebilir, **komut uzunlukları farklıdır**, bazı komutlar çok az kullanılır ama tanımlıdır,
  **çip maliyeti yüksek**, **güç tüketimi fazla** → **mobil cihazlar için uygun değil**.
* Üreticiler: **Intel, AMD, VIA**.

**RISC (Reduced Instruction Set Computers — İndirgenmiş Komut Kümesi):**
* CISC'in eksiklerini gidermek için ortaya çıktı; **daha az bellek erişimi** ile performansı artırır.
* **Az sayıda, basit** komut ve az sayıda basit adresleme kipi; **komut uzunlukları sabit**.
* Komutlar bellekte değil **işlemci içindeki yazmaçlarda** çalışır; belleğe **sadece okuma/yazma (load/store)** için erişilir; **çok sayıda yazmaç**.
* CISC'in **tek komutla** yaptığını RISC **iki veya daha fazla** komutla yapar.
* **ARM (Acorn RISC Machine):** RISC tabanlı, 32 ve 64 bit sürümleri; **düşük güç tüketimi**, diğer RISC'lere göre yüksek performans.
  Üreticiler: **Qualcomm, Samsung, MediaTek, HiSilicon, NVIDIA**.

**Örnek — RAM'de 01 adresinde 4, 02 adresinde 6 var; çarpıp sonucu 01'e yaz:**

| ARM (RISC) | CISC |
|---|---|
| `LDR A,01` — 01'deki değeri A yazmacına yükle | `MUL 01,02` — tek komut: çarp ve 01'e yaz |
| `LDR B,02` — 02'deki değeri B'ye yükle | |
| `MUL A,B` — yazmaçlarda çarp (A = 24) | |
| `STR 01,A` — sonucu belleğe (01) yaz | |

#### Komut döngüsü (Fetch – Decode – Execute – Write Back)
1. **Getir (Fetch):** program dosyası depolamadan **RAM'e** alınır; başlangıç adresi **PC'ye** yüklenir; PC'nin gösterdiği adresteki kod RAM'den **kod kaydedicisine (IR)** getirilir.
   İşlemcinin kodları **birer birer okuduğu** aşamadır.
2. **Çöz (Decode):** **kod çözücü**, kodları parametrelerinden ayırıp **ALU için anlamlı** hâle getirir (kontrol birimi).
3. **Çalıştır (Execute):** kodlardaki işlemler **ALU**'da çalıştırılır.
4. **Yaz (Write Back / store):** sonuç komutun gerektirdiği biçimde **yazmaca veya doğrudan RAM'e** yazılır.
Ardından PC bir sonraki komutu gösterir ve döngü tekrarlanır.
""",
            "concepts": [
                ("ALU", "Tüm aritmetik ve mantıksal işlemleri yapan birim."),
                ("Program Sayacı (PC)", "Sıradaki işlenecek komutun bellek adresini tutan yazmaç."),
                ("Kod Kaydedicisi (IR)", "RAM'den getirilen komutun geçici tutulduğu yer."),
                ("Kod Çözücü", "Komutu ayrıştırıp ALU için anlamlı hâle getirir."),
                ("Yazmaç (register)", "İşlemci içindeki, veri uzunluğu boyutunda geçici hafıza."),
                ("Bayrak (flag)", "1 bitlik sonuç göstergesi: sıfır, işaret, elde, taşma."),
                ("Von Neumann", "Komut ve veri tek bellekte; darboğaz → önbellek."),
                ("Harvard", "Komut ve veri ayrı bellekte; hızlı, güvenli; mikrodenetleyiciler."),
                ("CISC", "Çok ve karmaşık komut, mikro-kod; Intel, AMD, VIA."),
                ("RISC / ARM", "Az, basit, sabit uzunlukta komut; yazmaç ağırlıklı, düşük güç."),
            ],
            "must": [
                "CPU = beyin; transistörlerden oluşur; komut kümesi (instruction set)",
                "Temel işlemler: atama · aritmetik/mantık · dallanma/kontrol",
                "PC = sıradaki komutun ADRESİ · IR = getirilen KOMUTUN kendisi",
                "Bayraklar 1 bit: sıfır, işaret, elde, taşma (sonuç 0 → sıfır bayrağı 1)",
                "Von Neumann: tek bellek, darboğaz, çözüm önbellek, kişisel bilgisayarlar · Harvard: ayrı bellek, hızlı/güvenli, mikrodenetleyici",
                "CISC: çok komut, mikro-kod, değişken uzunluk, pahalı, çok güç; Intel/AMD/VIA",
                "RISC: az/basit/sabit uzunluk komut, çok yazmaç, bellek sadece load/store; ARM düşük güç (Qualcomm, Samsung…)",
                "CISC MUL 01,02 = ARM LDR, LDR, MUL, STR (4 komut)",
                "Komut döngüsü: Fetch → Decode → Execute → Write Back",
            ],
            "cheat": [
                {"title": "İşlemci bileşenleri", "columns": ["Bileşen", "Görevi"], "rows": [
                    ["ALU", "Aritmetik ve mantıksal işlemler"], ["Program Sayacı (PC)", "Sıradaki komutun adresi"],
                    ["Kod Kaydedicisi (IR)", "Getirilen komutu geçici tutar"], ["Kod Çözücü", "Komutu ALU için çözer"],
                    ["Yazmaçlar", "Geçici veri (işlemci veri uzunluğu kadar)"], ["Bayraklar", "1 bit: sıfır, işaret, elde, taşma"]]},
                {"title": "Von Neumann vs Harvard", "columns": ["", "Von Neumann", "Harvard"], "rows": [
                    ["Bellek", "Komut + veri tek bellek", "Komut ve veri ayrı bellek"], ["Sorun", "Darboğaz, karışma riski", "—"],
                    ["Hız / güvenlik", "Daha yavaş (önbellekle iyileşir)", "Daha hızlı, daha güvenli"], ["Kullanım", "Kişisel bilgisayarlar", "Mikrodenetleyiciler, performans/güvenlik kritik"]]},
                {"title": "CISC vs RISC", "columns": ["", "CISC", "RISC"], "rows": [
                    ["Komut sayısı", "Çok, karmaşık", "Az, basit"], ["Komut uzunluğu", "Değişken", "Sabit"],
                    ["Çalıştırma", "Mikro-kod", "Yazmaçlarda, donanımsal"], ["Bellek erişimi", "Komutlar bellekte çalışabilir", "Sadece load/store"],
                    ["Yazmaç", "Az", "Çok"], ["Güç / maliyet", "Yüksek", "Düşük"], ["Üretici", "Intel, AMD, VIA", "ARM: Qualcomm, Samsung, MediaTek, HiSilicon, NVIDIA"]]},
                {"title": "Komut döngüsü", "columns": ["Aşama", "Ne olur?"], "rows": [
                    ["Fetch (Getir)", "PC'deki adresteki komut RAM'den IR'ye"], ["Decode (Çöz)", "Kod çözücü komutu ayrıştırır"],
                    ["Execute (Çalıştır)", "ALU işlemi yapar"], ["Write Back (Yaz)", "Sonuç yazmaca veya RAM'e"]]},
            ],
            "images": [("dn_islemci_blok.jpg", "İşlemci blok diyagramı (btp239_Islemci s.3)"),
                       ("dn_islemci_bilesenleri.jpg", "İşlemci bileşenleri: önbellekler, kod çözücü, yazmaçlar, ALU, hatlar (s.12)"),
                       ("dn_cisc_mikrokod.jpg", "CISC: makine komutu → mikro-kod çevrimi → mikro komut çalıştırma (s.18)"),
                       ("dn_arm_cisc_ornek.jpg", "Aynı çarpma: ARM 4 komut, CISC tek komut (s.24)"),
                       ("dn_komut_dongusu.jpg", "Komut döngüsü: fetch → decode → execute → store (s.30)"),
                       ("dn_ayrintili_dongu.jpg", "Ayrıntılı komut döngüsü: PC, kod kaydedicisi, kod çözücü, yazmaçlar, ALU (s.31)")],
            "templates": [],
        },
        {
            "id": "dn-h5",
            "title": "5. Hafta — İşlemcilerin Farklı Özellikleri, Yollar (Bus), Pipeline ve Soğutma",
            "sources": ["btp239_islemci_farklı_ozellikler.pdf"],
            "summary": """
#### 1. Kelime uzunluğu (word length), işlemci hızı ve FSB hızı
* **Kelime uzunluğu (bit genişliği, s.4–5):** İşlemcinin **her saat darbesinde işlem yapabileceği bit sayısı**dır.
  * **ALU'nun bit sayısı ile sınırlıdır**, işlemcinin kaç bit olduğunu gösterir ve **veri yolu uzunluğu ile eşittir**.
  * Bit birimleri diyagramı: **Nibble = 4 bit (`0–3`)** · **Bayt = 8 bit (`0–7`)** · **Word = 16 bit (`0–15`)** · **Doubleword = 32 bit (`0–31`)**.
* **İşlemci hızı ve saat sinyali (s.6–8):** İşlemciler senkron çalışmak için kare dalga **saat (clock) sinyallerini** (**yükselen kenar** ve **alçalan kenar**) kullanır.
  * **Frekans ($f$):** birim zamandaki (1 saniyedeki) titreşim sayısıdır; birimi **Hertz (Hz) = `1 / saniye`**; frekans yükseldikçe sistem hızlanır. Günümüz işlemcileri **GHz** hızındadır (örn. `3,2 GHz`).
  * **Periyot ($T$):** bir saat darbesinin süresidir ve **frekansın tersidir** ($T = 1 / f$).
  * **İşlemcinin hızını artıran 6 temel etmen (s.8):** **1)** CPU tasarım teknolojisi · **2)** Kelime uzunluğu · **3)** İşlemci komut kümesi türü · **4)** Zamanlama ve kontrol düzeni · **5)** Kesme (interrupt) altyordamlarının türleri · **6)** Bilgisayar belleğine ve G/Ç aygıtlarına erişim hızı.
* **FSB (Front Side Bus) hızı (s.9):** İşlemcinin **kuzey köprüsü (Northbridge)** ile iletişim hızıdır (`64 bit = 8 bayt` aktarım üzerinden bant genişliği):

| FSB Hızı | Bant Genişliği |
|---|---|
| **1066 MHz** | **8,5 GB/s** |
| **1333 MHz** | **10,6 GB/s** |
| **1600 MHz** | **12,8 GB/s** |
| **2000 MHz** | **16,0 GB/s** |

#### 2. Adresleme kapasitesi, kaydediciler ve adresleme modları
* **Adresleme kapasitesi (s.10):** İşlemcinin doğrudan erişebileceği bellek alanının büyüklüğünü **adres hattı sayısı ($n$)** belirler (`2ⁿ` adres gözü).
  * Slayt örneği: **16 bitlik adres hattına** sahip bir mikroişlemcinin adres büyüklüğü = **$2^{16} = 65.536$ → `64 KB`**.
* **Kaydedici (register) sayısı (s.11):** Geçici depolama sağlayan çok hızlı bellek gözleridir; **genel amaçlı** ve **özel amaçlı** yazmaçlar olarak ayrılır (`8, 16, 32, 64 bitlik`).
* **Farklı adresleme modları (s.12–13):** **1)** Acil (Immediate) adresleme · **2)** Kaydedici (Register) adresleme · **3)** Doğrudan (Direct) adresleme · **4)** Dolaylı (Indirect) adresleme · **5)** Sıralı adresleme · **6)** Bağıl (Relative) adresleme.

#### 3. L1/L2/L3 önbellek, çekirdek (core) sayısı ve Hyper-Threading
* **L1 / L2 / L3 Cache (s.14):** CPU içerisinde yer alır, **RAM hafızaya göre çok daha hızlıdır**, RAM erişimini hızlandırır. Erişim sırası: **`L1 → L2 → L3 → RAM`**.
* **Çekirdek (Core) sayısı (s.15–16):** İşlemci paketi içinde yer alan ve **birbirinden bağımsız olarak komutları çalıştırabilen** yapıların her birine **çekirdek** denir. Slayta göre her çekirdek bağımsız FSB'ye sahiptir ve **tüm çekirdekler L3 önbelleğini ortak kullanır**.
* **Hyper-Threading (HT) teknolojisi (s.17 diyagramı):** Tek bir fiziksel çekirdeğin iç yürütme hatlarını daha verimli doldurarak **aynı anda iki iş akışını (İşlem 1 ve İşlem 2)** paralel beslemesi ve işletim sistemine mantıksal çift çekirdek gibi görünmesidir.

#### 4. Bellek desteği, paket (PGA / LGA), mikron ve transistör sayısı
* **Bellek desteği (s.18):** **DDR3, DDR4, DDR5** — **DDR5** daha düşük güç tüketimi ve daha yüksek bant genişliği sunar.
* **Paket (Pin) yapısı (s.19):**
  * **PGA (Pin Grid Array):** pinler (iğne bacaklar) **işlemcinin altında** yer alır, anakarttaki delikli sokete oturur.
  * **LGA (Land Grid Array):** pinler **anakart soketindedir**, işlemcinin altında düz metal temas yüzeyleri bulunur.
* **Mikron (üretim teknolojisi, s.20):** İşlemci çipi içerisindeki **en küçük iletkenin kalınlığıdır** (küçüldükçe daha az alan/ısı ve daha yüksek hız sağlar).
* **Transistör sayısı ve mikron evrimi (s.20–21):**

| İşlemci | Mikron (İletken Kalınlığı) | Transistör Sayısı |
|---|---|---|
| **Intel 8080** (ilk işlemcilerden) | **~6 mikron** | **6.000** |
| **Intel Itanium (IA-64)** | **0,18 mikron** | — |
| **Intel Pentium 4** | — | **42 milyon** |
| **Intel Core i9** (slayt örneği) | **0,010 mikron (10 nm)** | **4,2 milyar** |

#### 5. Yol (Bus) sistemleri ve Kesintisiz İş Akışı (Pipeline)
* **Yol (Bus) sistemleri (s.22–25):** İşlemci tabanlı sistemdeki elemanları birbirine bağlayan ve veri alışverişini gerçekleştiren devrelerdir:
  1. **Adres Yolu:** okunacak veya yazılacak bellek adresini taşır; **TEK YÖNLÜDÜR** (**İşlemciden → Bellek / arabirim elemanlarına**).
  2. **Veri Yolu:** CPU ile bellek ve G/Ç birimleri arasında komutları ve sonuç verilerini taşır (**çift yönlüdür**); genişliği mikroişlemcinin komut/veri kapasitesini belirler.
  3. **Kontrol Yolu:** birimler arasındaki ilişkiyi ve zamanlamayı düzenleyen sinyalleri iletir.
* **Kesintisiz İş Akışı — Pipeline (Boru Hattı, s.26):** Komut döngüsünün 4 aşaması (`F` Fetch · `D` Decode · `E` Execute · `WB` Write Back):
  * **Pipeline olmayan yapıda:** 1. komutun 4 aşaması bitmeden 2. komut başlamaz → **3 komut = 12 saat darbesi** (`1–4`, `5–8`, `9–12`).
  * **Pipeline yapıda:** 1. komut `D`'ye geçince 2. komut hemen `F`'ye girer (aşamalar örtüşür) → **4 komut yalnızca 7 saat darbesinde** biter (`N + 3` saat)!

#### 6. İşlemci soğutma, hız aşırtma (overclocking) ve başlıca problemler (s.27–30)
* **İşlemci soğutma** doğrudan işlemci üzerine uygulanmalıdır:
  * **Hava ile:** **alüminyum ve bakır** malzemeden yapılmış ısı emici plaka (heatsink) + fan.
  * **Sıvı ile:** ısı sıvıya aktarılır; ısınan sıvı **radyatör ve fan** düzeneğiyle soğutulur.
  * **Isıl Boru (Heat Pipe) ile:** kapalı borularda **çok çabuk buharlaşabilen ve yoğunlaşabilen özel sıvı** vardır; ısınan sıvı **buharlaşıp yukarı çıkar**, fanla soğutulunca **yoğunlaşarak aşağı iner**.
* **Hız Aşırtma (Overclocking, s.29):** Başta **işlemci** olmak üzere **veri yolu, RAM ve ekran kartı işlemcisinin (GPU)** hızını fabrika değerinin üzerine çıkarma işlemidir.
  * **Riskleri:** **aşırı ısınma problemi** ve yüksek hıza yeterince tepki veremeyen işlemcinin kararsızlaşıp **hiçbir işe yetişememesi (kilitlenme/çökme)**.
* **Başlıca işlemci problemleri (s.30):**
  1. Bilgisayar açılmıyor ve **uzun uzun bip sesi** geliyor.
  2. Bilgisayar **aniden donuyor veya aniden kapanıyor**.
  3. Bilgisayar çalışıyor fakat **ekrana görüntü gelmiyor** *(sorun ekran kartı veya kablolardan kaynaklanmıyorsa)*.
""",
            "concepts": [
                ("Kelime Uzunluğu", "İşlemcinin bir saat darbesinde işleyebildiği bit sayısı; ALU ve veri yolu genişliğiyle eşittir."),
                ("Frekans ve Periyot", "Saat hızı Hz (1/s) ve GHz ile ölçülür; periyot frekansın tersidir (T = 1/f)."),
                ("FSB Hızı", "İşlemcinin kuzey köprüsüyle iletişim hızı (1066 MHz → 8,5 GB/s … 2000 MHz → 16,0 GB/s)."),
                ("Adresleme Kapasitesi", "n adres hattı ile 2ⁿ bellek gözüne erişim (16 bit → 65536 = 64 KB)."),
                ("Hyper-Threading (HT)", "Tek fiziksel çekirdeğin yürütme birimlerini iki iş akışıyla paylaşarak verimi artırması."),
                ("PGA / LGA", "Pinlerin işlemci altında (PGA) veya anakart soketinde (LGA) yer aldığı paket yapıları."),
                ("Mikron", "İşlemci çipindeki en küçük iletkenin kalınlığı (8080: ~6 µm, i9: 0,010 µm)."),
                ("Adres / Veri / Kontrol Yolu", "Adres yolu tek yönlü (CPU → bellek); veri yolu çift yönlü; kontrol yolu düzenleyici sinyaller."),
                ("Pipeline (Kesintisiz Akış)", "Bir komut bitmeden sıradaki komutun Fetch aşamasına alınması (4 komut 16 yerine 7 saat)."),
                ("Isıl Boru (Heat Pipe)", "Hızla buharlaşıp yukarı çıkan ve fanla yoğunlaşıp aşağı inen özel sıvılı soğutma borusu."),
                ("Overclocking (Hız Aşırtma)", "CPU, veri yolu, RAM veya GPU'yu standart hızın üstünde çalıştırma; aşırı ısınma riski taşır."),
            ],
            "must": [
                "Kelime uzunluğu = bir saat darbesinde işlenen bit sayısı = ALU bit sayısı = veri yolu uzunluğu (Nibble 4, Bayt 8, Word 16, Doubleword 32 bit)",
                "Frekans birimi Hz (1/s), periyot = 1/frekans; saat darbesinin yükselen ve alçalan kenarları vardır",
                "FSB bant genişliği: 1066 MHz → 8,5 GB/s · 1333 MHz → 10,6 GB/s · 1600 MHz → 12,8 GB/s · 2000 MHz → 16,0 GB/s",
                "16 bit adres hattı → 2¹⁶ = 65.536 adres = 64 KB bellek kapasitesi",
                "6 adresleme modu: acil, kaydedici, doğrudan, dolaylı, sıralı, bağıl",
                "Tüm çekirdekler L3 önbelleğini ORTAK kullanır (L1 → L2 → L3 → RAM)",
                "PGA'da pinler işlemcide, LGA'da anakart soketindedir · DDR5 daha düşük güç ve daha yüksek bant genişliği sağlar",
                "Mikron = en küçük iletken kalınlığı: 8080 ~6 µm (6.000 transistör), Itanium 0,18 µm, Pentium 4 42 milyon, i9 0,010 µm (4,2 milyar)",
                "Adres yolu TEK YÖNLÜDÜR (işlemciden belleğe/birimlere); veri yolu çift yönlüdür",
                "Pipeline olmadan 3 komut = 12 saat; Pipeline ile 4 komut = 7 saat (F-D-E-WB örtüşür)",
                "Soğutma: hava (alüminyum/bakır plaka), sıvı (radyatör+fan), ısıl boru (buharlaşma-yoğunlaşma döngüsü)",
                "Overclocking CPU, veri yolu, RAM ve GPU'ya yapılır; aşırı ısınma ve işlemcinin işlere yetişememesi riski vardır",
            ],
            "cheat": [
                {"title": "FSB hızı ve bant genişliği", "columns": ["FSB Hızı", "Bant Genişliği"], "rows": [
                    ["1066 MHz", "8,5 GB/s"], ["1333 MHz", "10,6 GB/s"], ["1600 MHz", "12,8 GB/s"], ["2000 MHz", "16,0 GB/s"],
                ]},
                {"title": "Mikron ve transistör gelişimi", "columns": ["İşlemci", "Mikron", "Transistör Sayısı"], "rows": [
                    ["Intel 8080", "~6 mikron", "6.000"], ["Intel Itanium (IA-64)", "0,18 mikron", "—"],
                    ["Intel Pentium 4", "—", "42 milyon"], ["Intel Core i9", "0,010 mikron", "4,2 milyar"],
                ]},
                {"title": "Yol (Bus) sistemleri", "columns": ["Yol", "Yön", "Görevi"], "rows": [
                    ["Adres Yolu", "Tek yönlü (CPU → Bellek/G-Ç)", "Okunacak/yazılacak bellek bölgesinin adresini taşır"],
                    ["Veri Yolu", "Çift yönlü (CPU ↔ Bellek/G-Ç)", "Komutları ve verileri taşır; genişliği kelime boyutuyla ilişkili"],
                    ["Kontrol Yolu", "Kontrol hatları", "Birimler arası ilişki ve zamanlama sinyallerini düzenler"],
                ]},
                {"title": "İşlemci soğutma yöntemleri", "columns": ["Yöntem", "Çalışma Prensibi"], "rows": [
                    ["Hava soğutma", "Alüminyum ve bakır plaka + fan"],
                    ["Sıvı soğutma", "Isı sıvıya aktarılır, radyatör ve fan ile soğutulur"],
                    ["Isıl boru (Heat pipe)", "Hızla buharlaşan sıvı yukarı çıkar, fanla yoğunlaşıp aşağı iner"],
                ]},
            ],
            "images": [
                ("dn_kelime_uzunlugu.jpg", "Kelime uzunluğu: Nibble (4 bit), Bayt (8 bit), Word (16 bit), Doubleword (32 bit) (s.5)"),
                ("dn_saat_sinyali.jpg", "Saat (clock) işareti: yükselen kenar ve alçalan kenar (s.7)"),
                ("dn_tek_cift_cekirdek.jpg", "Tek çekirdekli vs çift çekirdekli işlemcide iş akışı (s.16)"),
                ("dn_hyper_threading.jpg", "Hyper-Threading kullanmayan vs HT kullanan işlemci (s.17)"),
                ("dn_pga_lga.jpg", "Paket (pin) yapısı: PGA (pinler işlemcide) ve LGA (pinler sokette) (s.19)"),
                ("dn_pipeline.jpg", "Kesintisiz iş akışı: Pipeline olmayan (3 komut 12 saat) vs Pipeline yapı (4 komut 7 saat) (s.26)"),
            ],
            "templates": ["c_adresleme_pipeline"],
        },
        {
            "id": "dn-h6",
            "title": "6. Hafta — Bellek Düzeni: Hiyerarşi, Önbellek (Cache), SRAM ve DRAM Türleri",
            "sources": ["btp239_bellek_duzeni.pdf"],
            "summary": """
#### 1. Bellek düzeni (hiyerarşisi): hız ve kapasite sıralaması (s.2)
Bilgisayardaki bellek birimleri işlemciye yakınlıklarına göre dört kademede incelenir:
1. **Yazmaçlar / Kaydediciler (Registers)** — CPU içinde, en hızlı, en küçük kapasiteli
2. **Tampon Bellekler / Ön Bellekler (Cache: L1, L2, L3)** — genellikle CPU içinde
3. **Ana / Birincil Bellekler (Main / Primary Memory: RAM)**
4. **İkincil Bellekler (Secondary Memory: HDD, SSD vb.)** — kalıcı, en yüksek kapasiteli, en yavaş

* **Kapasite sıralaması (küçükten büyüğe):** **`Yazmaçlar < L1 cache < L2 cache < L3 cache < RAM < İkincil bellek`**
* **Hız sıralaması (hızlıdan yavaşa):** **`Yazmaçlar > L1 cache > L2 cache > L3 cache > RAM > İkincil bellek`**

#### 2. Bilgisayar belleğinin açılıştan kapanışa çalışması (s.3–5)
1. Bilgisayar açıldığında veriler **ROM'dan** alınır ve **POST (Power-On Self-Test)** işlemi gerçekleştirilir.
2. **Bellek denetleyicisi**, tüm sistem belleğini okuma ve yazma modunda hızlıca test eder.
3. ROM içerisindeki **BIOS** yüklenir; ardından **işletim sistemi** sabit diskten çağrılarak **RAM belleğe** yüklenir.
4. İşletim sistemi açıldıktan sonra çalıştırılan her **uygulama** ve ilişkili tüm dosya/bilgiler **RAM'e yüklenir**.
5. Uygulama kapatıldığında yapılan işlemler ve dosyalar **sabit diske yazılır**, ardından uygulamanın **RAM'deki kopyaları silinir**.
* *Neden doğrudan sabit diskten çalışılmaz?* Bellek her zaman sabit diskten çok daha hızlıdır; CPU veriyi doğrudan diskten almaya çalışsaydı sistem kullanılamayacak kadar yavaşlardı.

#### 3. Yazmaçlar (Registers) ve Ön Bellek (Cache Memory) (s.6–9)
* **Yazmaç türleri (s.6):** İşlemci için en hızlı geçici bellek tamponudur. Slayttaki 7 grup: **Veri yazmaçları · Genel amaçlı yazmaçlar · Ondalık yazmaçlar · Sabit yazmaçlar · Özel amaçlı yazmaçlar · Komut yazmaçları · Gösterici yazmaçları**.
* **Tampon / Ön Bellek (Cache — L1, L2, L3, s.7–9):**
  * İşlemci tarafından **sıkça tekrarlanan komutları ve verileri** saklar; ALU'ya en yakın bellek türüdür (`L1` en yakın), RAM'den hızlıdır, **pahalıdır** ve küçük boyutludur (ancak boyutunun büyümesi ciddi hız kazandırır).
  * **Kritik kural:** Önbellekler **programcılar tarafından doğrudan adreslenemez!** (Donanım/denetleyici otomatik yönetir.)
  * *CPU aradığı veriyi cache'te bulamazsa (cache miss):* sırasıyla bir üst önbelleğe (`L1 → L2 → L3`) ve orada da yoksa **RAM'e** gider.
  * Çok çekirdekli yapıda (s.9): her çekirdeğin (`Core 0..3`) kendi `L1` ve `L2` önbelleği vardır; **`L3 Cache` tüm çekirdeklerce ortak (Shared L3 Cache)** kullanılır.

#### 4. Çalışma biçimlerine göre bellek sınıflandırması (s.10 ağacı)
* **RAM Bellekler**
  * **Uçucu (Volatile) Bellekler:** **SRAM** (`ASRAM, BSRAM, PBSRAM`) ve **DRAM** (`FPM DRAM, EDO DRAM, BEDO DRAM, RDRAM, SDRAM → DDR, DDR2, DDR3, DDR4, DDR5 SDRAM`)
  * **Kalıcı Bellekler:** **NVRAM, PRAM, FRAM**
* **ROM Bellekler**
  * **Programlanamayan Bellekler:** **ROM**
  * **Programlanabilir Bellekler:** **PROM, EPROM, EEPROM, Flash Bellekler**

#### 5. RAM'in genel özellikleri ve Oku/Yaz (R/W) kontrol sinyali (s.11–13)
* **RAM (Random Access Memory — Rastgele Erişimli Bellek):** **uçucudur (volatile)** — veriyi elektrik enerjisiyle tutar, güç kesilince silinir. Herhangi bir hücreye doğrudan erişilir ve **tüm hücrelerin erişim süresi birbirine eşittir**. Aynı değerde iki farklı bellek adresi bulunmaz.
* **Oku / Yaz (Read/Write) kontrol girişi (s.13):**
  * **Oku/Yaz kontrolü = `1` (yüksek değer):** **OKUMA** işlemi yapılır (veri çıkışı = adreslenen hücrede saklanan değer).
  * **Oku/Yaz kontrolü = `0` (düşük değer):** **YAZMA** işlemi yapılır (veri girişindeki değer adreslenen hücreye yazılır).

#### 6. Statik RAM (SRAM) vs Dinamik RAM (DRAM) ve DDR nesilleri (s.14–27)
| Özellik | **Statik RAM (SRAM)** | **Dinamik RAM (DRAM)** |
|---|---|---|
| **Hücre yapısı** | **Flip-flop** (VE kapıları + invertör/DEĞİL + **6 adet MOSFET transistör**) | **1 yarıiletken kondansatör (kapasitör) + 1 MOSFET transistör** |
| **Bit saklama mantığı** | Transistörlü kilitleme devresi (tazeleme gerekmez) | **Kapasitör şarjlı = `1`**, **deşarj = `0`**; transistör okumak için anahtar |
| **Hız ve Maliyet** | **Daha hızlı**, **oldukça pahalı**, az miktarda | SRAM'e göre **daha yavaş**, **daha ucuz**, yüksek yoğunluklu |
| **Kullanım yeri** | **Cache (L1/L2/L3 önbellek)** | **Sistem ana belleği (RAM modülleri)** |
| **Alt türleri** | **ASRAM** (Asenkron), **BSRAM** (Burst), **PBSRAM** (Pipeline Burst) | FPM, EDO, BEDO, RDRAM, **SDRAM, DDR, DDR2, DDR3, DDR4, DDR5** |

* **DRAM kapasitör formülü (s.16):** $C = \\varepsilon \\frac{A}{d}$ (`ε`: dielektrik yalıtkan katsayısı, `A`: paralel levhaların yüzey alanı, `d`: levhalar arası uzaklık). Hücreler **Satırlar (RAS)** ve **Sütunlar (CAS)** matrisinde dizilir.
* **SDRAM ve DDR nesillerinde Prefetch (ön getirme) evrimi (s.22–27):**
  * **SDRAM:** **`1n prefetch`** (sistem saatiyle senkron)
  * **DDR SDRAM:** **`2n prefetch`** (saatin hem yükselen hem düşen kenarında veri aktarımı)
  * **DDR2 SDRAM:** **`4n prefetch`**
  * **DDR3 SDRAM:** **`8n prefetch`**
  * **DDR4 / DDR5 SDRAM:** daha yüksek saat frekansları, daha düşük çalışma gerilimi ve yüksek modül kapasiteleri.
""",
            "concepts": [
                ("Bellek Hiyerarşisi", "Hız: Yazmaç > L1 > L2 > L3 > RAM > İkincil bellek (kapasite tam tersidir)."),
                ("POST & BIOS Yükleme", "Açılışta ROM'dan POST çalışır, bellek test edilir, BIOS → OS → Uygulama RAM'e yüklenir."),
                ("Cache Adreslenemezliği", "Önbellekler donanımca yönetilir; programcılar tarafından doğrudan adreslenemez."),
                ("Oku/Yaz (R/W) Kontrolü", "RAM'de kontrol girişi 1 (yüksek) iken OKUMA, 0 (düşük) iken YAZMA yapılır."),
                ("SRAM (Statik RAM)", "Flip-flop ve 6 MOSFET transistörlü, çok hızlı ve pahalı bellek; cache yapımında kullanılır."),
                ("ASRAM / BSRAM / PBSRAM", "Asynchronous, Burst ve Pipeline Burst Statik RAM türleri."),
                ("DRAM (Dinamik RAM)", "1 kondansatör + 1 transistörlü (şarj=1, deşarj=0), ucuz ve yoğun ana bellek."),
                ("1n / 2n / 4n / 8n Prefetch", "SDRAM (1n), DDR (2n), DDR2 (4n) ve DDR3 (8n) ön getirme tampon genişlikleri."),
            ],
            "must": [
                "Kapasite: Yazmaçlar < L1 < L2 < L3 < RAM < İkincil bellek · Hız: Yazmaçlar > L1 > L2 > L3 > RAM > İkincil bellek",
                "Açılış sırası: ROM'dan POST → bellek denetleyicisi testi → BIOS → OS diskten RAM'e → uygulama RAM'e (kapanınca diske yazılıp RAM'den silinir)",
                "Cache (L1/L2/L3) programcılar tarafından doğrudan ADRESLENEMEZ; L3 tüm çekirdeklerce ortak kullanılır",
                "RAM uçucudur (volatile) ve rastgele erişimlidir: tüm hücrelerin erişim süresi aynıdır",
                "RAM Oku/Yaz kontrol girişi: 1 (yüksek) = OKUMA · 0 (düşük) = YAZMA",
                "SRAM: flip-flop, VE + DEĞİL kapıları, hücre başına 6 MOSFET transistör, hızlı ve pahalı (ASRAM, BSRAM, PBSRAM)",
                "DRAM: hücre başına 1 kondansatör + 1 MOSFET transistör; kondansatör şarj = 1, deşarj = 0, transistör okumayı sağlar; ucuzdur",
                "Kalıcı RAM'ler: NVRAM, PRAM, FRAM · Programlanabilir ROM'lar: PROM, EPROM, EEPROM, Flash",
                "Prefetch genişliği: SDRAM = 1n · DDR = 2n · DDR2 = 4n · DDR3 = 8n",
            ],
            "cheat": [
                {"title": "Bellek hiyerarşisi (en hızlıdan en yavaşa)", "columns": ["Kademe", "Hız / Maliyet", "Kapasite", "Özellik"], "rows": [
                    ["1. Yazmaçlar (Registers)", "En yüksek", "En küçük", "CPU içindeki anlık işlem gözleri"],
                    ["2. L1 → L2 → L3 Cache", "Çok yüksek", "Küçük (KB–MB)", "SRAM tabanlı; programcı adresleyemez"],
                    ["3. Ana Bellek (RAM)", "Yüksek", "Orta (GB)", "DRAM tabanlı, uçucu çalışma alanı"],
                    ["4. İkincil Bellek (HDD/SSD)", "En düşük", "En büyük (TB)", "Kalıcı depolama"],
                ]},
                {"title": "SRAM vs DRAM karşılaştırması", "columns": ["Özellik", "SRAM", "DRAM"], "rows": [
                    ["Hücre bileşeni", "Flip-flop (6 MOSFET transistör)", "1 Kondansatör + 1 MOSFET transistör"],
                    ["1 ve 0 temsili", "Lojik kapı kilitlemesi", "Kondansatör şarjlı = 1, deşarj = 0"],
                    ["Hız / Fiyat", "Çok hızlı / Çok pahalı", "Daha yavaş / Ucuz"],
                    ["Kullanım", "Önbellek (Cache)", "Sistem ana RAM'i"],
                    ["Türler", "ASRAM, BSRAM, PBSRAM", "FPM, EDO, BEDO, RDRAM, SDRAM, DDR–DDR5"],
                ]},
                {"title": "SDRAM ve DDR Prefetch tablosu", "columns": ["Bellek Türü", "Prefetch (Ön Getirme)"], "rows": [
                    ["SDRAM", "1n prefetch"], ["DDR SDRAM", "2n prefetch"],
                    ["DDR2 SDRAM", "4n prefetch"], ["DDR3 SDRAM", "8n prefetch"],
                ]},
            ],
            "images": [
                ("dn_bellek_okuma_yazma.jpg", "Bellekte yazma/okuma akışı: Klavye → İşlemci → RAM → İşlemci → Monitör (btp239_bellek_duzeni s.5)"),
                ("dn_cache_mimari.jpg", "Çekirdeklere özel L1/L2 ve ortak kullanılan L3 Cache (Shared L3) mimarisi (s.9)"),
                ("dn_bellek_tipleri_agaci.jpg", "Çalışma biçimlerine göre bilgisayardaki bellek tipleri ağacı (s.10)"),
                ("dn_sram_hucre.jpg", "Statik RAM (SRAM) 6 transistörlü (T1–T6) flip-flop hücre yapısı (s.14)"),
                ("dn_dram_hucre.jpg", "Dinamik RAM (DRAM): kapasitör C = εA/d, 1T+1C hücre ve RAS/CAS matrisi (s.16)"),
                ("dn_ddr_prefetch.jpg", "SDRAM (1n), DDR (2n), DDR2 (4n) ve DDR3 (8n) prefetch mimarisi karşılaştırması (s.22–25)"),
            ],
            "templates": [],
        },
        {
            "id": "dn-h7",
            "title": "7. Hafta — Bellekler: RAM Zamanlama, Parite/ECC, Kalıcı RAM, ROM Ailesi ve Sanal Bellek",
            "sources": ["BTP239_Bellekler.pdf"],
            "summary": """
#### 1. RAM zamanlamaları (Timings) ve ön şarj (s.2–4)
DRAM hücrelerine satır (**RAS**) ve sütun (**CAS**) sinyalleriyle erişilirken belirli saat darbesi gecikmeleri oluşur (**düşük çevrim sayısı = düşük gecikme = daha hızlı yanıt**):
* **CAS Latency (`CL`):** sütun adresi verildikten sonra verinin hazır olmasına kadar geçen **sütun gecikmesi** (`CL2` = 2 saat darbesi, `CL3` = 3 saat darbesi).
* **RAS Latency:** satır gecikmesi.
* **RAS to CAS (`tRCD`):** satırın aktifleşmesinden sütun erişimine geçiş gecikmesi.
* **RAS Precharge (`tRP`):** açık satırı kapatıp (ön şarj / precharge) yeni satırı aktif edene (`Precharge → Active`) kadar geçen süre.
* **Active to Precharge (`tRAS`):** bir satırın ön şarj edilmeden önce en az aktif kalması gereken süre (`Aktif → ön şarj aralığı`).
* **Standart Timing gösterimi (Şekil 1):** **`CL – tRCD – tRP – tRAS`** → Slayt örneği **`3-2-2-7`** (`CL=3`, `tRCD=2`, `tRP=2`, `tRAS=7`).

#### 2. RAM'de hata kontrolü: Parite (Eşlik) biti ve ECC (s.5–6)
DRAM ile bellek denetleyicisi arasındaki aktarımlarda sıcaklık ve elektriksel etkilerle bit bozulmaları yaşanabilir:
* **Parite (Parity / Eşlik) biti (Şekil 2):** Her **8 veri bitine 1 parite biti** eklenir (`8 + 1 = 9 bit`).
  * Slayttaki çift eşlik kuralı: 8 veri bitindeki **`1` sayısı TEK ise parite = `1`** (`01101101` → beş tane 1 → eşlik `1`) · **`1` sayısı ÇİFT ise parite = `0`** (`10101100` → dört tane 1 → eşlik `0`).
  * **Önemli sınır:** Parite biti yalnızca **hatayı TESPİT eder, hatayı DÜZELTEMEZ!** (`Hata tespiti ≠ hata düzeltme`).
* **ECC (Error Correction Code):** Ek kontrol bitleriyle tek bitlik hataları hem **tespit eder hem de anında düzeltir** (sunucu/iş istasyonu RAM'leri).

#### 3. Modül yapıları (SIMM/DIMM), SPD, Bank, Bursting, Çoklu Kanal ve Soğutma (s.7–12)
* **SIMM (Single In-line Memory Module):** modülün iki yüzündeki karşılıklı pinler birbirine bağlıdır (tek yüz / ortak pin, eski).
* **DIMM (Dual In-line Memory Module):** modülün **iki yüzünde birbirinden bağımsız** pin bağlantıları bulunur (modern standart).
* **SPD (Serial Presence Detect, s.8):** RAM modülü üzerindeki küçük bir **EEPROM** yongasıdır; modülün **zamanlama, yapı ve frekans** bilgilerini saklar. Açılışta **BIOS/UEFI** bu bilgileri okuyarak `Auto` modda en uygun ayarları otomatik yükler.
* **Bank ve Bursting (s.9):** **Bank**, modül içindeki bağımsız bellek bölümüdür (`Bank + satır + sütun` adresiyle eş zamanlı işlem/tazeleme sağlar). **Bursting**, ilk adresten sonra ardışık hücrelerdeki verilerin peş peşe hızla aktarılmasıdır.
* **Çoklu kanal mimarisi (Single / Dual / Triple / Quad Channel, s.10–11):** Bellek denetleyicisi (**MCH**), her biri **64 bit** olan kanalları paralel çalıştırarak (örn. Dual Channel = `2 × 64 = 128 bit`) **bant genişliğini katlar**.
  * **Doğru modül eşleşmesi için 4 kural:** **1)** Anakarttaki eşleşen kanal slotlarına takmak · **2)** Aynı üretici ve hız · **3)** Aynı kapasite · **4)** Benzer bellek çipi sayısı.
* **RAM soğutma (s.12):** **Pasif soğutma** (metal ısı yayıcı / kanatçık) ve **Aktif soğutma** (modüllerin üstüne takılan fanlı hava akışı).

#### 4. Kalıcı RAM türleri: NVRAM, PRAM ve FRAM (s.13–15)
| Tür | Açılımı | Temel Özelliği ve Slayttaki Kullanım Örnekleri |
|---|---|---|
| **NVRAM** | Non-Volatile RAM | Elektrik kesilse de veriyi korur; slaytta **lityum pil destekli** kart örneği (**tıbbi cihazlar, uzay araçları**) |
| **PRAM** | Parameter RAM | **Macintosh** bilgisayarlarda sistem ayarlarını (**ekran çözünürlüğü/renk derinliği, saat dilimi, hoparlör ve başlatma sesi**) tutar |
| **FRAM** | Ferroelektrik RAM | **Ferroelektrik kristal / kapasitör** kullanır; düşük voltaj, yüksek performans, **periyodik tazeleme gerektirmez** (**akıllı kart, kablosuz sistem, PDA**) |

#### 5. ROM bellek ailesi: ROM, PROM, EPROM, EEPROM ve Flash (s.16–23)
| Bellek | Yazma / Silme Yöntemi | Öne Çıkan Özellikler ve Sınırlar |
|---|---|---|
| **ROM** | Fabrikada üretilirken yazılır, **silinemez** | Salt okunur; kalıcı açılış kodları (anakart / BIOS) |
| **PROM** | Özel programlayıcı ile **yalnızca BİR KEZ** yazılır | **Sabit AND dizisi + programlanabilir OR dizisi (sigortalar)**; silme ve yeniden yazma **yoktur** |
| **EPROM** | **Ultraviyole (UV) ışınlarıyla** silinip yeniden yazılır | Üzerinde **kuvars cam pencere** vardır (modem, sayısal işlemci, telefon). **Dezavantajları:** çip sistemden sökülür, ek donanım gerekir, **tüm içerik** silinir, silme **dakikalar sürer** |
| **EEPROM** | **Elektriksel** olarak silinip yeniden yazılır | Çip sökülmeden **devre üzerinde**, **yazılım kontrolüyle** ve **seçili veri (bayt)** bazında değiştirilir. Yazması yavaştır (**~10 ms/byte**), sık değişimde RAM yerine uygun değildir, EPROM'dan pahalıdır |
| **Flash** | **EEPROM ailesi** — elektriksel silme/yazma | Hızlı veri ekleme/silme/biçimlendirme (blok bazlı); **sınırlı yazma-silme ömrü** vardır (USB bellek, SSD, modern BIOS) |

#### 6. Sanal Bellek (Virtual Memory, s.24)
* **İşletim sistemi** tarafından yönetilir; fiziksel RAM yetersiz kaldığında **sabit disk / SSD** alanını ek bellek gibi kullanır.
* Çoklu süreçlerin (multitasking) ve büyük uygulamaların çalışabilmesini sağlar; fiziksel RAM burada **hızlı erişim / tampon** görevi üstlenir.
""",
            "concepts": [
                ("CL – tRCD – tRP – tRAS", "RAM zamanlama dizilimi (örn. 3-2-2-7); çevrim sayısı küçüldükçe gecikme azalır."),
                ("Parite (Eşlik) Biti", "8 veri + 1 parite biti; hatayı yalnızca TESPİT eder, düzeltemez."),
                ("ECC Bellek", "Error Correction Code; bellek hatalarını hem tespit eden hem düzelten yapı."),
                ("SIMM vs DIMM", "SIMM'de karşılıklı pinler ortaktır; DIMM'de iki yüzdeki pinler bağımsızdır."),
                ("SPD", "RAM üzerindeki EEPROM'da tutulan ve BIOS/UEFI'nin Auto ayar için okuduğu modül kimlik/hız verisi."),
                ("Bank & Bursting", "Bağımsız bellek bölümü (bank) ve tek adresle ardışık hızlı veri aktarımı (bursting)."),
                ("Çoklu Kanal (MCH)", "Bellek denetleyicisinin 64 bitlik kanalları paralel çalıştırarak bant genişliğini artırması."),
                ("NVRAM / PRAM / FRAM", "Pil destekli kalıcı RAM / Macintosh ayar RAM'i / ferroelektrik kristalli tazelemesiz kalıcı RAM."),
                ("PROM / EPROM / EEPROM", "Tek yazımlık sigortalı / UV ışınla tümü silinen pencereli / devre üzerinde elektriksel bayt silinen ROM."),
                ("Sanal Bellek", "İşletim sisteminin fiziksel RAM'i disk/SSD desteğiyle genişletmesi."),
            ],
            "must": [
                "RAM timing sırası: CL – tRCD – tRP – tRAS (örnek 3-2-2-7); düşük çevrim = düşük gecikme",
                "CL = sütun gecikmesi · tRCD = RAS to CAS · tRP = RAS Precharge · tRAS = Active to Precharge",
                "Parite: 8 veri + 1 eşlik biti; 1 sayısı tek → parite 1, çift → parite 0; parite hatayı TESPİT eder ama DÜZELTMEZ (ECC düzeltir)",
                "SIMM tek yüz/ortak pin · DIMM iki yüzde bağımsız bağlantılar",
                "SPD: EEPROM üzerinde zamanlama/yapı/frekans tutar, BIOS/UEFI Auto ayar için okur",
                "Çoklu kanal (Single/Dual/Triple/Quad): MCH ile kanal başına 64 bit → aynı hız, aynı kapasite, eşleşen slotlar gerekir",
                "NVRAM (lityum pil, tıbbi/uzay) · PRAM (Macintosh çözünürlük, saat dilimi, başlatma sesi) · FRAM (ferroelektrik kristal, tazeleme istemez, akıllı kart/PDA)",
                "PROM: bir kez yazılır (sabit AND + programlanabilir OR / sigorta), silinemez",
                "EPROM: pencereli çip, UV ışınıyla silinir; dezavantajı sistemden sökülür, tüm içerik dakikalar içinde silinir",
                "EEPROM: elektriksel, devre üzerinde, yazılım kontrollü, seçili veri değişir; ~10 ms/byte olduğu için RAM yerine geçmez",
                "Flash bellek EEPROM ailesindendir, elektriksel yazılıp silinir ama yazma-silme ömrü sınırlıdır",
                "Sanal bellek işletim sistemi tarafından yönetilir (Fiziksel RAM + disk/SSD desteği)",
            ],
            "cheat": [
                {"title": "RAM zamanlama parametreleri (3-2-2-7)", "columns": ["Kısaltma", "Adı", "Örnek", "Anlamı"], "rows": [
                    ["CL", "CAS Latency", "3", "Sütun adresi sonrası veri gecikmesi"],
                    ["tRCD", "RAS to CAS Delay", "2", "Satır aktifleşmesinden sütuna geçiş"],
                    ["tRP", "RAS Precharge", "2", "Satırı kapatıp yenisini açma (Precharge → Active)"],
                    ["tRAS", "Active to Precharge", "7", "Satırın en az aktif kalma süresi"],
                ]},
                {"title": "ROM ailesi karşılaştırması", "columns": ["Tür", "Programlama", "Silme Yöntemi", "Kritik Not"], "rows": [
                    ["ROM", "Fabrikada", "Silinemez", "Kalıcı açılış/BIOS kodları"],
                    ["PROM", "Özel cihazla 1 kez", "Silinemez", "Sabit AND + sigortalı OR dizisi"],
                    ["EPROM", "Yeniden yazılabilir", "Ultraviyole (UV) ışın", "Pencereli çip; sökülür, tümü dakikalarca silinir"],
                    ["EEPROM", "Devre üzerinde", "Elektriksel (seçili bayt)", "Yazılım kontrollü; ~10 ms/byte (yavaş)"],
                    ["Flash", "Devre üzerinde", "Elektriksel (blok bazlı)", "EEPROM ailesi; sınırlı yazma-silme ömrü"],
                ]},
                {"title": "Kalıcı RAM türleri", "columns": ["Tür", "Teknoloji", "Kullanım Yeri"], "rows": [
                    ["NVRAM", "Genellikle lityum pil destekli", "Tıbbi cihazlar, uzay araçları"],
                    ["PRAM", "Parametre RAM'i", "Macintosh: çözünürlük, saat dilimi, ses ayarları"],
                    ["FRAM", "Ferroelektrik kristal (refresh yok)", "Akıllı kartlar, kablosuz sistemler, PDA"],
                ]},
            ],
            "images": [
                ("dn_ram_timing.jpg", "Şekil 1 — Bellek zamanlama yapısı: 3-2-2-7 (CL – tRCD – tRP – tRAS) (BTP239_Bellekler s.4)"),
                ("dn_parite_kontrol.jpg", "Şekil 2 — Parite (eşlik) biti kontrolü: 8 veri biti + 1 eşlik biti (s.6)"),
                ("dn_coklu_kanal.jpg", "Şekil 3 — İki kanallı (Dual Channel) bellek mimarisi: CPU – MCH – 2×64 bit DIMM (s.10)"),
                ("dn_ram_sogutma.jpg", "Şekil 5a/5b — RAM pasif (ısı yayıcı) ve aktif (fanlı) soğutucular (s.12)"),
                ("dn_prom_ic_yapi.jpg", "Şekil 10 — PROM iç yapısı: sabit AND dizisi ve sigortalı programlanabilir OR dizisi (s.17)"),
                ("dn_eprom_uv.jpg", "Şekil 12a/12b — UV pencereli EPROM çipi ve örnekleri (s.19)"),
            ],
            "templates": ["c_parite_ram"],
        },
        {
            "id": "dn-h8",
            "title": "8. Hafta — Disk Arabirimleri, Biçimlendirme, Disk Arızaları, RAID ve NAS",
            "sources": ["BTP239_Disk_Arabirimleri_RAID_NAS.pdf"],
            "summary": """
**Disk arabirimi**, diskin bilgisayara nasıl bağlandığını belirler: bant genişliği, kablo ve konnektör.

| Arabirim | Öne çıkan özellikler |
|---|---|
| **PATA / IDE** | **Paralel** iletim, **40 pin**, 40/80 iletkenli şerit (ribbon) kablo; HDD ve optik sürücüler |
| **SATA** | **Seri** iletim, ATA komutları, ince **7 pin** veri kablosu, **tek bağlantı – tek aygıt**, kasada daha iyi hava dolaşımı |
| **SCSI** | Sunucu ve iş istasyonu; paralel SCSI'de 8/16 adres, **SCSI ID** ve **terminasyon** gerekir |
| **SAS** | **Seri SCSI**, **full duplex**, 3/6/12 Gbit/s, **STP** ile SATA disk desteği, kurumsal depolama |
| **PCIe** | Lane yapısı (x1, x4, x16); PCIe 3.0'da **lane başına** yaklaşık **985 MB/s** |
| **NVMe** | SSD'ler için düşük gecikmeli **protokol**; PCIe üzerinde paralel komut kuyrukları |
| **U.2** | **SFF-8639** konnektörü, **PCIe x4**, kablolu 2,5 inç sürücü, sunucu/kurumsal |
| **SATA Express** | SATA 3.2; SATA ve PCIe'yi birleşik konnektörde destekler; **geçiş dönemi** teknolojisi |
| **mSATA** | Küçük form faktörü, **SATA protokolü**, 6 Gbit/s, mobil sistemler |

**Karşılaştırma (slayt tablosu)**

| Özellik | PATA (IDE) | SATA | SCSI | SAS |
|---|---|---|---|---|
| Maks. bant genişliği | 100, 133 MB/s | 150, 300, 600 MB/s | 320, 640 MB/s | 3, 6, 12 Gbps |
| Kablo uzunluğu | 45 cm | 100 cm | 1,5–25 m | 10 m |
| Kablo pin sayısı | 40 | 7 | 50, 68, 80 | 7, 26, 32, 36 |
| Disk / kanal | 2 | 1 | 8–16 | teorik 65535 |
| Güç girişi (pin) | 4 | 15 | 4 | 15 |

🔑 **Arayüz ≠ protokol ≠ form faktörü.** NVMe bir protokol, PCIe bir veri yolu, mSATA ve 2,5 inç birer form faktörüdür. mSATA SSD küçük olsa da SATA hızındadır.

**PATA'da master / slave:** tek IDE kanalına iki aygıt takılır: **Master (Device 0)**, **Slave (Device 1)**. Seçim **jumper** ile (belirli pinleri kısa devre ederek) yapılır; ayar disk etiketindeki tablodadır.
**Cable Select:** **80 iletkenli** kabloda rol, diskin **kablodaki konumuna** göre belirlenir. **SATA'da master/slave yoktur**, her disk kendi portuna bağlanır.

**Biçimlendirme**

| | **Fiziksel (low-level)** | **Mantıksal (high-level)** |
|---|---|---|
| Ne oluşturur? | **İz ve sektör** yapısı | **Dosya sistemi** |
| Kim yapar? | Modern HDD'de **üretici**; eskiden BIOS araçları | Kullanıcı / işletim sistemi |
| Örnek | — | FAT16, FAT32, NTFS, ext2/3/4, JFS, APFS; küme, boot sector, FAT, kök dizin |

**Bölümleme (partitioning):** tek fiziksel diski birden çok **mantıksal** bölüme ayırır; sistem ve kişisel dosyaları ayırmak veya birden çok işletim sistemi kurmak için.
Diskin başında **MBR (Ana Önyükleme Kaydı)**, her bölümün başında **bölüm boot sektörü** bulunur. **Biçimlendirme ≠ bölümleme.**

**Harici diskler:** **USB** veya **eSATA**; kutunun içinde dahili SATA/PATA disk ya da SSD denetleyicisi vardır. Gerçek hız, bağlantı standardına bağlıdır.

**Arızalar**
* **Mekanik:** kafa hasarı, plakada çizilme, kullanılamayan alan · nedenleri darbe, üretim kusuru, kirlenme
* **Elektronik:** motor/kafa kontrol devresi, firmware, iletişim kontrolcüsü · nedenleri güç kaynağı, statik elektrik, kesinti

**RAID** (bağımsız disklerin artıklı dizisi): birden çok diski **tek mantıksal aygıt** gibi gösterir. Amaç: performans, kapasite, arıza toleransı. **Yazılım, donanım** veya **firmware** RAID olabilir.

| Seviye | En az disk | Tolerans | Yapı | Kullanılabilir kapasite¹ |
|---|---|---|---|---|
| **RAID 0** | 2 | **0** | Şeritleme (striping) | n × disk |
| **RAID 1** | 2 | 1 (iki diskli ayna) | Aynalama (mirroring) | bir disk |
| **RAID 2** | düzene bağlı (10+4, 32+7) | ECC'ye bağlı | **Bit** düzeyi, Hamming kodu | veri diskleri |
| **RAID 3** | 3 | 1 | **Bayt** düzeyi, **ayrı** eşlik diski | (n − 1) × disk |
| **RAID 4** | 3 | 1 | **Blok** düzeyi, **ayrı** eşlik diski (yazmada darboğaz) | (n − 1) × disk |
| **RAID 5** | 3 | 1 | Blok düzeyi, **dağıtılmış** eşlik | (n − 1) × disk |
| **RAID 6** | 4 | **2** | **Çift** dağıtılmış eşlik | (n − 2) × disk |

¹ Eşit boyutlu disklerle; RAID 1 iki disk için. RAID 6 formülü slaytta, RAID 3-4-5'in (n − 1) formülü bir diskin eşliğe ayrılmasından gelir.

**Örnek:** 4 adet 2 TB disk → RAID 0: **8 TB** · RAID 5: 3 × 2 = **6 TB** · RAID 6: 2 × 2 = **4 TB**.
**RAID 4 ile 5 farkı:** RAID 4'te bütün eşlik tek diskte olduğundan her yazma o diske uğrar (darboğaz); RAID 5 eşliği disklere dağıtır.
⚠️ **RAID ≠ yedekleme.** Yanlışlıkla silinen dosya aynada da silinir; RAID yalnız disk arızasına karşı korur.

**NAS (Network Attached Storage):** ağa bağlı **dosya sunucusu**. Kendi **IP adresi** ve işletim sistemi (FreeNAS, NASLite, NexentaOS) vardır, çoklu disk ve RAID kullanabilir, farklı işletim sistemli istemcilere merkezi dosya hizmeti verir.
""",
            "concepts": [
                ("SATA", "Seri, 7 pin veri kablosu; her porta bir disk."),
                ("NVMe", "PCIe üzerinden çalışan SSD protokolü."),
                ("Jumper", "PATA diskte master/slave seçimini yapan kısa devre parçası."),
                ("Cable Select", "80 iletkenli kabloda rolün konuma göre seçilmesi."),
                ("Mantıksal biçimlendirme", "Dosya sistemi (NTFS, ext4…) oluşturma."),
                ("Striping", "Veriyi bloklar hâlinde disklere dağıtma (RAID 0)."),
                ("Mirroring", "Aynı veriyi iki diske yazma (RAID 1)."),
                ("Parity (eşlik)", "Arızalı diskin verisini yeniden hesaplamayı sağlayan bilgi."),
                ("NAS", "Ağ üzerinden dosya hizmeti veren, IP adresi olan depolama."),
            ],
            "must": [
                "PATA 40 pin paralel, kanal başına 2 disk; SATA 7 pin seri, porta 1 disk",
                "SATA 150/300/600 MB/s; SAS 3/6/12 Gbps, full duplex, SATA disk destekler",
                "NVMe protokoldür; mSATA küçük ama SATA hızındadır",
                "Master = Device 0, Slave = Device 1; SATA'da yoktur",
                "Low-level = iz/sektör (üretici); high-level = dosya sistemi",
                "RAID 0 toleranssız, RAID 1 ayna, RAID 5 en az 3 disk, RAID 6 en az 4 disk ve 2 arıza",
                "Kapasite: RAID 5 (n−1), RAID 6 (n−2) × disk",
                "RAID 4 ayrı eşlik diski (darboğaz), RAID 5 dağıtılmış eşlik",
                "RAID yedekleme değildir",
                "NAS = ağa bağlı dosya sunucusu, IP adresi vardır",
            ],
            "cheat": [
                {"title": "RAID özeti", "columns": ["Seviye", "En az disk", "Tolerans", "Anahtar kelime"], "rows": [
                    ["0", "2", "0", "Şeritleme"], ["1", "2", "1", "Aynalama"], ["2", "Düzene bağlı", "ECC", "Bit + Hamming"], ["3", "3", "1", "Bayt + ayrı eşlik"],
                    ["4", "3", "1", "Blok + ayrı eşlik"], ["5", "3", "1", "Blok + dağıtılmış eşlik"], ["6", "4", "2", "Çift eşlik"]]},
                {"title": "Arabirim karşılaştırması", "columns": ["", "PATA", "SATA", "SCSI", "SAS"], "rows": [
                    ["Hız", "100/133 MB/s", "150/300/600 MB/s", "320/640 MB/s", "3/6/12 Gbps"], ["Kablo", "45 cm", "100 cm", "1,5–25 m", "10 m"],
                    ["Veri pini", "40", "7", "50/68/80", "7/26/32/36"], ["Disk/kanal", "2", "1", "8–16", "65535"]]},
                {"title": "Karıştırma!", "columns": ["Bu…", "…şu değildir"], "rows": [
                    ["Biçimlendirme", "Bölümleme"], ["RAID", "Yedekleme"], ["Protokol (NVMe)", "Form faktörü (mSATA)"], ["Fiziksel düzen", "Dosya sistemi"]]},
            ],
            "images": [("dn_pata_sata.jpg", "PATA disk, ribbon kablo ve master/slave konumları (s.3)"),
                       ("dn_disk_karsilastirma.jpg", "PATA, SATA, SCSI ve SAS karşılaştırması (s.13)"),
                       ("dn_jumper_tablosu.jpg", "Disk etiketindeki jumper ayarları (s.16)"),
                       ("dn_bolumleme.jpg", "Boş, bölümlenmiş ve biçimlendirilmiş disk; MBR ve boot sektörleri (s.20)"),
                       ("dn_raid_0_1.jpg", "RAID 0 (şeritleme) ve RAID 1 (aynalama) (s.27–28)"),
                       ("dn_raid_2_3.jpg", "RAID 2 (bit + ECC) ve RAID 3 (bayt + ayrı eşlik) (s.29–30)"),
                       ("dn_raid_4_5.jpg", "RAID 4 (ayrı eşlik) ve RAID 5 (dağıtılmış eşlik) (s.31–32)"),
                       ("dn_raid_6.jpg", "RAID 6: iki bağımsız eşlik (s.33)")],
            "templates": [],
        },
    ],
    "flashcards": [
        ("GIGO ilkesi?", "Garbage In, Garbage Out — çöp girerse çöp çıkar."),
        ("Pascaline hangi işlemleri yapabiliyordu?", "Sadece toplama ve çıkarma (1642)."),
        ("Leibniz Çarkı'nın Pascaline'den farkı?", "Çarpma ve bölme de yapabiliyordu (1671)."),
        ("Röle kullanan ilk programlanabilir elektromekanik bilgisayar?", "Konrad Zuse – Z3 (1941)."),
        ("ENIAC'taki vakum tüpü sayısı (BTP239 slaytı)?", "17.468."),
        ("Von Neumann mimarisinin 5 birimi?", "Giriş, Çıkış, Bellek, ALU, Kontrol Birimi."),
        ("İlk saklı programlı bilgisayar?", "EDVAC (1951)."),
        ("Moore Yasası?", "Çipteki transistör sayısı her 2 yılda ikiye katlanır."),
        ("Türkiye'ye ilk bilgisayar hangi kuruma geldi?", "Karayolları Genel Müdürlüğü (1960)."),
        ("Hibrit bilgisayar örneği?", "Yoğun bakım monitörü."),
        ("(10101)₂ = ?", "21"),
        ("37 = (?)₂", "100101"),
        ("(403)₈ = ?", "259"),
        ("(B03)₁₆ = ?", "2819"),
        ("(11110101011111)₂ = (?)₁₆", "3D5F"),
        ("'F' karakterinin ASCII kodu?", "70 → 1000110"),
        ("67256 kaç baytla ifade edilir?", "3 bayt (2 bayt en fazla 65535)."),
        ("Yazılımın diğer adı ve türleri?", "Program; uygulama ve sistem yazılımları."),
        ("Akıllı donanım nedir?", "Kendine has işlemcisi olan, ana CPU'nun yükünü hafifleten donanım."),
        ("En büyük PC kasası ve yüksekliği?", "Full-tower, 60–90 cm."),
        ("En sık tercih edilen kasa?", "Mid-tower (50–60 cm)."),
        ("1U ve rack genişliği?", "1U = 1,75 inç; genişlik her zaman 19 inç (48,3 cm)."),
        ("5¼ inç bölmeler bugün ne için kullanılır?", "CD-ROM / DVD-ROM optik sürücüler."),
        ("PSU hangi voltajları üretir?", "220 V AC → 12 V, 5 V, 3,3 V DC."),
        ("AT ve ATX anakart güç konnektörleri?", "AT: P8/P9 · ATX: P1 (20 → 24 pin)."),
        ("Molex kablo renkleri?", "Sarı 12 V · kırmızı 5 V · siyah toprak."),
        ("SATA güç konnektörü kaç pin?", "15 pin, L şeklinde."),
        ("UPS'in 3 bileşeni?", "Akü · dönüştürücü/invertör (DC→AC) · şarj ünitesi (AC→DC)."),
        ("UPS devreye girme süresi?", "2–4 ms."),
        ("ATX / Micro ATX / Mini-ITX boyutları?", "305×244 · 244×244 · 170×170 mm."),
        ("Kuzey köprüsüne bağlı birimler?", "CPU (FSB), RAM, PCIe x16."),
        ("ISA ve PCI yuva renkleri?", "ISA siyah · PCI beyaz."),
        ("AGP 8x bant genişliği?", "8 × 266 = 2128 MB/s (~2,1 GB/s)."),
        ("PCIe x16 bant genişliği?", "16 × 250 MB/s = 4 GB/s (tek yön)."),
        ("USB 2.0 ve 3.0 port renkleri / pin sayıları?", "2.0 siyah, 4 pin · 3.0 mavi, 9 pin."),
        ("IRQ 0, 1, 8, 12, 13?", "Sistem saati, klavye, RTC, PS/2 fare, FPU."),
        ("Kaç IRQ ve kaç DMA kanalı vardır?", "16 IRQ (0–15) · 8 DMA (0–7)."),
        ("İşlemcinin anladığı ikilik kod kümesine ne denir?", "Komut kümesi (instruction set)."),
        ("İşlemcinin 3 temel işlem türü?", "Atama · aritmetik/mantıksal · dallanma ve kontrol."),
        ("Program Sayacı (PC) ne tutar?", "Sıradaki işlenecek komutun bellek adresini."),
        ("Kod Kaydedicisi (IR) ne tutar?", "RAM'den getirilen ve işletilecek komutu (geçici)."),
        ("Bayraklar kaç bit ve örnekleri?", "1 bit; sıfır, işaret, elde, taşma."),
        ("Von Neumann mimarisinin temel sorunu ve çözümü?", "Tek bellek/yol → darboğaz; çözüm önbellek (cache)."),
        ("Harvard mimarisi nerede kullanılır?", "Performans ve güvenliğin önemli olduğu sistemler, mikrodenetleyiciler."),
        ("CISC üreticileri?", "Intel, AMD, VIA."),
        ("RISC'te komut uzunluğu?", "Sabit (CISC'te değişken)."),
        ("ARM nedir?", "Acorn RISC Machine; RISC tabanlı, düşük güçlü; Qualcomm, Samsung, MediaTek…"),
        ("CISC'in 'MUL 01,02' komutu ARM'de kaç komut?", "4: LDR A,01 · LDR B,02 · MUL A,B · STR 01,A."),
        ("Komut döngüsü aşamaları?", "Getir (fetch) → Çöz (decode) → Çalıştır (execute) → Yaz (write back)."),
        # ── 5. Hafta: İşlemcilerin Farklı Özellikleri ──
        ("Kelime uzunluğu (word length) nedir ve neyle sınırlıdır?", "Her saat darbesinde işlenebilen bit sayısıdır; ALU bit sayısıyla sınırlıdır ve veri yolu uzunluğuna eşittir."),
        ("Word ve Doubleword kaç bittir?", "Word = 16 bit · Doubleword = 32 bit (Nibble = 4, Bayt = 8 bit)."),
        ("Frekans ile periyot arasındaki ilişki?", "Birbirinin tersidir: T = 1 / f (frekans birimi Hz = 1/saniye)."),
        ("FSB hızı neyi ifade eder? 2000 MHz FSB bant genişliği?", "İşlemcinin kuzey köprüsüyle iletişim hızıdır; 2000 MHz → 16,0 GB/s (1066 → 8,5 GB/s)."),
        ("16 bitlik adres hattına sahip işlemcinin adresleme kapasitesi?", "2¹⁶ = 65.536 adres = 64 KB."),
        ("Çok çekirdekli işlemcide tüm çekirdeklerin ortak kullandığı önbellek?", "L3 önbellek (Shared L3 Cache)."),
        ("PGA ile LGA paket yapısı farkı?", "PGA'da pinler işlemcinin üzerinde, LGA'da anakart soketinin üzerindedir."),
        ("İşlemcilerde 'mikron' neyi ölçer?", "İşlemci çipi içindeki en küçük iletkenin kalınlığını (8080: ~6 µm, i9: 0,010 µm)."),
        ("Intel 8080, Pentium 4 ve Core i9 transistör sayıları (slayt)?", "6.000 · 42 milyon · 4,2 milyar."),
        ("Adres yolu tek yönlü mü çift yönlü mü?", "Tek yönlüdür (işlemciden → bellek ve arabirim elemanlarına)."),
        ("4 aşamalı komut işlemede Pipeline olmadan 3 komut ve Pipeline ile 4 komut kaç saat sürer?", "Pipeline olmadan 3 komut = 12 saat · Pipeline ile 4 komut = 7 saat."),
        ("Isıl boru (heat pipe) soğutma nasıl çalışır?", "Borudaki özel sıvı ısınıp buharlaşarak yukarı çıkar, fanla soğuyup yoğunlaşarak aşağı iner."),
        ("Overclocking (hız aşırtma) hangi iki temel probleme yol açabilir?", "Aşırı ısınma ve yüksek hıza tepki veremeyen işlemcinin hiçbir işe yetişememesi."),
        # ── 6. Hafta: Bellek Düzeni ──
        ("Bellek birimlerinin en hızlıdan en yavaşa sıralaması?", "Yazmaçlar > L1 cache > L2 cache > L3 cache > RAM > İkincil bellek (kapasite tam tersidir)."),
        ("Önbellekler (L1/L2/L3) programcılar tarafından adreslenebilir mi?", "Hayır, programcılar tarafından doğrudan adreslenemez."),
        ("RAM'de Oku/Yaz (R/W) kontrol girişi 1 ve 0 olduğunda hangi işlem yapılır?", "1 (yüksek) → Okuma (Read) · 0 (düşük) → Yazma (Write)."),
        ("SRAM hücresi nelerden oluşur ve kaç transistör içerir?", "Flip-flop devresinden (VE + DEĞİL kapıları) oluşur, hücre başına 6 MOSFET transistör içerir."),
        ("DRAM hücresi nelerden oluşur ve 1 / 0 nasıl saklanır?", "1 kondansatör + 1 MOSFET transistör; kondansatör şarjlı = 1, deşarj = 0."),
        ("ASRAM, BSRAM ve PBSRAM hangi bellek türünün çeşitleridir?", "Statik RAM (SRAM)."),
        ("SDRAM, DDR, DDR2 ve DDR3'ün prefetch (ön getirme) değerleri?", "SDRAM: 1n · DDR: 2n · DDR2: 4n · DDR3: 8n."),
        # ── 7. Hafta: Bellekler (RAM, ROM, Sanal Bellek) ──
        ("RAM'de 3-2-2-7 gibi verilen 4 zamanlama değerinin sırası nedir?", "CL – tRCD – tRP – tRAS."),
        ("Parite (eşlik) kontrolünde 10101100 ve 01101101 için parite biti kaçtır?", "10101100 (çift sayıda 1) → 0 · 01101101 (tek sayıda 1) → 1."),
        ("Parite biti ile ECC arasındaki temel fark?", "Parite hatayı yalnızca TESPİT eder; ECC hatayı hem tespit eder hem DÜZELTİR."),
        ("SIMM ile DIMM arasındaki pin farkı?", "SIMM'de iki yüzdeki karşılıklı pinler ortaktır; DIMM'de iki yüzdeki bağlantılar bağımsızdır."),
        ("RAM modülündeki SPD çipi nedir ve kim okur?", "Zamanlama/frekans bilgilerini tutan EEPROM'dur; açılışta BIOS/UEFI Auto ayar için okur."),
        ("NVRAM, PRAM ve FRAM'in ayırt edici özellikleri?", "NVRAM: lityum pilli (tıbbi/uzay) · PRAM: Macintosh sistem ayarları · FRAM: ferroelektrik kristal, tazeleme istemez (akıllı kart/PDA)."),
        ("PROM'un iç yapısı ve kullanım sınırı nedir?", "Sabit AND + sigortalı programlanabilir OR dizisi; yalnızca BİR KEZ yazılır, silinemez."),
        ("EPROM nasıl silinir ve en önemli dezavantajları nelerdir?", "Cam pencereden UV ışınıyla silinir; devreden sökülür, tüm içerik dakikalar içinde silinir."),
        ("EEPROM'un EPROM'a göre üstünlüğü ve hız sınırı nedir?", "Devre üzerinde elektriksel olarak seçili bayt silinir; ancak ~10 ms/byte hızıyla RAM yerine geçemez."),
        ("Flash bellek hangi bellek ailesindendir ve sınırı nedir?", "EEPROM ailesindendir; elektriksel yazılıp silinir, yazma-silme ömrü sınırlıdır."),
        ("Sanal bellek (Virtual Memory) kim tarafından yönetilir?", "İşletim sistemi tarafından (fiziksel RAM + disk/SSD desteğiyle)."),
        ("PATA ve SATA veri kablosu pin sayısı?", "40 ve 7."),
        ("Bir IDE kanalına kaç aygıt bağlanır?", "2: Master (Device 0) ve Slave (Device 1)."),
        ("NVMe nedir?", "SSD'ler için PCIe üzerinde çalışan düşük gecikmeli protokol."),
        ("mSATA'nın hızı neye bağlı?", "SATA protokolüne; en fazla 6 Gbit/s."),
        ("Low-level ile high-level format farkı?", "İz/sektör yapısı; dosya sistemi."),
        ("RAID 0'ın arıza toleransı?", "Yok; bir disk bozulursa dizi kaybolur."),
        ("RAID 5 için en az disk ve tolerans?", "3 disk, 1 arıza."),
        ("RAID 6 için en az disk ve tolerans?", "4 disk, 2 arıza."),
        ("RAID 4'ün zayıf noktası?", "Tek eşlik diski yazmada darboğaz olur."),
        ("6 adet 1 TB diskle RAID 6 kapasitesi?", "(6 − 2) × 1 = 4 TB."),
        ("RAID yedekleme yerine geçer mi?", "Hayır; silinen veya bozulan veriyi geri getirmez."),
        ("NAS nedir?", "Ağa bağlı, kendi IP adresi olan dosya sunucusu."),
    ],
}

QUESTIONS = [
    {"week": "dn-h1", "q": "Kasiyer 25 TL yerine 52 TL giriyor, program toplamı kusursuz hesaplıyor ama fiş yanlış çıkıyor. Bu durum hangi ilkeyle açıklanır?",
     "options": ["GIGO", "Moore Yasası", "Saklı program", "Pipeline"], "answer": 0,
     "explain": "**Garbage In, Garbage Out**: girdi yanlışsa çıktı da yanlıştır; işlem doğru yapılmıştır."},
    {"week": "dn-h1", "q": "Pascaline (1642) ile 24 × 15 nasıl hesaplanabilirdi?",
     "options": ["Çarpma kolunu bir kez çevirerek", "Delikli kart takarak", "Sayıları ikiliye çevirerek", "Art arda toplama yaparak"], "answer": 3,
     "explain": "Pascaline yalnız **toplama ve çıkarma** yapar; çarpma ancak tekrarlı toplamayla elde edilir."},
    {"week": "dn-h1", "q": "Röle denilen elektromekanik anahtarlar kullanan ilk programlanabilir elektromekanik bilgisayar hangisidir?",
     "options": ["MARK I", "ENIAC", "Z3", "EDVAC"], "answer": 2,
     "explain": "Konrad Zuse – Z3 (1941, Almanya). MARK I (1944, Howard Aiken) 17 m uzunluğunda, 4,5 tonluk ABD makinesidir."},
    {"week": "dn-h1", "q": "Yeni bir program çalıştırmak için kabloları sökmek yerine onu diskten belleğe yüklemek yetiyor. Bunu mümkün kılan fikir kimin adıyla anılır?",
     "options": ["Babbage", "Von Neumann", "Hollerith", "Zuse"], "answer": 1,
     "explain": "**Saklı program**: komutlar da veri gibi bellekte tutulur."},
    {"week": "dn-h1", "q": "Von Neumann mimarisindeki beş birim arasında hangisi YOKTUR?",
     "options": ["Kontrol birimi", "Aritmetik mantık birimi", "Bellek birimi", "Ekran kartı"], "answer": 3,
     "explain": "Beş birim: Giriş, Çıkış, Bellek, ALU, Kontrol Birimi. Ekran kartı bu temel modelin birimi değildir."},
    {"week": "dn-h1", "q": "Entegre devrelerin kullanıldığı, delikli kart yerine klavye ve monitöre geçilen ve işletim sistemlerinin ortaya çıktığı kuşak hangisidir?",
     "options": ["3. kuşak", "1. kuşak", "2. kuşak", "4. kuşak"], "answer": 0,
     "explain": "3. kuşak (1964–1971): entegre devreler, yüzlerce transistör tek çipte, işletim sistemleri, klavye/monitör standart; IBM System/360, PDP-8."},
    {"week": "dn-h1", "q": "2016'da 4 milyar transistörlü bir çip üretildi. Moore Yasası sürerse 2022'deki benzer çipte yaklaşık kaç transistör beklenir?",
     "options": ["12 milyar", "32 milyar", "16 milyar", "64 milyar"], "answer": 1,
     "explain": "Yaklaşık **2 yılda bir ikiye katlanma**: 6 yıl = 3 katlama → 4 × 2³ = 32 milyar."},
    {"week": "dn-h1", "q": "Türkiye'ye gelen ilk bilgisayar 1960 yılında hangi kurumdaydı?",
     "options": ["Devlet İstatistik Enstitüsü", "Orta Doğu Teknik Üniversitesi", "Karayolları Genel Müdürlüğü", "Türkiye Cumhuriyet Merkez Bankası"], "answer": 2,
     "explain": "1960 Karayolları Genel Müdürlüğü; 1964 DİE; 1993 TÜBİTAK öncülüğünde internet altyapısı."},
    {"week": "dn-h1", "q": "ABD nüfus sayımının değerlendirilmesi elle yaklaşık 8 yıl sürüyordu. Hollerith'in delikli kart sistemi bunu ne kadara indirdi?",
     "options": ["5 yıla", "1 yıla", "3 yıla", "1 aya"], "answer": 1,
     "explain": "Sayım süresi 8 yıldan 1 yıla indi; şirketi zamanla IBM'e dönüştü."},
    {"week": "dn-h1", "q": "Bankalar ve sigorta şirketlerinde binlerce kullanıcıya aynı anda, 7/24 hizmet veren bilgisayar sınıfı hangisidir?",
     "options": ["Mainframe", "Süper bilgisayar", "İş istasyonu", "Mini bilgisayar"], "answer": 0,
     "explain": "Mainframe: büyük kurumların veri merkezleri, yüksek güvenilirlik; IBM z Series, Fujitsu BS2000."},
    {"week": "dn-h1", "q": "Çamaşır makinesi, mikrodalga ve otomobil ECU'su hangi bilgisayar sınıfına girer?",
     "options": ["Mini bilgisayar", "Mikro bilgisayar", "Gömülü sistem", "İş istasyonu"], "answer": 2,
     "explain": "Gömülü sistemler başka cihazın içine yerleştirilmiş, tek işe adanmış, mikrodenetleyicili bilgisayarlardır."},
    {"week": "dn-h1", "q": "Yoğun bakım monitörleri veri işleme biçimine göre hangi tür bilgisayara örnektir?",
     "options": ["Analog", "Dijital", "Kuantum", "Hibrit"], "answer": 3,
     "explain": "Hibrit = analog + dijital. Analog örnek: termometre, eski uçak göstergeleri."},
    {"week": "dn-h1", "q": "Aşağıdakilerden hangisi süper bilgisayara örnek DEĞİLDİR?",
     "options": ["Frontier", "IBM z", "Fugaku", "Summit"], "answer": 1,
     "explain": "IBM z Series bir mainframe'dir. Frontier, Fugaku ve Summit süper bilgisayar örnekleridir."},
    {"week": "dn-h1b", "q": "(10101)₂ sayısının onluk karşılığı nedir?",
     "options": ["19", "23", "42", "21"], "answer": 3,
     "explain": "1×2⁴ + 0×2³ + 1×2² + 0×2¹ + 1×2⁰ = 16 + 0 + 4 + 0 + 1 = **21**."},
    {"week": "dn-h1b", "q": "(110110)₂ sayısının onluk karşılığı nedir?",
     "options": ["54", "46", "52", "108"], "answer": 0,
     "explain": "32 + 16 + 0 + 4 + 2 + 0 = **54**."},
    {"week": "dn-h1b", "q": "(37)₁₀ sayısının ikilik karşılığı nedir?",
     "options": ["101001", "100011", "100101", "110001"], "answer": 2,
     "explain": "37/2=18 k1, 18/2=9 k0, 9/2=4 k1, 4/2=2 k0, 2/2=1 k0, son 1 → aşağıdan yukarı **100101**."},
    {"week": "dn-h1b", "q": "(192)₁₀ sayısının ikilik karşılığı nedir?",
     "options": ["11000000", "10100000", "11100000", "10010000"], "answer": 0,
     "explain": "192 = 128 + 64 → **11000000**. (IP adreslerinde 192.168… ilk oktetinin ikiliği.)"},
    {"week": "dn-h1b", "q": "(403)₈ sayısının onluk karşılığı nedir?",
     "options": ["403", "259", "323", "263"], "answer": 1,
     "explain": "4×8² + 0×8¹ + 3×8⁰ = 256 + 0 + 3 = **259**."},
    {"week": "dn-h1b", "q": "(24301)₈ sayısının onluk karşılığı nedir?",
     "options": ["10241", "9985", "12545", "10433"], "answer": 3,
     "explain": "2×4096 + 4×512 + 3×64 + 0×8 + 1 = 8192 + 2048 + 192 + 0 + 1 = **10433**."},
    {"week": "dn-h1b", "q": "(67)₁₀ sayısının sekizlik karşılığı nedir?",
     "options": ["(83)₈", "(130)₈", "(103)₈", "(43)₈"], "answer": 2,
     "explain": "67/8 = 8 kalan 3; 8/8 = 1 kalan 0; son 1 → **(103)₈**."},
    {"week": "dn-h1b", "q": "(723)₈ sayısının ikilik karşılığı nedir?",
     "options": ["111011010", "110010011", "111010110", "111010011"], "answer": 3,
     "explain": "Her oktal basamak 3 bit: 7→111, 2→010, 3→011 → **111010011**."},
    {"week": "dn-h1b", "q": "(100101011110)₂ sayısının sekizlik karşılığı nedir?",
     "options": ["(4527)₈", "(4536)₈", "(2536)₈", "(4636)₈"], "answer": 1,
     "explain": "Sağdan 3'lü grupla: 100|101|011|110 → 4 5 3 6 → **(4536)₈**."},
    {"week": "dn-h1b", "q": "(B03)₁₆ sayısının onluk karşılığı nedir?",
     "options": ["2819", "2803", "1795", "11003"], "answer": 0,
     "explain": "B=11 → 11×256 + 0×16 + 3×1 = 2816 + 3 = **2819**."},
    {"week": "dn-h1b", "q": "(FA1B)₁₆ sayısının onluk karşılığı nedir?",
     "options": ["64011", "62747", "64027", "65051"], "answer": 2,
     "explain": "15×4096 + 10×256 + 1×16 + 11 = 61440 + 2560 + 16 + 11 = **64027**."},
    {"week": "dn-h1b", "q": "(97)₁₀ sayısının onaltılık karşılığı nedir?",
     "options": ["(61)₁₆", "(16)₁₆", "(97)₁₆", "(5F)₁₆"], "answer": 0,
     "explain": "97/16 = 6 kalan 1 → **(61)₁₆**. (ASCII'de 97 = 'a'.)"},
    {"week": "dn-h1b", "q": "(BE04)₁₆ sayısının ikilik karşılığı nedir?",
     "options": ["1011111000000010", "1101111000000100", "1011111000000100", "1011111100000100"], "answer": 2,
     "explain": "Her hex basamak 4 bit: B=1011, E=1110, 0=0000, 4=0100 → **1011 1110 0000 0100**."},
    {"week": "dn-h1b", "q": "(11110101011111)₂ sayısının onaltılık karşılığı nedir?",
     "options": ["(F57C)₁₆", "(3D5E)₁₆", "(7AAF)₁₆", "(3D5F)₁₆"], "answer": 3,
     "explain": "Sağdan 4'lü grupla, solu 0 ile tamamla: 0011|1101|0101|1111 → 3 D 5 F."},
    {"week": "dn-h1b", "q": "(1000000010100011)₂ sayısının onaltılık karşılığı nedir?",
     "options": ["(8A03)₁₆", "(80A3)₁₆", "(80B3)₁₆", "(40A3)₁₆"], "answer": 1,
     "explain": "1000|0000|1010|0011 → 8 0 A 3 → **(80A3)₁₆**."},
    {"week": "dn-h1b", "q": "Klavyede basılan 'F' karakterinin ASCII kodu ve ikilik karşılığı hangisidir?",
     "options": ["65 – 1000001", "102 – 1100110", "70 – 1000110", "70 – 1000111"], "answer": 2,
     "explain": "Slayt örneği: F → onluk 70 → ikilik **1000110**. (Küçük 'f' = 102.)"},
    {"week": "dn-h1b", "q": "4 bitten oluşan birime ne ad verilir?",
     "options": ["Byte", "Nibble", "Word", "Kilobit"], "answer": 1,
     "explain": "4 bit = 1 Nibble, 8 bit = 1 Byte."},
    {"week": "dn-h1b", "q": "67256 sayısı en az kaç bayt ile ifade edilebilir?",
     "options": ["3 bayt", "1 bayt", "2 bayt", "4 bayt"], "answer": 0,
     "explain": "1 bayt en fazla 255, 2 bayt en fazla 65535 tutar. 67256 > 65535 olduğundan **3 bayt** gerekir (en fazla 16.777.215)."},
    {"week": "dn-h1b", "q": "\"Bilgisayar Donanımı\" ifadesi ASCII'de (karakter başına 1 bayt, boşluk dahil) kaç bit yer kaplar?",
     "options": ["144 bit", "160 bit", "19 bit", "152 bit"], "answer": 3,
     "explain": "Bilgisayar (10) + boşluk (1) + Donanımı (8) = 19 karakter = 19 bayt = 19 × 8 = **152 bit**."},
    {"week": "dn-h1b", "q": "Standart ASCII kod tablosu hangi aralığı kapsar?",
     "options": ["0 – 255", "1 – 128", "128 – 255", "0 – 127"], "answer": 3,
     "explain": "Standart ASCII 0–127; genişletilmiş ASCII 128–255."},
    # ───────────────────────── 2. Hafta · Donanım, Kasa, Güç Kaynağı, UPS ─────────────────────────
    {"week": "dn-h2", "q": "Aynı bilgisayar bir gün muhasebe, ertesi gün oyun için kullanılabiliyor. Kasada hiçbir parça değişmediğine göre değişen nedir?",
     "options": ["Yazılım", "Yonga seti", "Donanım", "Form faktörü"], "answer": 0,
     "explain": "Donanıma ne yapacağını söyleyen komutlar dizisi **yazılımdır**."},
    {"week": "dn-h2", "q": "Aşağıdakilerden hangisi CPU'nun gerçekleştirdiği üç temel işlemden biri DEĞİLDİR?",
     "options": ["Matematiksel işlem yapma", "Şebeke gerilimini DC'ye çevirme", "Bellekte verinin yerini değiştirme", "Komuta göre yeni bir göreve geçme"], "answer": 1,
     "explain": "AC → DC dönüşümü güç kaynağının (PSU) işidir. CPU'nun 3 işlemi: ALU işlemleri, bellekte veri taşıma, komutlara göre görev başlatma."},
    {"week": "dn-h2", "q": "Bir işlemci için üretilmiş makine kodu, başka mimarideki işlemcide neden çalışmaz?",
     "options": ["Makine kodu işletim sistemine göre yazıldığı için", "Kodlar yalnız üretildiği çipin ROM'unda durduğu için", "Her işlemcinin kendi kod tanımları olduğu için", "İkinci işlemci kodu onluk tabanda beklediği için"], "answer": 2,
     "explain": "Makine kodları (genellikle 16'lık yazılır) **işlemciye özgüdür**; aynı sayı başka işlemcide başka komuttur."},
    {"week": "dn-h2", "q": "Ses işlemeyi kendi yongasında yapan bir ses kartı takılınca CPU kullanımı düşüyor. Bu tür donanıma ne denir?",
     "options": ["Pasif donanım", "Akıllı donanım", "Gömülü yazılım", "Çevre birimi"], "answer": 1,
     "explain": "**Akıllı donanım** kendi işlemcisiyle ana işlemcinin yükünü alır."},
    {"week": "dn-h2", "q": "Aşağıdakilerden hangisi ÇIKIŞ birimidir?",
     "options": ["Tarayıcı (scanner)", "Barkod okuyucu", "Çizici (plotter)", "Mikrofon"], "answer": 2,
     "explain": "Çıkış birimleri: ekran, yazıcı, çizici (plotter), hoparlör, disket/CD/DVD. Tarayıcı, mikrofon ve klavye giriş birimidir."},
    {"week": "dn-h2", "q": "Aşağıdakilerden hangisi iyi bir bilgisayar kasasında bulunması gereken özelliklerden biri DEĞİLDİR?",
     "options": ["Yüksek watt değeri", "Genişletilebilirlik", "Sessiz çalışma", "Kolay bakım yapılabilmesi"], "answer": 0,
     "explain": "Kasa özellikleri: genişletilebilirlik, sessiz çalışma, standartlara uyum ve kalite, montaj-bakım kolaylığı, yaralanmalara karşı önlem. Watt, güç kaynağının özelliğidir."},
    {"week": "dn-h2", "q": "En büyük boyuta sahip, 60–90 cm yüksekliğinde, daha çok küçük sunucularda kullanılan dikey kasa türü hangisidir?",
     "options": ["Mid-tower", "Mini-tower", "Desktop", "Full-tower"], "answer": 3,
     "explain": "Full-tower: en büyük PC kasası, 60–90 cm, ATX/MicroATX, en az 3 bazen 5 sabit disk yeri. Mid-tower 50–60 cm."},
    {"week": "dn-h2", "q": "Esnek tasarımı ve çoğu kullanıcıya yeterli alanı sayesinde en sık tercih edilen kasa türü hangisidir?",
     "options": ["Full-tower", "Mid-tower", "Mini-tower", "Rack-mount"], "answer": 1,
     "explain": "Mid-tower: orta boy (50–60 cm), ATX ve MicroATX destekler, sıklıkla tercih edilir."},
    {"week": "dn-h2", "q": "MicroATX anakart için uygun olan, ileride terfi yapmayı planlayanlar için iyi bir seçim olmayan ve iç soğutması en düşük kasa hangisidir?",
     "options": ["Mini-tower", "Full-tower", "Rack-mount", "Sunucu kasası"], "answer": 0,
     "explain": "Mini-tower mid-tower'dan alçak ve biraz geniştir; terfiye uygun değildir ve iç soğutmanın en düşük düzeyini sunar."},
    {"week": "dn-h2", "q": "3U yüksekliğindeki bir rack-mount kasa kaç inç yüksekliğindedir?",
     "options": ["3 inç", "7 inç", "19 inç", "5,25 inç"], "answer": 3,
     "explain": "1U = 1,75 inç → 3 × 1,75 = **5,25 inç**. (Slayt örneği: 4U = 7 inç.)"},
    {"week": "dn-h2", "q": "Rack-mount kasaların standart raflara uyabilmesi için genişliği her zaman ne kadardır?",
     "options": ["17 inç", "21 inç", "19 inç", "1,75 inç"], "answer": 2,
     "explain": "Genişlik her zaman 19 inç (48,3 cm); yükseklik U birimiyle (1U = 1,75 inç) ifade edilir."},
    {"week": "dn-h2", "q": "Günümüzde 5¼ inçlik sürücü bölmeleri hangi aygıtlar için kullanılmaya devam etmektedir?",
     "options": ["Sabit diskler", "Disket sürücüler", "Optik sürücüler", "Güç kaynakları"], "answer": 2,
     "explain": "5¼ disketler kullanılmasa da optik sürücüler 5¼ bölmeye ihtiyaç duyar. Sabit diskler dâhili 3½ inç bölmelere takılır."},
    {"week": "dn-h2", "q": "Güç kaynağının girişine 220 V AC geliyor. Anakart ve sürücülere giden çıkış nasıldır?",
     "options": ["12, 5 ve 3,3 V alternatif akım", "12, 5 ve 3,3 V doğru akım", "24, 12 ve 5 V doğru akım", "110, 12 ve 5 V alternatif akım"], "answer": 1,
     "explain": "PSU elektrik üretmez; şebeke gerilimini düşürüp **DC**'ye çevirir."},
    {"week": "dn-h2", "q": "Aşağıdaki voltajlardan hangisi PC güç kaynağının ürettiği DC voltajlardan biri DEĞİLDİR?",
     "options": ["12 V", "5 V", "3,3 V", "24 V"], "answer": 3,
     "explain": "Dönüştürülen voltajlar 12 V, 5 V ve 3,3 V'tur. ('24' P1 konnektörünün pin sayısıdır, voltaj değil.)"},
    {"week": "dn-h2", "q": "ATX tip güç kaynağı anakarta hangi konnektörle bağlanır?",
     "options": ["P1", "P8/P9", "Molex", "Mini"], "answer": 0,
     "explain": "AT (eski) → P8/P9 · ATX (modern) → tek P1 konnektörü (önceleri 20, yenilerde 24 pin; 3,3 V hattı da var)."},
    {"week": "dn-h2", "q": "P8/P9 konnektörleri takılırken siyah kablolar yan yana gelmezse ne olur?",
     "options": ["Bilgisayar yavaşlar", "Fan ters yönde döner", "Anakart yanabilir", "Yalnız saat sıfırlanır"], "answer": 2,
     "explain": "UYARI slaytı: siyah kablolar yan yana gelmezse anakart yanabilir. Çıkıntı ters takmayı önlemeye yardımcı olur."},
    {"week": "dn-h2", "q": "Molex konnektöründe sarı kablo kaç volt taşır?",
     "options": ["12 V", "3,3 V", "5 V", "Toprak (0 V)"], "answer": 0,
     "explain": "Molex: **sarı 12 V**, kırmızı 5 V, siyah toprak (ground)."},
    {"week": "dn-h2", "q": "SATA diske güç verecek uç hangisidir?",
     "options": ["7 pinli ve L biçimli", "15 pinli ve L biçimli", "4 pinli ve dikdörtgen", "24 pinli ve çift sıralı"], "answer": 1,
     "explain": "SATA güç konnektörü 15 pin ve L şeklindedir. Güç kaynağında yoksa Molex-SATA dönüştürücü kullanılır."},
    {"week": "dn-h2", "q": "Bir sistemde anakart 30 W, işlemci 95 W, RAM 15 W, sabit disk 25 W ve optik sürücü 25 W çekiyor. Güç kaynağına %30 pay bırakılırsa en az kaç watt gerekir?",
     "options": ["190 W", "220 W", "285 W", "247 W"], "answer": 3,
     "explain": "Toplam 30 + 95 + 15 + 25 + 25 = 190 W; 190 × 1,3 = **247 W**."},
    {"week": "dn-h2", "q": "Aşağıdakilerden hangisi yetersiz güç durumunda görülen sorunlardan biri DEĞİLDİR?",
     "options": ["Monitörde ölü piksel oluşması", "POST ekranında takılıp kalma", "İşletim sisteminin yüklenmemesi", "Yük altında yeniden başlama"], "answer": 0,
     "explain": "Slayttaki üç belirti: POST'ta kalma, OS'in yüklenememesi, yük binince sürekli yeniden başlama."},
    {"week": "dn-h2", "q": "Elektrik kesilince UPS'in aküsü 12 V DC veriyor, bilgisayar ise 220 V AC bekliyor. Aradaki dönüşümü hangi parça yapar?",
     "options": ["Şarj ünitesi", "Doğrultucu", "İnvertör", "Sigorta"], "answer": 2,
     "explain": "DC → AC dönüşümünü **invertör** yapar; şarj ünitesi tersini yapıp aküyü doldurur."},
    {"week": "dn-h2", "q": "Normal şartlarda bir UPS'in devreye girme süresi ne kadar olmalıdır?",
     "options": ["20–40 ms", "2–4 ms", "0,2–0,4 s", "2–4 s"], "answer": 1,
     "explain": "Devreye girme zamanı 2–4 ms olmalı; daha uzun olanlar tercih edilmemeli. Satın alırken anahtarlama süresi ~2 ms."},
    {"week": "dn-h2", "q": "Elektrikler kesikken UPS'in aküden başlatılabilmesi özelliğine ne ad verilir?",
     "options": ["Hot swap", "Overclock", "Plug and play", "Cold start"], "answer": 3,
     "explain": "Cold start: AC şebeke yokken sadece güç anahtarına basarak UPS'i aküden çalıştırabilme."},
    # ───────────────────────── 3. Hafta · Anakart ─────────────────────────
    {"week": "dn-h3", "q": "ATX kasaya aldığın yeni anakartın delikleri tutmuyor. Satın almadan önce hangi özelliği karşılaştırmalıydın?",
     "options": ["Yonga setini", "Soket tipini", "Veri yolu hızını", "Form faktörünü"], "answer": 3,
     "explain": "**Form faktörü** boyutu, montaj deliklerini ve slot dizilimini belirler."},
    {"week": "dn-h3", "q": "ATX form faktörlü anakartın boyutları ve en fazla slot sayısı hangisidir?",
     "options": ["244×244 mm, 4 slot", "305×244 mm, 7 slot", "170×170 mm, 1 slot", "305×244 mm, 4 slot"], "answer": 1,
     "explain": "ATX 305×244 (7) · Micro ATX 244×244 (4) · Mini-ITX 170×170 (1) · BTX 325×266 (7)."},
    {"week": "dn-h3", "q": "Tablodaki form faktörlerinden en küçüğü hangisidir?",
     "options": ["Pico-ITX", "Mini-ITX", "Nano-ITX", "Flex ATX"], "answer": 0,
     "explain": "Pico-ITX 100×72 mm · Nano-ITX 120×120 · Mini-ITX 170×170 · Flex ATX 229×191."},
    {"week": "dn-h3", "q": "Mini-ITX anakart montaj noktaları C, F, H, J'dir. Bu noktalar ATX ve MicroATX listelerinde de bulunduğuna göre hangisi söylenebilir?",
     "options": ["Mini-ITX kart, yalnız Mini-ITX kasaya takılır", "ATX kart, Mini-ITX kasaya da takılabilir", "Mini-ITX kart, ATX kasaya da takılabilir", "Kartın takılacağı kasa CPU soketine bağlıdır"], "answer": 2,
     "explain": "MicroATX: B, C, F, H, J, L, M, R, S · ATX: A, C, F, G, H, J, K, L, M → C, F, H, J ortak; küçük kart büyük kasaya takılabilir."},
    {"week": "dn-h3", "q": "Yonga seti (chipset) için hangisi YANLIŞTIR?",
     "options": ["Desteklenen işlemci tipini belirler", "Güç kaynağının kaç watt olacağını belirler", "Desteklenen bellek tipini belirler", "Birimler arası veri alışverişini yönetir"], "answer": 1,
     "explain": "Yonga seti anakart performansını, işlemci/bellek tipini ve çevre birimlerini belirler. Watt değeri PSU'ya aittir."},
    {"week": "dn-h3", "q": "Kuzey-güney köprüsü mimarisinde RAM ve PCI Express x16 (ekran kartı) hangi yongaya bağlıdır?",
     "options": ["Güney köprüsü", "Super I/O", "Kuzey köprüsü", "BIOS"], "answer": 2,
     "explain": "Kuzey köprüsü CPU'ya FSB ile bağlıdır ve hızlı birimleri (RAM, PCIe x16) yönetir. Güney köprüsü SATA, USB, PCI, ses, BIOS gibi yavaş birimleri."},
    {"week": "dn-h3", "q": "BIOS yongası, USB portları ve SATA diskler klasik yonga setinde hangi yongaya bağlıdır?",
     "options": ["Kuzey köprüsü", "Grafik işlemcisi", "Bellek denetleyicisi", "Güney köprüsü"], "answer": 3,
     "explain": "Southbridge: S-ATA, USB, IDE, PCI, PCIe x1, HD-Audio, Super I/O (LPC), BIOS (SPI), SMBus. Kuzeye DMI ile bağlanır."},
    {"week": "dn-h3", "q": "İlk üretilen, siyah yuvalı, 8 ve 16 bitlik veri yolu genişliğine sahip ve artık üretilmeyen veri yolu hangisidir?",
     "options": ["ISA", "PCI", "AGP", "PCIe"], "answer": 0,
     "explain": "ISA (Industry Standard Architecture). PCI beyaz yuvalı, 32/64 bit."},
    {"week": "dn-h3", "q": "Elindeki eski kart beyaz yuvaya takılıyor, 33 MHz'te 32 bit çalışıyor ve sistem onu kendiliğinden tanıyor. Bu hangi veri yoludur?",
     "options": ["PCI", "ISA", "AGP", "PCIe"], "answer": 0,
     "explain": "**PCI**: beyaz yuva, 32/64 bit, 33/66 MHz, tak-çalıştır. ISA siyah yuvalı ve 8/16 bittir."},
    {"week": "dn-h3", "q": "AGP 1x yaklaşık 266 MB/s taşıyorsa AGP 8x yuva yaklaşık kaç MB/s taşır?",
     "options": ["1064", "532", "4256", "2128"], "answer": 3,
     "explain": "Çarpan doğrudan uygulanır: 266 × 8 = **2128 MB/s**."},
    {"week": "dn-h3", "q": "AGP için hangisi YANLIŞTIR?",
     "options": ["32 bit genişliğindedir", "Seri iletişim kullanır", "Paralel iletişim kullanır", "0,8 V ile çalışan türü vardır"], "answer": 1,
     "explain": "Seri iletişim ve hat başına 250 MB/s PCIe'nin özelliğidir. AGP paraleldir ve yerini PCIe'ye bırakmıştır."},
    {"week": "dn-h3", "q": "Her hattı tek yön için 250 MB/s sağlayan PCIe'de x4 bir yuvanın tek yöndeki bant genişliği nedir?",
     "options": ["250 MB/s", "2 GB/s", "1 GB/s", "4 GB/s"], "answer": 2,
     "explain": "4 × 250 MB/s = **1000 MB/s ≈ 1 GB/s**. x16 = 16 × 250 = 4 GB/s."},
    {"week": "dn-h3", "q": "Aynı anda iki PCI kart çalışınca ikisi de yavaşlıyor, iki PCIe kart çalışınca yavaşlamıyor. Neden?",
     "options": ["PCIe'de her aygıtın hattı kendine ait olduğu için", "PCIe'de bütün aygıtlar tek geniş yolu paylaştığı için", "PCI'da veriler seri olarak iletildiği için", "PCI kartlar aynı IRQ hattını kullanamadığı için"], "answer": 0,
     "explain": "PCI **paylaşımlı** paralel yol, PCIe **noktadan noktaya** seri yoldur."},
    {"week": "dn-h3", "q": "Dış diskini takacağın kasada siyah (4 pinli) ve mavi (9 pinli) USB portları var. En yüksek hız için hangisi seçilir?",
     "options": ["Siyah, çünkü USB 3.0'dır", "Mavi, çünkü USB 1.1'dir", "Fark etmez, ikisi aynıdır", "Mavi, çünkü USB 3.0'dır"], "answer": 3,
     "explain": "Mavi ve 9 pinli port **USB 3.0** (5 Gbps), siyah olan USB 2.0'dır (480 Mbps)."},
    {"week": "dn-h3", "q": "\"High Speed\" olarak adlandırılan USB 2.0'ın bant genişliği nedir?",
     "options": ["12 Mbps", "5 Gbps", "480 Mbps", "10 Gbps"], "answer": 2,
     "explain": "USB 1.1 12 Mbps · **2.0 High Speed 480 Mbps (2000)** · 3.0 SuperSpeed 5 Gbps · 3.1 10 Gbps · 3.2 20 Gbps · 4.0 40 Gbps."},
    {"week": "dn-h3", "q": "Monitör, şarj ve 40 Gbps veri aktarımı tek C tipi kablodan sağlanacak. Hangi USB sürümü gerekir?",
     "options": ["USB 3.0", "USB 4.0", "USB 3.1", "USB 3.2"], "answer": 1,
     "explain": "USB 4.0 (2019) 40 Gbps, 5 A / 20 V / 100 W, C tipi. USB 3.1 10 Gbps, 3.2 20 Gbps (ikisi de C)."},
    {"week": "dn-h3", "q": "Aşağıdaki işlemci soketlerinden hangisi 1331 pinlidir?",
     "options": ["TR4", "LGA 1366", "LGA 2066", "AM4"], "answer": 3,
     "explain": "AM4 1331 pin · TR4 4094 pin · LGA soketlerde sayı adın içindedir (1366, 2066)."},
    {"week": "dn-h3", "q": "Yeni bir anakart seçerken hangisine bakmanın yararı YOKTUR?",
     "options": ["Ekran çözünürlüğü", "İşlemci soketi", "Bellek desteği", "Genişleme yuvaları"], "answer": 0,
     "explain": "Kriterler: soket tipi, FSB hızı, bellek desteği, slot tipi ve sayısı, tümleşik kartlar, disk arayüzü (SATA / IDE-PATA)."},
    {"week": "dn-h3", "q": "Yeni takılan kart ile ses kartına aynı IRQ atanmış. Beklenen belirti nedir?",
     "options": ["Kesmelerin iki kat hızlı işlenmesi", "Çakışma yüzünden sistemin kilitlenmesi", "Yeni kartın kendiliğinden IRQ 16'ya geçmesi", "İki kartın sırayla sorunsuz çalışması"], "answer": 1,
     "explain": "Klasik yapıda 0–15 arası **16 IRQ** vardır; iki aygıt aynı hattı kullanırsa çakışır."},
    {"week": "dn-h3", "q": "IRQ 1 hangi aygıta atanmıştır?",
     "options": ["Sistem saati", "PS/2 fare", "Klavye", "Birinci IDE kanalı"], "answer": 2,
     "explain": "IRQ 0 sistem saati · **IRQ 1 klavye** · IRQ 12 PS/2 fare · IRQ 14 birinci IDE."},
    {"week": "dn-h3", "q": "IRQ 13 hangi birim tarafından kullanılır?",
     "options": ["Gerçek zamanlı saat (RTC)", "Matematik işlemci (FPU)", "Disket sürücü denetleyicisi", "Birinci yazıcı portu (LPT1)"], "answer": 1,
     "explain": "IRQ 13 FPU · IRQ 8 gerçek zamanlı saat · IRQ 6 disket denetleyicisi · IRQ 7 LPT1."},
    {"week": "dn-h3", "q": "Aygıtların doğrudan bellek ile veri alışverişi için kullandığı DMA kanalları kaç tanedir?",
     "options": ["4 (0–3)", "16 (0–15)", "8 (0–7)", "2 (0–1)"], "answer": 2,
     "explain": "Bir PC'de 8 DMA kanalı vardır (0–7); ses kartı, disket sürücü, yazıcı portu, ağ kartı kullanır. (IRQ ise 16 hat.)"},
    {"week": "dn-h4", "q": "İşlemci bir komutu bitirdi. Sıradaki komutun RAM'deki adresini nereden öğrenir?",
     "options": ["Program sayacından", "Kod kaydedicisinden", "Durum bayraklarından", "Aritmetik mantık biriminden"], "answer": 0,
     "explain": "**PC** sıradaki komutun adresini, IR ise o an getirilmiş komutun kendisini tutar."},
    {"week": "dn-h4", "q": "RAM'den işletilmek üzere getirilen kodun geçici olarak tutulduğu bileşen hangisidir?",
     "options": ["Program sayacı (PC)", "Aritmetik birim (ALU)", "Adres yolu (address bus)", "Kod kaydedicisi (IR)"], "answer": 3,
     "explain": "Fetch aşamasında PC'nin gösterdiği adresteki kod IR'ye getirilir."},
    {"week": "dn-h4", "q": "ALU'da yapılan bir çıkarma işleminin sonucu 0 ise ne olur?",
     "options": ["Sıfır bayrağı 0 olur", "Sıfır bayrağı 1 olur", "Taşma bayrağı 1 olur", "Program sayacı 0 olur"], "answer": 1,
     "explain": "Bayraklar 1 bitliktir ve sonuca göre değer alır; sonuç 0 → sıfır (zero) bayrağı = 1."},
    {"week": "dn-h4", "q": "`if (a > b)` satırındaki karşılaştırmayı işlemcinin hangi birimi yapar?",
     "options": ["ALU", "Önbellek", "Kod çözücü", "Program sayacı"], "answer": 0,
     "explain": "Karşılaştırma mantıksal işlemdir; aritmetik ve mantıksal bütün işlemler **ALU**'da yapılır."},
    {"week": "dn-h4", "q": "Aşağıdakilerden hangisi işlemcinin temel işlem türlerinden biri DEĞİLDİR?",
     "options": ["Atama ve taşıma", "Dallanma ve kontrol", "Aritmetik ve mantık", "Görüntü sıkıştırma"], "answer": 3,
     "explain": "Slayta göre temel işlemler: atama, aritmetik/mantıksal, dallanma ve kontrol."},
    {"week": "dn-h4", "q": "İşlemci bir veriyi okurken sıradaki komutu getiremiyor, çünkü ikisi de aynı yoldan geçiyor. Bu darboğaz hangi mimariye özgüdür?",
     "options": ["Harvard", "Yalnız RISC", "Von Neumann", "Yalnız ARM"], "answer": 2,
     "explain": "Von Neumann'da komut ve veri **aynı belleği ve yolu** paylaşır; Harvard'da ayrıdır."},
    {"week": "dn-h4", "q": "Von Neumann mimarisindeki darboğaz sorununu azaltmak için geliştirilen çözüm hangisidir?",
     "options": ["Mikro-kod", "Bayraklar", "Daha uzun komutlar", "Önbellek (cache)"], "answer": 3,
     "explain": "Komut ve veriler işlem birimine yakın, ayrı önbelleklerde tutularak darboğaz azaltılır."},
    {"week": "dn-h4", "q": "Komut ve verileri ayrı belleklerde saklayan, daha hızlı ve güvenli olup mikrodenetleyicilerde tercih edilen mimari hangisidir?",
     "options": ["Von Neumann", "Harvard", "CISC", "Mainframe"], "answer": 1,
     "explain": "Harvard (yalıtılmış çift bellek). Von Neumann ise kişisel bilgisayar işlemcilerinde kullanılır."},
    {"week": "dn-h4", "q": "Aşağıdakilerden hangisi CISC mimarisinin özelliklerinden biridir?",
     "options": ["Komutların mikro-kodla çalıştırılması", "Komut uzunluklarının sabit olması", "Az sayıda ve basit komut bulunması", "Belleğe yalnız yükle/sakla ile erişilmesi"], "answer": 0,
     "explain": "CISC: çok sayıda karmaşık komut, mikro-kod, değişken komut uzunluğu, yüksek maliyet ve güç tüketimi. Diğer şıklar RISC özellikleridir."},
    {"week": "dn-h4", "q": "Aşağıdakilerden hangisi RISC mimarisinin özelliği DEĞİLDİR?",
     "options": ["Komut uzunluklarının sabit olması", "Çok sayıda yazmaç kullanılması", "Her işe özel karmaşık komut bulunması", "Belleğe yalnız okuma/yazma için erişilmesi"], "answer": 2,
     "explain": "'Her eylem için bir komut' CISC'e aittir. RISC'te az sayıda basit komut vardır."},
    {"week": "dn-h4", "q": "Intel, AMD ve VIA firmaları yaygın olarak hangi mimaride işlemci üretir?",
     "options": ["CISC", "RISC", "ARM", "Harvard"], "answer": 0,
     "explain": "Slayta göre Intel, AMD ve VIA CISC; Qualcomm, Samsung, MediaTek, HiSilicon, NVIDIA ARM tabanlı işlemci üretir."},
    {"week": "dn-h4", "q": "Akıllı telefonlarda ARM işlemcilerin tercih edilmesinin temel nedeni nedir?",
     "options": ["CISC yapısıyla karmaşık komut içermesi", "x86 programlarını doğrudan çalıştırması", "Önbelleğe hiç ihtiyaç duymaması", "RISC yapısıyla az güç tüketmesi"], "answer": 3,
     "explain": "**Acorn RISC Machine**: basit ve sabit uzunluklu komutlar, düşük güç tüketimi."},
    {"week": "dn-h4", "q": "MUL 01,02 CISC'te tek komutken ARM'de LOAD, LOAD, PROD, STORE olarak yazılır. Bu fark neyi gösterir?",
     "options": ["RISC'te çarpma işlemi donanımla yapılamaz", "RISC'te belleğe erişim ve hesap ayrı komutlardır", "CISC'te bellek yerine yalnız yazmaç kullanılır", "CISC'te her komut tek saat darbesinde biter"], "answer": 1,
     "explain": "RISC'te 4 basit komut, CISC'te **mikro-kodla** açılan 1 karmaşık komut vardır."},
    {"week": "dn-h4", "q": "Komut döngüsünün doğru sıralaması hangisidir?",
     "options": ["Çöz, getir, çalıştır, yaz", "Getir, çalıştır, çöz, yaz", "Getir, çöz, çalıştır, yaz", "Getir, çöz, yaz, çalıştır"], "answer": 2,
     "explain": "Fetch → Decode → Execute → Write Back."},
    {"week": "dn-h4", "q": "Komut döngüsünde kodların parametrelerinden ayrıştırılarak ALU için anlamlı hâle getirildiği aşama hangisidir?",
     "options": ["Fetch", "Decode", "Execute", "Write Back"], "answer": 1,
     "explain": "Decode (çöz) aşamasını kod çözücü yapar."},
    {"week": "dn-h4", "q": "İşlem sonucunun komutun gerektirdiği biçimde yazmaca veya doğrudan RAM'e yazıldığı aşama hangisidir?",
     "options": ["Yaz (write back)", "Getir (fetch)", "Kodu çöz (decode)", "Çalıştır (execute)"], "answer": 0,
     "explain": "Write Back aşamasında sonuç yazmaca veya RAM'e kaydedilir."},
    {"week": "dn-h4", "q": "Yazmaçların (register) boyutu neye göre belirlenir?",
     "options": ["Takılı RAM'in kapasitesine", "Önbelleğin boyutuna", "Saat sinyalinin hızına", "İşlemcinin veri uzunluğuna"], "answer": 3,
     "explain": "Yazmaçlar geçici hafıza birimleridir ve işlemci veri uzunluğu kadar (örn. 64 bit) boyuta sahiptir."},
    # ───────────────────────── 5. Hafta · İşlemcilerin Farklı Özellikleri ─────────────────────────
    {"week": "dn-h5", "q": "64 bitlik bir işlemci 32 bitlik olana göre tek saat darbesinde iki kat uzun veriyi işliyor. Bu özelliğe ne denir?",
     "options": ["Saat frekansı", "FSB hızı", "Kelime uzunluğu", "Komut kümesi"], "answer": 2,
     "explain": "**Kelime uzunluğu** ALU'nun ve veri yolunun bit sayısıyla belirlenir."},
    {"week": "dn-h5", "q": "Bir doubleword kaç nibble eder?",
     "options": ["4", "2", "16", "8"], "answer": 3,
     "explain": "Doubleword 32 bit, nibble 4 bittir: 32 / 4 = **8**. (Bayt 8, word 16 bit.)"},
    {"week": "dn-h5", "q": "İşlemci saat sinyali için aşağıdakilerden hangisi YANLIŞTIR?",
     "options": ["Periyot, frekansın karesine eşittir", "Frekansın birimi Hertz'dir", "Sinyalin yükselen ve alçalan kenarı vardır", "1 GHz, saniyede bir milyar darbedir"], "answer": 0,
     "explain": "Periyot frekansın karesi değil **tersidir**: T = 1/f."},
    {"week": "dn-h5", "q": "İşlemcinin kuzey köprüsü (Northbridge) ile iletişim hızını ifade eden FSB'de 1066 MHz ve 2000 MHz hızlara karşılık gelen bant genişlikleri sırasıyla hangisidir?",
     "options": ["4,2 GB/s ve 8,0 GB/s", "10,6 GB/s ve 12,8 GB/s", "8,5 GB/s ve 16,0 GB/s", "1,0 GB/s ve 2,0 GB/s"], "answer": 2,
     "explain": "Slayt s.9: 1066 MHz → **8,5 GB/s** · 1333 MHz → 10,6 GB/s · 1600 MHz → 12,8 GB/s · 2000 MHz → **16,0 GB/s**."},
    {"week": "dn-h5", "q": "16 bitlik adres hattına sahip bir mikroişlemcinin doğrudan adresleyebileceği bellek büyüklüğü ne kadardır?",
     "options": ["32 KB", "64 KB", "16 KB", "128 KB"], "answer": 1,
     "explain": "2¹⁶ = 65.536 bellek gözü; 65.536 / 1024 = **64 KB**."},
    {"week": "dn-h5", "q": "Aşağıdakilerden hangisi bir adresleme modu DEĞİLDİR?",
     "options": ["Dolaylı adresleme", "Optik adresleme", "Bağıl adresleme", "Acil adresleme"], "answer": 1,
     "explain": "Slayt s.12–13'teki 6 mod: Acil, Kaydedici, Doğrudan, Dolaylı, Sıralı ve Bağıl adresleme."},
    {"week": "dn-h5", "q": "Dört çekirdekli işlemcide 1. çekirdeğin hesapladığı veriyi 3. çekirdek RAM'e gitmeden alabiliyor. Bunu hangi önbellek sağlar?",
     "options": ["L1", "L2", "TLB", "L3"], "answer": 3,
     "explain": "L1 ve L2 genelde çekirdeğe özeldir; **L3 bütün çekirdeklerce paylaşılır**. Arama sırası L1 → L2 → L3 → RAM."},
    {"week": "dn-h5", "q": "Görev Yöneticisi \"4 çekirdek, 8 mantıksal işlemci\" gösteriyor. Bunun nedeni nedir?",
     "options": ["Hız aşırtma", "Çift kanallı RAM", "Hyper-Threading", "L3 önbellek"], "answer": 2,
     "explain": "**Hyper-Threading** bir fiziksel çekirdeğe iki iş akışı verir; işletim sistemi bunu iki işlemci sayar."},
    {"week": "dn-h5", "q": "İşlemcinin altı düz temas noktalı, pinler ise anakart yuvasında. Bu paket tipi hangisidir?",
     "options": ["LGA", "PGA", "DIP", "BGA"], "answer": 0,
     "explain": "**LGA**'da pinler sokettedir. PGA'da pinler işlemcinin altındadır ve eğilme riski taşır."},
    {"week": "dn-h5", "q": "Üretim teknolojisi 0,13 mikrondan 0,09 mikrona inerse aynı yüzeye ne olur?",
     "options": ["Daha az transistör sığar", "İletkenler kalınlaşır", "Saat sinyali durur", "Daha çok transistör sığar"], "answer": 3,
     "explain": "Mikron, çipteki **en küçük iletkenin kalınlığıdır**; incelince yoğunluk artar."},
    {"week": "dn-h5", "q": "Intel 8080 (1974), Pentium 4 (2000) ve Core i9 (2017+) için yaklaşık transistör sayıları hangisidir?",
     "options": ["600, 42 bin, 4,2 milyon", "6 bin, 42 milyon, 4,2 milyar", "60 bin, 4,2 milyon, 420 milyon", "6 bin, 420 bin, 42 milyon"], "answer": 1,
     "explain": "Slayt s.21: Intel 8080 → **6.000**, Pentium 4 → **42 milyon**, Intel i9 → **4,2 milyar**."},
    {"week": "dn-h5", "q": "Bir işlemcinin veri yolu çift yönlüyken adres yolu neden tek yönlüdür?",
     "options": ["Adresler bellekte üretilip işlemciye geldiği için", "Adres yolu yalnız güç taşımak için kullanıldığı için", "Adresi yalnız işlemci belirleyip dışarı verdiği için", "Adresler veri yolundan geri okunamadığı için"], "answer": 2,
     "explain": "Hangi hücreye erişileceğine **işlemci karar verir**; veri ise okunur da yazılır da."},
    {"week": "dn-h5", "q": "Mikroişlemcili sistemde birimler arasındaki ilişkiyi ve zamanlamayı düzenleyen sinyallerin iletildiği hat hangisidir?",
     "options": ["Kontrol yolu", "Adres yolu", "Veri yolu", "AGP yolu"], "answer": 0,
     "explain": "Slayt s.25: Birimler arası ilişkiyi düzenleyen sinyalleri **kontrol yolu** taşır; komut/veri aktarımını ise çift yönlü **veri yolu** yapar."},
    {"week": "dn-h5", "q": "4 aşamalı (F–D–E–WB) bir işlemcide 10 komut, pipeline ile kaç saat darbesinde biter?",
     "options": ["13", "40", "10", "14"], "answer": 0,
     "explain": "k + (n − 1) = 4 + 9 = **13**. Pipeline olmasaydı 10 × 4 = 40 darbe gerekirdi."},
    {"week": "dn-h5", "q": "İçinde çok çabuk buharlaşabilen ve yoğunlaşabilen özel bir sıvı bulunan; ısınan sıvının buharlaşıp yukarı çıktığı ve fanla soğuyup yoğunlaşarak aşağı indiği soğutma yöntemi hangisidir?",
     "options": ["Pasif alüminyum blok", "Termal macun", "Isı borusu (heat pipe)", "Peltier soğutucu"], "answer": 2,
     "explain": "Slayt s.27: Isıl boru (heat pipe) faz değişimi (buharlaşma → yükselme → fanla soğuyup yoğunlaşma → aşağı inme) döngüsüyle çalışır."},
    {"week": "dn-h5", "q": "İşlemciye hız aşırtma yapıldıktan sonra bilgisayar yoğun işlerde donmaya başladı. En olası açıklama nedir?",
     "options": ["Sabit diskin dolması", "Isınma ve kararsız çalışma", "IRQ numaralarının bitmesi", "Kelime uzunluğunun değişmesi"], "answer": 1,
     "explain": "Overclock saat hızını ve **ısıyı** artırır; işlemci işlere yetişemeyip kararsızlaşabilir."},
    {"week": "dn-h5", "q": "Hangi belirti işlemciyle ilgili bir soruna işaret edebilir?",
     "options": ["Yazıcıda kâğıdın sıkışması", "Tarayıcı çerezlerinin silinmesi", "İki cihazda IP adresinin çakışması", "Açılışta uzun uzun bip sesi gelmesi"], "answer": 3,
     "explain": "Slayt s.30: 1) Açılmama + uzun uzun bip sesi, 2) Aniden donma/kapanma, 3) Kasa çalışırken ekrana görüntü gelmemesi (ekran kartı/kablo sağlamsa)."},
    {"week": "dn-h5", "q": "DDR5 belleğin DDR4'e göre başlıca kazancı nedir?",
     "options": ["Daha çok güç, daha az bant genişliği", "Elektrik kesilince veriyi koruması", "Daha az güç, daha çok bant genişliği", "DDR4 yuvalarına takılabilmesi"], "answer": 2,
     "explain": "Slayt s.18: DDR5 daha düşük güç tüketimi ve daha yüksek bant genişliği sunar."},
    {"week": "dn-h5", "q": "Aşağıdakilerden hangisi işlemcinin hızını artıran temel etmenler arasında SAYILMAZ?",
     "options": ["Kasadaki sürücü bölmesi sayısı", "İşlemcinin kelime uzunluğu", "İşlemcinin komut kümesi türü", "Belleğe erişim hızı"], "answer": 0,
     "explain": "Slayt s.8: Tasarım teknolojisi, kelime uzunluğu, komut kümesi, zamanlama/kontrol, kesme altyordamları ve bellek/G-Ç erişim hızı 6 temel etmendir."},
    {"week": "dn-h5", "q": "20 bitlik adres yoluna sahip bir işlemci doğrudan kaç bayt (veya MB) bellek adresleyebilir?",
     "options": ["64 KB", "1 MB", "512 KB", "4 GB"], "answer": 1,
     "explain": "Her adres hattı kapasiteyi iki katına çıkarır: 16 bit = 64 KB, 20 bit = 2²⁰ = 1.048.576 bayt = **1 MB**, 32 bit = 4 GB."},
    # ───────────────────────── 6. Hafta · Bellek Düzeni ─────────────────────────
    {"week": "dn-h6", "q": "Hangi sıralama hızlıdan yavaşa doğrudur?",
     "options": ["L1, yazmaç, L3, RAM, SSD", "Yazmaç, L1, RAM, L3, SSD", "RAM, yazmaç, L1, L3, SSD", "Yazmaç, L1, L3, RAM, SSD"], "answer": 3,
     "explain": "Slayt s.2: Hız sıralaması `Yazmaçlar > L1 > L2 > L3 > RAM > İkincil bellek`; kapasite sıralaması ise bunun tam tersidir."},
    {"week": "dn-h6", "q": "Hiyerarşide yukarı çıkıldıkça (SSD → RAM → cache → yazmaç) ne olur?",
     "options": ["Hız azalır, kapasite artar", "Hız ve kapasite artar", "Hız ve kapasite azalır", "Hız artar, kapasite azalır"], "answer": 3,
     "explain": "Hızlı bellek pahalı olduğundan **küçük** yapılır; en küçük ve hızlı olan yazmaçlardır."},
    {"week": "dn-h6", "q": "Bilgisayar ilk açıldığında gerçekleştirilen bellek ve sistem başlatma adımlarının doğru sırası hangisidir?",
     "options": ["BIOS, uygulama, POST, işletim sistemi", "POST, BIOS, işletim sistemi, uygulama", "İşletim sistemi, POST, BIOS, uygulama", "POST, işletim sistemi, BIOS, uygulama"], "answer": 1,
     "explain": "Slayt s.3: ROM'dan POST → bellek denetleyicisi okuma/yazma testi → BIOS → OS diskten RAM'e → çalıştırılan uygulama RAM'e."},
    {"week": "dn-h6", "q": "Çalışmakta olan bir uygulama kullanıcı tarafından kapatıldığında bellekte ne olur?",
     "options": ["RAM'deki kopyası bilgisayar kapanana dek kilitli kalır", "RAM'deki işletim sistemi de silinip yeniden yüklenir", "RAM'deki kopyası silinir, kaydedilen veri diskte kalır", "Program ve verileri L1 önbelleğe taşınıp saklanır"], "answer": 2,
     "explain": "Slayt s.4: Kapatılan uygulamanın işlemleri diske kaydedilir ve RAM'deki kopyaları boşaltılır."},
    {"week": "dn-h6", "q": "Tampon bellek / ön bellek (Cache Memory) için aşağıdakilerden hangisi YANLIŞTIR?",
     "options": ["Programcı onu adresini yazarak kullanır", "Sık kullanılan veri ve komutları tutar", "RAM'den hızlı, kapasitesi küçüktür", "Genellikle işlemcinin içinde bulunur"], "answer": 0,
     "explain": "Slayt s.7: 'Programcılar tarafından **adreslenemezler**.' Cache yönetimi donanım tarafından otomatik yapılır."},
    {"week": "dn-h6", "q": "Aşağıdakilerden hangisi işlemcideki yazmaç türlerinden biri DEĞİLDİR?",
     "options": ["Komut ve gösterici yazmaçları", "Genel amaçlı yazmaçlar", "Sabit değer yazmaçları", "Optik disk yazmaçları"], "answer": 3,
     "explain": "Slayt s.6: Veri, genel amaçlı, ondalık, sabit, özel amaçlı, komut ve gösterici yazmaçları."},
    {"week": "dn-h6", "q": "Elektrik kesilince içeriğini koruyan RAM türleri hangi seçenekte birlikte verilmiştir?",
     "options": ["NVRAM, PRAM, FRAM", "SRAM, DRAM, SDRAM", "PROM, EPROM, EEPROM", "FPM, EDO, BEDO"], "answer": 0,
     "explain": "Sınıflandırma ağacı: RAM → Uçucu (SRAM, DRAM) ve **Kalıcı (NVRAM, PRAM, FRAM)**. PROM/EPROM/EEPROM ise Programlanabilir ROM grubundadır."},
    {"week": "dn-h6", "q": "RAM'e neden \"rastgele erişimli\" denir?",
     "options": ["Veriler rastgele hücrelere dağıtıldığı için", "Her hücreye aynı sürede ulaşılabildiği için", "Güç kesilince veriler rastgele bozulduğu için", "Adresler her açılışta yeniden belirlendiği için"], "answer": 1,
     "explain": "Teyp gibi baştan sarmak gerekmez; ilk ve son hücrenin **erişim süresi aynıdır**. RAM ayrıca uçucudur."},
    {"week": "dn-h6", "q": "RAM'de Oku/Yaz (Read/Write) kontrol girişi yüksek değerde (`1`) ve düşük değerde (`0`) olduğunda sırasıyla hangi işlemler gerçekleşir?",
     "options": ["1 → Yazma, 0 → Okuma", "1 → Silme, 0 → Tazeleme", "1 → Okuma, 0 → Yazma", "1 → POST, 0 → Uyku"], "answer": 2,
     "explain": "Slayt s.13: Oku/Yaz kontrolü **1 (yüksek)** iken **okuma**, **0 (düşük)** iken **yazma** işlemi gerçekleştirilir."},
    {"week": "dn-h6", "q": "SRAM hücresi neden tazeleme istemez?",
     "options": ["Bilgiyi tek bir kondansatörde tuttuğu için", "Bilgiyi manyetik yüzeye yazdığı için", "Bilgiyi yakılmış sigortalarla sakladığı için", "Bilgiyi flip-flop devresinde tuttuğu için"], "answer": 3,
     "explain": "6 transistörlü **flip-flop** güç olduğu sürece durumunu korur. Kondansatörlü yapı DRAM'dir ve sızıntı yüzünden tazelenir."},
    {"week": "dn-h6", "q": "ASRAM, BSRAM ve PBSRAM kısaltmaları hangi bellek sınıfının alt türleridir?",
     "options": ["Dinamik RAM (DRAM)", "Statik RAM (SRAM)", "ROM", "Flash bellek"], "answer": 1,
     "explain": "Slayt s.14: Asynchronous SRAM (ASRAM), Burst SRAM (BSRAM), Pipeline Burst SRAM (PBSRAM)."},
    {"week": "dn-h6", "q": "DRAM neden saniyede birçok kez tazelenmek zorundadır?",
     "options": ["Kondansatördeki yük zamanla boşaldığı için", "Transistör her okumada yandığı için", "Flip-flop her saat darbesinde sıfırlandığı için", "Veri yolu yükü geri emdiği için"], "answer": 0,
     "explain": "1 bit = 1 kondansatör + 1 transistör. Dolu 1, boş 0; yük **sızdığı** için yenilenmelidir."},
    {"week": "dn-h6", "q": "DRAM hücresindeki kondansatörün sığası C = ε·A/d ile verilir. Hücre küçülüp A yarıya inerken d sabit kalırsa sığa ne olur?",
     "options": ["İki katına çıkar", "Değişmez", "Yarıya iner", "Dörtte birine iner"], "answer": 2,
     "explain": "A levha **alanı**, d levhalar **arası uzaklıktır**; C, A ile doğru orantılıdır."},
    {"week": "dn-h6", "q": "Aşağıdakilerden hangisi DRAM alt türlerinden biri DEĞİLDİR?",
     "options": ["SDRAM", "RDRAM", "PBSRAM", "EDO DRAM"], "answer": 2,
     "explain": "PBSRAM bir **SRAM** türüdür. FPM, EDO, BEDO, RDRAM, SDRAM ve DDR–DDR5 ise DRAM ailesindedir (s.10, s.17)."},
    {"week": "dn-h6", "q": "SDRAM, DDR SDRAM, DDR2 SDRAM ve DDR3 SDRAM'in prefetch (ön getirme) tampon değerleri sırasıyla hangisidir?",
     "options": ["1n – 2n – 3n – 4n", "1n – 2n – 4n – 8n", "2n – 4n – 8n – 16n", "8n – 4n – 2n – 1n"], "answer": 1,
     "explain": "Slayt s.22–25 diyagramları: SDRAM = **1n**, DDR = **2n**, DDR2 = **4n**, DDR3 = **8n prefetch**."},
    {"week": "dn-h6", "q": "İşlemci çalışırken ihtiyaç duyduğu bir veriyi tampon belleklerde (L1/L2/L3 cache) bulamazsa ne yapar?",
     "options": ["RAM'e başvurur", "Sabit diske başvurur", "BIOS'tan okur", "Komutu atlar"], "answer": 0,
     "explain": "Slayt s.7: Cache miss durumunda işlemci bir alt bellek kademesi olan ana belleğe (RAM) yönelir."},
    {"week": "dn-h6", "q": "DRAM matrisinde satır ve sütun seçimi için kullanılan kontrol sinyali çifti hangisidir?",
     "options": ["IRQ ve DMA", "PGA ve LGA", "MAR ve MBR", "RAS ve CAS"], "answer": 3,
     "explain": "Slayt s.16 diyagramı: Satırlar **RAS** (Row Address Strobe), sütunlar **CAS** (Column Address Strobe) ile seçilir."},
    {"week": "dn-h6", "q": "Önbelleği 16 MB SRAM yerine 16 MB DRAM ile yapmak neden kötü bir fikirdir?",
     "options": ["DRAM güç kesilince veriyi koruyamaz, SRAM korur", "DRAM hücresi SRAM hücresinden fazla yer kaplar", "DRAM'in birim maliyeti SRAM'den yüksektir", "Tazeleme ve erişim gecikmesi işlemciyi bekletir"], "answer": 3,
     "explain": "SRAM'in seçilme nedeni **hızdır**. İkisi de uçucudur; DRAM daha küçük ve ucuzdur."},
    {"week": "dn-h6", "q": "32 GB ana belleğin SRAM ile yapılmamasının başlıca nedeni nedir?",
     "options": ["DRAM'den yavaş olup işlemciyi bekletmesi", "Sürekli tazelenmek zorunda olması", "Bit başına çok daha pahalı olması", "Yalnızca okunabilir bir bellek olması"], "answer": 2,
     "explain": "SRAM'de bit başına 6 transistör, DRAM'de **1 transistör + 1 kondansatör** vardır."},
    {"week": "dn-h6", "q": "Bellek sınıflandırma şemasına göre aşağıdakilerden hangisi 'Programlanamayan ROM' grubundadır?",
     "options": ["PROM", "Mask ROM", "EPROM", "Flash"], "answer": 1,
     "explain": "Slayt s.10: ROM Bellekler → Programlanamayan (ROM) ve Programlanabilir (PROM, EPROM, EEPROM, Flash)."},
    # ───────────────────────── 7. Hafta · Bellekler: RAM, ROM ve Sanal Bellek ─────────────────────────
    {"week": "dn-h7", "q": "Bir RAM modülünün etiketinde yer alan `3-2-2-7` zamanlama (timing) değerleri sırasıyla hangi parametreleri gösterir?",
     "options": ["CL – tRCD – tRP – tRAS", "tRAS – tRP – tRCD – CL", "Frekans – Voltaj – Kanal – Parite", "L1 – L2 – L3 – RAM"], "answer": 0,
     "explain": "Slayt s.4 (Şekil 1): Timing sırası **CL (CAS Latency) – tRCD (RAS to CAS) – tRP (RAS Precharge) – tRAS (Active to Precharge)** şeklindedir."},
    {"week": "dn-h7", "q": "Aynı frekanstaki iki modülden biri CL2, diğeri CL3. Hangisi seçilmeli ve neden?",
     "options": ["CL2; sütun gecikmesi bir çevrim daha kısadır", "CL3; her çevrimde daha çok veri taşır", "CL2; daha çok bellek kanalı destekler", "Fark etmez; CL yalnız ROM'larda anlamlıdır"], "answer": 0,
     "explain": "CL, sütun erişiminde beklenen **saat darbesi** sayısıdır; aynı frekansta küçük olan hızlıdır."},
    {"week": "dn-h7", "q": "Çift eşlikte `01101101` ve `10101100` baytlarının parite bitleri sırasıyla nedir?",
     "options": ["0 ve 1", "1 ve 1", "0 ve 0", "1 ve 0"], "answer": 3,
     "explain": "01101101'de beş tane 1 var (tek) → parite 1. 10101100'da dört tane 1 var (çift) → parite 0."},
    {"week": "dn-h7", "q": "Sunucuda bir bellek biti bozuldu; sistem hatayı düzeltip çalışmaya devam etti. Bellekte ne vardır?",
     "options": ["Parite", "SPD", "ECC", "CAS"], "answer": 2,
     "explain": "**Parite** (8+1 bit) hatayı yalnız fark eder; **ECC** hem bulur hem düzeltir."},
    {"week": "dn-h7", "q": "DIMM, SIMM'e göre neden daha geniş veri yolu sunabilir?",
     "options": ["İki yüzündeki pinler birbirine bağlı olduğu için", "İki yüzündeki pinler bağımsız olduğu için", "Yalnız tek yüzünde pin bulunduğu için", "Üzerinde kendi işlemcisini taşıdığı için"], "answer": 1,
     "explain": "SIMM'de karşılıklı pinler **aynı** sinyali taşır; DIMM'de her yüz ayrı bağlantıdır."},
    {"week": "dn-h7", "q": "RAM'i taktın, hiçbir ayar yapmadan BIOS doğru hız ve zamanlamayı seçti. Bu bilgiyi nereden okudu?",
     "options": ["İşlemcideki L3 önbellekten", "Diskteki sayfa dosyasından", "Modüldeki SPD yongasından", "Anakarttaki parite bitinden"], "answer": 2,
     "explain": "**SPD** (Serial Presence Detect), modül üzerindeki küçük EEPROM'dur."},
    {"week": "dn-h7", "q": "Ardışık adreslerdeki verileri tek adres göndererek peş peşe okumaya ne denir?",
     "options": ["Banking", "Parity", "Refresh", "Bursting"], "answer": 3,
     "explain": "**Bursting** ardışık verinin hızlı aktarımıdır; **bank** ise bağımsız çalışabilen bellek bölümüdür."},
    {"week": "dn-h7", "q": "Tek 16 GB modül yerine aynı hızda 2 × 8 GB takıldı. Çift kanal çalışınca ne kazanılır?",
     "options": ["Veri yolu 64 bitten 128 bite çıkar", "Toplam kapasite 32 GB'a çıkar", "RAM'in saat frekansı ikiye katlanır", "Veriler iki modülde yedeklenir"], "answer": 0,
     "explain": "Her kanal **64 bittir**; MCH ikisine paralel erişir ve bant genişliği artar."},
    {"week": "dn-h7", "q": "Çoklu kanal çalışacak RAM modüllerini anakarta takarken aşağıdakilerden hangisine dikkat EDİLMEZ?",
     "options": ["Modüllerin kapasitesinin aynı olmasına", "Sabit diskin dönüş hızının aynı olmasına", "Modüllerin hızının aynı olmasına", "Eşleşen kanal yuvalarının seçilmesine"], "answer": 1,
     "explain": "Slayt s.11: Eşleşen slotlar, aynı üretici ve hız, aynı kapasite ve benzer bellek çipi sayısı önerilir."},
    {"week": "dn-h7", "q": "Alüminyum kanatçıklı ama fansız bir RAM modülü nasıl soğutulmaktadır?",
     "options": ["Aktif soğutmayla", "Sıvı soğutmayla", "Soğutma yoktur", "Pasif soğutmayla"], "answer": 3,
     "explain": "Kanatçık/ısı yayıcı **pasif**, fanla hava üfleme **aktif** soğutmadır."},
    {"week": "dn-h7", "q": "Genellikle lityum pil desteğiyle elektrik kesilse bile veriyi koruyan ve tıbbi cihazlar ile uzay araçlarında kullanılan kalıcı RAM örneği hangisidir?",
     "options": ["SRAM", "NVRAM", "EDO DRAM", "PROM"], "answer": 1,
     "explain": "Slayt s.13: Pil destekli NVRAM elektrik kesilse de veriyi korur; tıbbi cihazlar ve uzay araçlarında kullanılır."},
    {"week": "dn-h7", "q": "Apple Macintosh sistemlerinde ekran çözünürlüğü, renk derinliği, saat dilimi ve başlatma sesi gibi sistem ayarlarını saklayan kalıcı RAM hangisidir?",
     "options": ["FRAM", "SDRAM", "PRAM", "EPROM"], "answer": 2,
     "explain": "Slayt s.14: PRAM (Parameter RAM) Macintosh sistem parametrelerini saklar."},
    {"week": "dn-h7", "q": "Ferroelektrik kristal/kapasitör kullanan, düşük voltajlı, periyodik tazeleme GEREKTİRMEYEN ve akıllı kartlar / kablosuz sistemler / PDA'larda kullanılan kalıcı RAM hangisidir?",
     "options": ["FRAM", "DRAM", "SRAM", "SDRAM"], "answer": 0,
     "explain": "Slayt s.15: FRAM periyodik tazeleme gerektirmez, düşük voltajda yüksek performansla kalıcı veri saklar."},
    {"week": "dn-h7", "q": "Sabit AND dizisi ile sigortalı programlanabilir OR dizisinden oluşan ve özel programlayıcıyla YALNIZCA BİR KEZ yazılıp bir daha silinemeyen bellek hangisidir?",
     "options": ["EPROM", "PROM", "EEPROM", "Flash"], "answer": 1,
     "explain": "Slayt s.17–18 (Şekil 10): PROM (Programmable ROM) tek seferlik yazılır, silme ve yeniden yazma yoktur."},
    {"week": "dn-h7", "q": "Üzerinde şeffaf bir pencere bulunan ve ultraviyole (UV) ışınlarıyla silinip yeniden programlanabilen ROM türü hangisidir?",
     "options": ["PROM", "EEPROM", "EPROM", "FRAM"], "answer": 2,
     "explain": "Slayt s.19: EPROM (Erasable Programmable ROM) pencereli çip yapısına sahiptir ve UV ışınlarıyla silinir."},
    {"week": "dn-h7", "q": "Aşağıdakilerden hangisi EPROM'un dezavantajlarından biri DEĞİLDİR?",
     "options": ["Silmek için çipin sökülmesi", "Silmenin dakikalar sürmesi", "Silme sırasında bütün içeriğin gitmesi", "Tek baytın yazılımla silinebilmesi"], "answer": 3,
     "explain": "Slayt s.20–21: Devre üzerinde yazılımla seçili veriyi elektriksel silmek EPROM'un değil **EEPROM**'un özelliğidir."},
    {"week": "dn-h7", "q": "EEPROM neden sistemdeki normal RAM belleğin yerine kullanılamaz?",
     "options": ["Yazması çok yavaş olduğu için", "Elektrik kesilince silindiği için", "Ancak UV ışığıyla silindiği için", "Yalnızca bir kez yazıldığı için"], "answer": 0,
     "explain": "Slayt s.22: EEPROM'da yazma (~10 ms/byte) nanosaniyeler mertebesindeki RAM'e göre çok yavaştır ve maliyeti yüksektir."},
    {"week": "dn-h7", "q": "USB belleğin güç kesilince veriyi koruyor ama yıllarca yoğun yazınca bozulabiliyor. Bu iki özellik hangi bellek türünü anlatır?",
     "options": ["DRAM", "PROM", "SRAM", "Flash"], "answer": 3,
     "explain": "**Flash**, EEPROM ailesindendir: elektriksel silinir, kalıcıdır, **yazma-silme ömrü sınırlıdır**."},
    {"week": "dn-h7", "q": "8 GB RAM'li bilgisayarda açık programlar 10 GB istiyor ama hiçbiri kapanmıyor; yalnızca sistem yavaşlıyor. Bunu ne sağlar?",
     "options": ["Sanal bellek", "Ön bellek", "ECC bellek", "Gölge ROM"], "answer": 0,
     "explain": "İşletim sistemi RAM'e sığmayan sayfaları **diske** taşır; disk yavaş olduğundan sistem ağırlaşır."},
    {"week": "dn-h7", "q": "Aşağıdaki C kodu 8 bitlik bir dizgenin çift eşlik (parite) bitini hesaplamaktadır. Çıktısı nedir?", "lang": "c",
     "code": "const char *v = \"01101101\";\nint s = 0;\nfor (int i = 0; v[i]; i++)\n    if (v[i] == '1') s++;\nprintf(\"%d %d\\n\", s, s % 2);",
     "options": ["4 0", "5 1", "5 0", "3 1"], "answer": 1,
     "explain": "`01101101` içinde **5** adet `'1'` vardır (`s = 5`, tek sayı); `5 % 2 = 1` olduğundan parite biti **1** olur (Şekil 2 alt örnek).",
     "run": "#include <stdio.h>\nint main() {\n    const char *v = \"01101101\";\n    int s = 0;\n    for (int i = 0; v[i]; i++)\n        if (v[i] == '1') s++;\n    printf(\"%d %d\\n\", s, s % 2);\n    return 0;\n}\n",
     "expect": "5 1"},
    # ── 8. Hafta: Disk arabirimleri, RAID, NAS ──
    {"week": "dn-h8", "q": "SATA güç kablosu yerine SATA veri kablosunu elinle ayırt etmek istiyorsun. Veri kablosu hangisidir?",
     "options": ["15 pinli, geniş olan", "4 pinli Molex uçlu olan", "7 pinli, dar olan", "40 pinli yassı şerit olan"], "answer": 2,
     "explain": "SATA **veri** 7 pin, SATA **güç** 15 pindir. 40 pinli şerit PATA kablosudur."},
    {"week": "dn-h8", "q": "3 TB'lık 5 diskle kurulan RAID 5 dizisinin kullanılabilir kapasitesi kaç TB'tır?",
     "options": ["15", "12", "9", "3"], "answer": 1,
     "explain": "(n − 1) × disk = 4 × 3 = **12 TB**; bir disklik alan eşliğe gider."},
    {"week": "dn-h8", "q": "3 TB'lık 5 diskle kurulan RAID 6 dizisinin kullanılabilir kapasitesi kaç TB'tır?",
     "options": ["12", "15", "6", "9"], "answer": 3,
     "explain": "(n − 2) × disk = 3 × 3 = **9 TB**."},
    {"week": "dn-h8", "q": "Aynı anda iki diskin bozulmasına dayanabilen RAID seviyesi hangisidir?",
     "options": ["RAID 0", "RAID 4", "RAID 6", "RAID 5"], "answer": 2,
     "explain": "RAID 6 iki bağımsız eşlik tutar. RAID 4 ve 5 yalnız bir arızayı, RAID 0 hiçbirini karşılamaz."},
    {"week": "dn-h8", "q": "RAID 4'te görülen yazma darboğazını RAID 5 nasıl giderir?",
     "options": ["Eşlik bilgisini disklere dağıtarak", "Eşlik bilgisini iki ayrı diske yazarak", "Eşlik hesabını bütünüyle kaldırarak", "Veriyi bit düzeyinde bölüp yazarak"], "answer": 0,
     "explain": "RAID 4'te her yazma tek eşlik diskine uğrar; RAID 5'te **eşlik dağıtılmıştır**."},
    {"week": "dn-h8", "q": "Yalnızca performans isteyen, veri kaybını önemsemeyen kullanıcı iki diskle hangi seviyeyi kurmalıdır?",
     "options": ["RAID 0", "RAID 1", "RAID 5", "RAID 6"], "answer": 0,
     "explain": "RAID 0 şeritleme ile hız ve toplam kapasite verir, arıza toleransı yoktur. RAID 5 en az 3, RAID 6 en az 4 disk ister."},
    {"week": "dn-h8", "q": "RAID 1 kullanan bir sunucuda önemli bir klasör yanlışlıkla silindi. Ne olur?",
     "options": ["Klasör ikinci diskten geri gelir", "Klasör iki diskten de silinir", "Klasör eşlikten yeniden hesaplanır", "Dizi kendiliğinden RAID 0'a geçer"], "answer": 1,
     "explain": "Ayna her işlemi iki diske de uygular. **RAID yedekleme değildir**, yalnız disk arızasına karşı korur."},
    {"week": "dn-h8", "q": "Aynı M.2 yuvasına takılabilen iki SSD'den biri 550 MB/s, diğeri 3.500 MB/s okuyor. İkincisinin farkı en olası hangisidir?",
     "options": ["SATA protokolünü iki kabloyla kullanması", "Disklerinin daha hızlı dönmesi", "NTFS yerine ext4 ile biçimlendirilmesi", "PCIe üzerinden NVMe protokolü kullanması"], "answer": 3,
     "explain": "SATA yaklaşık 600 MB/s ile sınırlıdır. **NVMe protokolü** PCIe hatlarını kullanır; form faktörü aynı olabilir."},
    {"week": "dn-h8", "q": "Hangisi mantıksal (high-level) biçimlendirmenin sonucudur?",
     "options": ["Diskte izlerin oluşturulması", "Sektörlerin fiziksel olarak yazılması", "NTFS dosya sisteminin oluşturulması", "Master/slave ayarının yapılması"], "answer": 2,
     "explain": "High-level format **dosya sistemi** kurar. İz ve sektörler low-level formattır ve modern HDD'de üretimde yapılır."},
    {"week": "dn-h8", "q": "Aynı IDE kablosuna iki PATA disk takılıyor. Çakışmaması için ne yapılır?",
     "options": ["Jumper ile ikisi de master yapılır", "Terminasyon direnci takılır", "Jumper ile master/slave ayarlanır", "Diskler aynı SCSI ID'ye alınır"], "answer": 2,
     "explain": "**Device 0 = Master, Device 1 = Slave**; 80 iletkenli kabloda Cable Select de kullanılabilir."},
    {"week": "dn-h8", "q": "SAS ile ilgili hangisi YANLIŞTIR?",
     "options": ["SCSI komutlarını seri hattan iletir", "Aynı anda iki yönde veri taşır", "SATA disklerle de çalışabilir", "Kanal başına en çok 2 disk bağlar"], "answer": 3,
     "explain": "Kanal başına 2 disk **PATA**'nın sınırıdır; SAS teorik olarak 65535 aygıta ulaşır."},
    {"week": "dn-h8", "q": "Ofisteki Windows, Linux ve macOS bilgisayarların ağ üzerinden ortak dosya kullanması için en uygun çözüm hangisidir?",
     "options": ["NAS", "RAID 0", "mSATA", "Jumper"], "answer": 0,
     "explain": "**NAS** kendi IP adresiyle ağ üzerinden dosya hizmeti verir ve farklı işletim sistemlerini destekler."},
    {"week": "dn-h8", "q": "Hangisi diskin elektronik arızasına örnektir?",
     "options": ["Okuma kafasının plakaya çarpıp yüzeyi çizmesi", "Kontrol devresinin statik elektrikle bozulması", "Plakaların darbe sonucu yerinden oynaması", "Gövdeye toz girip kafanın takılması"], "answer": 1,
     "explain": "Diğer üçü mekanik arızadır. Statik elektrik ve güç sorunları **elektronik** devreleri bozar."},
    {"week": "dn-h8", "q": "Eşlik (parity) için ayrı bir disk ayıran ve BAYT düzeyinde şeritleme yapan seviye hangisidir?",
     "options": ["RAID 2", "RAID 4", "RAID 3", "RAID 5"], "answer": 2,
     "explain": "RAID 2 bit, **RAID 3 bayt**, RAID 4 blok düzeyindedir; RAID 5'te eşlik dağıtılmıştır."},
]
