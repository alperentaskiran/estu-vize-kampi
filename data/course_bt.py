"""Bilgi Teknolojileri (Öğr. Gör. Erkut BÖLÜKBAŞ) — 1.–5. hafta.

Kaynaklar: 1.hafta.pdf, 2.hafta.pdf, 3.hafta.pdf, 4.hafta-ag.pdf, 5.Hafta-html.pdf (4.hafta 159 sayfa, görüntü tabanlı;
slaytlar görsel olarak okunup aktarıldı).
Final dönemi eklemeleri: 8.Hafta-word.pdf, 9.hafta-excel.pdf, İLERİ_EXCEL_GELİŞTİRME_VE_UYUM_EĞİTİMİ_NOTLARI.pdf, 12.hafta.pdf.
"""

COURSE = {
    "id": "bt",
    "name": "Bilgi Teknolojileri",
    "short": "BT",
    "icon": "🖥️",
    "color": "#38bdf8",
    "teacher": "Öğr. Gör. Erkut BÖLÜKBAŞ",
    "sources": ["1.hafta.pdf", "2.hafta.pdf", "3.hafta.pdf", "4.hafta-ag.pdf", "5.Hafta-html.pdf",
                "8.Hafta-word.pdf", "9.hafta-excel.pdf", "İLERİ_EXCEL_GELİŞTİRME_VE_UYUM_EĞİTİMİ_NOTLARI.pdf", "12.hafta.pdf"],
    "weeks": [
        {
            "id": "bt-h1",
            "title": "1. Hafta — Bilgi Teknolojisine Giriş",
            "sources": ["1.hafta.pdf"],
            "summary": """
**Bilgi nedir?** Tek ve net bir tanımı yoktur; disipline, kültüre ve döneme göre değişir. Köken: Latince
*informare/informatio* → "şekil vermek / eğitmek". Orta Çağ'da *biçimlendirme*, modern dönemde *iletim*,
20. yy'da bilgi kuramıyla yeniden gündeme geldi. Francis Bacon: **"Bilgi güçtür."**

* **Irzık (2002):** Bilgi doğru olmalıdır; nicelik artışı nitelik artışı demek değildir.
* **Tekeli (2002):** Bilgi toplumun ürünüdür ve görecelidir (baraj örneği: çiftçi "sulama", çevreci "köy sular altında").
* Nesnel görüş: bilgi biz olmasak da vardır · Öznel görüş: insan kavramlarıyla işlenince ortaya çıkar.

**Veri → Enformasyon → Bilgi zinciri** (sınav puanı örneği):

| Kavram | Tanım | Örnek |
|---|---|---|
| **Veri** | İşlenmemiş ham gerçek parçası; tek başına anlamsız, düşük soyutluk | 45, 60, 72, 85, 92 |
| **Enformasyon** | Verinin işlenip bağlama oturtulmuş, özetlenmiş hâli | Ortalama 70,8; en yüksek 92; en düşük 45 |
| **Bilgi** | Eğitim/deneyim/yorumla edinilen genellenebilir içerik; karar vermeyi sağlar. Felsefede *"haklı çıkarılmış doğru inanç"* | "Genel başarı orta; bazı öğrenciler tekrar etmeli" |

**Bilgiden teknolojiye:** Merak → Gözlem → Deneyim → Bilgi → Uygulama = **Teknoloji**. Brooks (1994): *bilim yeni bilgi
üretir, teknoloji bu bilgiyi dönüştürür* (Edison elektriği keşfetmedi ama ampulü icat etti).

**Tarihsel gelişim (kronoloji):**
* Mağara resimleri (Lascaux, Altamira) → ilk bilgi depoları · **Quipu** (İnka, düğümlü ipler) · **Ishango kemiği** (MÖ ~20.000)
* **Abaküs** (MÖ ~2300, ilk taşınabilir hesap aracı) · Romalıların *Calculi* taşları → "calculator" kelimesinin kökeni
* Papirüs (Mısır), kil tablet (Mezopotamya) → bilgi ilk kez sistemli depolandı
* **Kâğıt** MS 105 Çin → 8. yy Semerkand üzerinden İslam dünyası → Avrupa
* **Matbaa** 1450 Gutenberg; ilk çoğaltılan kitap İncil; 1500'e kadar 20 milyon kitap
* Üniversiteler: Bologna (1088), Oxford (1096), Paris (1150)
* **Jacquard dokuma tezgâhı** (1801) → delikli kart → *programlanabilirlik* fikri
* **Charles Babbage:** Difference Engine (1822, tablolar; tamamlanamadı) · **Analytical Engine** (1837): Store=hafıza, **Mill=işlem birimi (CPU)**, delikli kart I/O, koşul ve döngü desteği
* **Ada Lovelace** (1842): Bernoulli sayılarını hesaplayan algoritma → **ilk bilgisayar programı**; makineyi evrensel sembol işleyici olarak gördü
* **Herman Hollerith** (1890): ABD nüfus sayımı, elektrikli delikli kart → Tabulating Machine Company → **IBM**
* **Colossus** (1943, Bletchley Park, Tommy Flowers): Lorenz şifresi, ~2500 vakum tüpü, ikili sistem, saniyede 5000 karakter
* **Alan Turing – Bombe:** Enigma'yı çözen elektromekanik çözümleyici; algoritma ve programlanabilirlik kavramları
* **ENIAC** (1945, Eckert & Mauchly): ~18.000 tüp, 30 ton, 167 m², **onluk sistem**, programlama **elle kablo takarak**; saniyede 5000 toplama, 357 çarpma; insandan 1000 kat hızlı

**Bilgisayar kuşakları:** 1. vakum tüpü (makine dili, manyetik tambur, ENIAC) · 2. **transistör** (Assembly, COBOL/FORTRAN, ferrit çekirdek bellek, IBM 1401) ·
3. **entegre devre (IC)** (çoklu programlama, IBM System/360) · 4. **mikroişlemci** (Intel 4004 – 1971, Apple I/II, Commodore 64, IBM PC 1981) ·
5. yapay zekâ, çok çekirdek, GPU, mobil, bulut.

**İnternet:** ARPANET (1969, ARPA/DARPA) — ilk bağlantı **UCLA–Stanford, 29 Ekim 1969**, "LOGIN" yazılırken sistem çöktü, sadece **"LO"** gitti;
paket anahtarlamalı ilk ağ, TCP/IP'nin temeli. **E-posta:** 1971 Ray Tomlinson, "@" işareti; ilk e-posta içeriği **"QWERTYUIOP"**.
**WWW:** 1989 Tim Berners-Lee, CERN; ilk web sayfası 1991 – info.cern.ch. Web 2.0: herkes hem tüketici hem üretici.

**Bilgi Teknolojileri (BT):** veriyi toplamak, işlemek, depolamak ve iletmek için kullanılan **donanım, yazılım, ağ ve süreçlerin** bütünü.
Amaç: *doğru bilgiyi, doğru kişiye, doğru zamanda* ulaştırmak.

**BT'nin 5 bileşeni:** Donanım · Yazılım (sistem / uygulama / gömülü) · Ağ (LAN, WAN, Internet, Wi‑Fi/4G/5G) · **İnsan (Humanware)** · **Süreç (Process)**.
Senaryo: Doktor (insan) + bilgisayar (donanım) + hasta takip yazılımı (yazılım) + hastane ağı (ağ) + belirlenmiş adımlar (süreç).
""",
            "concepts": [
                ("Veri", "İşlenmemiş ham gerçek; sayım/ölçüm/gözlemle elde edilir, tek başına anlamsız."),
                ("Enformasyon", "Verinin işlenip bağlama oturtulmuş, özetlenmiş hâli."),
                ("Bilgi", "Yorum ve muhakemeyle edinilen, karar vermeyi sağlayan genellenebilir içerik."),
                ("Analytical Engine", "Babbage 1837; Store (hafıza) + Mill (CPU) + delikli kart I/O; ilk genel amaçlı programlanabilir tasarım."),
                ("Humanware", "BT sistemlerinin merkezindeki insan unsuru (kullanan, geliştiren, karar alan)."),
                ("Paket anahtarlama", "ARPANET'in kullandığı, veriyi paketlere bölen iletim yöntemi."),
            ],
            "must": [
                "Veri / Enformasyon / Bilgi ayrımı ve 45-60-72-85-92 örneği",
                "Babbage: Difference Engine 1822, Analytical Engine 1837 (Mill = CPU)",
                "Ada Lovelace = ilk programcı (1842, Bernoulli sayıları)",
                "Hollerith 1890 → IBM; Jacquard 1801 → programlanabilirlik",
                "ENIAC 1945: onluk sistem, kabloyla programlama, ~18.000 tüp",
                "Kuşaklar: tüp → transistör → IC → mikroişlemci (Intel 4004, 1971)",
                "ARPANET 1969 'LO' · e-posta 1971 '@' · WWW 1989 CERN",
                "BT'nin 5 bileşeni: donanım, yazılım, ağ, insan, süreç",
            ],
            "cheat": [
                {"title": "Kronoloji", "columns": ["Yıl", "Olay"], "rows": [
                    ["MÖ ~2300", "Abaküs"], ["MS 105", "Kâğıt (Çin)"], ["1450", "Gutenberg matbaası"],
                    ["1801", "Jacquard delikli kart"], ["1822 / 1837", "Difference / Analytical Engine"],
                    ["1842", "Ada Lovelace – ilk program"], ["1890", "Hollerith nüfus sayımı → IBM"],
                    ["1943", "Colossus"], ["1945", "ENIAC"], ["1969", "ARPANET (LO)"],
                    ["1971", "Intel 4004 · ilk e-posta"], ["1981", "IBM PC"], ["1989 / 1991", "WWW / ilk web sayfası"]]},
                {"title": "Kuşaklar", "columns": ["Kuşak", "Teknoloji", "Örnek"], "rows": [
                    ["1 (1940'lar–1956)", "Vakum tüpü, makine dili, manyetik tambur", "ENIAC"],
                    ["2 (1956–1963)", "Transistör, Assembly/COBOL/FORTRAN", "IBM 1401"],
                    ["3 (1964–1971)", "Entegre devre, çoklu programlama", "IBM System/360"],
                    ["4 (1971–1980'ler)", "Mikroişlemci", "Intel 4004, Apple II, IBM PC"],
                    ["5 (1980'ler–)", "Yapay zekâ, çok çekirdek, GPU, bulut", "Akıllı telefon, IoT"]]},
            ],
            "images": [],
            "templates": [],
        },
        {
            "id": "bt-h2",
            "title": "2. Hafta — Bilgisayar Sistemleri: Donanım ve Yazılım",
            "sources": ["2.hafta.pdf"],
            "summary": """
**Bilgisayar:** girilen bilgileri depolayabilen, aritmetik ve mantıksal işlem yapabilen, sonucu kullanıcıya ileten elektronik makine.
Sistem = **Donanım** (elle tutulur üniteler) + **Yazılım** (donanımın entegre çalışmasını sağlayan programlar).

**Anakart:** tüm bileşenleri bağlayan temel devre kartı. Üzerindekiler: **Yonga seti** (Kuzey köprüsü → CPU, RAM, ekran kartı gibi *yüksek hızlı*;
Güney köprüsü → depolama, USB, ses gibi *düşük hızlı*; yeni kartlarda kuzey köprüsünün görevi CPU'ya dağıtılmıştır), CPU soketi
(Intel **LGA**, AMD **AM4/AM5**), RAM slotları (DDR4/DDR5), PCIe/PCI genişleme yuvaları (PCIe en hızlı), SATA / **M.2 (NVMe)**,
**BIOS/UEFI** çipi (başlatma süreci), güç bağlantıları, I/O paneli. Form faktörleri: **ATX** (en yaygın), Micro ATX, **Mini ITX** (en küçük), E-ATX.
Seçim: işlemci uyumu (soket+yonga seti, ör. Intel Z690, AMD B550), RAM desteği, genişleme yuvaları, depolama bağlantıları, G/Ç portları.

**CPU:** Fetch (komutu al) → Decode (yorumla) → Execute (işle) → Store (sonucu sakla). Bileşenleri: **ALU** (aritmetik/mantık),
**Kontrol Ünitesi** (sıra ve koordinasyon), **Kayıtlar/Registers** (geçici veri). Program diskten **RAM'e** yüklenir, RAM'den CPU'ya aktarılır.
Intel 4004 (1971) 4-bit; bugün 64-bit. Performans: çekirdek sayısı, saat hızı (GHz), mimari, **önbellek (cache)**, transistör sayısı.
Soğutma: hava, su (daha verimli ama pahalı), **ısı borulu** (buharlaşıp yoğunlaşan sıvı); **termal macun** yüzeydeki mikro pürüzleri doldurur.

**Bellek:** RAM geçici, hızlı, kapatınca silinir. **DRAM** sürekli tazelenir, en yaygın · **SRAM** daha hızlı/pahalı, tazelenme gerektirmez → **önbellek** ·
DDR2→DDR5 · **GDDR** ekran kartı belleği (GDDR6) · **ECC** hata düzeltmeli → sunucular. Kapasite önerisi: ofis 4–8 GB, oyun ≥16 GB, profesyonel ≥32 GB.
RAM hızı MHz (3200 > 2400). **ROM:** sadece okunabilir, anakarta tümleşik, kalıcı; BIOS ekranından bilgisine ulaşılır.

**Depolama:** **HDD** manyetik dönen plakalar, okuma/yazma kafası, **RPM** (yüksek RPM → hızlı ama enerji/fiyat artar) ·
**SSD** hareketli parça yok; daha hızlı (açılış ~10 kat), sessiz, dayanıklı, pahalı · Optik: lazer, **1X = 150 KB/s**; **CD 700 MB** (52X=7800 KB/s),
**DVD 4,7 GB** (çift katman 17 GB), **Blu-ray 25 GB** (çift katman 50 GB) · USB bellek (ilk 1980 Toshiba, 2 MB) · SD kart (2001 SanDisk, en küçük fiziksel boyut) · Bulut (Google Drive, OneDrive...).

**Ekran kartı:** GPU + **VRAM** + soğutucu + portlar (HDMI, DisplayPort, VGA, DVI). **Entegre** (CPU içinde, düşük güç: Intel Iris, AMD Radeon Graphics) vs
**Harici** (Nvidia RTX, AMD RX). Terimler: çözünürlük, FPS, VRAM, FPS düşmesi.
**Ses kartı:** **DAC** dijital→analog (hoparlöre), **ADC** analog→dijital (mikrofondan), DSP efekt işlemcisi.
**Ethernet kartı (NIC):** RJ-45 portu, **MAC adresi**, LED, kontrol yongası; dahili (onboard) / harici (PCIe, USB).

**Monitör:** LCD (sıvı kristal, arka aydınlatma) · LED (LCD'nin LED arka aydınlatmalı hâli, en yaygın) · **OLED** (her piksel kendi ışığı; kontrast mükemmel, piksel yanması riski).
Panel: **TN** (en hızlı tepki, oyuncu, renk/açı zayıf) · **IPS** (renk doğruluğu, geniş açı, tasarım) · **VA** (yüksek kontrast, arada).
Özellikler: çözünürlük, yenileme hızı (Hz), tepki süresi (ms), görüş açısı, boyut (inç), panel türü.

**Giriş/çıkış:** Klavye en eski birim; **F klavye** Türkçeye daha uygun. Fare: mekanik (top), optik (LED), lazer (daha detaylı yüzey).
**Yazıcılar:** mürekkep püskürtmeli (fotoğraf), **lazer** (toner, hızlı, ofis), **nokta vuruşlu** (iğne + şerit, **çok nüshalı** fatura/makbuz), **termal** (fiş/bilet, solar),
3D. DPI = inç başına nokta, ppm = dakikadaki sayfa, duplex = çift taraflı.

**Sorun giderme:** Hiç ışık yok → güç kablosu/PSU/güç düğmesi · Fan dönüyor görüntü yok → monitör bağlantısı, ekran kartı, RAM'i çıkar-tak ·
Sürekli donma → RAM, aşırı ısınma, termal macun · **BSOD** → RAM veya sürücü · **Kısa sürekli bip** → RAM · Aniden kapanma → CPU/PSU ısınması.
Araçlar: **Ctrl+Shift+Esc** (Görev Yöneticisi), **msinfo32** (sistem bilgisi), **dxdiag** (ekran kartı), Aygıt Yöneticisi.
""",
            "concepts": [
                ("Kuzey köprüsü", "CPU, RAM, ekran kartı gibi yüksek hızlı bileşenleri yönetir."),
                ("Güney köprüsü", "Depolama, USB, ses gibi düşük hızlı bileşenleri yönetir."),
                ("BIOS/UEFI", "Başlatma sürecini ve donanımın doğru çalışmasını sağlayan anakart yazılımı."),
                ("SRAM", "Tazelenme gerektirmeyen, hızlı ve pahalı bellek; önbellekte kullanılır."),
                ("ECC RAM", "Hata düzeltme kodlu RAM; sunucu ve iş istasyonlarında."),
                ("DAC / ADC", "Ses kartında dijital→analog / analog→dijital çeviriciler."),
                ("RPM", "HDD'nin dakikadaki tur sayısı."),
            ],
            "must": [
                "CPU döngüsü: Fetch → Decode → Execute → Store",
                "CPU = ALU + Kontrol Ünitesi + Registers",
                "Kuzey köprüsü yüksek hız / Güney köprüsü düşük hız",
                "DRAM (tazelenir) vs SRAM (önbellek) vs ECC (sunucu) vs GDDR (GPU)",
                "CD 700 MB · DVD 4,7 GB · Blu-ray 25 GB · 1X = 150 KB/s",
                "TN hızlı / IPS renk / VA kontrast · OLED kendi ışığı",
                "Nokta vuruşlu = çok nüshalı belge; termal = fiş",
                "BSOD → RAM/sürücü · kısa sürekli bip → RAM · msinfo32 / dxdiag",
            ],
            "cheat": [
                {"title": "Bellek türleri", "columns": ["Tür", "Özellik", "Kullanım"], "rows": [
                    ["DRAM", "Sürekli tazelenir, en yaygın", "Ana bellek"], ["SRAM", "Hızlı, pahalı, tazelenmez", "Önbellek (cache)"],
                    ["DDR4/DDR5", "Çift veri hızı, nesiller", "Masaüstü/dizüstü"], ["GDDR6", "Grafik için optimize", "Ekran kartı"],
                    ["ECC", "Hata düzeltme", "Sunucu"], ["ROM", "Kalıcı, sadece okunur", "BIOS"]]},
                {"title": "Optik diskler", "columns": ["Disk", "Kapasite", "Not"], "rows": [
                    ["CD", "700 MB", "52X = 7800 KB/s"], ["DVD", "4,7 GB (çift katman 17 GB)", "12X ≈ 16244 KB/s"],
                    ["Blu-ray", "25 GB (çift katman 50 GB)", "Ultra HD Blu-ray 4K"]]},
                {"title": "Panel türleri", "columns": ["Panel", "Artı", "Eksi"], "rows": [
                    ["TN", "Çok hızlı tepki, ucuz", "Renk ve görüş açısı sınırlı"],
                    ["IPS", "Renk doğruluğu, geniş açı", "Tepki TN'den yavaş"],
                    ["VA", "Yüksek kontrast", "Tepki IPS–TN arası"]]},
            ],
            "images": [("bt_cpu_diyagram.jpg", "CPU nasıl çalışır? Giriş birimi → Kontrol birimi / ALU / Bellek birimi → Çıkış birimleri (2.hafta.pdf s.31)"),
                       ("bt_monitor_ozellikleri.jpg", "Monitörlerde temel teknik özellikler tablosu (2.hafta.pdf s.80)")],
            "templates": [],
        },
        {
            "id": "bt-h3",
            "title": "3. Hafta — Yazılım ve İşletim Sistemleri",
            "sources": ["3.hafta.pdf"],
            "summary": """
**Yazılım:** donanıma *ne yapacağını* söyleyen komutlar, veri yapıları, algoritmalar ve prosedürler bütünü; fiziksel varlığı yoktur.
Özellikleri: İşlevsellik · Kullanılabilirlik · Performans · Güvenlik · **Taşınabilirlik** (farklı platform) · **Ölçeklenebilirlik** (100 → 10.000 kullanıcı) · Bakım/Güncellenebilirlik.
Donanım yazılımsız işlevsiz, yazılım donanımsız var olamaz.

**Yazılım çeşitleri:**
* **Sistem yazılımları:** işletim sistemi, **sürücüler** (driver), yardımcı programlar (antivirüs, disk birleştirme, yedekleme)
* **Uygulama yazılımları:** Office, Photoshop, AutoCAD, EBA, Trello… (sistem yazılımı üzerinde çalışır)
* **Gömülü yazılım:** özel amaçlı, donanımla sıkı entegre, **gerçek zamanlı** (ABS fren), kaynak kısıtlı; güncellemesi zor.

**Lisans türleri:**

| Lisans | Kaynak kodu | Ücret | Örnek |
|---|---|---|---|
| Ticari | Kapalı | Ücretli | MS Office, Photoshop, AutoCAD |
| **Özgür (Free Software)** | Açık — *"free" = özgürlük* | — | GNU/Linux, LibreOffice, GIMP |
| Açık kaynak | Açık | Genelde ücretsiz | Firefox, Apache, MySQL |
| **Freeware** | **Kapalı** | Ücretsiz | Skype, Chrome, WhatsApp |
| Deneme/Demo | Kapalı | Süre/özellik sınırlı | 30 günlük antivirüs |
| **Shareware** | Kapalı | Ücretsiz başlar, sürekli kullanım ücretli | **WinRAR** |

**SDLC (Yazılım Geliştirme Yaşam Döngüsü):** Gereksinim analizi → Tasarım → Kodlama → Test (birim, entegrasyon, sistem, kabul) → Dağıtım → Bakım.
**Şelale (Waterfall):** aşamalar sırayla, geri dönüş zor, belgelendirme yoğun; gereksinimi net projeler (gömülü, askeri).
**Agile (Çevik):** iterasyonlar, sürekli müşteri geri bildirimi, değişikliğe hızlı uyum; web/mobil.

**İşletim sistemi:** donanım ile kullanıcı arasında köprü, kaynak yönetimi, uygulama desteği. Görevleri: donanım, dosya sistemi, arayüz (GUI/CLI),
program yürütme & bellek, güvenlik/erişim, hata yönetimi, çoklu görev. Bileşenleri: **Çekirdek (Kernel)** – bellek, süreç, cihaz yönetimi, güvenlik ·
**Kullanıcı arayüzü** – GUI (Windows masaüstü, Finder) / CLI (Terminal, PowerShell) · **Dosya sistemi** – **NTFS** (Windows), **APFS** (macOS), **EXT4** (Linux).

**İS türleri:** kişisel (Windows, macOS, Linux) · mobil (Android açık kaynak, iOS kapalı) · sunucu (Windows Server, Ubuntu Server, RHEL, Unix) · gömülü (RTOS, Embedded Linux).
**Mimariler:** Tekli görev (**MS-DOS**) / çoklu görev · tek / çok kullanıcı (Unix, Linux Server) ·
**Monolitik çekirdek** (Linux, Unix — yüksek performans, hata tüm sistemi etkiler) · **Mikro çekirdek** (QNX, Minix — güvenli, biraz yavaş) ·
**Hibrit** (Windows NT, macOS XNU) · **RTOS** (FreeRTOS, VxWorks).

**Popüler İS'ler:** Windows (Microsoft, 1985, NT mimarisi, Win 11) · macOS (Unix tabanlı, Sequoia) · Linux (1991 Linus Torvalds) · Android (Google 2008, Linux çekirdeği) ·
iOS (2007) · UNIX (1969 AT&T Bell Labs) · Chrome OS (2009) · **Pardus** (TÜBİTAK ULAKBİM, 2003, **Debian tabanlı**, yerli).
Açık kaynak İS: Linux dağıtımları, Pardus, FreeBSD, Android · Ticari: Windows, macOS, iOS.

**CMD uygulamaları:** `mkdir`, `cd`, `cd ..`, `cd \\`, `dir`, `copy`, `del`, `echo metin > dosya.txt`, `type`, `systeminfo`, `hostname`, `tasklist`,
`taskkill /im notepad.exe`, `ping`, `tracert`, `ipconfig`.
""",
            "concepts": [
                ("Sürücü (Driver)", "Donanım aygıtının işletim sistemiyle uyumlu çalışmasını sağlayan sistem yazılımı."),
                ("Kernel", "İS'nin kalbi; bellek, süreç, cihaz yönetimi ve güvenlik."),
                ("Freeware", "Ücretsiz ama genelde kapalı kaynak (Chrome, WhatsApp)."),
                ("Shareware", "Ücretsiz başlayıp sürekli kullanım için lisans isteyen yazılım (WinRAR)."),
                ("RTOS", "Gerçek zamanlı işletim sistemi; FreeRTOS, VxWorks."),
                ("Hibrit çekirdek", "Monolitik + mikro çekirdek; Windows NT, macOS XNU."),
            ],
            "must": [
                "Sistem / uygulama / gömülü yazılım ayrımı",
                "Özgür yazılım 'free' = özgürlük; Freeware kapalı kaynak",
                "Shareware = WinRAR; Ticari = Office/Photoshop",
                "SDLC 6 aşama; Şelale vs Agile",
                "Monolitik (Linux) / Mikro (QNX, Minix) / Hibrit (Windows NT, XNU)",
                "NTFS – APFS – EXT4 eşleşmesi",
                "MS-DOS tekli görev; Pardus = TÜBİTAK ULAKBİM, Debian tabanlı",
            ],
            "cheat": [
                {"title": "Çekirdek mimarileri", "columns": ["Mimari", "Özellik", "Örnek"], "rows": [
                    ["Monolitik", "Hepsi tek çekirdekte; hızlı, hata tümünü etkiler", "Linux, Unix"],
                    ["Mikro", "Sadece kritik görev çekirdekte; güvenli, biraz yavaş", "QNX, Minix"],
                    ["Hibrit", "İkisinin birleşimi", "Windows NT, macOS XNU"],
                    ["RTOS", "Zamanlama kritik", "FreeRTOS, VxWorks"]]},
                {"title": "CMD hızlı komutlar", "columns": ["Amaç", "Komut"], "rows": [
                    ["Klasör oluştur / gir / üst", "mkdir okul · cd okul · cd .."], ["Listele", "dir"],
                    ["Dosya yaz / oku", "echo merhaba > a.txt · type a.txt"], ["Kopyala / sil", "copy a.txt b.txt · del b.txt"],
                    ["Sistem bilgisi / ad", "systeminfo · hostname"], ["Süreçler / kapat", "tasklist · taskkill /im notepad.exe"],
                    ["Ağ testi", "ping google.com · tracert google.com · ipconfig"]]},
            ],
            "images": [],
            "templates": [],
        },
        {
            "id": "bt-h4",
            "title": "4. Hafta — Ağ Temelleri (topoloji, OSI, cihazlar, kablolar, kablosuz)",
            "sources": ["4.hafta-ag.pdf (159 slayt, görsel olarak okundu)"],
            "summary": """
**Bilgisayar ağı:** veri paylaşımı ve iletişim için birbirine bağlı cihazlar topluluğu. Kullanım: iletişim, donanım/veri/yazılım paylaşımı.
Evrim: 1960'lar ARPANET · 1970'ler TCP/IP · 1980'ler internetin yaygınlaşması · 1990'lar WWW · 2000'ler mobil/kablosuz.
Bileşenler: sunucu, istemci, ağ donanımı, ağ işletim sistemi. **Veri iletim sistemi:** Gönderici · Mesaj · Alıcı · İletim ortamı · **Protokol**.

**İletim yöntemleri:** Paralel (çok kablo, hızlı, pahalı) / **Seri** (tek kablo, yaygın) → Asenkron (eski modem) / Senkron (Ethernet).
**Yön:** **Simplex** tek yön (TV yayını) · **Half duplex** iki yön ama sırayla (telsiz) · **Full duplex** aynı anda iki yön (telefon).
Veri iletim hızı = bps; bant genişliği = kanalın taşıyabileceği maksimum veri.

**Coğrafi ağ türleri:** **PAN** (kişisel, Bluetooth) · **LAN** (ev/ofis/bina) · **MAN** (şehir/kampüs) · **WAN** (ülke/kıta, İnternet) · **SAN** (depolama alan ağı) · **VPN** (internet üzerinden güvenli tünel).
**İntranet** (kurum içi) ⊂ **Ekstranet** (iş ortakları/tedarikçiler) ⊂ **İnternet** (herkes).

**Topolojiler** (fiziksel = kablolar/cihazlar; mantıksal = verinin akışı):
* **Ortak yol (Bus):** tek omurga kablo; ucuz, kolay; omurga arızası tüm ağı etkiler, çarpışma (collision) olur
* **Halka (Ring):** veri halkada **tek yönde** dolaşır; çarpışma az; bir cihaz arızası tüm ağı etkiler, ekleme/çıkarma zor
* **Yıldız (Star):** merkezde hub/switch; **en yaygın**; kurulumu kolay, bir cihaz arızası diğerlerini etkilemez; **merkez arızası tüm ağı etkiler**, daha çok kablo
* **Ağaç (Tree):** hiyerarşik yıldız; ölçeklenebilir; omurga arızası tümünü etkiler
* **Örgü (Mesh):** çoklu bağlantı, **en yüksek güvenilirlik/hata toleransı**; tam (full) / kısmi (partial); pahalı, çok kablo

**OSI referans modeli (7 katman)** — farklı üreticilerin cihazları arasında uyumluluk, standartlaştırma, modülerlik, sorun giderme:

| # | Katman | Kısa soru | Örnek |
|---|---|---|---|
| 7 | Uygulama | Kullanıcının uygulamaları | HTTP, FTP, SMTP, DNS, SSH |
| 6 | Sunum | Verinin formatı ve şifreleme | ASCII/Unicode, JPEG/GIF/PNG, SSL/TLS |
| 5 | Oturum | İletişimi başlatır, sürdürür, bitirir | NFS, checkpoint |
| 4 | Taşıma | Veri sağlam mı, eksik mi gitti? | **TCP** (güvenilir) / **UDP** (bağlantısız) — *segment* |
| 3 | Ağ | Veri hangi yoldan gidecek? | **IP, router** — *paket* |
| 2 | Veri bağlantısı | Veri hangi cihaza gidecek? | **MAC, switch**, Ethernet — *çerçeve* |
| 1 | Fiziksel | Bitler kablodan/havadan nasıl gidiyor? | Kablo, fiber, voltaj — *bit* |

Kapsülleme: veri aşağı inerken her katman **başlık (header)** ekler; kapsül açma (decapsulation) yukarı çıkarken başlıkları çıkarır.

**Ağ cihazları:** **NIC** (MAC adresi; 48 bit, 6 oktet; ilk 3 oktet üretici, son 3 cihaz; ör. 00:11:22:33:44:55) ·
**Hub** – 1. katman, gelen veriyi **tüm portlara** yollar, "MAC'i bilmez", tek şeritli yol · **Switch** – 2. katman, **MAC tablosu** ile sadece hedef porta; "akıllı hub", çok şeritli yol ·
**Bridge (köprü)** – 2. katman, iki ağı bağlar, farklı hızları (10/100 Mbps) birleştirebilir · **Repeater** – 1. katman, sinyali güçlendirir, içeriğe bakmaz ·
**Router** – 3. katman, LAN-LAN/LAN-WAN/WAN-WAN, yönlendirme tablosu · **Access Point** – kablolu ağa kablosuz erişim ·
**Modem** – *modülasyon/demodülasyon*, dijital↔analog; **ADSL** (bakır telefon hattı, teorik 24 Mbps, upload sınırlı) · **VDSL** (ADSL'den ~5 kat hızlı, 100 Mbps'e kadar, kısa mesafe) ·
**Fiber modem** (ışık; 1000 Mbps+, simetrik, düşük gecikme) · **Firewall** (yazılım/donanım tabanlı, kurallara göre paket süzer) · Gateway.

**Kablolar:** **Koaksiyel** (merkez iletken + yalıtkan + metal örgü + dış kılıf; gürültüye dayanıklı; RG-8 **Thicknet 500 m**, RG-58 **Thinnet 185 m**; BNC/T-konnektör; bugün ağırlıklı kablo TV) ·
**Bükümlü çift** (4 çift; büküm parazitten korur) → **UTP** (korumasız, ucuz) / **STP** (metal zırhlı, pahalı, **topraklanmalı**) ·
Kategoriler: CAT1 telefon · CAT2 4 Mbps · CAT3 10 Mbps · CAT4 16 Mbps · **CAT5 100 Mbps, 100 m** · CAT5e gigabit · CAT6 1 Gbps · CAT6A 10 Gbps kısa mesafe · **CAT8 40 Gbps, 2 GHz** ·
Konnektör: **RJ-45** ağ, **RJ-11** telefon · **Fiber optik:** çekirdek (cam/plastik), cladding (yansıtıcı), kılıf; EMI'den etkilenmez, uzun mesafe, güvenli; pahalı, detaylı işçilik.
Simplex/duplex fiber; konnektörler LC, SC, ST, FDDI, MTRJ, MTP/MPO.

**EIA/TIA-568:** **T568A** ve **T568B** (dünyada en yaygın **T568B**). T568B sırası: turuncu-beyaz, turuncu, yeşil-beyaz, mavi, mavi-beyaz, yeşil, kahverengi-beyaz, kahverengi.
**Düz (straight-through):** iki uç aynı şema → **farklı cihazlar** (PC–switch). **Çapraz (crossover):** bir uç A, diğer uç B → **benzer cihazlar** (PC–PC, switch–switch, hub–hub).
Kablo hazırlama 13 adım: kılıf sıyırma → çiftleri çözme → sıraya dizme → ~14 mm kesme → konnektöre sokma (kılıf en az 6 mm içeri, kilit aşağı) → RJ-45 pensesiyle sıkma → test cihazı.

**Kablosuz:** Hertz (1800'ler), Marconi (1901), **Hedy Lamarr 1942 FHSS** (Wi‑Fi/Bluetooth temeli), Telstar 1962, 1G 1983, **IEEE 802.11 – 1997**.
**IR (kızılötesi):** ~10 m, **görüş hattı gerekir**, duvardan geçmez (kumanda, IrDA) · **RF:** uzun mesafe, duvardan geçer.
**Lisanssız spektrum** (2.4/5 GHz; Wi‑Fi, Bluetooth; ücretsiz, girişim çok) / **Lisanslı** (BTK ihaleyle; 4G/5G, TV; girişimden korunur, QoS, pahalı).
Türler: **WPAN** (Bluetooth BLE, Zigbee, Z-Wave) · **WLAN** (~100 m, Wi‑Fi) · **WMAN** (WiMAX) · **WWAN** (GSM/3G/4G/5G, uydu).
Wi‑Fi: 802.11b (Wi‑Fi 1, 2.4 GHz, 11 Mbps) · 802.11g (Wi‑Fi 3, 54 Mbps) · 802.11n (Wi‑Fi 4, 2.4+5 GHz, **MIMO**) · **802.11ac (Wi‑Fi 5, sadece 5 GHz)** · 802.11ax (Wi‑Fi 6/6E, 6 GHz).
Güvenlik evrimi: WEP (kırılır) → WPA → **WPA2 (AES)** → **WPA3** (en güncel). Paylaşımlı ortam: **CSMA/CA**.
Nesiller: 1G analog · 2G GSM dijital ses/SMS · 3G UMTS · 4G LTE (VoLTE) · **5G** çok düşük gecikme, IoT. **GPS** iletişim değil **konumlandırma** (sadece alır); uydu interneti örneği Starlink.
""",
            "concepts": [
                ("Simplex / Half / Full duplex", "Tek yön (TV) / sırayla iki yön (telsiz) / aynı anda iki yön (telefon)."),
                ("Yıldız topoloji", "Merkezi cihaza bağlı; en yaygın; merkez arızası tüm ağı etkiler."),
                ("Mesh", "Çoklu bağlantı, en yüksek hata toleransı, pahalı."),
                ("Düz kablo", "İki uç aynı şema; farklı cihazları (PC–switch) bağlar."),
                ("Çapraz kablo", "Bir uç T568A diğer T568B; benzer cihazları bağlar."),
                ("CSMA/CA", "Kablosuzda paylaşımlı ortamda sırayla konuşma (çarpışmadan kaçınma)."),
            ],
            "must": [
                "OSI 7 katman sırası ve her katmanın 'kısa sorusu'",
                "Hub=1, Repeater=1, Switch/Bridge=2, Router=3. katman",
                "Topoloji avantaj/dezavantajları (yıldız, halka, bus, mesh)",
                "CAT5 100 m · CAT8 40 Gbps · Thinnet 185 m · Thicknet 500 m",
                "T568B renk sırası; düz vs çapraz kullanım yerleri",
                "IR görüş hattı ister; GPS konumlandırmadır, iletişim değil",
                "802.11ac sadece 5 GHz; WPA3 en güncel",
            ],
            "cheat": [
                {"title": "Ağ cihazı ↔ OSI katmanı", "columns": ["Cihaz", "Katman", "Ne yapar"], "rows": [
                    ["Hub", "1 – Fiziksel", "Bitleri tüm portlara tekrarlar"], ["Repeater", "1 – Fiziksel", "Sinyali güçlendirir"],
                    ["Switch", "2 – Veri bağlantısı", "MAC tablosuyla hedef porta iletir"], ["Bridge", "2 – Veri bağlantısı", "İki ağı MAC'e göre bağlar"],
                    ["Router", "3 – Ağ", "IP'ye göre yönlendirir"], ["Firewall", "3+ ", "Kurallara göre süzer"]]},
                {"title": "Ağ türleri", "columns": ["Tür", "Kapsam", "Örnek"], "rows": [
                    ["PAN/WPAN", "Kişisel (~10 m)", "Bluetooth kulaklık"], ["LAN/WLAN", "Bina (~100 m)", "Ofis, Wi‑Fi"],
                    ["MAN/WMAN", "Şehir/kampüs", "Üniversite, WiMAX"], ["WAN/WWAN", "Ülke/kıta", "İnternet, 4G/5G"],
                    ["SAN", "Depolama", "Veri merkezi"], ["VPN", "Sanal tünel", "Uzaktan şirket ağı"]]},
            ],
            "images": [("bt_topoloji_turleri.jpg", "Ağ topoloji türleri: Mesh, Ring, Star, Tree, Bus (4.hafta-ag.pdf s.30)"),
                       ("bt_osi_katmanlari.jpg", "OSI modelinin 7 katmanı (4.hafta-ag.pdf s.45)"),
                       ("bt_t568a_t568b.jpg", "T568A ve T568B renk şemaları (4.hafta-ag.pdf s.118)"),
                       ("bt_duz_capraz.jpg", "Düz ve çapraz kablo bağlantı örnekleri (4.hafta-ag.pdf s.122)"),
                       ("bt_kablosuz_ag_turleri.jpg", "Kablosuz ağ türleri karşılaştırması: WPAN, WLAN, WMAN, WWAN (4.hafta-ag.pdf s.156)")],
            "templates": [],
        },
        {
            "id": "bt-h5",
            "title": "5. Hafta — HTML Temelleri ve Uygulamalar (etiketler, CSS stilleri, liste, resim, tablo, link, form)",
            "sources": ["5.Hafta-html.pdf"],
            "summary": """
#### 1. HTML nedir?
**HTML (HyperText Markup Language) — Hiper Metin İşaretleme Dili:** web sayfalarının **içeriğini ve temel yapısını** oluşturan **işaretleme dilidir**.
* Başlık, paragraf, resim, bağlantı, liste ve tablolar **HTML etiketleriyle** tanımlanır.
* **HTML bir programlama dili DEĞİLDİR**; içeriğin nasıl düzenleneceğini ve ne anlama geldiğini belirtir.
* Dosyalar **.html veya .htm** uzantılıdır; Chrome, Firefox gibi tarayıcılarda görüntülenir. **HTML5** ile modern özellikler geldi; standart gelişmeye devam ediyor.
* Not Defteri, Visual Studio Code, Notepad++ gibi **metin editörleriyle** yazılır.

#### 2. Web sitesi nasıl yayınlanır? (Alan adı, IP, DNS, hosting)
* **Alan adı (domain):** web sitesine ulaşmayı sağlayan **kolay hatırlanabilir adres** (www.google.com, www.eskisehir.edu.tr). Kayıt firmasından **kaydettirilir**,
  daha önce alınmamış olmalı, **belirli süreler için** kaydedilir ve **yenilenmesi** gerekir. Basit sayfa/ücretsiz yayın için zorunlu değildir.
* **IP adresi:** ağdaki cihazların tanınmasını ve iletişimini sağlayan **sayısal adres**. **IPv4:** noktalarla ayrılmış **dört sayı, her biri 0–255** (192.168.123.254).
  Daha geniş kapasiteli **IPv6** da kullanılır. Benzetme: evin posta adresi.
* **DNS (Domain Name System – Alan Adı Sistemi):** **alan adlarını IP adresleriyle eşleştirir**. www.meb.gov.tr yazınca: 1) tarayıcı DNS ile IP'yi öğrenir →
  2) sunucuya bağlanır → 3) gelen sayfa görüntülenir.
* **Uzantılar:** **.com** (commercial – ticari, bugün herkes) · **.edu** (eğitim, Türkiye'de .edu.tr) · **.gov** (devlet, .gov.tr) · **.org** (organization – başlangıçta ticari olmayan) ·
  **.net** (network). **Ülke kodları** (iki harf): **.tr** Türkiye, **.uk** Birleşik Krallık, **.jp** Japonya, **.it** İtalya, **.ch** İsviçre.
  .com/.org/.net sitenin kuruluş türünü **kesin göstermez**.
* **Hosting (barındırma):** site dosyalarının internetten erişilebilir olması için **bir sunucuda saklanması** hizmeti. Sunucular genelde **7/24** çalışır; ücretli/ücretsiz olabilir,
  kendi bilgisayarımız da (ağ/güvenlik ayarlarıyla) sunucu olabilir.
  **Alan adı = adres, hosting = dosyaların saklandığı yer** (mağaza adresi ↔ mağazanın fiziksel alanı).

#### 3. Gerekenler ve kaynak kodu görme
* **Metin editörü** (Not Defteri; VS Code/Notepad++ renklendirme, otomatik tamamlama, hata tespiti) + **web tarayıcısı** (HTML'i yorumlayıp gösterir: Chrome, Firefox, Edge).
* **Sayfa Kaynağını Görüntüle (Ctrl + U):** sunucudan gelen HTML kaynak kodu.
* **İncele (F12):** geliştirici araçları — HTML yapısı ve CSS; **geçici** değişiklik yapılabilir, **sadece kendi tarayıcında** görünür, sayfa yenilenince kaybolur, sitenin gerçek dosyaları değişmez.

#### 4. İlk HTML dosyası
Klasör oluştur → editöre kodu yaz → **index.html** adıyla kaydet (Not Defteri'nde kayıt türü **Tüm Dosyalar**, kodlama **UTF-8**) → çift tıkla.
Dikkat: yanlışlıkla **index.html.txt** olarak kaydedilirse tarayıcıda beklendiği gibi açılmaz.
```html
<!DOCTYPE html>
<html lang="tr">
<head>
    <meta charset="UTF-8">
    <title>İlk Sayfam</title>
</head>
<body>
    <h1>Merhaba Dünya!</h1>
    <p>Bu benim ilk HTML sayfam.</p>
</body>
</html>
```
* `<!DOCTYPE html>`: **belge türü bildirimi**, en başta; tarayıcıya **HTML5** olduğunu söyler; **HTML etiketi değildir, kapanışı yoktur**.
* `<html lang="tr">`: belgenin başlangıcı/bitişi; `lang="tr"` sayfa dilinin Türkçe olduğunu belirtir.
* `<head>`: başlık, karakter kodlaması gibi **teknik bilgiler** (görünen içerikte yer almaz). `<meta charset="UTF-8">` **Türkçe karakterlerin** doğru görünmesini sağlar.
* `<title>`: `<head>` içinde; **tarayıcı sekmesinde** görünen başlık. · `<body>`: sayfada **görüntülenen** içerik.

#### 5. Etiketler ve temel öğeler
* Etiketler `<` ve `>` arasına yazılır; çoğu **açılış** `<p>` ve **kapanış** `</p>` (adın önünde **/**) etiketinden oluşur; arası **içerik**. Genel: `<etiket_adi>İçerik</etiket_adi>`.
* Etiketler genellikle **büyük/küçük harfe duyarlı değildir** (`<p>` = `<P>`); okunabilirlik için **küçük harf** önerilir.
* **Kapanışı olmayan** etiketler: `<br>` (satır atla), `<img>` (resim), `<hr>` (yatay çizgi).
* **Başlıklar `<h1>`–`<h6>`:** altı seviye; `<h1>` en üst düzey ve **en büyük**, `<h6>` en küçük. Yalnızca boyut değil **önem sırası/hiyerarşi** belirtir;
  arama motorları ve ekran okuyucular için önemlidir. Öncesinde/sonrasında varsayılan boşluk bırakılır (CSS ile değişir).
* **Paragraf `<p>`:** her `<p>` yeni paragraf; aralarda varsayılan boşluk. Kaynak koddaki **birden fazla boşluk ve satır sonu tek boşluk** sayılır.
* **Satır atlama `<br>`:** aynı paragrafta alt satıra geçer, **kapanışı yok**; HTML5'te `<br>` yeterli, `<br />` da geçerli. Adres, şiir, şarkı sözünde kullanılır.

| `<p>` | `<br>` |
|---|---|
| Yeni paragraf oluşturur | Aynı paragrafta alt satıra geçirir |
| Paragraflar arasında varsayılan boşluk var | Ek paragraf boşluğu oluşturmaz |
| Açılış ve kapanış etiketi var | Kapanış etiketi yok |

* **Yorum:** `<!-- açıklama -->` — tarayıcıda **görüntülenmez**; kodu açıklamak veya bir kodu geçici devre dışı bırakmak için.

#### 6. Nitelikler (attributes) ve CSS ile stil
* Nitelikler etiketlere ek özellik kazandırır; **her zaman açılış etiketinin içinde**, **nitelik="değer"** biçiminde (tırnak önerilir); birden fazla kullanılabilir;
  bazıları (**required, disabled**) değersiz kullanılır.
* **style** niteliği öğeye **CSS** ekler. **CSS (Cascading Style Sheets – Basamaklı Stil Şablonları):** HTML yapıyı/içeriği, **CSS görünümü** belirler.
* `<h1 style="text-align: center;">` → başlık ortalanır. Eski `align="center"` ve **`<font>` etiketi artık önerilmez**, yerine CSS.

| CSS özelliği | Görevi | Örnek |
|---|---|---|
| font-size | Yazı boyutu | `style="font-size: 24px;"` (eski: `<font size="5">`) |
| color | **Metin** rengi | `style="color: red;"` |
| background-color | **Arka plan** rengi (body'de tüm sayfa) | `<body style="background-color: yellow;">` |
| font-family | Yazı tipi; ilki yoksa sıradakini dener | `font-family: Verdana, Arial, sans-serif;` |
| text-align | Hizalama: left, right, center, justify | `style="text-align: justify;"` |

* **Renk tanımlama:** İngilizce isim (red, blue, lightblue) · **HEX:** **#** + 6 karakter, ilk iki **kırmızı**, sonraki iki **yeşil**, son iki **mavi** (**#FF0000** kırmızı, **#00FF00** yeşil, **#0000FF** mavi) ·
  **RGB:** her bileşen **0–255** (**rgb(255, 0, 0)** kırmızı). **#A41A1B = rgb(164, 26, 27)** aynı renk (A4 = 164, 1A = 26, 1B = 27).
* **justify** iki yana yaslar (kelime boşluklarını ayarlar, etkisi çok satırlı metinde görülür); Türkçe gibi soldan sağa dillerde varsayılan **left**.

#### 7. Biçimlendirme etiketleri
| Etiket | Ne yapar? |
|---|---|
| `<strong>` | Önemli metin, genellikle **kalın** |
| `<em>` | Vurgu, genellikle *italik* |
| `<sub>` | **Alt** simge: H`<sub>`2`</sub>`O → H₂O |
| `<sup>` | **Üst** simge: 8`<sup>`2`</sup>` → 8² |
| `<ins>` | Eklenen metin, altı çizili |
| `<s>` | Geçerliliğini yitirmiş metin, üstü çizili |
| `<hr>` | Yatay ayırıcı çizgi (kapanışı yok) |
| `<mark>` | Arka plan rengiyle vurgulama |
| `<abbr title="Birleşmiş Milletler">BM</abbr>` | Kısaltmaya açıklama |
| `<pre>` | **Boşlukları ve satır sonlarını korur** |

#### 8. Listeler
* **Sırasız liste `<ul>`** (unordered list) + **`<li>`** (list item): varsayılan **nokta (•)**; sırası olmayan ürün/özellik listeleri. `type="square"` kare, `type="circle"` daire.
* **Sıralı liste `<ol>`** (ordered list): varsayılan **1, 2, 3…**; işlem adımları, yönergeler.
  * **start:** numaralandırmanın başlangıcı — `<ol start="3">` 3'ten başlar.
  * **type:** `"1"` sayı · `"A"` büyük harf · `"a"` küçük harf · `"I"` büyük Roma · `"i"` küçük Roma.
* **İç içe liste:** bir `<li>` içine yeni `<ul>`/`<ol>` yazılır (Peynir → Beyaz peynir, Kaşar peyniri; Kimya → a. Organik, b. İnorganik).

#### 9. Resimler
`<img src="manzara.jpg" alt="Doğa manzarası">` — **kapanışı yok** (`</img>` yazılmaz).
* **src (source):** dosya yolu/adres. Aynı klasör `"fil.gif"` · alt klasör `"yemekler/kurufasulye.jpg"` · internet `"https://siteadi.com/resim.jpg"` · **bir üst klasör `"../fil.gif"`**.
  Yol yanlışsa veya dosya yoksa resim görünmez.
* **alt:** **alternatif metin** — resim yüklenemezse gösterilir; **ekran okuyucu** kullanan görme engellilere yardım eder. Fare üzerine gelince ipucu göstermek **title**'ın işidir, alt'ın değil.
* **width / height:** piksel (`width="300" height="200"`); orantısız değiştirmek görüntüyü bozar → oranı korumak için sadece width verilebilir.
* **float** (CSS): `style="float: right; width: 200px; margin-left: 15px;"` → resim sağa, metin solundan akar.

#### 10. Tablolar
| Etiket | Görevi |
|---|---|
| `<table>` | Tablonun başı/sonu |
| `<tr>` | Yeni **satır** (table row) |
| `<td>` | **Veri hücresi** (table data) |
| `<th>` | **Başlık hücresi**, genellikle kalın ve ortalı |
| `<thead>` / `<tbody>` | Başlık bölümü / veri satırları grubu |

* **colspan:** hücre **birden fazla sütuna** yayılır (`<th colspan="2">DERS NOTLARI</th>`) · **rowspan:** **birden fazla satıra** yayılır (`<td rowspan="3">FEN BİLİMLERİ</td>`).
* CSS: **border** (kenarlık), width/height, background-color/image, **padding** (hücre içi boşluk), **border-spacing** (hücreler arası boşluk), **border-collapse** (komşu kenarlıkları birleştirir).
  Eski **cellpadding, cellspacing** önerilmez.
* **Uygulama — haftalık ders programı:** başlık "Haftalık Ders Programım", **3 sütun × 6 satır** (1 başlık satırı + 5 gün), başlıklar `<th>` (Gün, Ders Adı, Saat), diğerleri `<td>`, kenarlık görünür.

#### 11. Bağlantılar (linkler)
`<a href="https://www.google.com">Google'a Git</a>` — **a = anchor**, **href = Hypertext Reference** (hedef adres). Varsayılan görünüm mavi ve altı çizili.
* **target:** `_self` mevcut sekme (**varsayılan**) · `_blank` **yeni sekme**.
* Başka sayfa `href="hakkimda.html"` · resim `href="fotograf.jpg" target="_blank"` · PDF `href="ders-notlari.pdf"` · **tıklanabilir resim:** `<a href="…"><img src="logo.png" …></a>`.
* **Sayfa içi bağlantı:** hedefe **id** verilir (`<h2 id="iletisim">`), link `href="#iletisim"`; `#`'ten sonraki ad ile **id aynı olmalı** ("Başa Dön": `href="#baslangic"`).

#### 12. Formlar
`<form>` formun başı/sonu · `<label for="ad">` alanın amacını belirtir · `<input type="text" id="ad" name="ad">` · **name:** gönderildiğinde alanın adı.

| Nitelik / tür | Görevi |
|---|---|
| type="text" | Tek satırlık metin kutusu |
| type="password" | Girilen karakterleri **gizler** |
| type="email" | E-posta adresi |
| placeholder | Kutunun içinde **yol gösterici ipucu** (girilmiş değer değildir) |
| value | **Başlangıç değeri** (`value="Eskişehir"`); submit butonunda **buton yazısı** |
| required | Alanı **zorunlu** kılar (tarayıcı kontrol eder) |
| maxlength | Karakter sayısını sınırlar |

* `<textarea rows="4" cols="30">` çok satırlı metin; **rows** görünür satır sayısı, **cols** yaklaşık karakter genişliği.
* **checkbox:** **birden fazla** seçim · **radio:** gruptan **yalnızca bir** seçim — aynı gruptakilerin **name değeri aynı olmalı** · **select + option:** açılır liste.
* `<input type="submit" value="Gönder">` gönder butonu · **action:** verilerin gönderileceği adres (`action="/kayit"`) · **method:**
  **GET** verileri **URL'nin sorgu bölümüne** ekler (arama) · **POST** verileri **HTTP isteğinin gövdesinde** gönderir (kayıt).
* **HTML sadece formun görünümünü oluşturur; verileri kaydetmek/işlemek için sunucu tarafında çalışan bir sistem gerekir.**
* **Uygulama — öğrenci kayıt formu:** Ad Soyad (text), E-posta (email), Şifre (password) — bu üçü **required**; Sınıf (radio, 1/2), İlgi Alanları (checkbox: Oyun, Müzik, Spor),
  Şehir (select: Eskişehir, Ankara, İstanbul), Hakkımda (textarea), Gönder (submit); her alanın label'ı olmalı.
""",
            "concepts": [
                ("HTML", "HyperText Markup Language; programlama dili değil, işaretleme dili."),
                ("DNS", "Alan adlarını IP adresleriyle eşleştiren sistem."),
                ("Hosting", "Site dosyalarını internetten erişilebilir bir sunucuda barındırma hizmeti."),
                ("<!DOCTYPE html>", "Belge türü bildirimi (HTML5); etiket değil, kapanışı yok."),
                ("<head> / <body>", "Teknik bilgiler (title, meta) / sayfada görünen içerik."),
                ("Nitelik", "Açılış etiketine yazılan nitelik=\"değer\" ek özelliği (src, href, style)."),
                ("CSS", "Cascading Style Sheets; görünümü belirler (color, font-size, text-align)."),
                ("alt", "Resim yüklenmezse görünen, ekran okuyucuların okuduğu alternatif metin."),
                ("colspan / rowspan", "Hücreyi birden çok sütuna / satıra yayar."),
                ("target=\"_blank\"", "Bağlantıyı yeni sekmede açar (varsayılan _self)."),
                ("GET / POST", "Veriyi URL sorgusunda / HTTP isteğinin gövdesinde gönderir."),
                ("radio / checkbox", "Gruptan tek seçim (aynı name) / birden çok seçim."),
            ],
            "must": [
                "HTML = HyperText Markup Language, programlama dili DEĞİL; uzantı .html / .htm",
                "Alan adı = adres · IP (IPv4: 4 sayı, 0–255) · DNS: alan adı → IP · Hosting: dosyaların saklandığı sunucu",
                ".com ticari · .edu eğitim · .gov devlet · .org kuruluş · .net ağ · .tr .uk .jp .it .ch",
                "Ctrl + U kaynak kodu · F12 İncele (değişiklikler geçici, sadece kendi tarayıcında)",
                "<!DOCTYPE html> etiket değil · <title> sekmede görünür · <meta charset=\"UTF-8\"> Türkçe karakter",
                "Kapanışı olmayanlar: <br>, <img>, <hr>",
                "<h1> en büyük/en önemli, <h6> en küçük; <p> paragraf, <br> satır atlama",
                "Yorum <!-- ... --> görünmez",
                "color metin, background-color arka plan; HEX #RRGGBB (#FF0000 kırmızı), RGB 0–255",
                "<ol> type: 1, A, a, I, i · start=\"3\" · <ul> nokta",
                "<img src alt>: alt = alternatif metin (ekran okuyucu); ../ bir üst klasör",
                "<table> <tr> satır, <td> veri, <th> başlık; colspan sütun, rowspan satır birleştirir",
                "<a href> · target=\"_blank\" yeni sekme · href=\"#id\" sayfa içi bağlantı",
                "password gizler · placeholder ipucu · value başlangıç değeri · required zorunlu · maxlength sınır",
                "Radio: aynı name, tek seçim · checkbox çoklu · GET URL'de, POST gövdede",
            ],
            "cheat": [
                {"title": "Temel sayfa iskeleti", "columns": ["Etiket", "Görev"], "rows": [
                    ["`<!DOCTYPE html>`", "HTML5 belge türü bildirimi (etiket değil)"], ["`<html lang=\"tr\">`", "Belgenin başı/sonu, dil"],
                    ["`<head>`", "Teknik bilgiler (görünmez)"], ["`<meta charset=\"UTF-8\">`", "Türkçe karakter desteği"],
                    ["`<title>`", "Tarayıcı sekmesindeki başlık"], ["`<body>`", "Görünen içerik"]]},
                {"title": "Sık etiketler", "columns": ["Etiket", "Görev", "Kapanış"], "rows": [
                    ["`<h1>`–`<h6>`", "Başlık (h1 en büyük)", "Var"], ["`<p>`", "Paragraf", "Var"], ["`<br>`", "Satır atlama", "Yok"],
                    ["`<hr>`", "Yatay çizgi", "Yok"], ["`<img>`", "Resim (src, alt, width, height)", "Yok"], ["`<a>`", "Bağlantı (href, target)", "Var"],
                    ["`<ul>` / `<ol>` / `<li>`", "Sırasız / sıralı liste / madde", "Var"], ["`<table>` `<tr>` `<td>` `<th>`", "Tablo / satır / veri / başlık", "Var"],
                    ["`<form>` `<input>` `<textarea>` `<select>`", "Form öğeleri", "input'ta yok"]]},
                {"title": "CSS (style niteliği)", "columns": ["Özellik", "Örnek değer"], "rows": [
                    ["color", "red · #A41A1B · rgb(164, 26, 27)"], ["background-color", "yellow · lightblue"], ["font-size", "24px"],
                    ["font-family", "Verdana, Arial, sans-serif"], ["text-align", "left · right · center · justify"], ["float", "right / left (resmin yanında metin akışı)"]]},
                {"title": "Form alanları", "columns": ["Kod", "Sonuç"], "rows": [
                    ["type=\"text\" / \"email\" / \"password\"", "Metin / e-posta / gizli karakterli"], ["type=\"checkbox\"", "Çoklu seçim"],
                    ["type=\"radio\" (aynı name)", "Tekli seçim"], ["`<select>` + `<option>`", "Açılır liste"], ["`<textarea rows cols>`", "Çok satırlı metin"],
                    ["type=\"submit\" value=\"Gönder\"", "Gönder butonu"], ["method=\"get\" / \"post\"", "URL sorgusu / istek gövdesi"]]},
                {"title": "Liste type değerleri", "columns": ["type", "Görünüm"], "rows": [
                    ["1", "1, 2, 3"], ["A", "A, B, C"], ["a", "a, b, c"], ["I", "I, II, III"], ["i", "i, ii, iii"], ["ul: square / circle", "■ / ○"]]},
            ],
            "images": [("bt_html_ul_type.jpg", "Sırasız listede type=\"square\" ve type=\"circle\" (5.Hafta-html s.42)"),
                       ("bt_html_ic_ice_liste.jpg", "İç içe liste örneği (s.43)"),
                       ("bt_html_tablo.jpg", "2 satır × 3 sütunlu tablo: thead, tbody, th, td (s.55)"),
                       ("bt_html_rowspan.jpg", "rowspan=\"3\": hücre üç satıra yayılır (s.58)"),
                       ("bt_html_colspan.jpg", "colspan=\"2\": başlık iki sütuna yayılır (s.59)")],
            "templates": [],
        },
        {
            "id": "bt-h8",
            "title": "8. Hafta — MS Word 2016 (sekmeler, kısayollar, biçimlendirme, rapor hazırlama)",
            "sources": ["8.Hafta-word.pdf"],
            "summary": """
**Microsoft Word** bir **kelime işlemci** programıdır; dosya uzantısı **.docx**. Dilekçe, mektup, rapor, tez, özgeçmiş, etiket, toplu mektup hazırlanır.

**Sekmeler — hangi iş nerede?**

| Sekme | Ne yapılır? |
|---|---|
| **Dosya** | Yeni, Aç, Kaydet, Yazdır, Dışa Aktar, **Seçenekler** |
| **Giriş** | Pano, Yazı Tipi, Paragraf, Stiller, Düzenleme (Bul/Değiştir) |
| **Ekle** | Kapak sayfası, tablo, resim, şekil, SmartArt, grafik, üst/alt bilgi, sayfa numarası, metin kutusu, WordArt, denklem, simge |
| **Tasarım** | Temalar, renkler, filigran, sayfa rengi, sayfa kenarlığı |
| **Sayfa Düzeni** | Kenar boşlukları, yönlendirme, boyut, sütunlar, girinti/aralık, nesne hizalama |
| **Başvurular** | İçindekiler tablosu, dipnot, alıntı ve kaynakça, resim yazısı, dizin |
| **Postalar** | Zarf, etiket, **adres mektup birleştirme** |
| **Gözden Geçir** | Yazım ve dilbilgisi, çeviri, açıklama, **değişiklikleri izle**, karşılaştır, koruma |
| **Görünüm** | Belge görünümleri, cetvel, kılavuz çizgileri, yakınlaştır, pencereler, **makrolar** |

**Temel kavramlar:** **Karakter** harf, rakam, noktalama, özel karakter ve **boşluk**tur. **Kelime** iki boşluk arasında kalan karakterlerdir.
**Paragraf** **iki Enter arasında kalan her şeydir**; satır sonunda Enter'a basılmaz, Word kendiliğinden alt satıra geçer.

**Kaydet / Farklı Kaydet:** ilk kayıtta **Kaydet**; adı, konumu veya **dosya türü** değişecekse **Farklı Kaydet**. Belge OneDrive'a da kaydedilebilir.

**Metinde hareket:** Home/End → satır başı/sonu · **Ctrl+Home / Ctrl+End** → belgenin başı/sonu · Ctrl+Sağ/Sol → bir kelime · Ctrl+Yukarı → aktif paragrafın başı ·
Ctrl+Aşağı → sonraki paragrafın başı · PageUp/PageDown → bir sayfa.

**Fareyle seçim:** çift tık → **kelime** · satır başına tek tık → **satır** · **Ctrl** basılıyken cümleye tık → **cümle** · üç tık → **paragraf** · Ctrl+A → tüm belge.
**Klavyeyle seçim:** Shift + yön tuşları; satır başındayken Shift+End, satır sonundayken Shift+Home.

**Silme:** **Backspace** imlecin **solundaki**, **Delete** **sağındaki** karakteri siler.
**Kes** taşır, **Kopyala** çoğaltır. **Geri Al** Ctrl+Z, **Yeniden/Yinele** Ctrl+Y.

**Listeler:** sırasız öğeler → **madde işaretli** · sıralı öğeler → **numaralı** · alt liste → **Girintiyi Artır / Azalt** (Giriş – Paragraf).
**Biçim Boyacısı** (Giriş – **Pano**): bir metnin biçimini başka metne aktarır. **Birden fazla yere uygulamak için çift tıkla**, bitirmek için **ESC**.

**Ekle sekmesi:** Dosyadan resim · **Çevrimiçi Resimler** (Bing araması) · Şekil · **SmartArt** (bilgiyi görsel ifade eder) · **WordArt** (süslü yazı) ·
Metin kutusu · Simge (klavyede olmayan karakter) · Tablo. Nesne seçilince **sekmelerin en sağında** ilgili araç sekmesi (Biçim, Tasarım, Düzen) açılır.
**Üst bilgi / alt bilgi** kenar boşluklarında yer alır ve **tüm sayfalarda aynen** görünür.
**Filigran**, metnin **arkasına** yerleştirilen metin veya resimdir.

> ⚠️ Slaytlar filigran, sayfa rengi ve kenarlığı bir yerde **Tasarım** sekmesinde, adımlarda ise "Sayfa Düzeni" altında gösterir. Word 2016'da yeri **Tasarım – Sayfa Arka Planı**'dır.

**Sayfa Düzeni:** varsayılan yön **dikey**. Kenar Boşlukları · Yönlendirme (dikey/yatay) · Boyut · Sütunlar (tüm belge veya sadece seçili bölge; araya çizgi konabilir).

**Denetleme (Gözden Geçir):** yazım ve dilbilgisi kısayolu **F7** · **Yoksay** geçer, **Ekle** kelimeyi Word sözlüğüne ekler, **Tümünü Değiştir** bütün belgede düzeltir ·
**Sözcük Sayısı** karakter, sözcük, paragraf, satır ve sayfa sayısını gösterir · Eş Anlamlılar · Açıklama ekleme · **Değişiklikleri İzle** (değişiklikler kırmızı gösterilir).

**5 belge görünümü:** **Sayfa Düzeni** (varsayılan, yazıcı çıktısı gibi) · **Okuma Modu** · **Web Düzeni** · **Anahat** · **Taslak** (yalnız metin).
**Pencere grubu:** Yeni Pencere · Tümünü Yerleştir · **Böl** (aynı belgenin iki bölümü) · **Yan Yana Görüntüle** · Zaman Uyumlu Kaydırma · Pencere Konumunu Sıfırla · Pencerelerde Geçiş Yap.

**İçindekiler tablosu nasıl yapılır?**
1. Başlıklara düzey ver: Giriş – **Stiller** → Başlık 1, Başlık 2, Başlık 3
2. Numaralandır: Giriş – Paragraf → **Çok Düzeyli Liste** (1., 1.1., 1.1.1.)
3. **Başvurular – İçindekiler Tablosu** → hazır biçim veya Özel İçindekiler Tablosu
4. Belge değişince **Tabloyu Güncelleştir**

**Dipnot:** Başvurular – Dipnotlar; numara metnin sağ üstünde, not sayfanın altında. **Resim Yazısı** ile etiketlenen nesnelerden **Şekiller Tablosu** oluşturulur.
""",
            "concepts": [
                ("Kelime işlemci", "Metin yazma ve biçimlendirme programı; Word'ün uzantısı .docx."),
                ("Paragraf", "İki Enter arasında kalan her şey."),
                ("Biçim Boyacısı", "Biçimi kopyalar; çift tık → çoklu kullanım, ESC → çıkış."),
                ("Filigran", "Belge metninin arkasındaki metin veya resim."),
                ("Üst/alt bilgi", "Kenar boşluğunda, tüm sayfalarda aynen görünen alan."),
                ("SmartArt / WordArt", "Bilgiyi görselleştiren grafik / süslü yazı."),
                ("Çok Düzeyli Liste", "Başlıkları 1., 1.1., 1.1.1. diye numaralar."),
                ("Değişiklikleri İzle", "Belgedeki düzeltmeleri işaretleyerek gösterir (Gözden Geçir)."),
                ("Makro", "Sık yapılan işlemleri otomatikleştirir (Görünüm sekmesi)."),
            ],
            "must": [
                "Uzantı .docx; hangi komut hangi sekmede",
                "Ctrl+N yeni, Ctrl+O aç, Ctrl+S kaydet, Ctrl+F4 kapat, Ctrl+F bul, F7 dilbilgisi",
                "Ctrl+C kopyala, Ctrl+X kes, Ctrl+V yapıştır, Ctrl+Z geri al, Ctrl+Y yeniden, Ctrl+A tümünü seç",
                "Backspace solu, Delete sağı siler",
                "Çift tık kelime, üç tık paragraf, Ctrl+tık cümle seçer",
                "Biçim Boyacısı'na çift tık: birden fazla yere uygula, ESC ile çık",
                "İçindekiler: önce başlık stilleri, sonra Başvurular sekmesi, değişince Tabloyu Güncelleştir",
                "5 görünüm: Sayfa Düzeni (varsayılan), Okuma Modu, Web Düzeni, Anahat, Taslak",
                "Ad veya tür değişecekse Farklı Kaydet",
            ],
            "cheat": [
                {"title": "Word kısayolları", "columns": ["Kısayol", "İşlev"], "rows": [
                    ["Ctrl+N / Ctrl+O", "Yeni belge / Belge aç"], ["Ctrl+S / Ctrl+F4", "Kaydet / Belgeyi kapat"],
                    ["Ctrl+C / X / V", "Kopyala / Kes / Yapıştır"], ["Ctrl+Z / Ctrl+Y", "Geri al / Yeniden"],
                    ["Ctrl+A / Ctrl+F", "Tümünü seç / Bul"], ["Ctrl+Home / Ctrl+End", "Belgenin başı / sonu"],
                    ["Home / End", "Satır başı / sonu"], ["F7", "Yazım ve dilbilgisi denetimi"]]},
                {"title": "Fareyle seçim", "columns": ["Seçilecek", "Hareket"], "rows": [
                    ["Kelime", "Çift tık"], ["Satır", "Satırın başına tek tık"], ["Cümle", "Ctrl + tek tık"], ["Paragraf", "Üç tık"]]},
                {"title": "Hangi sekme?", "columns": ["İş", "Sekme"], "rows": [
                    ["İçindekiler, dipnot, resim yazısı", "Başvurular"], ["Zarf, etiket, mektup birleştirme", "Postalar"],
                    ["Yazım denetimi, açıklama, değişiklik izleme", "Gözden Geçir"], ["Makro, görünüm, pencere bölme", "Görünüm"],
                    ["Kenar boşluğu, yönlendirme, sütun", "Sayfa Düzeni"], ["Tablo, resim, sayfa numarası", "Ekle"]]},
            ],
            "images": [("bt_word_pencere.jpg", "Word 2016 penceresi ve bölümleri (8.Hafta-word s.5)")],
            "templates": [],
        },
        {
            "id": "bt-h9",
            "title": "9. Hafta — MS Excel 2016 (hücreler, temel formüller, grafik, sıralama, filtreleme)",
            "sources": ["9.hafta-excel.pdf"],
            "summary": """
**Microsoft Excel** bir **tablo işlemci** programıdır; dosya uzantısı **.xlsx**. Veriyi tablo ve liste hâlinde tutar, hesaplar ve analiz eder.

**Temel kavramlar**
* **Çalışma Kitabı** = Excel dosyasının kendisi · **Çalışma Sayfası** = kitabın içindeki sayfalar
* **Sütunlar harfle**, **satırlar rakamla** adlandırılır; kesiştikleri kutucuk **hücre**dir
* **Hücre adresi = sütun harfi + satır numarası** (H7). Hücre metin, sayı veya formül içerebilir

**Sekmeler:** Dosya · Giriş (Pano, Yazı Tipi, Hizalama, Sayı, Stiller, Hücreler, Düzenleme) · **Ekle** (tablo, resim, grafik) · **Sayfa Düzeni** (sayfa ve yazdırma ayarları) ·
**Formüller** (İşlev Kitaplığı, Tanımlı Adlar, Formül Denetleme, Hesaplama) · **Veri** (dış veri, sırala/filtrele, doğrulama, hedef ara, alt toplam) ·
**Gözden Geçir** (yazım, açıklama, koruma) · **Görünüm** (görünümler, pencere, makrolar). **Göster** kutucuğu, yerini unuttuğun komutu yazarak bulmanı sağlar.

**Çalışma sayfası işlemleri** (sayfa sekmesine **sağ tık** veya Giriş – Hücreler): Ekle · **Yeniden Adlandır** (sekmeye **çift tık** da olur) · Sil · Gizle/Göster · Taşı veya Kopyala · Sekme Rengi.
⚠️ **Sayfa silmenin geri dönüşü yoktur**; sayfada veri varsa Excel önce uyarır.

> Slaytta çalışma kitabının varsayılan olarak **üç** sayfa içerdiği yazar. Bu eski sürümlerin davranışıdır; Excel 2016 varsayılan kurulumda **bir** sayfayla açılır (aynı PDF'in 4. sayfasındaki ekran görüntüsünde de yalnız "Sayfa1" var). Sınavda slayttaki ifade sorulabilir.

**Hücrelerde hareket:** Tab → sağa · Enter → aşağı · **Ctrl+Home → A1** · **Ctrl+End → veri içeren son hücre** · **F5 → istenen hücreye git**.
**Seçim:** satır numarasına tık → tüm satır · sütun harfine tık → tüm sütun · köşeye tık → tüm sayfa · Ctrl+Shift+Aşağı → sütunda verinin sonuna kadar.
**Delete** seçili hücrelerin **içeriğini** temizler; biçimi de silmek için Giriş – Düzenleme – **Temizle**.

**Satır / sütun:** Ekle ve Sil Giriş – **Hücreler** grubunda. Boyutu elle girebilir, sınırdan sürükleyebilir veya **sınıra çift tıklayarak en uygun genişliği** verebilirsin.
Gizli sütunu geri getirmek için **iki yanındaki sütunları seç** → sağ tık → **Göster**.

**Formüller:** **Tüm formüller `=` ile başlar.** İki nokta `:` **aralık**, noktalı virgül `;` **ayrı ayrı hücreler** demektir.

| İşlev | Örnek | Ne yapar? |
|---|---|---|
| TOPLA | `=TOPLA(A1:A100)` · `=TOPLA(A1;B5;F11)` | Aralığı / yalnız sayılan üç hücreyi toplar |
| ORTALAMA | `=ORTALAMA(B1:B10)` | Ortalama |
| MAK / MİN | `=MAK(C1:C100)` · `=MİN(D1:D100)` | En büyük / en küçük |
| BUGÜN | `=BUGÜN()` | Yalnız **tarih** (parantez içi boş) |
| ŞİMDİ | `=ŞİMDİ()` | **Tarih ve saat** (parantez içi boş) |
| EĞER | `=EĞER(B2>=50;"Geçti";"Kaldı")` | Sınama; doğruysa değer; yanlışsa değer |

**Uygulama (oyun satış tablosu):** Toplam Gelir `=B2*C2` · Toplam Satış `=TOPLA(B2:B6)` → 6.050 · Ortalama Puan `=ORTALAMA(E2:E6)` → 81,6 ·
En Yüksek `=MAK(B2:B6)` → 2.100 · En Düşük `=MİN(B2:B6)` → 400 · Oyun Sayısı `=SAY(B2:B6)` → 5 (SAY yalnız **sayı** içeren hücreleri sayar).
Durum, **iç içe EĞER** ile: `=EĞER(E2>=85;"Başarılı";EĞER(E2>=70;"Orta";"Geliştirilmeli"))`

> ⚠️ Slayttaki tabloda City Builder'ın puanı **84** ve durumu "Başarılı" yazılmış. Verilen formüle göre 84 ≥ 85 yanlış, 84 ≥ 70 doğru olduğundan sonuç **"Orta"** olmalıdır.

**Grafik:** başlıklarla birlikte veriyi seç → **Ekle – Grafikler**. Tür değiştirmek: Grafik Araçları – **Tasarım** – Grafik Türünü Değiştir.
**Sütun grafiği** kategorileri **karşılaştırır**; **çizgi grafiği** **zaman içindeki değişimi** gösterir.

**Sıralama** (Giriş – Düzenleme – Sırala ve Filtre Uygula): artan A→Z, azalan Z→A, birden çok sütuna göre **Özel Sıralama**.
**Filtreleme:** ölçüte uyan kayıtlar görünür, uymayanlar **gizlenir (silinmez)**.

**Otomatik doldurma** (hücrenin sağ alt köşesinde imleç **ince siyah artı** olunca sürükle):
* **Sabit:** **tek** hücreyi sürükle → aynı veri kopyalanır
* **Sıralı:** ilk **iki** hücreyi doldur, ikisini seç, sürükle → seri devam eder (1, 2 → 3, 4, 5…)
""",
            "concepts": [
                ("Çalışma kitabı / sayfası", "Excel dosyası / dosyanın içindeki sayfa."),
                ("Hücre adresi", "Sütun harfi + satır numarası, örn. H7."),
                ("Formül", "Daima = ile başlar."),
                (": ve ;", "A1:A10 aralık; A1;A10 yalnız iki hücre."),
                ("BUGÜN / ŞİMDİ", "Yalnız tarih / tarih + saat."),
                ("EĞER", "Mantıksal sınama; doğruysa; yanlışsa."),
                ("Filtre", "Ölçüte uymayan satırları gizler, silmez."),
                ("Özel Sıralama", "Birden çok sütuna göre sıralar."),
                ("Doldurma tutamacı", "Hücrenin sağ alt köşesi; ince siyah artı ile sürüklenir."),
            ],
            "must": [
                "Uzantı .xlsx; dosya = çalışma kitabı, içindeki = çalışma sayfası",
                "Sütun harf, satır rakam; hücre adresi önce harf sonra rakam",
                "Bütün formüller = ile başlar",
                "A1:A5 aralık (5 hücre), A1;A5 iki hücre",
                "BUGÜN() tarih, ŞİMDİ() tarih + saat; parantez içi boş",
                "EĞER'in 3 bölümü ve iç içe EĞER",
                "Çalışma sayfası silme geri alınamaz",
                "Filtreleme gizler, silmez",
                "Tek hücre sürükle = kopya; iki hücre seçip sürükle = seri",
                "Sütun grafiği karşılaştırma, çizgi grafiği zaman içindeki değişim",
            ],
            "cheat": [
                {"title": "Temel formüller", "columns": ["Formül", "Sonuç"], "rows": [
                    ["=TOPLA(B2:B6)", "Aralığın toplamı"], ["=ORTALAMA(E2:E6)", "Aralığın ortalaması"], ["=MAK(B2:B6) / =MİN(B2:B6)", "En büyük / en küçük"],
                    ["=SAY(B2:B6)", "Sayı içeren hücre adedi"], ["=BUGÜN() / =ŞİMDİ()", "Tarih / tarih ve saat"],
                    ["=EĞER(sınama;doğruysa;yanlışsa)", "Koşula göre iki sonuçtan biri"]]},
                {"title": "Klavye ile hareket", "columns": ["Tuş", "Nereye?"], "rows": [
                    ["Tab / Enter", "Sağa / aşağı"], ["Ctrl+Home", "A1 hücresi"], ["Ctrl+End", "Veri içeren son hücre"],
                    ["Ctrl+yön tuşu", "Satır veya sütunun başı/sonu"], ["F5", "İstenen hücreye git"]]},
            ],
            "images": [("bt_excel_pencere.jpg", "Excel 2016 penceresi ve bölümleri (9.hafta-excel s.4)"),
                       ("bt_excel_uygulama.jpg", "Temel formüller uygulaması; City Builder satırındaki 'Başarılı' formüle göre 'Orta' olmalı (s.55)"),
                       ("bt_excel_sutun_grafik.jpg", "Sütun grafiği: ürünleri karşılaştırma (s.62)"),
                       ("bt_excel_cizgi_grafik.jpg", "Çizgi grafiği: zaman içindeki değişim (s.63)")],
            "templates": [],
        },
        {
            "id": "bt-h9b",
            "title": "9. Hafta (Ek) — İleri Excel Fonksiyonları (koşullu, arama, metin ve veritabanı)",
            "sources": ["İLERİ_EXCEL_GELİŞTİRME_VE_UYUM_EĞİTİMİ_NOTLARI.pdf"],
            "summary": """
**Metin fonksiyonları** (B2 = `ANKARA` olsun)

| Formül | Sonuç | Açıklama |
|---|---|---|
| `=SOLDAN(B2;2)` | AN | Soldan 2 karakter |
| `=SAĞDAN(B2;3)` | ARA | Sağdan 3 karakter |
| `=PARÇAAL(B2;3;2)` | KA | **3. karakterden başla, 2 karakter al** |
| `=UZUNLUK(B2)` | 6 | Karakter sayısı |
| `=KÜÇÜKHARF(B2)` / `=BÜYÜKHARF(B2)` | ankara / ANKARA | Harf dönüşümü |
| `=YAZIM.DÜZENİ(B2)` | Ankara | Baş harfleri büyütür |
| `=BİRLEŞTİR(B2;A2)` | B2 ve A2 yan yana | Metin birleştirir |
| `=METNEÇEVİR(B2;"GGGG")` | — | Hücre tarihse **haftanın gününü** yazar; `"000"` başa sıfır ekler |

**Sayısal ve yuvarlama:** `=ÇARPIM(B2:B8)` · `=KÜÇÜK(B2:B8;2)` en küçük **2.** değer · `=BÜYÜK(B2:B8;3)` en büyük **3.** değer ·
`=TAMSAYI(7,9)` → 7 · `=YUVARLA(3,14159;2)` → 3,14 · `=YUKARIYUVARLA(3,2;0)` → 4 · `=AŞAĞIYUVARLA(3,9;0)` → 3 ·
`=BÖLÜM(17;5)` → **3** (kalan yok) · `=MOD(17;5)` → **2** (yalnız kalan) · `=TOPLA.ÇARPIM(B2:B8;C2:C8)` → B2·C2 + B3·C3 + …

**Mantıksal:** `=VE(B2="KADIN";C2>50)` ikisi de doğruysa DOĞRU · `=YADA(...)` en az biri doğruysa DOĞRU ·
`=EĞER(B2>50;"GEÇTİ";"KALDI")` → **50 için sonuç KALDI** (büyüktür, eşit değil!) · `=EĞERHATA(B2/C2;"İŞLEMDE HATA VAR")` hata çıkarsa mesajı yazar.

**Sayma**

| Formül | Neyi sayar? |
|---|---|
| `BAĞ_DEĞ_SAY` | **Sayı** içeren hücreler |
| `BAĞ_DEĞ_DOLU_SAY` | **Dolu** hücreler (metin + sayı) |
| `BOŞLUKSAY` | **Boş** hücreler |
| `EĞERSAY` / `ÇOKEĞERSAY` | Bir / birden çok koşula uyanlar |

**Tek koşul mu, çok koşul mu?** Örnek: *kadınların maaş toplamı* tek koşul (ETOPLA); *evli kadınların maaş toplamı* iki koşul (ÇOKETOPLA).

| İş | Tek koşul | Çok koşul |
|---|---|---|
| Say | `EĞERSAY(nerede; ne)` | `ÇOKEĞERSAY(nerede; ne; nerede; ne…)` |
| Topla | `ETOPLA(nerede; ne; neyi topla)` | `ÇOKETOPLA(neyi topla; nerede; ne; …)` |
| Ortalama | `EĞERORTALAMA(nerede; ne; neyin ort.)` | `ÇOKEĞERORTALAMA(neyin ort.; nerede; ne; …)` |
| En büyük/küçük | — | `ÇOKEĞERMAK` / `ÇOKEĞERMİN(neyin; nerede; ne)` |

🔑 **En çok düşülen tuzak:** toplanacak aralık **ETOPLA'da en sonda, ÇOKETOPLA'da en baştadır.**

**Arama:** `=DÜŞEYARA("KADIN";A1:F8;4;YANLIŞ)` değeri tablonun **ilk sütununda** arar, aynı satırın **4. sütununu** getirir ·
`=YATAYARA(...;5;YANLIŞ)` **ilk satırda** arar, **5. satırı** getirir · son parametre **YANLIŞ = tam eşleşme** ·
`=KAÇINCI("KADIN";B2:B8;0)` değerin **sırasını** verir (0 = tam eşleşme) · `=İNDİS(A1:F8;4;5)` 4. satır, 5. sütundaki değeri verir.

**Veritabanı fonksiyonları:** hepsinin yapısı **(veritabanı; alan; ölçüt)**.
* **Veritabanı:** tablo **başlıklarıyla birlikte** seçilir
* **Alan:** başlığın hücresi (C1), tırnak içinde adı ("MAAŞ") veya **sütun numarası** (3) olabilir
* **Ölçüt:** başlığıyla birlikte seçilir (K1:K2); başlık tablodakiyle **birebir aynı** olmalıdır

`VSEÇTOPLA` toplam · `VSEÇORT` ortalama · `VSEÇMAK` / `VSEÇMİN` en büyük / en küçük · `VSEÇSAY` sayı içerenler · `VSEÇSAYDOLU` dolu hücreler.
Örnek: kadın personelin maaş toplamı → `=VSEÇTOPLA(A1:H10;C1;K1:K2)`

> ⚠️ **Nottaki yazım hataları:** VSEÇTOPLA satırında formül yanlışlıkla `=VSEÇORT(...)` yazılmış, doğrusu `=VSEÇTOPLA(...)`.
> YATAYARA örneğinde formül 5. satırı getirirken açıklamada "4. satır" deniyor. İNDİS örneğinde tablo A1:F8 iken açıklamada "B2'den B8'e" yazıyor.
""",
            "concepts": [
                ("PARÇAAL", "(metin; başlangıç; adet) — ortadan karakter alır."),
                ("BÖLÜM / MOD", "Bölümü verir / kalanı verir."),
                ("ETOPLA", "(nerede; ne; neyi topla) — tek koşul."),
                ("ÇOKETOPLA", "(neyi topla; nerede; ne; …) — çok koşul, toplanan başta."),
                ("DÜŞEYARA", "İlk sütunda arar, istenen sütunu getirir; YANLIŞ = tam eşleşme."),
                ("KAÇINCI / İNDİS", "Değerin sırası / konumdaki değer."),
                ("EĞERHATA", "Formül hata verirse gösterilecek değeri belirler."),
                ("VSEÇ… ailesi", "(veritabanı; alan; ölçüt); başlıklar seçime dahildir."),
                ("BAĞ_DEĞ_SAY / DOLU_SAY", "Yalnız sayılar / tüm dolu hücreler."),
            ],
            "must": [
                "ETOPLA'da toplanacak aralık sonda, ÇOKETOPLA'da başta",
                "Tek koşul: EĞERSAY, ETOPLA, EĞERORTALAMA; çok koşul: ÇOK… ile başlayanlar",
                "DÜŞEYARA ilk sütunda, YATAYARA ilk satırda arar; YANLIŞ tam eşleşme",
                "PARÇAAL(B2;3;2): 3. karakterden itibaren 2 karakter",
                "MOD kalan, BÖLÜM bölüm verir",
                "BAĞ_DEĞ_SAY sayı, BAĞ_DEĞ_DOLU_SAY dolu, BOŞLUKSAY boş hücre sayar",
                "VE: hepsi doğru; YADA: en az biri doğru",
                "Veritabanı fonksiyonları: (veritabanı; alan; ölçüt), başlıklarla birlikte",
                "EĞER(B2>50;…): 50 koşulu sağlamaz → KALDI",
            ],
            "cheat": [
                {"title": "Koşullu fonksiyonların sırası", "columns": ["Fonksiyon", "Parametre sırası"], "rows": [
                    ["EĞERSAY", "nerede; ne"], ["ETOPLA", "nerede; ne; neyi topla"], ["EĞERORTALAMA", "nerede; ne; neyin ortalaması"],
                    ["ÇOKEĞERSAY", "nerede; ne; nerede; ne…"], ["ÇOKETOPLA", "neyi topla; nerede; ne…"], ["ÇOKEĞERORTALAMA", "neyin ortalaması; nerede; ne…"]]},
                {"title": "Arama fonksiyonları", "columns": ["Fonksiyon", "Ne verir?"], "rows": [
                    ["DÜŞEYARA", "Eşleşen satırın istenen sütunu"], ["YATAYARA", "Eşleşen sütunun istenen satırı"],
                    ["KAÇINCI", "Değerin sıra numarası"], ["İNDİS", "Satır ve sütun numarası verilen hücre"]]},
            ],
            "images": [],
            "templates": [],
        },
        {
            "id": "bt-h12",
            "title": "12. Hafta — Sayı Sistemleri ve Mantık Kapıları",
            "sources": ["12.hafta.pdf"],
            "summary": """
**Dönüşüm yöntemleri**

| Dönüşüm | Yöntem | Slayt örnekleri |
|---|---|---|
| 10 → 2 | 2'ye böl, kalanları **tersten** oku | 19 = 10011₂ · 35 = 100011₂ · 84 = 1010100₂ |
| 10 → 8 | 8'e böl, kalanları tersten oku | 50 = 62₈ · 125 = 175₈ |
| 10 → 16 | 16'ya böl, kalanları tersten oku | 78 = 4E₁₆ · 254 = FE₁₆ |
| 2 → 10 | Basamak değerleriyle çarp, topla | 1101₂ = 13 · 101011₂ = 43 · 11100₂ = 28 |
| 2 → 8 | **Sağdan 3'lü** grupla | 111010₂ = 72₈ · 110101011₂ = 653₈ |
| 2 → 16 | **Sağdan 4'lü** grupla | 10101111₂ = AF₁₆ · 11000101₂ = C5₁₆ |
| 8 → 10 / 16 → 10 | 8'in / 16'nın kuvvetleriyle çarp | 157₈ = 111 · 73₈ = 59 · 2A₁₆ = 42 · 7F₁₆ = 127 |
| 8 → 2 / 16 → 2 | Her basamağı 3 / 4 bit yaz | 157₈ = 001101111₂ · 3B₁₆ = 00111011₂ · A9₁₆ = 10101001₂ |
| 8 ↔ 16 | **Önce ikiliye çevir**, sonra yeniden grupla | 4F₁₆ = 117₈ · A9₁₆ = 251₈ |

**Hex harfleri:** A=10, B=11, C=12, D=13, E=14, F=15.

> ⚠️ **Slaytta iki sonuç hatalı; doğrularını öğren:**
> * **157₈ → 16'lık:** slaytta 1B7₁₆ yazıyor. Doğrusu 157₈ = 001101111₂ → sağdan 4'lü: 0000 0110 1111 → **6F₁₆**. Sağlama: 6·16 + 15 = 111 ve 157₈ = 111 ✔ (1B7₁₆ ise 439 eder.)
> * **73₈ → 16'lık:** slaytta 7B₁₆ yazıyor. Doğrusu 73₈ = 111011₂ → 0011 1011 → **3B₁₆**. Sağlama: 3·16 + 11 = 59 ve 73₈ = 59 ✔ (7B₁₆ ise 123 eder.)
>
> Hatanın nedeni gruplamaya **soldan** başlamak. Gruplama daima **sağdan** yapılır, eksik kalan en sol gruba sıfır eklenir.

**Mantık kapıları:** 0 ve 1 girişlerine göre çıktı üreten yapılardır (1 = Doğru, 0 = Yanlış). İşlemciler, bellekler ve sensör sistemleri bu kapılardan oluşur.
Kullanıldığı yerler: **ALU**, karar/kontrol devreleri, şifreleme, programlamadaki koşullar, robotik, oyun motorları.
**Temel üçlü:** AND, OR, NOT.

| A | B | AND | OR | NAND | NOR | XOR | XNOR |
|---|---|---|---|---|---|---|---|
| 0 | 0 | 0 | 0 | 1 | 1 | 0 | 1 |
| 0 | 1 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 0 | 0 | 1 | 1 | 0 | 1 | 0 |
| 1 | 1 | 1 | 1 | 0 | 0 | 0 | 1 |

* **AND (VE):** ikisi de 1 ise 1. *Sınıfa girmek için hem öğrenci kartı hem kimlik.*
* **OR (VEYA):** en az biri 1 ise 1. *Okula otobüs veya metro.*
* **NOT (DEĞİL):** **tek girişli**, tersini alır.
* **NAND:** AND'in tersi; yalnız 1-1'de 0. · **NOR:** OR'un tersi; yalnız 0-0'da 1.
* **NAND ve NOR evrensel kapıdır:** tek başlarına diğer bütün kapıları kurabilirler.
* **XOR (özel veya):** girişler **farklıysa** 1. *Aynı lambayı kontrol eden iki anahtar.* · **XNOR (eşitlik):** girişler **aynıysa** 1.

**Karma ifadeler** (önce parantez içi, sonra NOT, AND, OR):
* (A OR B) AND NOT C, A=1 B=0 C=1 → 1 AND 0 = **0**
* (A XOR B) OR (A AND C), A=1 B=1 C=0 → 0 OR 0 = **0**
* NOT(A AND B) OR C, A=0 B=1 C=1 → 1 OR 1 = **1**
* (A OR C) AND (B XOR C), A=0 B=1 C=1 → 1 AND 0 = **0**
* NOT(A AND (B OR C)), A=1 B=0 C=1 → NOT 1 = **0**
* (A XOR B) OR (NOT C AND B), A=0 B=1 C=0 → 1 OR 1 = **1**
""",
            "concepts": [
                ("Kalanları tersten okuma", "10'luktan dönüşümde son kalan en soldaki basamaktır."),
                ("3'lü / 4'lü gruplama", "2→8 için 3 bit, 2→16 için 4 bit; sağdan başlanır."),
                ("Hex A–F", "10–15 değerleri."),
                ("AND / OR", "İkisi de 1 / en az biri 1."),
                ("XOR / XNOR", "Girişler farklı / aynı ise 1."),
                ("NAND / NOR", "AND'in / OR'un tersi; evrensel kapılar."),
                ("NOT", "Tek girişli, tersleyici kapı."),
                ("Doğruluk tablosu", "Bütün giriş kombinasyonları için çıktıyı gösterir (n giriş → 2ⁿ satır)."),
            ],
            "must": [
                "10'luktan dönüşümde kalanlar tersten okunur",
                "2→8 üçlü, 2→16 dörtlü grup; daima sağdan başla",
                "8↔16 dönüşümünde ikiliden geç",
                "157₈ = 6F₁₆ ve 73₈ = 3B₁₆ (slaytta hatalı yazılmış)",
                "NAND yalnız 1-1'de 0; NOR yalnız 0-0'da 1",
                "NAND ve NOR evrensel kapıdır",
                "XOR farklıysa 1, XNOR aynıysa 1",
                "Karma ifadede önce parantez, sonra NOT, AND, OR",
            ],
            "cheat": [
                {"title": "Kapıların kısa kuralı", "columns": ["Kapı", "Çıktı ne zaman 1?"], "rows": [
                    ["AND", "İki giriş de 1"], ["OR", "En az bir giriş 1"], ["NOT", "Giriş 0"], ["NAND", "Girişlerden en az biri 0"],
                    ["NOR", "İki giriş de 0"], ["XOR", "Girişler farklı"], ["XNOR", "Girişler aynı"]]},
                {"title": "4 bit ↔ hex", "columns": ["İkili", "Hex", "İkili", "Hex"], "rows": [
                    ["1000", "8", "1100", "C"], ["1001", "9", "1101", "D"], ["1010", "A", "1110", "E"], ["1011", "B", "1111", "F"]]},
            ],
            "images": [("bt_mantik_kapilari.jpg", "Mantık kapılarının sembolleri (12.hafta s.75–87)")],
            "templates": [],
        },
    ],
    "flashcards": [
        ("Veri mi, enformasyon mu? 'Ortalama 70,8; en yüksek 92'", "Enformasyon — işlenmiş, bağlama oturtulmuş veri."),
        ("Felsefede bilginin tanımı?", "Haklı çıkarılmış doğru inanç."),
        ("Analytical Engine'de 'Mill' neye karşılık gelir?", "İşlem birimi — bugünkü CPU."),
        ("İlk bilgisayar programı kimin?", "Ada Lovelace, 1842 — Bernoulli sayıları algoritması."),
        ("Hollerith'in şirketi neye dönüştü?", "IBM (Tabulating Machine Company)."),
        ("ENIAC hangi sayı sistemini kullanıyordu?", "Onluk (desimal); programlama kablo takılarak yapılırdı."),
        ("3. kuşak bilgisayarların teknolojisi?", "Entegre devre (IC) — IBM System/360."),
        ("ARPANET ilk mesajı?", "'LOGIN' yazılırken çöktü, sadece 'LO' gitti (UCLA–Stanford, 29 Ekim 1969)."),
        ("BT'nin 5 bileşeni?", "Donanım, yazılım, ağ, insan (humanware), süreç."),
        ("CPU komut döngüsü?", "Fetch → Decode → Execute → Store."),
        ("Önbellekte hangi RAM kullanılır?", "SRAM."),
        ("Sunucularda hata düzeltmeli RAM?", "ECC RAM."),
        ("1X optik sürücü hızı?", "150 KB/s."),
        ("Mikrofon sesini dijitale çeviren birim?", "ADC (Analogdan Dijitale Çevirici)."),
        ("Oyuncu için en hızlı tepkili panel?", "TN panel."),
        ("Fatura/makbuz için çok nüshalı yazıcı?", "Nokta vuruşlu (dot matrix)."),
        ("Özgür yazılımda 'free' ne demek?", "Özgürlük — ücretsiz değil."),
        ("WinRAR hangi lisans türü?", "Shareware (paylaşımlı yazılım)."),
        ("Mikro çekirdek örnekleri?", "QNX, Minix."),
        ("Pardus'un tabanı ve geliştiricisi?", "Debian tabanlı; TÜBİTAK ULAKBİM (2003)."),
        ("Switch OSI'nin hangi katmanında?", "2. katman — Veri bağlantısı (MAC)."),
        ("Benzer cihazları bağlayan kablo?", "Çapraz (crossover): bir uç T568A, diğer uç T568B."),
        ("CAT5 maksimum mesafe?", "100 metre."),
        ("Görüş hattı gerektiren kablosuz teknoloji?", "Kızılötesi (IR / IrDA)."),
        ("Sadece 5 GHz çalışan Wi‑Fi standardı?", "802.11ac (Wi‑Fi 5)."),
        ("HTML'in açılımı ve türü?", "HyperText Markup Language — işaretleme dili, programlama dili değil."),
        ("DNS ne yapar?", "Alan adlarını IP adresleriyle eşleştirir."),
        ("Alan adı ile hosting farkı?", "Alan adı sitenin adresi; hosting dosyaların saklandığı sunucu hizmeti."),
        ("IPv4 adresinin yapısı?", "Noktalarla ayrılmış 4 sayı, her biri 0–255 (192.168.123.254)."),
        ("Ctrl + U ve F12?", "Sayfa kaynağını görüntüle / İncele (geliştirici araçları)."),
        ("<!DOCTYPE html> nedir?", "HTML5 belge türü bildirimi; HTML etiketi değil, kapanışı yok."),
        ("<title> nerede görünür?", "Tarayıcı sekmesinde; <head> içinde yazılır."),
        ("<meta charset=\"UTF-8\"> ne işe yarar?", "Türkçe karakterlerin doğru görüntülenmesini sağlar."),
        ("Kapanış etiketi olmayan etiketler?", "<br>, <img>, <hr>."),
        ("<p> ile <br> farkı?", "<p> yeni paragraf (boşluklu, kapanışlı); <br> aynı paragrafta alt satır (kapanışsız)."),
        ("HTML yorum satırı?", "<!-- açıklama --> (tarayıcıda görünmez)."),
        ("color ile background-color farkı?", "color metin rengini, background-color arka plan rengini değiştirir."),
        ("#FF0000 ve rgb(0, 0, 255)?", "Kırmızı ve mavi."),
        ("<ol type=\"I\"> nasıl numaralandırır?", "Büyük Roma rakamlarıyla: I, II, III."),
        ("<img>'de alt niteliği?", "Alternatif metin: resim yüklenmezse görünür, ekran okuyucular okur."),
        ("src=\"../fil.gif\" ne demek?", "Resim, HTML dosyasının bir üst klasöründe."),
        ("<th> ile <td> farkı?", "<th> başlık hücresi (kalın, ortalı); <td> veri hücresi."),
        ("colspan ve rowspan?", "Hücreyi birden çok sütuna / birden çok satıra yayar."),
        ("target=\"_blank\"?", "Bağlantıyı yeni sekmede açar (varsayılan _self)."),
        ("Sayfa içi bağlantı nasıl yapılır?", "Hedefe id verilir, link href=\"#id\"."),
        ("placeholder ile value farkı?", "placeholder sadece ipucu; value gerçek başlangıç değeri."),
        ("Radio butonlarında tek seçim şartı?", "Aynı gruptakilerin name değeri aynı olmalı."),
        ("GET ile POST farkı?", "GET veriyi URL sorgusuna ekler; POST HTTP isteğinin gövdesinde gönderir."),
        ("Word ve Excel dosya uzantıları?", "Word .docx, Excel .xlsx."),
        ("Word'de yazım/dilbilgisi denetimi kısayolu?", "F7."),
        ("Biçim Boyacısı birden çok yere nasıl uygulanır?", "Fırçaya çift tıklanır; bitince ESC."),
        ("Backspace ile Delete farkı?", "Backspace imlecin solunu, Delete sağını siler."),
        ("İçindekiler tablosunun ön şartı?", "Başlıklara stil/düzey vermek (Başlık 1, 2, 3)."),
        ("Ctrl+Z ve Ctrl+Y?", "Geri al ve yeniden/yinele."),
        ("Word'ün varsayılan görünümü?", "Sayfa Düzeni."),
        ("Excel formülleri hangi işaretle başlar?", "= (eşittir)."),
        ("A1:A5 ile A1;A5 farkı?", "İlki A1'den A5'e aralık, ikincisi yalnız iki hücre."),
        ("BUGÜN() ile ŞİMDİ() farkı?", "BUGÜN tarih, ŞİMDİ tarih + saat verir."),
        ("Excel'de seri doldurma nasıl yapılır?", "İlk iki hücre doldurulup birlikte seçilir ve sürüklenir."),
        ("ETOPLA ile ÇOKETOPLA parametre farkı?", "Toplanacak aralık ETOPLA'da sonda, ÇOKETOPLA'da baştadır."),
        ("DÜŞEYARA'da YANLIŞ ne demek?", "Tam eşleşme ara."),
        ("PARÇAAL(\"ANKARA\";3;2)?", "KA."),
        ("MOD(17;5) ve BÖLÜM(17;5)?", "2 ve 3."),
        ("Veritabanı fonksiyonlarının yapısı?", "(veritabanı; alan; ölçüt), başlıklarla birlikte."),
        ("Evrensel kapılar?", "NAND ve NOR."),
        ("XOR ne zaman 1 verir?", "Girişler farklı olduğunda."),
        ("157₈ onaltılıkta kaçtır?", "6F₁₆ (= 111)."),
        ("2'likten 8'liğe ve 16'lığa gruplama?", "Sağdan 3'lü ve 4'lü."),
    ],
}

QUESTIONS = [
    {"week": "bt-h1", "q": "Bir sınavdan elde edilen '45, 60, 72, 85, 92' puanları için 'Bu beş öğrencinin not ortalaması 70,8'dir' ifadesi hangi kavrama örnektir?",
     "options": ["Enformasyon", "Veri", "Bilgi", "Bilgelik"], "answer": 0,
     "explain": "Ham puanlar veridir. Veriler işlenip özetlenerek bağlama oturtulduğunda (ortalama, en yüksek, en düşük) **enformasyon** olur. 'Genel başarı orta, konu tekrarı gerekebilir' gibi yorum ise bilgidir."},
    {"week": "bt-h1", "q": "Hava durumunu tesadüfen doğru tahmin eden biri \"biliyordum\" diyor. Klasik felsefi tanıma göre bunun bilgi sayılması için eksik olan nedir?",
     "options": ["Kişisel inanç", "Doğru olması", "Gerekçelendirme", "Ölçülebilirlik ve kesinlik"], "answer": 2,
     "explain": "Klasik tanım: bilgi = **gerekçelendirilmiş (haklı çıkarılmış) doğru inanç**. Tahmin doğru, kişi buna inanıyor; ama dayanağı yok."},
    {"week": "bt-h1", "q": "Babbage'ın Analytical Engine tasarımında sayılar \"Store\"da bekler, işlem için \"Mill\"e taşınırdı. Bugünkü bir bilgisayarda bu ikili sırasıyla neye karşılık gelir?",
     "options": ["CPU ve bellek", "Disk ve ekran kartı", "Klavye ve bellek", "Bellek ve CPU"], "answer": 3,
     "explain": "**Store** bellek, **Mill** ise işlem birimidir (CPU)."},
    {"week": "bt-h1", "q": "Ada Lovelace'ın 1843'te yayımladığı notların bilgisayar tarihindeki yeri nedir?",
     "options": ["Delikli kartın ilk kez tarif edildiği metin olması", "Bir makine için yazılmış ilk algoritmayı içermesi", "İkili sayı sisteminin ilk kez önerildiği metin olması", "İlk elektromekanik bilgisayarın çizimlerini içermesi"], "answer": 1,
     "explain": "Notlardaki **Bernoulli sayıları** algoritması ilk bilgisayar programı kabul edilir. Delikli kart Jacquard'a (1801) aittir."},
    {"week": "bt-h1", "q": "1890 ABD nüfus sayımını delikli kartlarla hızlandıran girişim, birleşmelerle bugün hangi şirkete dönüştü?",
     "options": ["Intel", "IBM", "HP", "Xerox"], "answer": 1,
     "explain": "Hollerith'in **Tabulating Machine Company**'si, IBM'in temelidir."},
    {"week": "bt-h1", "q": "Jacquard'ın 1801 tarihli dokuma tezgâhı neden bilgisayar tarihinde anılır?",
     "options": ["Deseni delikli kartlarla değiştirilebildiği için", "Toplama ve çıkarmayı dişlilerle yaptığı için", "Elektrikle çalışan ilk makine olduğu için", "Sonuçları kâğıda kendisi basabildiği için"], "answer": 0,
     "explain": "Kart destesi değişince makinenin yaptığı iş de değişiyordu: **programlanabilirlik** fikrinin temeli."},
    {"week": "bt-h1", "q": "ENIAC'ta yeni bir hesaba geçmek neden günler sürebiliyordu?",
     "options": ["Program manyetik diskten yavaş okunduğu için", "Vakum tüpleri her hesapta yenilendiği için", "Sonuçlar delikli karttan ikiliye çevrildiği için", "Program kablo ve anahtarlarla elle kurulduğu için"], "answer": 3,
     "explain": "ENIAC programı bellekte tutmuyordu; **kablolar elle takılıp sökülüyordu**. Ayrıca ikili değil **onluk** sistemle çalışırdı."},
    {"week": "bt-h1", "q": "Bir müzedeki bilgisayar etiketinde \"transistörlü, FORTRAN ile programlanır\" yazıyor. Makine hangi kuşaktandır?",
     "options": ["1. kuşak", "3. kuşak", "2. kuşak", "4. kuşak"], "answer": 2,
     "explain": "1. kuşak vakum tüpü, **2. kuşak transistör**, 3. kuşak entegre devre, 4. kuşak mikroişlemci."},
    {"week": "bt-h1", "q": "29 Ekim 1969'da UCLA'dan Stanford'a \"LOGIN\" yazılmaya çalışılırken sistem çöktü. Karşıya ne ulaşmıştı?",
     "options": ["LOG", "LO", "LOGI", "L"], "answer": 1,
     "explain": "İlk ARPANET mesajı, sistem üçüncü harfte çöktüğü için **LO** olarak kaldı."},
    {"week": "bt-h1", "q": "İnternet 1970'lerden beri vardı; Tim Berners-Lee'nin CERN'deki katkısı neydi?",
     "options": ["TCP/IP'yi geliştirmek", "İlk e-postayı göndermek", "Linux çekirdeğini yazmak", "Web'i tasarlamak"], "answer": 3,
     "explain": "İnternet altyapıdır, **Web** onun üzerindeki hizmettir. TCP/IP Vint Cerf ve Bob Kahn, e-posta Ray Tomlinson, Linux Linus Torvalds."},
    {"week": "bt-h1", "q": "Bir hastanede aynı bilgisayar ve yazılım kullanılsa da her servis hasta kaydını farklı sırayla giriyor, kayıtlar karışıyor. BT'nin hangi bileşeni eksik tanımlanmıştır?",
     "options": ["Donanım", "Yazılım", "Süreç", "Veri"], "answer": 2,
     "explain": "Kim, neyi, hangi sırayla yapacak sorusunu **süreç (process)** bileşeni yanıtlar."},
    {"week": "bt-h2", "q": "Anakart yonga setinde CPU, RAM ve ekran kartı gibi yüksek hızlı bileşenleri yöneten kısım hangisidir?",
     "options": ["Kuzey köprüsü", "Güney köprüsü", "BIOS çipi", "SATA denetleyicisi"], "answer": 0,
     "explain": "Kuzey köprüsü yüksek hızlı (CPU, RAM, GPU); güney köprüsü düşük hızlı (depolama, USB, ses) bileşenleri yönetir."},
    {"week": "bt-h2", "q": "CPU'nun bir komutu işleme adımlarının doğru sırası hangisidir?",
     "options": ["Fetch → Decode → Execute → Store", "Decode → Fetch → Execute → Store", "Fetch → Execute → Decode → Store", "Store → Fetch → Decode → Execute"], "answer": 0,
     "explain": "Komut bellekten alınır (Fetch), yorumlanır (Decode), işlenir (Execute), sonuç saklanır (Store)."},
    {"week": "bt-h2", "q": "İşlemci içindeki önbellekte neden DRAM değil SRAM kullanılır?",
     "options": ["Aynı alana daha çok veri sığdırdığı için", "Tazeleme istemeyip hızlı çalıştığı için", "Elektrik kesilince veriyi koruduğu için", "Üretimi DRAM'den ucuz olduğu için"], "answer": 1,
     "explain": "SRAM pahalı ve az yoğundur ama **tazelenmeden** çalışır ve hızlıdır. İkisi de uçucudur."},
    {"week": "bt-h2", "q": "CD'ye (700 MB) sığmayan 4 GB'lık bir kurulum dosyası tek katmanlı standart bir DVD'ye sığar mı?",
     "options": ["Sığmaz, kapasite 1,4 GB'tır", "Sığmaz, kapasite 2,8 GB'tır", "Sığar, kapasite 4,7 GB'tır", "Sığar, kapasite 25 GB'tır"], "answer": 2,
     "explain": "DVD yaklaşık 7 CD'ye denktir: **4,7 GB**. 25 GB tek katmanlı Blu-ray kapasitesidir."},
    {"week": "bt-h2", "q": "Hoparlörden ses geliyor ama mikrofon kaydı bozuk. Ses kartındaki hangi dönüştürücüden şüphelenilir?",
     "options": ["DAC", "GPU", "PSU", "ADC"], "answer": 3,
     "explain": "Mikrofon analog → dijital: **ADC**. Hoparlör dijital → analog: DAC (çalışıyor)."},
    {"week": "bt-h2", "q": "Siyah alanları tamamen kapalı piksellerle gösteren, ancak uzun süre sabit kalan logoların iz bırakabildiği ekran türü hangisidir?",
     "options": ["LED", "LCD", "OLED", "TN"], "answer": 2,
     "explain": "OLED'de **her piksel kendi ışığını** üretir; mükemmel siyah verir ama piksel yanması riski taşır."},
    {"week": "bt-h2", "q": "Üç nüshalı karbonlu irsaliye basan bir firmada lazer yazıcı neden işe yaramaz?",
     "options": ["Kâğıda vurmadığından alt nüshaya iz geçmez", "Toner karbonlu kâğıtta ısınıp yanar", "Sürekli form kâğıdını renkli basamaz", "Çözünürlüğü alt nüsha için yetersiz kalır"], "answer": 0,
     "explain": "Alt nüshaya iz, **nokta vuruşlu** yazıcının iğne darbesiyle geçer."},
    {"week": "bt-h2", "q": "Bilgisayar açılırken kısa ve sürekli bip sesleri çıkarıyor. Ders notuna göre en olası neden nedir?",
     "options": ["Ekran kartı sürücüsünün eski olması", "Sabit diskin tamamen dolu olması", "İşletim sisteminin güncel olmaması", "RAM modülünün yuvaya tam oturmaması"], "answer": 3,
     "explain": "Soru 7 cevabı: RAM'ler yuvaya tam oturmamış veya arızalı olabilir; çıkarıp tekrar takılmalı, sürerse değiştirilmeli."},
    {"week": "bt-h2", "q": "Windows'ta GPU modeli ve görüntü belleği gibi ekran kartı bilgilerini görmek için Çalıştır (Win+R) penceresine ne yazılır?",
     "options": ["msinfo32", "dxdiag", "devmgmt", "taskmgr"], "answer": 1,
     "explain": "Görev 3: **dxdiag** → Ekran/Display bölümü. msinfo32 sistem bilgisi (BIOS, anakart) içindir."},
    {"week": "bt-h3", "q": "Chrome ve WhatsApp ücretsizdir ama kaynak kodları kullanıcıya açılmaz. Bu lisans türü hangisidir?",
     "options": ["Shareware", "Açık kaynak", "Freeware", "Özgür yazılım"], "answer": 2,
     "explain": "Freeware ücretsizdir ama kapalı kaynaktır. Özgür yazılımda 'free' özgürlük demektir ve kaynak açıktır."},
    {"week": "bt-h3", "q": "Bir program 40 gün tam sürüm çalışıp sonra lisans uyarısı veriyor. Bu dağıtım biçimi hangisidir?",
     "options": ["Freeware", "Açık kaynak", "Özgür yazılım", "Shareware"], "answer": 3,
     "explain": "**Shareware**: dene, beğenirsen öde. WinRAR tipik örneğidir."},
    {"week": "bt-h3", "q": "Gereksinimleri baştan kesinleşmiş, her aşaması ayrı belgelenip onaylanacak bir kamu projesinde hangi model en doğal seçimdir?",
     "options": ["Şelale", "Çevik", "Scrum", "DevOps"], "answer": 0,
     "explain": "Şelalede aşamalar **sırayla** tamamlanır, geri dönüş zordur ve belgelendirme yoğundur."},
    {"week": "bt-h3", "q": "Aşağıdaki eşleştirmelerden hangisi YANLIŞTIR?",
     "options": ["Linux – monolitik çekirdek", "XNU (macOS) – mikro çekirdek", "QNX – mikro çekirdek", "Windows NT – hibrit çekirdek"], "answer": 1,
     "explain": "macOS XNU **hibrit** çekirdektir (Windows NT gibi). Mikro çekirdek örnekleri QNX ve Minix'tir."},
    {"week": "bt-h3", "q": "macOS'un kullandığı dosya sistemi hangisidir?",
     "options": ["NTFS", "EXT4", "APFS", "FAT32"], "answer": 2,
     "explain": "NTFS → Windows, **APFS → macOS**, EXT4 → Linux."},
    {"week": "bt-h3", "q": "MS-DOS'ta metin düzenleyici açıkken hesap programı çalıştırmak için ne yapmak gerekirdi?",
     "options": ["Alt+Tab ile geçiş yapmak", "İkinci bir pencere açmak", "Görev yöneticisini açmak", "Düzenleyiciyi kapatmak"], "answer": 3,
     "explain": "MS-DOS **tek görevlidir**: aynı anda yalnız bir uygulama çalışır."},
    {"week": "bt-h3", "q": "Bir kurum yerli bir Linux dağıtımı arıyor; Debian paketlerini (.deb) kullanabilmek istiyor. Hangisi uygundur?",
     "options": ["Pardus", "Arch Linux", "Fedora", "FreeBSD"], "answer": 0,
     "explain": "**Pardus**, Debian tabanlıdır ve TÜBİTAK ULAKBİM geliştirir."},
    {"week": "bt-h3", "q": "ABS fren denetleyicisindeki yazılımın masaüstü uygulamasından en kritik farkı nedir?",
     "options": ["Kullanıcı arayüzünün daha zengin olması", "Yanıtın kesin süre içinde üretilmesi", "Farklı işletim sistemlerine taşınabilmesi", "Birden çok kullanıcıya hizmet verebilmesi"], "answer": 1,
     "explain": "Bu bir **gömülü** yazılımdır; milisaniyelerle sınırlı tepki süresi vardır."},
    {"week": "bt-h4", "q": "Telsizde konuşan kişi mandalı bırakmadan karşı tarafı duyamaz. Bu hangi iletim yönüdür?",
     "options": ["Full duplex", "Half duplex", "Simplex", "Multiplex"], "answer": 1,
     "explain": "Her iki yönde iletişim var ama **aynı anda değil** → half duplex. Radyo yayını simplex, telefon full duplex."},
    {"week": "bt-h4", "q": "Bir ofiste tek bilgisayarın kablosu kopunca diğerleri çalışmayı sürdürüyor; ama ortadaki switch bozulunca herkes kopuyor. Topoloji hangisidir?",
     "options": ["Halka", "Ortak yol", "Örgü", "Yıldız"], "answer": 3,
     "explain": "Bütün bağlantılar merkezde toplanır: **yıldız (star)**. Merkez tek hata noktasıdır."},
    {"week": "bt-h4", "q": "6 cihazlık tam örgü (full mesh) ağda kaç bağlantı gerekir?",
     "options": ["6", "12", "15", "30"], "answer": 2,
     "explain": "n(n−1)/2 = 6·5/2 = **15**. Güvenilirliği yüksek, kurulumu pahalı olmasının nedeni budur."},
    {"week": "bt-h4", "q": "OSI modelinde 'Veri hangi cihaza gidecek? (MAC, switch)' sorusunun cevabını veren katman hangisidir?",
     "options": ["2 – Veri bağlantısı", "1 – Fiziksel katman", "3 – Ağ katmanı", "7 – Uygulama katmanı"], "answer": 0,
     "explain": "Veri bağlantısı katmanı MAC adresleriyle fiziksel adresleme yapar, çerçeve oluşturur. 'Hangi yoldan?' sorusu 3. katmanındır (IP, router)."},
    {"week": "bt-h4", "q": "Bir ağ cihazına bağlı bütün bilgisayarlar, kendilerine ait olmayan trafiği de alıyor. Bu cihaz büyük olasılıkla hangisidir?",
     "options": ["Switch", "Hub", "Router", "Modem"], "answer": 1,
     "explain": "**Hub** 1. katmanda çalışır, gelen sinyali hedefe bakmadan tüm portlara gönderir. Switch MAC adresine göre iletir."},
    {"week": "bt-h4", "q": "İki bilgisayarı (PC–PC) doğrudan birbirine bağlamak için hangi kablo kullanılır?",
     "options": ["Çapraz (crossover)", "Düz (straight-through)", "Koaksiyel (RG-58)", "Telefon kablosu (RJ-11)"], "answer": 0,
     "explain": "Benzer cihazlar (PC–PC, switch–switch, hub–hub) çapraz kabloyla bağlanır: bir uç T568A, diğer uç T568B."},
    {"week": "bt-h4", "q": "T568B standardında 1. ve 2. pinlerdeki renkler sırasıyla hangisidir?",
     "options": ["Yeşil-beyaz, yeşil", "Mavi, mavi-beyaz", "Kahverengi-beyaz, kahverengi", "Turuncu-beyaz, turuncu"], "answer": 3,
     "explain": "T568B: turuncu-beyaz, turuncu, yeşil-beyaz, mavi, mavi-beyaz, yeşil, kahverengi-beyaz, kahverengi. (T568A'da 1-2 yeşil-beyaz, yeşil'dir.)"},
    {"week": "bt-h4", "q": "40 Gigabit Ethernet'i destekleyen, 2 GHz'e kadar frekansta çalışabilen en yeni UTP kategori hangisidir?",
     "options": ["CAT5e", "CAT6", "CAT8", "CAT6A"], "answer": 2,
     "explain": "CAT8: en yeni ve en hızlı; 40 Gbps, 2 GHz; veri merkezleri için ideal."},
    {"week": "bt-h4", "q": "Kızılötesi kumanda, televizyonla arasına biri girince çalışmıyor. Bunun nedeni nedir?",
     "options": ["Lisanslı bant kullanması", "Şifreli iletim yapması", "Wi-Fi ile çakışması", "Görüş hattı gerektirmesi"], "answer": 3,
     "explain": "IR ışını engelleri aşamaz; **görüş hattı** ister ve menzili kısadır."},
    {"week": "bt-h4", "q": "Telefonunda mobil veri ve Wi-Fi kapalıyken GPS konumunu yine bulabiliyor. Neden?",
     "options": ["GPS alıcısı uydu sinyalini yalnızca dinlediği için", "GPS alıcısı konumu uyduya sorup yanıt aldığı için", "Uydular telefona internet bağlantısı sağladığı için", "Baz istasyonları konumu her an yayınladığı için"], "answer": 0,
     "explain": "GPS **tek yönlüdür**: alıcı, uydulardan gelen sinyallerin süresinden konumu kendisi hesaplar."},
    {"week": "bt-h4", "q": "Modern Wi‑Fi ve Bluetooth'un temelini atan frekans atlamalı yayılı spektrum (FHSS) tekniğinin patentini 1942'de alan kişi kimdir?",
     "options": ["Guglielmo Marconi", "Heinrich Hertz", "Hedy Lamarr", "Nikola Tesla"], "answer": 2,
     "explain": "Hedy Lamarr 1942'de FHSS patentini aldı. Marconi 1901'de Atlantik ötesine telsiz telgraf gönderdi."},
    {"week": "bt-h5", "q": "\"HTML ile 2 + 2 işlemini hesaplatan bir program yazdım\" diyen birine ne söylenir?",
     "options": ["HTML bunu yalnızca .exe olarak kaydedilirse yapar", "HTML içeriği işaretler, hesabı başka bir dil yapmıştır", "HTML hesap yapar ama sonucu yalnız sunucuda gösterir", "HTML bunu `<math>` etiketiyle kendiliğinden hesaplar"], "answer": 1,
     "explain": "HTML **işaretleme** dilidir, programlama dili değildir. Hesap için JavaScript gibi bir dil gerekir."},
    {"week": "bt-h5", "q": "Bir site IP adresiyle açılıyor, alan adıyla açılmıyor. Hangi hizmette sorun vardır?",
     "options": ["Hosting", "HTTP", "DNS", "HTML"], "answer": 2,
     "explain": "Alan adını IP adresine **DNS** çevirir. Site IP ile açıldığına göre sunucu ve hosting çalışıyor."},
    {"week": "bt-h5", "q": "Alan adını satın aldın, HTML dosyaların bilgisayarında hazır. Siteyi herkesin görebilmesi için hâlâ eksik olan nedir?",
     "options": ["Hosting", "Tarayıcı", "İkinci alan adı", "CSS dosyası"], "answer": 0,
     "explain": "Dosyaların sürekli açık bir **sunucuda barındırılması** gerekir."},
    {"week": "bt-h5", "q": "Aşağıdakilerden hangisi geçerli bir IPv4 adresidir?",
     "options": ["192.168.300.1", "192.168.1", "256.10.10.10", "192.168.123.254"], "answer": 3,
     "explain": "IPv4: noktalarla ayrılmış dört sayı ve her sayı 0–255 arası. 300 ve 256 aralık dışında; üç sayılı adres eksik."},
    {"week": "bt-h5", "q": "Türkiye'deki üniversitelerin web adreslerinde genellikle hangi uzantı kullanılır?",
     "options": [".com.tr", ".edu.tr", ".gov.tr", ".org.tr"], "answer": 1,
     "explain": ".edu eğitim kurumlarıyla ilişkilidir; Türkiye'de .edu.tr (örn. eskisehir.edu.tr). .gov.tr devlet kurumları içindir."},
    {"week": "bt-h5", "q": ".jp ve .ch ülke kodu uzantıları sırasıyla hangi ülkeleri temsil eder?",
     "options": ["Japonya – Çin", "Jamaika – Şili", "Japonya – Çekya", "Japonya – İsviçre"], "answer": 3,
     "explain": "Slayttaki ülke kodları: .tr Türkiye, .uk Birleşik Krallık, .jp Japonya, .it İtalya, .ch İsviçre."},
    {"week": "bt-h5", "q": "F12 ile bir haber sitesinin başlığını değiştirip ekran görüntüsü aldın. Sayfayı yenilersen ne olur?",
     "options": ["Yeni başlık herkese görünür", "Site sunucusu hata verir", "Eski başlık geri gelir", "Yeni başlık sende kalıcı olur"], "answer": 2,
     "explain": "İncele aracı yalnız **tarayıcındaki kopyayı** değiştirir; sunucudaki dosyaya dokunmaz."},
    {"week": "bt-h5", "q": "`<!DOCTYPE html>` satırı dosyadan silinirse ne olur?",
     "options": ["Tarayıcı sayfayı hiç açmaz ve hata iletisi gösterir", "Tarayıcı sayfayı eski uyumluluk kipinde yorumlayabilir", "Sekmedeki sayfa başlığı görünmez, içerik kalır", "Sayfadaki bütün etiketler düz metin olarak görünür"], "answer": 1,
     "explain": "DOCTYPE bir etiket değildir; belgenin en başında durur ve **HTML5** olduğunu bildirir."},
    {"week": "bt-h5", "q": "Tarayıcı sekmesinde görünen sayfa başlığı hangi etiketle belirlenir ve nerede yazılır?",
     "options": ["`<title>` — `<head>` içinde", "`<h1>` — `<body>` içinde", "`<title>` — `<body>` içinde", "`<header>` — `<head>` içinde"], "answer": 0,
     "explain": "`<title>` `<head>` içindedir ve sekmede görünür; `<h1>` ise sayfa içeriğindeki ana başlıktır."},
    {"week": "bt-h5", "q": "Sayfada \"ğ, ş, ı\" harfleri anlamsız simgelere dönüşüyor. `<head>` içine ne eklenmelidir?",
     "options": ["`<meta name=\"turkce\" content=\"1\">`", "`<html lang=\"tr\">`", "`<title>Türkçe</title>`", "`<meta charset=\"UTF-8\">`"], "answer": 3,
     "explain": "Karakter kodlamasını **charset** belirler. `lang` dili bildirir ama kodlamayı değiştirmez."},
    {"week": "bt-h5", "q": "Aşağıdaki etiketlerden hangisinin kapanış etiketi YOKTUR?",
     "options": ["`<br>`", "`<p>`", "`<h1>`", "`<title>`"], "answer": 0,
     "explain": "`<br>` (satır atlama), `<img>` (resim) ve `<hr>` (yatay çizgi) kapanışsızdır."},
    {"week": "bt-h5", "q": "Bir öğrenci yazıyı küçültmek için `<h1>` yerine `<h5>` kullanıyor. Asıl sorun nedir?",
     "options": ["`<h5>` etiketinin HTML'de bulunmaması", "`<h5>` metninin `<h1>`den büyük görünmesi", "Boyut için başlık düzeyini bozmuş olması", "Sayfada tek bir başlık kullanılabilmesi"], "answer": 2,
     "explain": "`<h1>`–`<h6>` **içeriğin düzeyini** gösterir. Boyut için CSS `font-size` kullanılır."},
    {"week": "bt-h5", "q": "`<p>` ve `<br>` için hangisi YANLIŞTIR?",
     "options": ["`<br>` aynı paragrafta alt satıra geçirir", "`<br>` paragraflar arasına boşluk ekler", "`<p>` yeni bir paragraf başlatır", "`<br>` etiketinin kapanışı yoktur"], "answer": 1,
     "explain": "Paragraflar arasında varsayılan boşluk vardır; `<br>` ek paragraf boşluğu oluşturmaz."},
    {"week": "bt-h5", "q": "HTML'de tarayıcıda görüntülenmeyen yorum satırı nasıl yazılır?",
     "options": ["`<!-- yorum -->`", "`// yorum`", "`/* yorum */`", "`# yorum`"], "answer": 0,
     "explain": "Yorumlar `<!--` ile başlar `-->` ile biter; kodu geçici devre dışı bırakmak için de kullanılabilir."},
    {"week": "bt-h5", "q": "Hangi yazımda nitelik doğru yere konmuştur?",
     "options": ["`<a>Bize yazın</a href=\"iletisim.html\">`", "`<a href=\"iletisim.html\">Bize yazın</a>`", "`<a>href=\"iletisim.html\" Bize yazın</a>`", "`href=\"iletisim.html\"<a>Bize yazın</a>`"], "answer": 1,
     "explain": "Nitelikler her zaman **açılış etiketinin içinde** ve genellikle `nitelik=\"değer\"` biçiminde yazılır."},
    {"week": "bt-h5", "q": "Günümüzde bir yazının boyutunu değiştirmek için önerilen yöntem hangisidir?",
     "options": ["`<font size=\"5\" color=\"red\">`", "`<big><big>metin</big></big>`", "`style=\"font-size: 24px;\"`", "`text-size=\"24px\"` niteliği"], "answer": 2,
     "explain": "`<font>` etiketi geçerliliğini yitirmiştir; boyut CSS'in font-size özelliğiyle verilir."},
    {"week": "bt-h5", "q": "`<p style=\"color: yellow;\">` yazıldı ama zemin yerine yazı sarı oldu. Hangi özellik kullanılmalıydı?",
     "options": ["text-background", "border-color", "font-background", "background-color"], "answer": 3,
     "explain": "`color` **yazının**, `background-color` **zeminin** rengini belirler."},
    {"week": "bt-h5", "q": "HEX renk kodu #00FF00 hangi rengi temsil eder?",
     "options": ["Yeşil", "Kırmızı", "Mavi", "Siyah"], "answer": 0,
     "explain": "#RRGGBB: ilk iki karakter kırmızı, sonraki iki yeşil, son iki mavi. #FF0000 kırmızı, #0000FF mavi."},
    {"week": "bt-h5", "q": "`color: #A41A1B;` ile aynı rengi veren RGB değeri hangisidir?",
     "options": ["rgb(26, 164, 27)", "rgb(41, 26, 27)", "rgb(255, 26, 27)", "rgb(164, 26, 27)"], "answer": 3,
     "explain": "A4₁₆ = 164, 1A₁₆ = 26, 1B₁₆ = 27. Slayt iki kodun aynı rengi verdiğini gösterir."},
    {"week": "bt-h5", "q": "Metni hem sol hem sağ kenara hizalamak için kullanılan text-align değeri hangisidir?",
     "options": ["center", "left", "justify", "right"], "answer": 2,
     "explain": "justify kelime boşluklarını ayarlayarak iki yana yaslar; etkisi çok satırlı metinlerde görülür."},
    {"week": "bt-h5", "q": "Boşlukları ve satır sonlarını olduğu gibi koruyan HTML etiketi hangisidir?",
     "options": ["`<mark>`", "`<pre>`", "`<abbr>`", "`<em>`"], "answer": 1,
     "explain": "`<pre>` biçimi korur. `<mark>` vurgulama, `<abbr>` kısaltma açıklaması, `<em>` italik vurgu."},
    {"week": "bt-h5", "q": "H₂O ve x² yazımları için sırasıyla hangi etiketler gerekir?",
     "options": ["`<sup>` ve `<sub>`", "`<sub>` ve `<ins>`", "`<small>` ve `<sup>`", "`<sub>` ve `<sup>`"], "answer": 3,
     "explain": "**sub**script alt simge, **sup**erscript üst simgedir."},
    {"week": "bt-h5", "q": "Maddeleri büyük Roma rakamlarıyla (I, II, III) numaralandıran sıralı liste hangisidir?",
     "options": ["`<ol type=\"i\">`", "`<ul type=\"I\">`", "`<ol type=\"I\">`", "`<ol start=\"I\">`"], "answer": 2,
     "explain": "type: \"1\" sayı, \"A\" büyük harf, \"a\" küçük harf, \"I\" büyük Roma, \"i\" küçük Roma. start başlangıç numarasını verir."},
    {"week": "bt-h5", "q": "`<ol start=\"3\">` ile başlayan bir listenin ikinci maddesinin numarası kaçtır?",
     "options": ["4", "2", "3", "5"], "answer": 0,
     "explain": "Liste 3'ten başlar: ilk madde 3, ikinci madde 4."},
    {"week": "bt-h5", "q": "Görme engelli bir kullanıcı ekran okuyucuyla sayfada geziyor. Fotoğrafı anlaması için `<img>` etiketinde hangi nitelik doldurulmalıdır?",
     "options": ["title", "alt", "src", "width"], "answer": 1,
     "explain": "**alt** metnini ekran okuyucu seslendirir; resim yüklenemezse de o görünür."},
    {"week": "bt-h5", "q": "Dosyalar: `site/sayfalar/index.html` ve `site/fil.gif`. index.html içinden resim nasıl çağrılır?",
     "options": ["`src=\"fil.gif\"`", "`src=\"sayfalar/fil.gif\"`", "`src=\"../fil.gif\"`", "`src=\"./fil.gif\"`"], "answer": 2,
     "explain": "`..` bir üst klasöre çıkar: sayfalar → site."},
    {"week": "bt-h5", "q": "HTML tablolarında başlık hücresi oluşturan ve genellikle kalın, ortalı görüntülenen etiket hangisidir?",
     "options": ["`<th>`", "`<td>`", "`<tr>`", "`<thead>`"], "answer": 0,
     "explain": "`<th>` başlık hücresi, `<td>` veri hücresi, `<tr>` satır, `<thead>` başlık bölümünü gruplandırır."},
    {"week": "bt-h5", "q": "Tablonun ilk satırında tek hücre, altındaki iki sütunun üstünü boydan boya kaplasın isteniyor. Hücreye ne yazılır?",
     "options": ["`rowspan=\"2\"`", "`cellspacing=\"2\"`", "`cellpadding=\"2\"`", "`colspan=\"2\"`"], "answer": 3,
     "explain": "Sütun birleştirme **colspan**, satır birleştirme rowspan."},
    {"week": "bt-h5", "q": "Tabloda komşu hücrelerin kenarlıklarının birleşmesini sağlayan CSS özelliği hangisidir?",
     "options": ["border-spacing", "border-collapse", "border-separate", "border-width"], "answer": 1,
     "explain": "padding hücre içi boşluk, border-spacing ayrı kenarlıklı hücreler arası boşluk, border-collapse kenarlıkları birleştirir."},
    {"week": "bt-h5", "q": "Ders programı uygulamasında (başlık satırı + Pazartesi–Cuma, Gün / Ders Adı / Saat) tablo kaç satır ve kaç sütundan oluşur?",
     "options": ["5 satır, 3 sütun", "6 satır, 3 sütun", "3 satır, 6 sütun", "6 satır, 2 sütun"], "answer": 1,
     "explain": "1 başlık satırı (`<th>`) + 5 gün = 6 satır; Gün, Ders Adı, Saat = 3 sütun."},
    {"week": "bt-h5", "q": "Bir bağlantının yeni sekmede açılması için hangi nitelik kullanılır?",
     "options": ["`target=\"_self\"`", "`target=\"_parent\"`", "`target=\"_blank\"`", "`href=\"_blank\"`"], "answer": 2,
     "explain": "_blank genellikle yeni sekmede açar; _self (varsayılan) mevcut sekmede açar."},
    {"week": "bt-h5", "q": "Sayfadaki `<h2 id=\"iletisim\">` başlığına giden sayfa içi bağlantı nasıl yazılır?",
     "options": ["`<a href=\"iletisim\">`", "`<a id=\"#iletisim\">`", "`<a target=\"iletisim\">`", "`<a href=\"#iletisim\">`"], "answer": 3,
     "explain": "href içindeki # işaretinden sonraki ifade hedef öğenin id değeriyle aynı olmalıdır."},
    {"week": "bt-h5", "q": "`<a>İletişim</a>` yazıldı; metin görünüyor ama tıklanınca hiçbir şey olmuyor. Neden?",
     "options": ["href niteliği eksik", "alt niteliği eksik", "name niteliği eksik", "type niteliği eksik"], "answer": 0,
     "explain": "Gidilecek adresi **href** (Hypertext Reference) belirtir."},
    {"week": "bt-h5", "q": "Parola kutusuna yazılan karakterler ekranda açıkça okunuyor. Input'un türü ne yapılmalıdır?",
     "options": ["`type=\"hidden\"`", "`type=\"secret\"`", "`type=\"text\"`", "`type=\"password\"`"], "answer": 3,
     "explain": "`hidden` alanı tamamen görünmez yapar; karakterleri noktayla gizleyen **password**'dür."},
    {"week": "bt-h5", "q": "Kullanıcı kutuya hiç dokunmadan formu gönderdi, sunucuya \"Eskişehir\" ulaştı. Kutu nasıl yazılmıştır?",
     "options": ["`<input name=\"il\" value=\"Eskişehir\">`", "`<input name=\"il\" placeholder=\"Eskişehir\">`", "`<input name=\"il\" title=\"Eskişehir\">`", "`<input name=\"il\" alt=\"Eskişehir\">`"], "answer": 0,
     "explain": "**value** gerçek başlangıç değeridir ve gönderilir; placeholder yalnızca ipucudur."},
    {"week": "bt-h5", "q": "\"Kız / Erkek\" radio butonlarının ikisi birden seçilebiliyor. Hata nedir?",
     "options": ["id değerleri farklı yazılmış", "name değerleri farklı yazılmış", "value değerleri farklı yazılmış", "required niteliği yazılmamış"], "answer": 1,
     "explain": "Radio butonları **aynı name** ile gruplanır; ancak o zaman tek seçim yapılır."},
    {"week": "bt-h5", "q": "Form gönderilince adres çubuğunda `?ad=Ali&no=12` görünüyor. Hangi yöntem kullanılmıştır?",
     "options": ["POST", "PUT", "GET", "HEAD"], "answer": 2,
     "explain": "**GET** verileri URL'nin sorgu bölümüne ekler. Parola gibi bilgiler için POST tercih edilir."},
    {"week": "bt-h5", "q": "Öğrenci kayıt formunda kullanıcının kendini tanıtacağı çok satırlı metin alanı hangi etiketle oluşturulur?",
     "options": ["`<input type=\"text\">`", "`<select>`", "`<textarea>`", "`<label>`"], "answer": 2,
     "explain": "`<textarea rows=\"4\" cols=\"30\">`: rows görünür satır sayısı, cols yaklaşık karakter genişliği."},
    {"week": "bt-h5", "q": "Yalnız HTML ile yapılan kayıt formunda \"Gönder\"e basılıyor ama bilgiler hiçbir yerde birikmiyor. Eksik olan nedir?",
     "options": ["Veriyi alacak sunucu tarafı program", "Forma eklenecek bir CSS dosyası", "Düğmeye verilecek bir id değeri", "Dosyanın .htm olarak kaydedilmesi"], "answer": 0,
     "explain": "HTML veriyi toplar ve gönderir; **kaydetmek sunucunun** işidir."},
    # ── 8. Hafta: Word ──
    {"week": "bt-h8", "q": "Word'de içindekiler tablosu hangi sekmeden eklenir?",
     "options": ["Ekle", "Gözden Geçir", "Sayfa Düzeni", "Başvurular"], "answer": 3,
     "explain": "İçindekiler, dipnot, kaynakça ve resim yazısı **Başvurular** sekmesindedir."},
    {"week": "bt-h8", "q": "Biçim Boyacısı'nı art arda birden fazla metne uygulamak için ne yapılır?",
     "options": ["Shift basılı tutulur", "Düğmeye çift tıklanır", "Düğmeye sağ tıklanır", "Her seferinde Ctrl+Y'ye basılır"], "answer": 1,
     "explain": "Fırçaya **çift tıklanır**, istenen metinlere uygulanır, **ESC** ile bitirilir."},
    {"week": "bt-h8", "q": "İmleç \"bil|gi\" konumundayken (| imleç) Backspace tuşuna bir kez basılırsa ne kalır?",
     "options": ["bigi", "bili", "big", "blgi"], "answer": 0,
     "explain": "Backspace imlecin **solundaki** karakteri (l) siler → **bigi**. Delete olsaydı sağdaki g silinir, \"bili\" kalırdı."},
    {"week": "bt-h8", "q": "Word'de bir paragrafın tamamını fareyle seçmenin yolu hangisidir?",
     "options": ["Paragrafın üstüne çift tıklamak", "Ctrl basılıyken bir kez tıklamak", "Satırın başına bir kez tıklamak", "Paragrafın içine üç kez tıklamak"], "answer": 3,
     "explain": "Üç tık paragraf, çift tık kelime, Ctrl+tık cümle, satır başına tek tık satır seçer."},
    {"week": "bt-h8", "q": "Kaydedilmiş bir belgeyi PDF türünde kaydetmek için hangi komut seçilir?",
     "options": ["Hızlı Kaydet", "Belgeyi Paylaş", "Farklı Kaydet", "Belgeyi Denetle"], "answer": 2,
     "explain": "Dosyanın adı, konumu veya **türü** değişecekse **Farklı Kaydet** kullanılır; Kayıt Türü kutusundan biçim seçilir."},
    {"week": "bt-h8", "q": "Yüzlerce kişiye aynı mektubu adları değişecek şekilde hazırlamak için hangi sekme kullanılır?",
     "options": ["Ekle", "Postalar", "Görünüm", "Tasarım"], "answer": 1,
     "explain": "**Adres Mektup Birleştirme** Postalar sekmesindedir."},
    {"week": "bt-h8", "q": "Aşağıdaki kısayol – işlev eşleştirmelerinden hangisi YANLIŞTIR?",
     "options": ["Ctrl+N → Yeni belge", "Ctrl+O → Belge aç", "F7 → Yazım ve dilbilgisi", "Ctrl+Y → Geri al"], "answer": 3,
     "explain": "**Geri al Ctrl+Z**'dir; Ctrl+Y yeniden/yinele komutudur."},
    {"week": "bt-h8", "q": "Word'de \"paragraf\" nasıl tanımlanır?",
     "options": ["İki nokta arasındaki sözcükler", "İki boşluk arasındaki karakterler", "İki Enter arasında kalan her şey", "Tek satıra sığan metin"], "answer": 2,
     "explain": "Bu yüzden satır sonunda Enter'a basılmaz; Word kendiliğinden alt satıra geçer."},
    {"week": "bt-h8", "q": "Belgenin yazıcıdan nasıl çıkacağını gösteren ve varsayılan olan görünüm hangisidir?",
     "options": ["Sayfa Düzeni", "Web Düzeni", "Okuma Modu", "Anahat"], "answer": 0,
     "explain": "Word'ün varsayılan görünümü **Sayfa Düzeni**'dir. Taslak yalnız metni, Anahat başlık yapısını gösterir."},
    {"week": "bt-h8", "q": "İçindekiler tablosu eklendikten sonra belgeye yeni başlıklar yazıldı. Tabloda görünmeleri için ne yapılmalıdır?",
     "options": ["Belge kaydedilip yeniden açılmalı", "Tabloyu Güncelleştir komutu verilmeli", "Başlıklar yeniden numaralandırılmalı", "Yeni bir kapak sayfası eklenmeli"], "answer": 1,
     "explain": "Başlıklara stil verildikten sonra Başvurular – İçindekiler Tablosu grubundaki **Tabloyu Güncelleştir** kullanılır."},
    # ── 9. Hafta: Excel ──
    {"week": "bt-h9", "q": "=TOPLA(A1;A5) formülü ne yapar?",
     "options": ["A1'den A5'e beş hücreyi toplar", "A1'i A5'e böler", "Yalnız A1 ile A5'i toplar", "Hata verir"], "answer": 2,
     "explain": "Noktalı virgül ayrı hücreleri belirtir. Beş hücre için iki nokta gerekir: A1:A5."},
    {"week": "bt-h9", "q": "A1=10, A2=20, A3=30 iken =TOPLA(A1:A3)-MAK(A1:A3) kaçtır?",
     "options": ["60", "20", "10", "30"], "answer": 3,
     "explain": "Toplam 60, en büyük 30 → 60 − 30 = **30**."},
    {"week": "bt-h9", "q": "E2 hücresinde 84 varken `=EĞER(E2>=85;\"Başarılı\";EĞER(E2>=70;\"Orta\";\"Geliştirilmeli\"))` ne yazar?",
     "options": ["Başarılı", "Orta", "Geliştirilmeli", "YANLIŞ"], "answer": 1,
     "explain": "84 ≥ 85 yanlış → ikinci EĞER'e geçilir; 84 ≥ 70 doğru → **Orta**. (Slayttaki tabloda bu satıra yanlışlıkla Başarılı yazılmış.)"},
    {"week": "bt-h9", "q": "Hücreye hem o günün tarihini hem saati yazan formül hangisidir?",
     "options": ["=ŞİMDİ()", "=BUGÜN()", "=TARİH()", "=SAAT()"], "answer": 0,
     "explain": "**ŞİMDİ()** tarih ve saat, BUGÜN() yalnız tarih verir."},
    {"week": "bt-h9", "q": "Excel'de Ctrl+Home hangi hücreye götürür?",
     "options": ["Satırın ilk hücresine", "A1 hücresine", "Veri içeren son hücreye", "Bir sayfa yukarıya"], "answer": 1,
     "explain": "Ctrl+Home → A1; Ctrl+End → veri içeren son hücre."},
    {"week": "bt-h9", "q": "Excel'de filtre uygulandığında ölçüte uymayan satırlara ne olur?",
     "options": ["Gizlenir", "Silinir", "Başka sayfaya taşınır", "Sona sıralanır"], "answer": 0,
     "explain": "Filtre kayıtları yalnız **gizler**; filtre kaldırılınca geri gelir."},
    {"week": "bt-h9", "q": "A1'e 5, A2'ye 10 yazıldı; iki hücre birlikte seçilip aşağı sürüklendi. A4'te ne olur?",
     "options": ["5", "10", "20", "15"], "answer": 2,
     "explain": "İki hücre artış miktarını (5) belirler: 5, 10, 15, **20**."},
    {"week": "bt-h9", "q": "Hangisi geri alınamayan bir işlemdir?",
     "options": ["Sütunun genişliğini değiştirmek", "Hücre içeriğini temizlemek", "Hücreyi biçimlendirmek", "Çalışma sayfasını silmek"], "answer": 3,
     "explain": "Slaytta özellikle vurgulanır: **çalışma sayfası silme işleminin geri dönüşü yoktur**."},
    {"week": "bt-h9", "q": "Ürün satışlarının aylara göre artış ve azalışını göstermek için en uygun grafik türü hangisidir?",
     "options": ["Çizgi", "Pasta", "Sütun", "Halka"], "answer": 0,
     "explain": "Zaman içindeki değişim **çizgi**, kategori karşılaştırması **sütun** grafiğiyle gösterilir."},
    {"week": "bt-h9", "q": "Listeyi önce şehre, aynı şehirdekileri de soyadına göre sıralamak için ne seçilir?",
     "options": ["A'dan Z'ye Sırala", "Filtre", "Özel Sıralama", "Hedef Ara"], "answer": 2,
     "explain": "Birden çok sütuna göre sıralama **Özel Sıralama** ile yapılır."},
    # ── 9. Hafta (Ek): İleri Excel ──
    {"week": "bt-h9b", "q": "Cinsiyet B2:B8, maaş C2:C8 aralığında. Kadınların maaş toplamını veren formül hangisidir?",
     "options": ["=ETOPLA(C2:C8;\"KADIN\";B2:B8)", "=ETOPLA(B2:B8;\"KADIN\";C2:C8)", "=EĞERSAY(B2:B8;\"KADIN\")", "=TOPLA(C2:C8;\"KADIN\")"], "answer": 1,
     "explain": "ETOPLA(**nerede**; **ne**; **neyi topla**). EĞERSAY toplamı değil adedi verir."},
    {"week": "bt-h9b", "q": "Kocaeli'de yaşayan kadınların maaş toplamı için doğru yazım hangisidir? (cinsiyet B, şehir F, maaş C)",
     "options": ["=ÇOKETOPLA(B2:B8;\"KADIN\";F2:F8;\"KOCAELİ\";C2:C8)", "=ETOPLA(B2:B8;\"KADIN\";F2:F8;\"KOCAELİ\")", "=ÇOKEĞERSAY(B2:B8;\"KADIN\";F2:F8;\"KOCAELİ\")", "=ÇOKETOPLA(C2:C8;B2:B8;\"KADIN\";F2:F8;\"KOCAELİ\")"], "answer": 3,
     "explain": "ÇOKETOPLA'da **toplanacak aralık en başta** yazılır, sonra koşul çiftleri gelir."},
    {"week": "bt-h9b", "q": "B2 hücresinde \"ESKİŞEHİR\" varken =PARÇAAL(B2;4;3) sonucu nedir?",
     "options": ["ESK", "HİR", "İŞE", "KİŞ"], "answer": 2,
     "explain": "4. karakter İ (E-S-K-**İ-Ş-E**) → 3 karakter: **İŞE**."},
    {"week": "bt-h9b", "q": "=MOD(23;4)+BÖLÜM(23;4) sonucu kaçtır?",
     "options": ["5", "9", "23", "8"], "answer": 3,
     "explain": "23 = 4·5 + 3 → MOD 3, BÖLÜM 5 → 3 + 5 = **8**."},
    {"week": "bt-h9b", "q": "=DÜŞEYARA(\"KADIN\";A1:F8;4;YANLIŞ) formülündeki 4 neyi belirtir?",
     "options": ["Sonucun alınacağı sütunu", "Aranacak satırların sayısını", "Eşleşmenin türünü", "Kaçıncı eşleşmenin alınacağını"], "answer": 0,
     "explain": "Değer tablonun ilk sütununda aranır, eşleşen satırın **4. sütunundaki** değer yazılır. YANLIŞ tam eşleşmedir."},
    {"week": "bt-h9b", "q": "B2:B8'de 3 sayı, 2 metin ve 2 boş hücre var. BAĞ_DEĞ_DOLU_SAY ve BAĞ_DEĞ_SAY sırasıyla kaç verir?",
     "options": ["3 ve 5", "5 ve 3", "7 ve 3", "5 ve 2"], "answer": 1,
     "explain": "Dolu hücreler 3 + 2 = **5**, yalnız sayı içerenler **3**."},
    {"week": "bt-h9b", "q": "B2'de 50 varken =EĞER(B2>50;\"GEÇTİ\";\"KALDI\") ne yazar?",
     "options": ["GEÇTİ", "DOĞRU", "KALDI", "50"], "answer": 2,
     "explain": "50 > 50 yanlıştır → **KALDI**. 50'nin geçmesi için `>=` kullanılmalıdır."},
    {"week": "bt-h9b", "q": "B2=\"KADIN\", C2=40 iken =VE(B2=\"KADIN\";C2>50) ve =YADA(B2=\"KADIN\";C2>50) sırasıyla ne verir?",
     "options": ["YANLIŞ, DOĞRU", "DOĞRU, DOĞRU", "DOĞRU, YANLIŞ", "YANLIŞ, YANLIŞ"], "answer": 0,
     "explain": "İkinci koşul yanlış: VE hepsini ister → YANLIŞ; YADA'ya biri yeter → DOĞRU."},
    {"week": "bt-h9b", "q": "Personel tablosunda =VSEÇTOPLA(A2:H10;C1;K1:K2) yazıldı ve sonuç yanlış çıktı. Başlıklar 1. satırda olduğuna göre hata nedir?",
     "options": ["Alan yalnızca tırnak içinde yazılabilir", "Veritabanı başlık satırını içermiyor", "Ölçüt tek bir hücreden oluşmalıdır", "Parametreler ters sırada yazılmıştır"], "answer": 1,
     "explain": "Veritabanı ve ölçüt **başlıklarıyla birlikte** seçilir: A1:H10. Alan hücre adresi, ad veya sütun numarası olabilir."},
    {"week": "bt-h9b", "q": "B2:B8 = 4, 9, 2, 7, 5, 1, 8 iken =KÜÇÜK(B2:B8;2) kaçtır?",
     "options": ["1", "4", "9", "2"], "answer": 3,
     "explain": "Küçükten büyüğe 1, **2**, 4, 5… → en küçük 2. değer 2'dir."},
    # ── 12. Hafta: Sayı sistemleri ve mantık kapıları ──
    {"week": "bt-h12", "q": "84₁₀ sayısının ikilik karşılığı hangisidir?",
     "options": ["1010100₂", "1010010₂", "0010101₂", "1100100₂"], "answer": 0,
     "explain": "64 + 16 + 4 = 84 → **1010100₂**. 0010101 kalanların ters çevrilmeden okunmuş hâlidir."},
    {"week": "bt-h12", "q": "254₁₀ onaltılık sistemde kaçtır?",
     "options": ["EF₁₆", "FE₁₆", "FF₁₆", "F14₁₆"], "answer": 1,
     "explain": "254 ÷ 16 = 15 kalan 14 (E); 15 ÷ 16 = 0 kalan 15 (F) → tersten **FE₁₆**."},
    {"week": "bt-h12", "q": "157₈ sayısının onaltılık karşılığı hangisidir?",
     "options": ["1B7₁₆", "F6₁₆", "9D₁₆", "6F₁₆"], "answer": 3,
     "explain": "157₈ = 001 101 111₂ → sağdan 4'lü 0110 1111 → **6F₁₆** (= 111). Slayttaki 1B7₁₆ hatalıdır; 439 eder."},
    {"week": "bt-h12", "q": "73₈ sayısının onaltılık karşılığı hangisidir?",
     "options": ["7B₁₆", "49₁₆", "3B₁₆", "B3₁₆"], "answer": 2,
     "explain": "73₈ = 111 011₂ → 0011 1011 → **3B₁₆** (= 59). Slayttaki 7B₁₆ hatalıdır; 123 eder."},
    {"week": "bt-h12", "q": "110101011₂ sekizlik sistemde kaçtır?",
     "options": ["1AB₈", "356₈", "6530₈", "653₈"], "answer": 3,
     "explain": "Sağdan 3'lü: 110 | 101 | 011 → 6 5 3 → **653₈**. (1AB aynı sayının onaltılık karşılığıdır.)"},
    {"week": "bt-h12", "q": "A9₁₆ sayısının sekizlik karşılığı kaçtır?",
     "options": ["251₈", "521₈", "124₈", "169₈"], "answer": 0,
     "explain": "A9₁₆ = 10101001₂ → 010 101 001 → **251₈** (= 169₁₀)."},
    {"week": "bt-h12", "q": "Yalnızca iki girişi de 1 olduğunda 0 veren kapı hangisidir?",
     "options": ["NOR", "NAND", "XOR", "XNOR"], "answer": 1,
     "explain": "NAND, AND'in tersidir. XOR da 1-1'de 0 verir ama 0-0'da da 0'dır."},
    {"week": "bt-h12", "q": "Hangi ikili \"evrensel kapı\" olarak adlandırılır?",
     "options": ["AND ve OR", "XOR ve XNOR", "NAND ve NOR", "NOT ve AND"], "answer": 2,
     "explain": "NAND veya NOR tek başına kullanılarak bütün diğer kapılar kurulabilir."},
    {"week": "bt-h12", "q": "A=1, B=0, C=1 için NOT(A AND (B OR C)) sonucu nedir?",
     "options": ["1", "A'ya eşittir", "0", "Tanımsız"], "answer": 2,
     "explain": "B OR C = 1; A AND 1 = 1; NOT 1 = **0**."},
    {"week": "bt-h12", "q": "A=0, B=1, C=0 için (A XOR B) AND (NOT C) sonucu ile aynı sonucu veren hangisidir?",
     "options": ["1 AND 0", "0 NOR 1", "1 XOR 1", "1 XNOR 1"], "answer": 3,
     "explain": "0 XOR 1 = 1, NOT 0 = 1, 1 AND 1 = 1. Seçenekler: 0, 0, 0 ve **1 XNOR 1 = 1**."},
    {"week": "bt-h12", "q": "Merdivenin altındaki ve üstündeki iki anahtar aynı lambayı kontrol ediyor; durumları farklıyken lamba yanıyor. Bu hangi kapıdır?",
     "options": ["AND", "XOR", "OR", "NAND"], "answer": 1,
     "explain": "Girişler farklıysa 1 → **XOR**."},
]
