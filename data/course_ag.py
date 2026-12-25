"""Bilgisayar Ağları (BBO1001, Cisco Networking Basics / BNET) — 1.–7. hafta.

Kaynaklar: hafta_1_ag_dunyasi_v4.pdf, hafta_2_kablosuz_ve_ev_agi.pdf,
hafta_3_katmanli_modeller_ve_ag_ortamlari.pdf (görüntü tabanlı), packet tracer PDU uygulaması.docx,
Ağ_Modellerinde_Kapsülleme_ve_Dekapsülleme.png, hafta4_Erişim Katmanı_MAC Address_Switch (görüntü tabanlı, 44 slayt),
hafta_5_ipv4_ipv6_ve_subnetting.pdf, Hafta6_DHCP_ve_NAT_ile_Ağ_Adresleme v1.pdf (görüntü tabanlı),
Hafta6_bilgisayar_aglari_dhcp_nat_sunumu_V2.pdf, hafta_7_arp_ve_routing.pdf.
Final dönemi eklemeleri: Ağ_İletişiminin_Temelleri_hafta8_24_kasım_2026.pdf, BBO1001_Bilgisayar_Aglari_1_Aralık_2026.pdf.
"""

COURSE = {
    "id": "ag",
    "name": "Bilgisayar Ağları (Cisco BNET)",
    "short": "AĞ",
    "icon": "🌐",
    "color": "#34d399",
    "teacher": "",
    "sources": ["hafta_1…hafta_5 PDF'leri", "Hafta6 DHCP/NAT (v1 + V2)", "hafta_7 ARP ve Routing", "hafta4 Erişim Katmanı", "packet tracer PDU uygulaması.docx",
                "Ağ_Modellerinde_Kapsülleme_ve_Dekapsülleme.png",
                "Ağ_İletişiminin_Temelleri_hafta8_24_kasım_2026.pdf", "BBO1001_Bilgisayar_Aglari_1_Aralık_2026.pdf"],
    "weeks": [
        {
            "id": "ag-h1",
            "title": "1. Hafta — Ağ Dünyasına Giriş ve Temel Bileşenler",
            "sources": ["hafta_1_ag_dunyasi_v4.pdf"],
            "summary": """
**Ağların rolü:** SOHO (ev/küçük ofis, tek tümleşik router) · Mobil & IoT (Wi‑Fi, 5G, Bluetooth) · Kurumsal (Layer 2/3 switch, firewall, fiber).

**Sinyal türleri:**

| Ortam | Sinyal | Avantaj | Kısıt |
|---|---|---|---|
| Bakır (UTP Cat5e/6, koaksiyel) | Voltaj değişimi | Ucuz, kolay kurulum | **EMI**, ~**100 m** sınırı |
| Fiber optik | Işık darbeleri (lazer/LED) | Çok yüksek bant genişliği, parazitsiz | Pahalı, hassas işçilik |
| Kablosuz | Elektromanyetik/radyo dalgası | Mobilite | Duvar sönümlemesi, frekans çakışması |

* **Bant genişliği (Bandwidth):** ortamın *teorik* olarak birim zamanda taşıyabileceği **maksimum** veri (100 Mbps hat)
* **Aktarım hızı (Throughput):** belirli anda *fiilen* başarıyla aktarılan **gerçek** hız (yoğunlukta 65 Mbps)
* **Gecikme (Latency):** kaynaktan hedefe geçen süre; trafik, cihaz işleme süresi, paket kaybı throughput'u düşürür

**Mimariler:** **İstemci-Sunucu** — roller belirgin, merkezi yönetim (güvenlik, yedek, yetki), HTTP/SMTP/FTP sunucuları, güçlü donanım gerekir ·
**P2P** — her cihaz hem istemci hem sunucu, merkeziyetsiz, kurulumu kolay (SOHO paylaşım, BitTorrent, Blockchain); güvenlik takibi zor, cihaz arttıkça performans düşer.

**3 temel eleman:** **Uç cihazlar** (PC, telefon, IP telefon, sunucu, yazıcı, IP kamera) · **Ara cihazlar** (switch, router, wireless AP, firewall) · **Ağ ortamları** (UTP, fiber, radyo).

**ISP bağlantı yöntemleri:** Cable (TV koaksiyel) · **DSL** (bakır telefon hattı, ADSL/VDSL) · **Fiber FTTH/FTTB** (simetrik, yüksek hız) · Hücresel 4G/5G · **Uydu** (kırsal/uzak bölge).

**Vaka:** 20 kişilik mimarlık bürosu, 100 Mbps fiber; 2 çalışanın kontrolsüz **P2P/Torrent** trafiği throughput'u **15 Mbps**'e düşürdü, VoIP kesildi →
P2P kısıtlandı, VoIP'ye öncelik veren **QoS** kuralları, kurumsal Layer 2 switch.

**Lab:** 2 PC + Server + Cisco **2960** switch, **düz bakır kablo**; PC0 192.168.1.10, PC1 .11, Server .100 /24; `ping 192.168.1.100`; Simulation Mode'da ICMP/HTTP izleme.
""",
            "concepts": [
                ("Bandwidth", "Teorik maksimum taşıma kapasitesi."), ("Throughput", "Fiilen ölçülen gerçek aktarım hızı."),
                ("Latency", "Verinin kaynaktan hedefe ulaşma süresi."), ("QoS", "Belirli trafiğe (VoIP) öncelik veren hizmet kalitesi kuralları."),
                ("Ara cihaz", "Veriyi kaynaktan hedefe yönlendiren cihaz: switch, router, AP, firewall."),
            ],
            "must": ["Bandwidth (teorik) ≠ Throughput (gerçek)", "Bakır EMI + ~100 m; fiber ışık; kablosuz radyo",
                     "Client-Server vs P2P özellikleri", "Uç / ara cihaz / ortam ayrımı", "DSL = telefon hattı; Cable = TV koaksiyel"],
            "cheat": [{"title": "Uç vs Ara cihaz", "columns": ["Uç cihaz", "Ara cihaz"], "rows": [
                ["PC, laptop", "Switch"], ["Akıllı telefon", "Router"], ["IP telefon, IP kamera", "Wireless Access Point"], ["Sunucu, yazıcı", "Firewall"]]}],
            "images": [],
            "templates": [],
        },
        {
            "id": "ag-h2",
            "title": "2. Hafta — Kablosuz/Mobil Ağlar ve Ev Ağı Kurulumu",
            "sources": ["hafta_2_kablosuz_ve_ev_agi.pdf"],
            "summary": """
**Kablosuz teknolojiler:** **Wi‑Fi (IEEE 802.11)** WLAN, 2.4/5 GHz, AP üzerinden · **Bluetooth (IEEE 802.15.1)** PAN, düşük güç, eşleştirme (pairing) ·
**Hücresel 3G/4G/5G** WAN, baz istasyonları, 5G çok düşük gecikme · **NFC** ~**4 cm**, temassız ödeme (Apple Pay, Google Wallet).

**Mobil güvenlik:** tanınmayan açık ağlarda otomatik bağlantıyı kapat · kullanılmayan Bluetooth'u kapat · roaming kontrolü · hotspot ·
Açık Wi‑Fi'da **sniffing** ve **Rogue AP** riski → **VPN** · biyometrik/güçlü ekran kilidi · uygulama izinlerini kısıtla.

**SOHO router** = Switch + Access Point + Router + Firewall tek kutuda. **WAN portu** ISP modemine; **LAN portları** dahili switch; **AP** radyo vericisi.

**2.4 GHz vs 5 GHz:**

| | 2.4 GHz | 5 GHz |
|---|---|---|
| Menzil / duvar | Daha uzak, duvardan kolay geçer | Kısa, engel geçirgenliği az |
| Hız | Düşük/orta (802.11n ~450 Mbps) | Çok yüksek (ac/ax 1 Gbps+) |
| Kanal | **Sadece 3 çakışmayan kanal: 1, 6, 11**; mikrodalga/Bluetooth paraziti | **24+ çakışmayan kanal** |

Standartlar: **802.11n (Wi‑Fi 4)** çift bant · **802.11ac (Wi‑Fi 5)** 5 GHz · **802.11ax (Wi‑Fi 6/6E)** 2.4/5/6 GHz yüksek yoğunluk.

**WLAN güvenliği:** SSID = ağ adı; **SSID broadcast'i kapatmak gerçek güvenlik değildir** (tarayıcıyla bulunur) · varsayılan admin parolasını değiştir ·
**WEP** güvensiz · **WPA2-Personal (AES)** yaygın standart · **WPA3-Personal (SAE)** brute-force'a karşı üstün · **MAC filtreleme** (ağır yönetim yükü) ·
**Misafir ağı** (LAN'dan izole) · **WPS kapalı tutulmalı** (PIN açığı).

**Vaka (kafe):** Open (şifresiz) Wi‑Fi → paketler dinlendi (Wireshark) + **AP Client Isolation kapalı** → müşteriler birbirine erişti.
Çözüm: WPA2-AES + günlük değişen parola (fişe basılı), Client Isolation açık, personel için ayrı VLAN/SSID.

**Lab:** WRT300N router, cable modem; Internet Setup = DHCP; LAN IP **192.168.0.1/24**, DHCP Server enabled; SSID 'MYO_EvAgi', WPA2 Personal AES; laptop WPC300N kartı;
tarayıcıdan 192.168.0.1 yönetim paneli.
""",
            "concepts": [
                ("NFC", "~4 cm menzilli; temassız ödeme."), ("Bluetooth", "IEEE 802.15.1, PAN, pairing."),
                ("Rogue AP", "Sahte erişim noktası."), ("Client Isolation", "Aynı AP'deki kablosuz istemcilerin birbirine erişimini engeller."),
                ("SAE", "WPA3'ün kimlik doğrulaması; brute-force'a dayanıklı."), ("WPS", "PIN açığı nedeniyle kapatılması gereken hızlı kurulum özelliği."),
            ],
            "must": ["Wi‑Fi 802.11 / Bluetooth 802.15.1 / NFC ~4 cm", "2.4 GHz çakışmayan kanallar: 1, 6, 11",
                     "802.11ac = Wi‑Fi 5 (5 GHz), 802.11ax = Wi‑Fi 6/6E", "SSID gizlemek güvenlik değildir", "WEP < WPA2 (AES) < WPA3 (SAE); WPS kapalı",
                     "SOHO router = switch + AP + router + firewall"],
            "cheat": [{"title": "Wi‑Fi standartları", "columns": ["Standart", "Ad", "Bant"], "rows": [
                ["802.11b", "Wi‑Fi 1", "2.4 GHz, 11 Mbps"], ["802.11g", "Wi‑Fi 3", "2.4 GHz, 54 Mbps"], ["802.11n", "Wi‑Fi 4", "2.4 + 5 GHz, MIMO"],
                ["802.11ac", "Wi‑Fi 5", "5 GHz"], ["802.11ax", "Wi‑Fi 6/6E", "2.4/5/6 GHz"]]}],
            "images": [],
            "templates": [],
        },
        {
            "id": "ag-h3",
            "title": "3. Hafta — İletişim İlkeleri, Katmanlı Modeller ve Ağ Ortamları",
            "sources": ["hafta_3_katmanli_modeller_ve_ag_ortamlari.pdf (görsel)", "packet tracer PDU uygulaması.docx", "Ağ_Modellerinde_Kapsülleme_ve_Dekapsülleme.png"],
            "summary": """
**İletişim ilkeleri (protokol kuralları):** 1) **Kodlama (encoding)** — mesajı elektrik/ışık/radyo sinyaline çevirme · 2) **Biçimlendirme & kapsülleme** — başlık bilgileri ·
3) **Boyutlandırma & zamanlama** — uzun mesajları segmentlere bölme, akış kontrolü, yanıt bekleme süresi · 4) **Teslimat seçenekleri** — Unicast (bire-bir), Multicast (bire-grup), Broadcast (bire-hepsi).

**Açık standartlar:** **IEEE** fiziksel & veri bağlantısı (802.3 Ethernet, 802.11 Wi‑Fi) · **IETF/RFC** mantıksal iletişim (RFC 791 – IPv4) · **IANA & ICANN** IP tahsisi ve DNS · **ISO & ITU-T** OSI modeli.
**Neden katmanlı mimari?** Tek parça sistemde küçük hata tüm ağı çökertir; katmanlarda bir katmandaki değişiklik diğerini etkilemez.

**OSI vs TCP/IP:** OSI (7) eğitim ve arıza tespiti haritası; TCP/IP (4) internetin gerçek motoru.
OSI 7-6-5 → **Uygulama** · OSI 4 → **Taşıma** · OSI 3 → **İnternet** · OSI 2-1 → **Ağ Erişimi**.

**Kapsülleme (gönderici, yukarıdan aşağı):**

| Katman | TCP/IP | PDU | Eklenen başlık |
|---|---|---|---|
| 5–7 | Uygulama | **Veri (Data)** | Ham kullanıcı mesajı (HTTP, DNS, FTP) |
| 4 | Taşıma | **Segment** | TCP/UDP başlığı (kaynak & hedef **port**) |
| 3 | İnternet/Ağ | **Paket** | IP başlığı (kaynak & hedef **IP**) |
| 2 | Veri bağlantısı | **Çerçeve (Frame)** | MAC başlığı + **FCS** kuyruğu (hata kontrolü) |
| 1 | Fiziksel | **Bitler** | Elektrik, ışık veya radyo sinyalleri |

**Dekapsülleme (alıcı, aşağıdan yukarı):** L1 bitler alınır → L2 **cihaz kendi MAC'ini doğrularsa** çerçeve sökülür → L3 IP doğrulanırsa paket sökülür → L4 port kontrol edilir, TCP/UDP başlığı çıkarılır → L7 uygulamaya teslim.
**Önemli kural:** alıcı sadece kendi katmanıyla eşleşen adres bilgisini okur, uymuyorsa paketi **düşürür (drop)**.

**Packet Tracer PDU lab'ı:** PC1 192.168.1.10 → switch 2960 → Server1 192.168.1.100 (HTTP ON), düz kablo. Simulation mode, filtre sadece HTTP (ve TCP).
Out Layers: L7 HTTP GET · L4 TCP **kaynak port 1025** (rastgele), **hedef port 80** · L3 IP · L2 Ethernet II + FCS · L1 bitler.
**Switch'te sadece L1 ve L2 aktiftir** — IP/HTTP katmanlarını açmaz, hedef MAC'e bakar. Router eklenirse L2 MAC adresleri her atlamada değişir.

**Ağ ortamları:** **UTP** (bükümlü çift, Ethernet'in yaygın standardı) · **Fiber** (cam çekirdek, ışık palsleri) · **Koaksiyel** (bakır çekirdek, metal kalkan; geniş bant/kablo TV).
Karşılaştırma: Bakır elektriksel, **100 m / 10 Gbps'e kadar**, EMI'ye hassas · Fiber ışık, **100 km / 100+ Gbps**, EMI'ye tam bağışık · Wi‑Fi radyo, **~50 m / 1–9 Gbps**, gürültüye açık.

**Vaka – otomotiv fabrikasında EMI krizi:** robotların elektromanyetik paraziti UTP'deki sinyalleri bozdu (kablolar anten gibi davrandı) → kritik omurga **fiber optiğe** geçirildi; manyetik alan ışığı bükemez, parazit %100 engellendi.
""",
            "concepts": [
                ("PDU", "Protokol Veri Birimi: Veri → Segment → Paket → Çerçeve → Bit."), ("FCS", "Çerçeve kuyruğundaki hata kontrol alanı (CRC)."),
                ("Kapsülleme", "Her katmanın veriye kendi başlığını eklemesi."), ("Dekapsülleme", "Alıcıda başlıkların sırayla sökülmesi."),
                ("IEEE", "Fiziksel & veri bağlantısı standartları (802.3, 802.11)."), ("IANA/ICANN", "IP tahsisi ve DNS yönetimi."),
            ],
            "must": ["PDU sırası: Veri – Segment – Paket – Çerçeve – Bit", "L4 port, L3 IP, L2 MAC + FCS", "OSI 7 ↔ TCP/IP 4 eşlemesi",
                     "Switch sadece L1-L2'yi açar", "HTTP hedef port 80; istemci portu rastgele (1025)", "EMI ortamında fiber; fiber 100 km / 100+ Gbps",
                     "4 iletişim ilkesi: kodlama, biçimlendirme/kapsülleme, boyutlandırma/zamanlama, teslimat"],
            "cheat": [{"title": "Ortam karşılaştırma", "columns": ["", "Bakır (UTP)", "Fiber", "Kablosuz"], "rows": [
                ["Sinyal", "Elektriksel", "Işık palsleri", "Radyo dalgaları"], ["Mesafe & hız", "100 m / 10 Gbps", "100 km / 100+ Gbps", "~50 m / 1–9 Gbps"],
                ["EMI", "Hassas", "Tam bağışık", "Gürültüye açık"]]}],
            "images": [("ag_kapsulleme_infografik.jpg", "Kapsülleme ve dekapsülleme süreci + PDU dönüşüm tablosu (Ağ_Modellerinde_Kapsülleme_ve_Dekapsülleme.png)"),
                       ("ag_osi_vs_tcpip.jpg", "OSI vs TCP/IP referans modelleri (hafta 3, s.6)"),
                       ("ag_kapsulleme_asamalari.jpg", "Kapsülleme: verinin zırh kuşanma süreci (hafta 3, s.7)"),
                       ("ag_dekapsulleme.jpg", "De-kapsülleme ve 'önemli kural' (hafta 3, s.8)"),
                       ("ag_unicast_multicast_broadcast.jpg", "Teslimatın geometrisi: unicast / multicast / broadcast (hafta 3, s.3)"),
                       ("ag_ortam_karsilastirma.jpg", "Ortam karşılaştırma matrisi (hafta 3, s.10)")],
            "templates": [],
        },
        {
            "id": "ag-h4",
            "title": "4. Hafta — Erişim Katmanı, Ethernet, MAC Adresi ve Layer 2 Switch",
            "sources": ["hafta4_Erişim Katmanı_MAC Address_Switch (Access Layer).pdf (44 slayt, görsel)"],
            "summary": """
**Erişim katmanı:** uç cihazların ağa bağlandığı sınır. 4 görevi: **Bağlantı** · **Anahtarlama** (MAC tablosuna göre doğru porta) · **Performans** (her port ayrı fiziksel bağlantı, full-duplex) · **Kontrol** (Port Security, VLAN, erişim politikaları).

**Hub / Switch / Router:** Hub fiziksel katman, bitleri tüm portlara tekrarlar → **ortak collision domain** · Switch veri bağlantısı katmanı, MAC tablosuyla port seçer → **her port ayrı collision domain** · Router ağ katmanı, IP ağına göre yönlendirir → **broadcast alanlarını ayırır**.

**IEEE 802.3 Ethernet:** 100BASE-TX 100 Mb/s bakır · 1000BASE-T 1 Gb/s Cat5e+ · 10GBASE-T 10 Gb/s Cat6a · 10GBASE-SR 10 Gb/s çok modlu fiber. (802.3 = Ethernet, 802.11 = Wi‑Fi.)
Bakır/UTP: RJ-45, ekonomik, EMI'den etkilenir, yatay bağlantı **100 m** · Fiber: uzak mesafe, EMI'ye dayanıklı, çok/tek modlu → binalar arası tercih edilir.
**Half-duplex:** bir anda tek yön (eski paylaşımlı Ethernet/hub) · **Full-duplex:** iki yön eş zamanlı (switch + uygun NIC).

**Ethernet II çerçevesi:** `Preamble+SFD (8 B) | Hedef MAC (6) | Kaynak MAC (6) | EtherType (2) | Veri/Payload (46–1500) | FCS (4)`
* Preamble/SFD fiziksel iletimde kullanılır, **64–1518 B sayımına girmez**
* **Minimum: 6+6+2+46+4 = 64 bayt** · **Maksimum (etiketsiz): 14 + 1500 + 4 = 1518 bayt**
* Payload 46'dan azsa **padding** eklenir (20 B veri → 26 B padding)
* **FCS** CRC-32 ile bit hatalarını **saptar; düzeltmez**
* **EtherType:** **0x0800 IPv4** · **0x0806 ARP** (IPv4→MAC çözümleme) · **0x86DD IPv6**

**MAC adresi:** **48 bit, 6 bayt, 12 hex rakam** (00:60:2F:AA:BB:CC); her iki hex = 1 bayt. **İlk 24 bit OUI** (üretici) + son 24 bit üreticinin atadığı kısım.
OUI üreticiyi tanır, kimliği kesin ispatlamaz. **BIA** (Burned-In Address) fabrika MAC'i; İS/sanal arayüz/gizlilik yazılımsal MAC kullanabilir → MAC = *yerel bağlantı kimliği*, değişmez kişi kimliği değil.
**MAC vs IP:** MAC yerel bağlantıda çerçeve teslimi, 48 bit, switch hedef MAC'e bakar · IP ağlar arası mantıksal adresleme, IPv4 32 / IPv6 128 bit, router hedef IP ağına bakar.
**Router araya girince:** 1. atlama MAC A → Router MAC; 2. atlama Router MAC → MAC B (her bağlantıda L2 başlığı farklı, IP aynı).

**Layer 2 switch'in 3 davranışı:** 1) **Öğrenme** – gelen çerçevenin **kaynak MAC**'ini ve giriş portunu tabloya yazar · 2) **İletme** – hedef MAC biliniyorsa uygun porta ·
3) **Flooding** – hedef bilinmiyorsa veya broadcast ise aynı VLAN'daki diğer portlara. *Önce kaynak öğrenilir, sonra hedef için karar verilir.*
MAC tablosu **IP değil MAC–port** eşleşmesi tutar (AA:..:01 → Fa0/1 DYNAMIC).
Bilinen unicast → tek porta · Bilinmeyen unicast → flood · Broadcast (FF:FF:FF:FF:FF:FF) → flood. **Flood, geldiği porta geri gönderilmez.**

**Ping öncesi ARP:** PC-A hedef IP'nin MAC'ini bilmez → "192.168.1.11 kimde?" **ARP Request (broadcast)** → PC-B **ARP Reply** ile MAC'ini bildirir → ICMP Echo Request. ARP aynı IPv4 yerel ağında IP→MAC çözümlemesidir.

**Collision domain:** hub ortak alan; switch her port ayrı; full-duplex'te çakışma beklenmez · **Broadcast domain:** tek VLAN'lı switch = **1 alan**; farklı VLAN'lar ayrı; router arayüzleri ayırır.
**Store-and-forward:** çerçevenin tamamını alır, FCS denetler, hatalıyı atar; gecikme alma süresine bağlı · **Cut-through:** hedef MAC okununca iletmeye başlar; düşük gecikme, hatalı çerçeveyi iletme riski.
**Vaka – MAC tablosu taşırma:** sahte kaynak MAC'lerle tablo doldurulur → bilinmeyen unicast flooding artabilir → önlem: **Port Security, 802.1X**, izleme. (Yanlış genelleme: "her dolu tablo switch'i hub'a çevirir".)

**Port Security CLI:**
```
Switch(config)# interface fastEthernet 0/1
Switch(config-if)# switchport mode access
Switch(config-if)# switchport port-security
Switch(config-if)# switchport port-security maximum 1
Switch(config-if)# switchport port-security mac-address sticky
Switch(config-if)# switchport port-security violation shutdown
```
İhlalde port **err-disabled** olur; geri almak için `shutdown` + `no shutdown`. Kontrol: `show port-security interface fa0/1`, `show mac address-table (dynamic)`, `clear mac address-table dynamic`.
**Lab 1:** PC0 .10 Fa0/1, PC1 .11 Fa0/2, PC2 .12 Fa0/3 (/24) — başlangıçta tablonun boş olması beklenmez.
""",
            "concepts": [
                ("OUI", "MAC'in ilk 24 biti; üreticiyi tanımlar."), ("BIA", "Burned-In Address — NIC'e üretici tarafından yazılan MAC."),
                ("Flooding", "Hedef bilinmediğinde/broadcast'te çerçevenin diğer tüm portlara gönderilmesi."),
                ("Collision domain", "Olası çakışmanın kapsamı; switch'te her port ayrı."), ("Broadcast domain", "Yayın çerçevesinin ulaştığı L2 alanı; router ayırır."),
                ("Sticky MAC", "Port Security'de görülen MAC'in otomatik güvenli listeye eklenmesi."), ("err-disabled", "Port Security ihlalinde portun kapandığı durum."),
            ],
            "must": ["Ethernet II alan sırası ve boyutları; min 64 / max 1518 B", "EtherType 0x0800 / 0x0806 / 0x86DD", "MAC 48 bit = 6 bayt = 12 hex; OUI ilk 24 bit",
                     "Switch: öğren (kaynak) → ilet/flood (hedef)", "Bilinmeyen unicast ve broadcast flood edilir; geldiği porta geri gitmez",
                     "Tek VLAN'lı switch = 1 broadcast domain; her port ayrı collision domain", "Store-and-forward vs cut-through", "Port Security komutları, violation shutdown → err-disabled"],
            "cheat": [{"title": "Ethernet II çerçevesi", "columns": ["Alan", "Boyut", "Görev"], "rows": [
                ["Preamble + SFD", "8 B", "Senkronizasyon (sayıma girmez)"], ["Hedef MAC", "6 B", "Alıcı"], ["Kaynak MAC", "6 B", "Gönderen"],
                ["EtherType", "2 B", "Taşınan protokol"], ["Payload", "46–1500 B", "Üst katman verisi (+padding)"], ["FCS", "4 B", "CRC-32 hata saptama"]]},
                      {"title": "Switch kararları", "columns": ["Trafik", "Hedef MAC", "Switch ne yapar?"], "rows": [
                ["Bilinen unicast", "Tabloda var", "Tek hedef porta iletir"], ["Bilinmeyen unicast", "Tabloda yok", "Aynı VLAN'da flood"],
                ["Broadcast", "FF:FF:FF:FF:FF:FF", "Aynı VLAN'da flood"]]}],
            "images": [("ag_ethernet_cerceve.jpg", "Ethernet II çerçevesi: alanların sırası (Erişim Katmanı, slayt 13)"),
                       ("ag_64_bayt.jpg", "64 bayt sınırı hesabı (slayt 15)"), ("ag_ethertype.jpg", "EtherType değerleri (slayt 16)"),
                       ("ag_mac_vs_ip.jpg", "MAC ve IP adresi karşılaştırması (slayt 22)"), ("ag_switch_davranis.jpg", "MAC adres tablosu (slayt 27)"),
                       ("ag_broadcast_unknown_unicast.jpg", "Broadcast ve unknown unicast farkı (slayt 30)"), ("ag_arp_ping.jpg", "Ping öncesi ARP (slayt 31)")],
            "templates": [],
        },
        {
            "id": "ag-h5",
            "title": "5. Hafta — IPv4/IPv6 Adresleme ve Subnetting",
            "sources": ["hafta_5_ipv4_ipv6_ve_subnetting.pdf (metin + görsel sayfalar)"],
            "summary": """
**IPv4:** **32 bit**, 8'er bitlik **4 oktet**, noktalı onluk (192.168.1.10 = 11000000.10101000.00000001.00001010); 2³² ≈ **4,3 milyar** adres.
**Ağ kısmı** (posta kodu gibi; router sadece buna bakar) + **Host kısmı** (kapı numarası). **Subnet mask:** 1 bitleri ağ, 0 bitleri host; 255.255.255.0 = **/24** (CIDR).

**Sınıflar:** A 1.0.0.0–127.255.255.255 /8 (16 milyon+ host) · B 128–191 /16 (**65.534** host) · C 192–223 /24 (**254** host) · **D 224–239 multicast** · E 240–255 deneysel.
**RFC 1918 özel IP:** **10.0.0.0/8** · **172.16.0.0 – 172.31.255.255 /12** · **192.168.0.0/16** — internette yönlendirilemez, **NAT gerekir**.
Özel adresler: **127.0.0.1 loopback** (kendi TCP/IP yığınını test) · **169.254.0.0/16 APIPA** (DHCP'ye ulaşılamayınca Windows) · **255.255.255.255** yerel broadcast · **0.0.0.0/0** varsayılan rota.

**AND işlemi** (1 AND 1 = 1, diğerleri 0): Kaynak IP AND mask = kaynak ağ; Hedef IP AND mask = hedef ağ. **Eşitse yerel** (ARP ile MAC bul, doğrudan gönder) · **farklıysa uzak** (Default Gateway'e teslim).
Örn. 192.168.1.130 AND 255.255.255.0 = **192.168.1.0**.

**İletim türleri:** Unicast bire-bir (HTTP, SMTP, FTP) · **Broadcast** bire-hepsi, hedef IP 255.255.255.255 / MAC FF:FF:FF:FF:FF:FF (DHCP Discover, ARP); **router broadcast'i geçirmez** · **Multicast** bire-grup, D sınıfı 224.0.0.0–239.255.255.255 (IPTV, borsa, routing güncellemeleri).

**Adres türleri (/24):** **Ağ adresi** host bitleri tümü 0 (192.168.1.0, cihaza atanamaz) · İlk host son bit 1 (.1, genelde gateway) · Son host (.254) · **Broadcast** host bitleri tümü 1 (.255).

**Subnetting:** büyük broadcast domain → yoğunluk + güvenlik zafiyeti; broadcast alanını yalnızca L3 cihaz böler. Host bitlerinden **bit ödünç alma** →
**alt ağ sayısı = 2ⁿ** (n ödünç bit), **kullanılabilir host = 2ʰ − 2** (h kalan host biti; −2 ağ + broadcast). Faydalar: performans, departman güvenliği (ACL), IP israfını önleme (P2P WAN linkine /30), yönetilebilirlik.

**Örnek: 192.168.1.0/24 → 4 alt ağ:** 2ⁿ=4 → n=2 → **/26**, mask **255.255.255.192**, h=6 → **62 host**, blok (magic number) **256−192 = 64**.

| Alt ağ | Ağ adresi | İlk host | Son host | Broadcast |
|---|---|---|---|---|
| 1 (00) | 192.168.1.0 | .1 | .62 | .63 |
| 2 (01) | 192.168.1.64 | .65 | .126 | .127 |
| 3 (10) | 192.168.1.128 | .129 | .190 | .191 |
| 4 (11) | 192.168.1.192 | .193 | .254 | .255 |

**Vaka – yanlış mask:** 172.16.10.15'e /24 yerine **/16** girildi → hem kendi ağı hem sunucu (172.16.20.50) AND sonucu 172.16.0.0 → sunucuyu yerel sandı, ARP attı, gateway'e göndermedi.
Düzeltme /24 → sunucu 172.16.20.0 farklı ağda → router'a gitti. Ders: DHCP insan hatasını önler.

**IPv6:** **128 bit** (2¹²⁸ ≈ 3,4×10³⁸, 340 undesilyon); **8 hekstet** × 16 bit, hex; sabit **40 bayt başlık**; dahili **IPsec**; **broadcast yok** (multicast + anycast); NAT bağımlılığı kalkar.
Kısaltma: **Kural 1** her hekstetteki **baştaki** sıfırlar atılır (sondakiler atılamaz) · **Kural 2** ardışık sıfır hekstetleri **`::`** ile — **yalnızca bir kez**.
2001:0db8:0000:0000:0008:0800:200c:417a → 2001:db8:0:0:8:800:200c:417a → **2001:db8::8:800:200c:417a**.
Geçiş: **Dual Stack** (eşzamanlı), **Tunneling** (IPv6'yı IPv4 içinde kapsülleme), **NAT64** (çeviri).

**Lab 1:** aynı subnet (192.168.1.10 ↔ .20) ping başarılı; PC1 192.168.2.20 yapılınca ağ adresleri farklı ve router yok → **Request Timed Out**.
**Lab 2:** Simulation Mode; unicast sadece PC1'e; `ping 192.168.1.255` subnet broadcast → switch geldiği port hariç tüm portlara çoğaltır.
""",
            "concepts": [
                ("CIDR", "Eğik çizgi gösterimi; /24 = 24 adet 1 biti."), ("APIPA", "169.254.0.0/16; DHCP yoksa Windows'un atadığı adres."),
                ("Loopback", "127.0.0.1; kendi TCP/IP yığınını test."), ("Magic number", "256 − maskenin ilgili okteti = blok boyutu."),
                ("Hekstet", "IPv6'da 16 bitlik grup (8 adet)."), ("Dual Stack", "IPv4 ve IPv6'nın aynı cihazda eşzamanlı çalışması."),
            ],
            "must": ["RFC 1918: 10/8, 172.16/12, 192.168/16", "AND ile yerel/uzak kararı", "2ⁿ alt ağ, 2ʰ−2 host",
                     "/26 = 255.255.255.192, 62 host, blok 64", "Ağ adresi host bitleri 0, broadcast host bitleri 1",
                     "IPv6 128 bit, 8 hekstet, '::' bir kez, broadcast yok", "Sınıf D = multicast; router broadcast geçirmez"],
            "cheat": [{"title": "Prefix tablosu (son oktet)", "columns": ["Prefix", "Mask", "Blok", "Host"], "rows": [
                ["/24", "255.255.255.0", "256", "254"], ["/25", "255.255.255.128", "128", "126"], ["/26", "255.255.255.192", "64", "62"],
                ["/27", "255.255.255.224", "32", "30"], ["/28", "255.255.255.240", "16", "14"], ["/29", "255.255.255.248", "8", "6"],
                ["/30", "255.255.255.252", "4", "2"]]},
                      {"title": "Özel adresler", "columns": ["Adres", "Anlam"], "rows": [
                ["10.0.0.0/8", "A sınıfı özel"], ["172.16.0.0/12", "B sınıfı özel (172.16–172.31)"], ["192.168.0.0/16", "C sınıfı özel"],
                ["127.0.0.1", "Loopback"], ["169.254.0.0/16", "APIPA / link-local"], ["255.255.255.255", "Yerel broadcast"], ["0.0.0.0/0", "Varsayılan rota"]]}],
            "images": [("ag_and_islemi.jpg", "Bitsel VE (AND) işlemi ve cihazın karar süreci (hafta 5, s.9)"),
                       ("ag_network_host_broadcast.jpg", "Network, host ve yayın adresleri (s.10)"),
                       ("ag_subnetting_26.jpg", "192.168.1.0/24 ağının 4 alt ağa bölünmesi (s.24)"),
                       ("ag_ipv6_kisaltma.jpg", "IPv6 hekstet yapısı ve kısaltma kuralları (s.21)"),
                       ("ag_ipv4_ipv6_gecis.jpg", "IPv4 → IPv6 geçiş: Dual-Stack, Tunneling, NAT64 (s.22)")],
            "templates": ["c_subnet_hesap"],
        },
        {
            "id": "ag-h6",
            "title": "6. Hafta — DHCP ve NAT/PAT ile Ağ Adresleme",
            "sources": ["Hafta6_DHCP_ve_NAT_ile_Ağ_Adresleme v1.pdf (görsel)", "Hafta6_bilgisayar_aglari_dhcp_nat_sunumu_V2.pdf"],
            "summary": """
Cihazın 4 parametresi: **IP, Subnet Mask, Default Gateway, DNS**.
**Statik:** elle girilir, asla değişmez → sunucular, ağ yazıcıları, router/switch yönetim arabirimleri, IP kamera/NVR; büyük ağda zaman alır, **IP çakışması** riski.
**Dinamik (DHCP):** belirli süreyle **kiralama**, merkezi yönetim, tak-çalıştır, çakışmayı önler; ayrılan cihazın IP'si havuza döner → PC, telefon, Wi‑Fi istemcileri.
**Public** IP: küresel benzersiz, IANA/RIPE/ARIN, ISP'den ücretli · **Private** IP: LAN içinde benzersiz, ücretsiz, internette yönlendirilemez (ISP sınırda düşürür) → NAT.

**DHCPv4 bileşenleri:** İstemci **UDP 68** · Sunucu **UDP 67** · **Relay Agent** – farklı alt ağdaki sunucuya router üzerinden `ip helper-address` ile broadcast'i unicast iletir.

**DORA:**
1. **DISCOVER** – istemci → **broadcast**; kaynak IP **0.0.0.0**, hedef **255.255.255.255**, hedef MAC FF:FF:FF:FF:FF:FF, port 68→67. Router broadcast'i geçirmez. Yanıt yoksa tekrar; hiç yoksa **APIPA 169.254.x.x**.
2. **OFFER** – sunucu → teklif: IP (örn. 192.168.1.50), mask, gateway, DNS, lease. Sunucu önce ICMP ping ile çakışma kontrol edebilir; birden çok sunucu varsa istemci genelde **ilk gelen** teklifi alır.
3. **REQUEST** – istemci → **broadcast** (diğer sunuculara "X'i seçtim" demek için); kaynak IP hâlâ 0.0.0.0. Yenilemede (T1) **unicast**.
4. **ACK** – sunucu onaylar, MAC–IP **binding table**'a yazar; istemci **Gratuitous ARP** ile son çakışma kontrolü yapar. **DHCPNAK** → istemci DORA'ya baştan başlar.

**Zamanlayıcılar:** Lease (Cisco varsayılan **1 gün**, Windows Server **8 gün**) · **T1 = %50** unicast REQUEST ile yenileme · **T2 = %87,5** herhangi bir sunucuya broadcast REQUEST (rebinding) · %100 → IP bırakılır, DORA baştan.
**Havuz parametreleri:** Pool (örn. 192.168.10.1–254) · **Exclusion** (`ip dhcp excluded-address`, statik cihazlar) · **MAC rezervasyonu** (hep aynı IP).

**Default Gateway:** kendi alt ağında olmayan hedefler için ilk router arabirimi. AND sonucu farklıysa paket gateway'in MAC'ine çerçevelenir. **Gateway yoksa yerel ağda haberleşir ama İNTERNETE ÇIKAMAZ.**
Router: L3 başlığını açar, routing table'a bakar (next-hop), yeni L2 başlığıyla **yeniden çerçeveler**. **Sınır router'ı:** inside (özel IP) ↔ outside (public IP), NAT yapar.
**Kablosuz router çift rol:** iç ağa **DHCP Server** (192.168.1.x dağıtır, gateway 192.168.1.1) · ISP'ye karşı **DHCP Client** (WAN'dan tek public IP alır, örn. 203.0.113.45).

**NAT neden?** IPv4 tasarrufu (binlerce cihaz tek public IP) · güvenlik (iç IP'ler gizli, dışarıdan başlatılan erişim engellenir) · ISP değişim esnekliği.
**Terimler:** **Inside Local** iç cihazın özel IP'si (192.168.1.10) · **Inside Global** iç cihazın dışarıdaki public IP'si (203.0.113.1) · Outside Local (genelde Outside Global ile aynı) · **Outside Global** hedefin gerçek public IP'si (198.51.100.5).

| | Statik NAT | Dinamik NAT | PAT (NAT Overload) |
|---|---|---|---|
| Oran | **1:1** | **M:N** (havuz) | **M:1** |
| Public IP | Her iç cihaza 1 | Eşzamanlı aktif cihaz kadar | **Tek IP yeter** |
| Dışarıdan erişim | **Evet** (sürekli) | Hayır | Hayır (port forwarding ile) |
| Kullanım | Web/mail/VPN sunucuları | Özel kurumsal | Evler, şirketler, internetin **%99**'u |

Dinamik NAT: havuz bitince sonraki cihazlar engellenir, pahalı. **PAT:** **soket çifti** (IP + **kaynak port**) ile ayırt eder; teorik **65.535** oturum/IP.
Örnek tablo: 192.168.1.10:1554 → 203.0.113.1:**8001** · 192.168.1.11:1554 → 203.0.113.1:**8002** (aynı iç port, router dışarıda farklı port atar).

**Vaka (çağrı merkezi, 150 kişi):** bazı PC'ler 192.168.0.x aldı → çalışanın getirdiği modem = **Rogue DHCP** (hatalı gateway); ayrıca PAT **65.535 port sınırı** doldu →
çözüm: access switch'lerde **DHCP Snooping**, NAT translation timeout optimizasyonu.
**Sorun giderme:** `ipconfig /all` (APIPA? gateway?) · `ip helper-address` eksik mi? · **inside/outside yönlerinin unutulması en sık NAT hatası** · ACL iç bloğu kapsıyor mu, komut sonunda `overload` var mı?

**Lab 1 – DHCP:**
```
Router(config)# ip dhcp excluded-address 192.168.10.1 192.168.10.10
Router(config)# ip dhcp pool MYO_LAN_POOL
Router(dhcp-config)# network 192.168.10.0 255.255.255.0
Router(dhcp-config)# default-router 192.168.10.1
Router(dhcp-config)# dns-server 8.8.8.8
Router(dhcp-config)# lease 2
```
Doğrulama: PC'de IP Configuration → DHCP; `ipconfig /all`; router'da **`show ip dhcp binding`**; Simulation'da DORA (broadcast mavi, unicast turuncu).

**Lab 2 – PAT:**
```
Router(config)# access-list 1 permit 192.168.10.0 0.0.0.255
Router(config)# ip nat inside source list 1 interface GigabitEthernet0/0/1 overload
Router(config)# interface g0/0/0
Router(config-if)# ip nat inside
Router(config)# interface g0/0/1
Router(config-if)# ip nat outside
```
**`overload`** kelimesi dinamik NAT'ı PAT'a (M:1) çevirir. Doğrulama: **`show ip nat translations`** (aynı inside global, farklı portlar :1025, :1026), **`show ip nat statistics`** (hits/misses).
""",
            "concepts": [
                ("DORA", "Discover → Offer → Request → Acknowledgment."), ("Relay Agent", "ip helper-address ile DHCP broadcast'ini başka alt ağa unicast ileten router."),
                ("T1 / T2", "%50 yenileme (unicast) / %87,5 rebinding (broadcast)."), ("Inside Local", "İç cihazın özel IP'si."),
                ("Inside Global", "İç cihazın dış dünyada göründüğü public IP."), ("PAT", "NAT Overload; tek public IP + port numaralarıyla M:1."),
                ("Rogue DHCP", "Yetkisiz DHCP sunucusu; DHCP Snooping ile engellenir."),
            ],
            "must": ["DORA sırası; Discover & Request broadcast", "Discover: kaynak 0.0.0.0, hedef 255.255.255.255; UDP 68→67",
                     "T1 %50, T2 %87,5; Cisco 1 gün, Windows Server 8 gün", "ip helper-address = relay", "Gateway yoksa internete çıkılamaz",
                     "Inside Local / Inside Global / Outside Global", "Statik 1:1 – Dinamik M:N – PAT M:1; overload", "65.535 port; Rogue DHCP → DHCP Snooping",
                     "show ip dhcp binding · show ip nat translations · show ip nat statistics"],
            "cheat": [{"title": "DORA özeti", "columns": ["Adım", "Yön", "Tür", "Mesaj"], "rows": [
                ["Discover", "İstemci → ağ", "Broadcast", "DHCP sunucusu var mı?"], ["Offer", "Sunucu → istemci", "Unicast/Bcast", "Sana IP/Mask/GW/DNS teklifim"],
                ["Request", "İstemci → ağ", "Broadcast (yenilemede unicast)", "Teklifi kabul ettim"], ["Ack", "Sunucu → istemci", "Unicast/Bcast", "Kiralama onaylandı"]]},
                      {"title": "Cisco komutları", "columns": ["Amaç", "Komut"], "rows": [
                ["Havuzdan hariç tut", "ip dhcp excluded-address 192.168.10.1 192.168.10.10"], ["Havuz", "ip dhcp pool AD"], ["Gateway", "default-router 192.168.10.1"],
                ["Kiralamaları gör", "show ip dhcp binding"], ["Relay", "ip helper-address <DHCP-IP>"], ["PAT", "ip nat inside source list 1 interface g0/0/1 overload"],
                ["Statik NAT", "ip nat inside source static 192.168.10.254 203.0.113.10"], ["NAT tablosu", "show ip nat translations"]]}],
            "images": [("ag_dora.jpg", "4 adımlı DORA süreci (Hafta 6 v1, s.3)"), ("ag_dhcp_havuz.jpg", "DHCP sunucu parametreleri: havuz, opsiyonlar, lease, dışlama (s.4)"),
                       ("ag_nat_turleri.jpg", "Statik NAT, Dinamik NAT, PAT karşılaştırması (s.7)"), ("ag_pat_tablosu.jpg", "PAT soket seviyesinde dönüşüm (s.8)"),
                       ("ag_paket_yasam_dongusu.jpg", "Uçtan uca paket yaşam döngüsü: DHCP → Gateway → PAT → İnternet (s.9)"),
                       ("ag_dhcp_cli.jpg", "Cisco DHCPv4 yapılandırması (s.11)"), ("ag_pat_cli.jpg", "Cisco PAT (NAT Overload) yapılandırması (s.13)")],
            "templates": [],
        },
        {
            "id": "ag-h7",
            "title": "7. Hafta — ARP (Adres Çözümleme) ve Ağlar Arası Yönlendirme (Routing)",
            "sources": ["hafta_7_arp_ve_routing.pdf (slaytlarda '8. Hafta'; Cisco BNET Modül 13 & 14)"],
            "summary": """
**IP ve MAC'in rolleri:**
* **Katman 3 – mantıksal IP:** paketin kaynaktan **nihai hedefe (end-to-end)** ulaşmasını sağlar; hiyerarşik (ağ + host kısmı); IPv4 32 bit / 4 oktet, IPv6 128 bit / 8 hekstet;
  cihaz **başka ağa taşınınca değişir**. Analoji: mektuptaki alıcı adresi / posta kodu.
* **Katman 2 – fiziksel MAC:** çerçevenin **yerel segmentte cihazdan cihaza (hop-by-hop)** teslimi; **sadece aynı LAN içinde** geçerli; **48 bit (6 oktet, hex)**, NIC'e üreticide yazılır (**burned-in**);
  **konumla değişmez**. Analoji: T.C. kimlik numarası / parmak izi.

**ARP (Address Resolution Protocol):** gönderici hedef IP'yi bilir ama Ethernet çerçevesi için **hedef MAC** şarttır → **bilinen IP'den bilinmeyen MAC'i bulma**.
* **ARP Request:** **BROADCAST** (FF:FF:FF:FF:FF:FF) — "192.168.1.50 kimdeyse MAC adresini söylesin!" → tüm cihazlara gider.
* **ARP Reply:** **UNICAST** — sadece ilgili cihaz kendi MAC'ini kaynağa bildirir.
* **ARP tablosu (ARP cache):** öğrenilen IP-MAC eşleşmeleri **RAM**'de belirli bir süre tutulur (sürekli broadcast yapmamak için). **`arp -a`** görüntüle · **`arp -d`** sil/temizle (`arp -d *` hepsini).
* EtherType **0x0806 = ARP** (4. haftadan).

**IPv6 — Neighbor Discovery (ND):** IPv6'da **broadcast YOKTUR**; ARP yerine **ICMPv6 Neighbor Discovery** kullanılır; broadcast yerine **Solicited-Node Multicast** grupları.
* **Neighbor Solicitation (NS) — ICMPv6 Tip 135:** ARP Request karşılığı; hedefin dinlediği solicited-node multicast adresine gider.
* **Neighbor Advertisement (NA) — ICMPv6 Tip 136:** ARP Reply karşılığı; **unicast** olarak doğrudan isteyene gider. Bilgi **IPv6 Neighbor Table** (komşuluk tablosu) içine yazılır.

**Yerel mi, uzak mı? (Default gateway rolü):** kaynak cihaz **hedef IP ile kendi subnet mask'ini AND'ler**.
* **Aynı yerel ağ:** ARP **doğrudan hedef cihazın IP'si** için yapılır → çerçevenin hedef MAC'i **alıcı cihazın MAC'i** → iletişim switch üzerinden doğrudan.
* **Uzak ağ:** paket doğrudan uzak hedefe atılamaz → **varsayılan ağ geçidine (default gateway / router)** gönderilir. ARP **hedef için DEĞİL, router'ın LAN arayüz MAC'i için** yapılır.
  Çerçevenin hedef MAC'ine **router MAC** yazılır, **hedef IP değişmez**. (Router her hopta MAC'leri yeniler; IP uçtan uca aynı kalır — NAT hariç.)

**Router paket iletim adımları:**
1. **De-capsulation:** gelen Ethernet çerçevesini alır, **FCS** denetler, Katman 2 başlığını söker → IP paketi açığa çıkar.
2. **IP inceleme:** hedef IP'ye bakar, **TTL'yi 1 azaltır** (**TTL 0 olursa paket düşürülür**).
3. **Rota arama:** routing table'da hedefe uyan **en spesifik rotayı** arar (**Longest Prefix Match**), çıkış arayüzünü belirler.
4. **Re-capsulation:** çıkış arayüzünün Katman 2 çerçevesiyle (**yeni kaynak/hedef MAC**) tekrar kapsülleyip sonraki hopa iletir.

**Routing table kodları (`show ip route`):**
**C** (Directly Connected) — arayüze doğrudan bağlı ağ; arayüz IP + maske verilip açılınca otomatik ·
**L** (Local) — router arayüzünün kendi **/32** IP'si ·
**S** (Static) — yönetici tarafından elle yazılan rota (`ip route ...`) ·
**D / O** (Dynamic) — EIGRP (D) / OSPF (O), BGP gibi protokollerle otomatik öğrenilen ·
**S\\*** (Default Route / **Gateway of Last Resort**) — bilinmeyen tüm dış trafik için **0.0.0.0/0**.

**Broadcast domain'i bölmek:** switch'ler **çatışma alanını (collision domain) port bazında ayırır** ama **broadcast domain'i BÖLEMEZ** — ARP/DHCP broadcast'leri tüm portlara gider;
binlerce cihazlık tek LAN'da **broadcast storm** oluşur, ağ kilitlenir. **Router'lar broadcast domain'i fiziksel olarak BÖLER**; router arayüzü broadcast'i **asla diğer ağa geçirmez**.
Büyük ağ küçük, yönetilebilir LAN segmentlerine bölünür → güvenlik, performans, trafik yönetimi.

**Vaka – ARP Spoofing / Poisoning:** finans departmanında internet kesildi, ağ yavaşladı. `arp -a` → gateway 192.168.1.1'in karşısında router yerine **kaçak bilgisayarın MAC'i**.
Saldırgan **sahte ARP Reply** yayarak kendini router gibi tanıtmış, trafiği üzerine çekmiş (**Man-in-the-Middle**).
Çözüm: switch'lerde **Dynamic ARP Inspection (DAI)** ve **DHCP Snooping**; ARP tabloları `arp -d *` ile temizlendi.

**Packet Tracer Lab 1 (ARP):** 3 PC (192.168.1.10/.20/.30, /24) + 2960 switch, düz kablo. PC0'da `arp -a` → **boş**. Simulation modu (ARP + ICMP filtresi), `ping 192.168.1.20` →
**önce ARP, sonra ICMP** paketi; ARP broadcast tüm PC'lere gider, sadece PC1 unicast yanıt verir; PC0'ın `arp -a` tablosuna PC1'in MAC'i eklenir.
**Lab 2 (statik routing):** LAN1 192.168.10.0/24 — R1 — **10.0.0.0/30** — R2 — LAN2 192.168.20.0/24.
R1 g0/0/0 `192.168.10.1 255.255.255.0`, g0/0/1 `10.0.0.1 255.255.255.252` · R2 g0/0/0 `192.168.20.1`, g0/0/1 `10.0.0.2` · her arayüzde **`no shutdown`**.
Rotalar: **R1 `ip route 192.168.20.0 255.255.255.0 10.0.0.2`** · **R2 `ip route 192.168.10.0 255.255.255.0 10.0.0.1`** → `show ip route`'ta **S**; 192.168.10.10'dan 192.168.20.10'a ping.

*Gelecek hafta: TCP/UDP, port numaraları, DNS, HTTP/HTTPS, FTP, SSH/Telnet, `ipconfig`, `ping`, `tracert`, `nslookup`, `netstat`.*
""",
            "concepts": [
                ("ARP", "Bilinen IPv4 adresinden bilinmeyen MAC adresini bulur; istek broadcast, yanıt unicast."),
                ("ARP cache", "IP-MAC eşleşmelerinin RAM'de tutulduğu tablo; arp -a / arp -d."),
                ("NS / NA", "IPv6 Neighbor Solicitation (Tip 135) / Neighbor Advertisement (Tip 136)."),
                ("Default gateway", "Uzak ağa giden paketlerin gönderildiği router arayüzü."),
                ("TTL", "Her router'da 1 azalır; 0 olunca paket düşürülür."),
                ("Longest Prefix Match", "Hedefe uyan en uzun (en spesifik) prefix'li rotanın seçilmesi."),
                ("Gateway of Last Resort", "Varsayılan rota S* 0.0.0.0/0."),
                ("ARP spoofing", "Sahte ARP Reply ile kendini router gibi tanıtıp trafiği çekme (MitM)."),
            ],
            "must": [
                "IP = uçtan uca, ağ değişince değişir · MAC = hop-by-hop, aynı LAN'da geçerli, 48 bit, değişmez",
                "ARP Request = broadcast FF:FF:FF:FF:FF:FF · ARP Reply = unicast",
                "arp -a göster · arp -d sil · ARP tablosu RAM'de",
                "IPv6'da broadcast yok → ND: NS Tip 135, NA Tip 136, solicited-node multicast",
                "Uzak hedef → ARP router'ın LAN MAC'i için; hedef MAC = router, hedef IP değişmez",
                "Router: FCS kontrol → TTL−1 (0 → düşür) → longest prefix match → yeni MAC ile kapsülle",
                "C bağlı · L /32 yerel · S statik · D EIGRP · O OSPF · S* 0.0.0.0/0",
                "Switch collision domain'i böler, broadcast domain'i BÖLEMEZ; router böler",
                "ARP spoofing → MitM; çözüm DAI + DHCP Snooping",
                "ip route <hedef ağ> <maske> <next-hop>",
            ],
            "cheat": [
                {"title": "IP vs MAC", "columns": ["Özellik", "IP (Katman 3)", "MAC (Katman 2)"], "rows": [
                    ["Görev", "Uçtan uca (end-to-end)", "Hop-by-hop, yerel segment"], ["Kapsam", "Ağlar arası, hiyerarşik", "Sadece aynı LAN"],
                    ["Boyut", "IPv4 32 bit · IPv6 128 bit", "48 bit (6 oktet, hex)"], ["Değişir mi?", "Ağ değişince değişir", "Sabit (burned-in)"],
                    ["Analoji", "Posta adresi / posta kodu", "T.C. kimlik no / parmak izi"]]},
                {"title": "ARP ve IPv6 ND", "columns": ["IPv4 (ARP)", "IPv6 (ICMPv6 ND)", "İletim"], "rows": [
                    ["ARP Request", "Neighbor Solicitation (Tip 135)", "Broadcast ↔ solicited-node multicast"],
                    ["ARP Reply", "Neighbor Advertisement (Tip 136)", "Unicast"], ["ARP tablosu (arp -a)", "Neighbor table", "—"]]},
                {"title": "Routing table kodları", "columns": ["Kod", "Anlam", "Nasıl oluşur?"], "rows": [
                    ["C", "Directly Connected", "Arayüze IP + maske verilip açılınca"], ["L", "Local (/32)", "Router arayüzünün kendi IP'si"],
                    ["S", "Static", "Yönetici: ip route ..."], ["D / O", "EIGRP / OSPF", "Dinamik protokollerle öğrenilir"],
                    ["S*", "Default route (Gateway of Last Resort)", "0.0.0.0/0"]]},
                {"title": "Lab 2 komutları", "columns": ["Cihaz", "Komut"], "rows": [
                    ["R1 g0/0/0", "ip address 192.168.10.1 255.255.255.0 → no shutdown"], ["R1 g0/0/1", "ip address 10.0.0.1 255.255.255.252 → no shutdown"],
                    ["R2 g0/0/0", "ip address 192.168.20.1 255.255.255.0 → no shutdown"], ["R2 g0/0/1", "ip address 10.0.0.2 255.255.255.252 → no shutdown"],
                    ["R1 rota", "ip route 192.168.20.0 255.255.255.0 10.0.0.2"], ["R2 rota", "ip route 192.168.10.0 255.255.255.0 10.0.0.1"],
                    ["Kontrol", "show ip route  (S satırı)"]]},
            ],
            "images": [("ag_arp_routing_topoloji.jpg", "ARP isteği/yanıtı, gateway'e giden paket, ARP cache ve Router 1 routing table (hafta 7, s.7)")],
            "templates": ["c_arp_hedefi", "c_longest_prefix"],
        },
        {
            "id": "ag-h8",
            "title": "8. Hafta — Ağ İletişiminin Temelleri: Yönlendirme, TCP/UDP, Port, Soket ve İstemci-Sunucu",
            "sources": ["Ağ_İletişiminin_Temelleri_hafta8_24_kasım_2026.pdf"],
            "summary": """
**Üç katman, üç soru** (yukarıdan aşağı)

| Katman | Görevi | Elemanları |
|---|---|---|
| **Uygulama** | İstemci-sunucu etkileşimi | HTTP, DNS, e-posta, FTP |
| **Taşıma (L4)** | Paketin **hangi uygulamaya, nasıl** teslim edileceği | TCP, UDP, port, soket |
| **Ağ (L3)** | Paketi **doğru cihaza** ulaştırmak, ağlar arası yönlendirme | Router, IP adresi |

*Benzetme:* **IP** paketi doğru **binaya** (cihaza), **taşıma katmanı** doğru **daireye** (uygulamaya) getirir.

**LAN'dan çıkmak:** LAN içinde iletişim MAC adresleriyle yapılır ve kapalı bir **yayın alanıdır** (broadcast domain).
Kaynak ve hedef IP'nin **ağ kısımları eşleşmiyorsa** 3. katman cihazı olan **router** gerekir.

**Yönlendirme tablosu:** **C (Connected)** doğrudan bağlı ağlar · **statik/dinamik** rotalar uzak ağlar · **varsayılan ağ geçidi** tabloda bilinmeyen her yer için çıkış.
⚠️ **İstemcide default gateway yanlışsa cihaz yerel ağda çalışır ama hiçbir uzak ağa ulaşamaz.**

**TCP ve UDP**

| | **TCP** (taahhütlü kargo) | **UDP** (canlı radyo yayını) |
|---|---|---|
| Teslim | Segmentlere ayırır, **sıra numarası** verir, **ACK** ister, kaybolanı **tekrar iletir** | **Best effort**: onay yok, tekrar iletim yok |
| Karakter | Güvenilir, görece yavaş | Hızlı, paket kaybı riski var |
| Kullanım | Web (HTTP), e-posta, FTP | VoIP, video akışı, çevrimiçi oyun, DNS |

**Port aralıkları (0–65535)**

| Aralık | Ad | Açıklama |
|---|---|---|
| **0–1023** | Bilinen (well-known) | Standart hizmetler: HTTP 80, HTTPS 443, DNS 53 |
| **1024–49151** | Tescilli (registered) | Şirketlerin uygulamaları için kaydedilen |
| **49152–65535** | Dinamik / özel | İstemcinin rastgele seçtiği **kaynak** portu |

Her mesajın bir **kaynak** ve bir **hedef** portu vardır. İstek sunucunun bilinen portuna gider, cevap istemcinin dinamik portuna döner.

**Soket = IP adresi + port numarası.** Örnek: `192.168.1.5:1305` → `192.168.1.7:21` (FTP). Aynı bilgisayar aynı anda `192.168.1.5:1099` → `192.168.1.7:80` ile web'e bağlanabilir;
farklı **kaynak portları** iki konuşmayı birbirinden ayırır. **`netstat -n`** açık TCP bağlantılarını sayısal olarak listeler.

**İstemci-sunucu:** **İstemci** talep eder (request), aynı anda birden çok istemci yazılımı çalıştırabilir. **Sunucu** arka planda sürekli çalışır, belirli portları **dinler** (listening) ve yanıtlar (response). Kuralları **protokoller** belirler.

**URI, URL, URN:** `https://www.example.com/author/book.html#page155`

| Parça | Örnekte | Soru |
|---|---|---|
| Şema / protokol | `https` | Nasıl erişilecek? |
| Sunucu adı (host) | `www.example.com` | Nerede? |
| Dosya yolu (path) | `/author/book.html` | Hangi kaynak? |
| Parça (fragment) | `#page155` | Sayfanın neresi? |

**URI** şemsiye terimdir · **URL** kaynağın **konumunu ve erişim yolunu** · **URN** yalnız **adını** belirtir.

**DNS ve HTTP akışı:** 1) kullanıcı alan adını yazar 2) **UDP 53** ile DNS'e sorulur 3) DNS IP adresini döndürür 4) tarayıcı bu IP'ye **TCP 80/443** üzerinden **HTTP GET** gönderir 5) sunucu HTML'i yollar 6) tarayıcı sayfayı çizer.

**E-posta:** gönderme ve sunucular arası aktarım **SMTP (25)** · cihaza indirme **POP3 (110)** · sunucuda tutup eşitleme **IMAP4 (143)**.
**FTP:** kontrol ve komutlar **TCP 21**, veri **TCP 20**. **Telnet (23)** düz metin, güvensiz · **SSH (22)** şifreli, yönetim erişimi için bu kullanılmalı.
""",
            "concepts": [
                ("Taşıma katmanı", "Veriyi doğru uygulamaya, TCP veya UDP mantığıyla teslim eder."),
                ("TCP", "Sıra no, ACK ve tekrar iletim ile güvenilir teslim."),
                ("UDP", "Best effort; hızlı, onaysız."),
                ("Port", "Cihazdaki uygulamayı belirleyen 0–65535 arası sayı."),
                ("Soket", "IP adresi + port numarası."),
                ("Default gateway", "Yerel ağdan dışarı çıkış kapısı olan router adresi."),
                ("URI / URL / URN", "Genel tanımlayıcı / konum / yalnız ad."),
                ("Dinamik port", "İstemcinin geçici kaynak portu (49152–65535)."),
            ],
            "must": [
                "TCP güvenilir (sıra no, ACK, tekrar iletim); UDP hızlı (best effort)",
                "TCP: web, e-posta, FTP · UDP: VoIP, video, oyun, DNS",
                "Port aralıkları: 0–1023 / 1024–49151 / 49152–65535",
                "Soket = IP + port",
                "Yanlış gateway → yerel ağ çalışır, uzak ağ çalışmaz",
                "URL konum, URN ad, URI ikisinin şemsiyesi",
                "SMTP 25 gönderir, POP3 110 indirir, IMAP4 143 sunucuda tutar",
                "FTP kontrol 21, veri 20 · Telnet 23 düz metin, SSH 22 şifreli",
                "Web isteği sırası: önce DNS, sonra HTTP GET",
            ],
            "cheat": [
                {"title": "TCP ile UDP", "columns": ["Ölçüt", "TCP", "UDP"], "rows": [
                    ["Onay (ACK)", "Var", "Yok"], ["Tekrar iletim", "Var", "Yok"], ["Sıra numarası", "Var", "Yok"],
                    ["Hız", "Görece yavaş", "Hızlı"], ["Örnek", "HTTP, FTP, e-posta", "VoIP, video, oyun, DNS"]]},
                {"title": "URL'nin parçaları", "columns": ["Parça", "Örnek"], "rows": [
                    ["Şema", "https"], ["Host", "www.example.com"], ["Yol", "/author/book.html"], ["Fragment", "#page155"]]},
            ],
            "images": [("ag_uc_katman.jpg", "Uygulama, taşıma ve ağ katmanı (hafta8 s.2)"),
                       ("ag_yonlendirme_gecit.jpg", "Yönlendirme tablosu ve varsayılan ağ geçidi (s.4)"),
                       ("ag_tcp_udp.jpg", "TCP ve UDP karşılaştırması (s.6)"),
                       ("ag_port_araliklari.jpg", "Port aralıkları (s.7)"),
                       ("ag_soket.jpg", "Soket = IP + port ve netstat -n çıktısı (s.8)"),
                       ("ag_uri_url_urn.jpg", "URI, URL ve URN'nin parçaları (s.10)"),
                       ("ag_eposta_ftp.jpg", "E-posta ekosistemi ve FTP mimarisi (s.12)"),
                       ("ag_telnet_ssh.jpg", "Telnet düz metin, SSH şifreli (s.13)")],
            "templates": [],
        },
        {
            "id": "ag-h9",
            "title": "9. Hafta — Uygulama Katmanı Servisleri ve Ağ Test Araçları (Modül 16–17)",
            "sources": ["BBO1001_Bilgisayar_Aglari_1_Aralık_2026.pdf"],
            "summary": """
### Modül 16 — Uygulama katmanı servisleri

| Protokol | Port | Taşıma | Görev |
|---|---|---|---|
| **DNS** | 53 | UDP / TCP | Alan adı → IP adresi |
| **HTTP** / **HTTPS** | 80 / 443 | TCP | Web; şifresiz / **SSL-TLS şifreli** |
| **FTP** | 21 kontrol, 20 veri | TCP | Dosya aktarımı |
| **Telnet** / **SSH** | 23 / 22 | TCP | Uzaktan terminal; düz metin / şifreli |
| **SMTP** | 25 | TCP | E-posta **gönderme** |
| **POP3** | 110 | TCP | E-postayı **indirir, varsayılan olarak sunucudan siler** |
| **IMAP4** | 143 | TCP | E-postayı **sunucuda tutar**, cihazlar arasında eşitler |

**Daemon:** sunucuda arka planda çalışıp istekleri dinleyen program. Farklı üreticilerin cihazları standart TCP/IP kuralları sayesinde anlaşır.

**DNS hiyerarşisi:** kök (`.`) → üst düzey alan (**TLD**: .com, .edu, .tr) → yetkili sunucu. Kayıtlar: **A** IPv4 · **AAAA** IPv6 · **NS** yetkili ad sunucusu · **MX** e-posta sunucusu.

**FTP çift kanal:** **21** oturum, parola ve komutlar; **20** gerçek dosya aktarımında açılır, bitince kapanır. **get** indirir, **put** yükler, **dir** listeler, **quit** çıkar.

**SSH** parolaya ek olarak **açık/özel anahtar** doğrulamasını destekler. **Telnet** trafiğini dinleyen biri kullanıcı adı ve parolayı okuyabilir; üretim ortamında önerilmez.

**Anlık mesajlaşma (IM):** gerçek zamanlı metin, **varlık (presence)** bilgisi. **VoIP:** analog sesi IP paketlerine çevirir; telefon şebekesine (**PSTN**) **gateway** ile bağlanır; kontrol **SIP/H.323**, ses taşıma **RTP**.

### Modül 17 — Test araçları

| Komut (Windows) | Ne gösterir? |
|---|---|
| `ipconfig` | IPv4 adresi, alt ağ maskesi, varsayılan geçit |
| `ipconfig /all` | + **MAC adresi**, DHCP etkin mi, DHCP ve DNS sunucuları, kira süreleri |
| `ipconfig /release` | DHCP'den alınan IP'yi **bırakır** (bağlantı geçici kesilir) |
| `ipconfig /renew` | DHCP'den **yeni IP ister** |
| `ping` | Erişilebilirlik ve gecikme (RTT) |
| `tracert` | Hedefe giden **yoldaki routerlar** |
| `netstat` | Aktif bağlantılar ve dinlenen portlar |
| `nslookup` | DNS sorgusu |

> Slaytlar bu işlemleri çoğunlukla adıyla anlatır ("IP adresi bırakma", "ad sunucusu sorgulama"); `/all`, `/release`, `/renew` ve `nslookup` yazımları Windows'taki karşılıkları olarak eklendi.

**ping nasıl çalışır?** **ICMP Tip 8 (Echo Request)** gider, **ICMP Tip 0 (Echo Reply)** döner. **RTT** gidiş-dönüş süresi (ms) · **TTL** paketin geçebileceği router sayısı, **her hopta 1 azalır**.

| Parametre | Etkisi |
|---|---|
| (yok) | Windows'ta varsayılan **4 paket** |
| `-t` | Durdurulana kadar sürekli; **Ctrl+C** ile biter |
| `-n 10` | 10 paket |
| `-l 1024` | 1024 bayt veri |
| `-w 2000` | Her yanıt için 2000 ms bekler |
| `-a` | IP'den ad çözümler (ters DNS) |
| `-4` / `-6` | IPv4 / IPv6 kullanır |

**RTT yorumu** (yaklaşık, kesin standart değil): 0–20 ms çok iyi · 20–50 iyi · 50–100 normal · 100–200 yüksek · 200+ çok yüksek.

**Aşamalı erişilebilirlik testi — içeriden dışarıya**

| Sıra | Komut | Sınanan |
|---|---|---|
| 1. Loopback | `ping 127.0.0.1` | Bilgisayarın kendi **TCP/IP yığını** |
| 2. Yerel IP | `ping 192.168.1.10` | **Ağ kartı** ve IP yapılandırması |
| 3. Gateway | `ping 192.168.1.1` | Yerel ağ ve router erişimi |
| 4. İnternet | `ping 8.8.8.8` | WAN / uzak ağ erişimi |
| 5. DNS | `ping www.google.com` | Ad çözümleme |

🔑 **`ping 8.8.8.8` çalışıyor, `ping www.google.com` çalışmıyorsa sorun DNS'tedir.**

**tracert nasıl çalışır?** TTL=1 ile başlar; ilk router TTL'yi 0'a düşürüp **ICMP Time Exceeded** yollar. TTL 2, 3… diye artırılarak yoldaki routerlar sırayla bulunur, hedeften **Echo Reply** gelince biter.

**netstat:** `netstat` aktif TCP bağlantıları · `-a` dinlenen portlar ve UDP uçları da · `-n` adresler **sayısal** · `-o` işlem numarası (**PID**).
Durumlar: **LISTENING** bağlantı bekliyor · **ESTABLISHED** bağlantı kurulu · **TIME_WAIT** kapanış bekleniyor.

### Packet Tracer laboratuvarları
* **16.1.5 / 16.4.3 Web ve DNS:** Simulation modunda DNS ve HTTP süzülür; önce **DNS sorgusu (UDP 53)**, sonra **HTTP GET (TCP 80)** görülür
* **16.5.3 FTP:** bağlan → kullanıcı adı/parola → `dir` → `get samplefile.txt` → `put mydata.txt` → `quit`. Kodlar: 220 hoş geldin · 331 parola gerekli · 230 oturum açıldı · 226 aktarım tamam
* **16.6.4 Telnet / SSH:** Telnet PDU'sunda bilgiler açık okunur, SSH'ın veri kısmı şifrelidir
* **17.1.3 / 17.1.6 Sorun giderme:** PC-A'nın IP'si **APIPA** aralığında (169.254.x.x) → DHCP'den adres alamamış → **IP yenile** → gateway'e ping → sunucuya ping
""",
            "concepts": [
                ("Daemon", "Sunucuda arka planda çalışıp istek dinleyen program."),
                ("A / AAAA / NS / MX", "IPv4 / IPv6 / ad sunucusu / e-posta sunucusu kaydı."),
                ("POP3 ile IMAP4", "İndirip siler / sunucuda tutup eşitler."),
                ("ICMP Tip 8 / Tip 0", "Echo Request / Echo Reply."),
                ("RTT", "Paketin gidiş-dönüş süresi (ms)."),
                ("TTL", "Her routerda 1 azalan yaşam süresi; 0 olunca paket düşer."),
                ("APIPA", "DHCP'ye ulaşılamayınca alınan 169.254.x.x adresi."),
                ("LISTENING / ESTABLISHED", "Port dinleniyor / bağlantı kurulu."),
                ("RTP / SIP", "VoIP'te ses taşıma / çağrı kontrolü."),
            ],
            "must": [
                "Portlar: 20-21 FTP, 22 SSH, 23 Telnet, 25 SMTP, 53 DNS, 80 HTTP, 110 POP3, 143 IMAP, 443 HTTPS",
                "DNS kayıtları: A, AAAA, NS, MX",
                "Test sırası: 127.0.0.1 → yerel IP → gateway → 8.8.8.8 → alan adı",
                "IP'ye ping var, ada ping yok → DNS sorunu",
                "ping: ICMP Echo Request (8) ve Echo Reply (0)",
                "tracert TTL'yi 1'den artırır; routerlar Time Exceeded döndürür",
                "-t sürekli (Ctrl+C ile durur), -n adet, -l boyut, -a ters DNS",
                "169.254.x.x → DHCP'den IP alınamamış → yenile",
                "FTP: get indirir, put yükler",
                "netstat -ano: tüm bağlantılar, sayısal adres, PID",
            ],
            "cheat": [
                {"title": "Port numaraları", "columns": ["Port", "Protokol", "Port", "Protokol"], "rows": [
                    ["20 / 21", "FTP veri / kontrol", "80", "HTTP"], ["22", "SSH", "110", "POP3"], ["23", "Telnet", "143", "IMAP4"],
                    ["25", "SMTP", "443", "HTTPS"], ["53", "DNS", "", ""]]},
                {"title": "Belirti → teşhis", "columns": ["Belirti", "Olası neden"], "rows": [
                    ["127.0.0.1 yanıt vermiyor", "TCP/IP yığını bozuk"], ["Gateway yanıt vermiyor", "Yerel ağ, kablo/switch veya IP ayarı"],
                    ["8.8.8.8 yanıtlı, google.com değil", "DNS"], ["IP 169.254.x.x", "DHCP'ye ulaşılamıyor"], ["Yerel var, uzak yok", "Default gateway / WAN"]]},
                {"title": "Test komutları", "columns": ["Komut", "İş"], "rows": [
                    ["ipconfig /all", "MAC, DHCP, DNS dahil ayrıntı"], ["ipconfig /release → /renew", "IP bırak → yenile"], ["ping -n 10 -l 1024 IP", "10 paket, 1024 bayt"],
                    ["tracert", "Yol üzerindeki routerlar"], ["netstat -an", "Bağlantılar, sayısal"], ["nslookup", "DNS sorgusu"]]},
            ],
            "images": [("ag_ping_cikti.jpg", "ping çıktısındaki alanların anlamı (BBO1001 s.12)"),
                       ("ag_ping_parametre.jpg", "ping parametreleri (s.13)"),
                       ("ag_rtt_yorum.jpg", "RTT değerinin yorumu (s.14)"),
                       ("ag_asamali_test.jpg", "Aşamalı ağ erişilebilirlik testi (s.15)"),
                       ("ag_netstat.jpg", "netstat -ano çıktısı ve sütunları (s.17)"),
                       ("ag_tracert.jpg", "tracert: TTL artırılarak routerların bulunması (s.18)")],
            "templates": [],
        },
    ],
    "flashcards": [
        ("Bandwidth ile throughput farkı?", "Bandwidth teorik maksimum; throughput fiilen ölçülen gerçek hız."),
        ("NFC menzili?", "Yaklaşık 4 cm."), ("2.4 GHz'te çakışmayan kanallar?", "1, 6, 11."),
        ("SSID gizlemek güvenlik sağlar mı?", "Hayır; tarayıcı araçlarla tespit edilir."),
        ("WPA3'ün kimlik doğrulama yöntemi?", "SAE (Simultaneous Authentication of Equals)."),
        ("PDU sırası (yukarıdan aşağı)?", "Veri → Segment → Paket → Çerçeve → Bit."),
        ("Segment'e hangi bilgiler eklenir?", "Kaynak ve hedef port numaraları (TCP/UDP başlığı)."),
        ("Switch PDU'nun hangi katmanlarını açar?", "Sadece L1 ve L2 (hedef MAC'e bakar)."),
        ("Ethernet II minimum / maksimum çerçeve?", "64 bayt / 1518 bayt (preamble hariç)."),
        ("EtherType 0x0806?", "ARP."), ("EtherType 0x86DD?", "IPv6."),
        ("MAC adresi kaç bit, OUI kaç bit?", "48 bit; OUI ilk 24 bit."),
        ("Switch tabloya hangi adresi yazar?", "Gelen çerçevenin KAYNAK MAC adresini (ve portunu)."),
        ("Bilinmeyen unicast'te switch ne yapar?", "Aynı VLAN'daki diğer portlara flood eder."),
        ("Tek VLAN'lı 5 portlu switch'te broadcast domain sayısı?", "1."),
        ("Store-and-forward avantajı?", "FCS denetler, hatalı çerçeveyi iletmez."),
        ("RFC 1918 B sınıfı özel blok?", "172.16.0.0 – 172.31.255.255 (/12)."),
        ("APIPA aralığı?", "169.254.0.0/16."),
        ("/26 maskesi ve host sayısı?", "255.255.255.192 — 62 host, blok 64."),
        ("Kullanılabilir host formülü?", "2ʰ − 2."),
        ("IPv6'da '::' kaç kez kullanılabilir?", "Sadece bir kez."),
        ("IPv6'da broadcast var mı?", "Hayır; multicast ve anycast var."),
        ("DHCP istemci / sunucu portları?", "UDP 68 / UDP 67."),
        ("DHCPDISCOVER kaynak IP'si?", "0.0.0.0 (hedef 255.255.255.255)."),
        ("T1 ve T2 oranları?", "%50 ve %87,5."),
        ("Relay agent komutu?", "ip helper-address <DHCP-IP>."),
        ("Inside Local nedir?", "İç ağdaki cihazın RFC 1918 özel IP'si."),
        ("PAT'ı etkinleştiren anahtar kelime?", "overload."),
        ("Rogue DHCP'ye karşı switch özelliği?", "DHCP Snooping."),
        ("ARP ne işe yarar?", "Bilinen IPv4 adresinden bilinmeyen MAC adresini bulur."),
        ("ARP Request ve Reply nasıl iletilir?", "Request broadcast (FF:FF:FF:FF:FF:FF), Reply unicast."),
        ("ARP tablosunu gösteren / temizleyen komut?", "arp -a / arp -d (hepsi: arp -d *)."),
        ("IPv6'da ARP yerine ne kullanılır?", "ICMPv6 Neighbor Discovery: NS (Tip 135) ve NA (Tip 136)."),
        ("Uzak ağa giden pakette ARP kimin için yapılır?", "Default gateway'in (router LAN arayüzünün) MAC adresi için."),
        ("Uzak ağa giden çerçevede hedef MAC ve hedef IP?", "Hedef MAC = router; hedef IP = uzak cihaz (değişmez)."),
        ("Router her pakette TTL'yi ne yapar?", "1 azaltır; 0 olursa paketi düşürür."),
        ("Longest Prefix Match?", "Hedefe uyan en spesifik (en uzun maskeli) rota seçilir."),
        ("show ip route'ta C, L, S, S*?", "Bağlı ağ · arayüzün /32 IP'si · statik rota · varsayılan rota 0.0.0.0/0."),
        ("Broadcast domain'i hangi cihaz böler?", "Router (switch sadece collision domain'i böler)."),
        ("ARP spoofing'e karşı switch özellikleri?", "Dynamic ARP Inspection (DAI) ve DHCP Snooping."),
        ("Statik rota komutu?", "ip route <hedef ağ> <maske> <next-hop IP>."),
        ("Soket nedir?", "IP adresi + port numarası."),
        ("TCP'yi güvenilir yapan üç şey?", "Sıra numarası, ACK, tekrar iletim."),
        ("UDP nerelerde kullanılır?", "VoIP, video akışı, çevrimiçi oyun, DNS."),
        ("Bilinen port aralığı?", "0–1023."),
        ("Dinamik port aralığı?", "49152–65535."),
        ("URL ile URN farkı?", "URL konumu ve erişim yolunu, URN yalnız adı belirtir."),
        ("FTP portları?", "21 kontrol, 20 veri."),
        ("SMTP, POP3, IMAP4 portları?", "25, 110, 143."),
        ("SSH ve Telnet portları?", "22 (şifreli) ve 23 (düz metin)."),
        ("POP3 ile IMAP4 farkı?", "POP3 indirir ve sunucudan siler; IMAP4 sunucuda tutup eşitler."),
        ("AAAA kaydı neyi gösterir?", "Alan adının IPv6 adresini."),
        ("ping hangi ICMP mesajlarını kullanır?", "Tip 8 Echo Request, Tip 0 Echo Reply."),
        ("8.8.8.8 yanıtlı, google.com yanıtsız: sorun?", "DNS."),
        ("tracert routerları nasıl bulur?", "TTL'yi 1'den başlayarak artırır; her router Time Exceeded döndürür."),
        ("169.254.x.x adresi ne anlatır?", "APIPA: DHCP'den adres alınamamış."),
        ("ping -t nasıl durdurulur?", "Ctrl+C."),
    ],
}

QUESTIONS = [
    {"week": "ag-h1", "q": "100 Mbps fiber hattı olan bir ofiste yoğun saatlerde fiilen 65 Mbps ölçülüyor. 65 Mbps değeri neyi ifade eder?",
     "options": ["Bandwidth (kuramsal bant genişliği)", "Throughput (gerçek aktarım hızı)", "Latency (gecikme süresi)", "Jitter (gecikme değişkenliği)"], "answer": 1,
     "explain": "Bandwidth teorik maksimumdur (100 Mbps); belirli anda fiilen aktarılan gerçek hız **throughput**'tur."},
    {"week": "ag-h1", "q": "Aşağıdakilerden hangisi bir 'ara cihaz' (intermediary device) DEĞİLDİR?",
     "options": ["Switch", "Router", "Firewall", "IP kamera"], "answer": 3,
     "explain": "IP kamera bir **uç cihazdır**. Ara cihazlar: switch, router, wireless access point, firewall."},
    {"week": "ag-h1", "q": "Binaya yeni kablo çekilmeden, var olan telefon hattı üzerinden internet verilecek. Hangi teknoloji kullanılır?",
     "options": ["FTTH", "Kablo TV interneti", "VDSL", "Uydu"], "answer": 2,
     "explain": "**DSL** ailesi bakır telefon hattının konuşmada kullanılmayan yüksek frekanslarını kullanır. FTTH yeni fiber ister."},
    {"week": "ag-h1", "q": "20 kişilik büroda iki çalışan torrent indirirken VoIP görüşmeleri kesiliyor. Hattı büyütmeden uygulanacak çözüm hangisidir?",
     "options": ["P2P'yi kısıtlayıp VoIP'e QoS önceliği vermek", "Bütün bilgisayarlara statik IP adresi vermek", "VoIP telefonları 5 GHz Wi-Fi ağına taşımak", "Binadaki ağ kablolarını Cat6 ile değiştirmek"], "answer": 0,
     "explain": "İki çalışanın torrent trafiği ev tipi router'ı boğdu, throughput 15 Mbps'e düştü. P2P kısıtlandı, QoS kuralları tanımlandı, kurumsal L2 switch'e geçildi."},
    {"week": "ag-h2", "q": "2,4 GHz'te yan yana üç erişim noktası kurulacak. İlk ikisi 1 ve 6. kanalda; üçüncüsü çakışmaması için hangi kanala alınmalıdır?",
     "options": ["11", "9", "8", "3"], "answer": 0,
     "explain": "Çakışmayan üçlü **1, 6, 11**'dir. 8 ve 9, 6. kanalla örtüşür."},
    {"week": "ag-h2", "q": "\"SSID yayınını kapattım, artık ağım güvende\" diyen birine verilecek en doğru yanıt hangisidir?",
     "options": ["Doğru, adı görünmeyen ağa hiçbir cihaz bağlanamaz", "Doğru, ama bunun için WEP şifreleme de açılmalıdır", "Yanlış, SSID kapatılınca ağ şifresi de devre dışı kalır", "Ağ adı dinlenerek yine bulunur, WPA2/WPA3 şarttır"], "answer": 3,
     "explain": "İstemciler bağlanırken SSID'yi açıkta yollar; gizlemek **güvenlik sağlamaz**. WEP kırılmıştır, WPS kapatılmalıdır."},
    {"week": "ag-h2", "q": "Kafede müşterilerin birbirinin cihazına erişmesini engellemek için erişim noktasında hangi özellik açılmalıdır?",
     "options": ["MAC adresi filtreleme", "SSID yayınını gizleme", "AP Client Isolation", "WPS ile eşleştirme"], "answer": 2,
     "explain": "Vaka çözümü: WPA2-AES şifreleme + **Client Isolation** + personel için ayrı VLAN/SSID."},
    {"week": "ag-h2", "q": "Eski dizüstü yalnız 2,4 GHz destekliyor. Hangi standartta yayın yapan erişim noktasını hiç göremez?",
     "options": ["802.11n", "802.11ac", "802.11ax", "802.11g"], "answer": 1,
     "explain": "**802.11ac (Wi-Fi 5) yalnız 5 GHz**'te çalışır; n ve ax iki bandı da destekler, g 2,4 GHz'tir."},
    {"week": "ag-h2", "q": "Bluetooth hangi IEEE standardı ve ağ türüyle ilişkilidir?",
     "options": ["802.11 – WLAN", "802.15.1 – PAN", "802.3 – LAN", "802.16 – MAN"], "answer": 1,
     "explain": "Bluetooth IEEE 802.15.1, kişisel alan ağı (PAN); düşük güç, eşleştirme (pairing)."},
    {"week": "ag-h3", "q": "Tarayıcıdan çıkan veriye taşıma katmanında ne eklenir ve ortaya çıkan birime ne denir?",
     "options": ["Port numaraları, segment", "IP adresleri, paket", "MAC adresleri, çerçeve", "FCS alanı, çerçeve"], "answer": 0,
     "explain": "L4'te kaynak ve hedef port numaralarını içeren TCP/UDP başlığı eklenir → **Segment**."},
    {"week": "ag-h3", "q": "Veri bağlantısı katmanında çerçeveye eklenen ve hata kontrolü sağlayan kuyruk alanı hangisidir?",
     "options": ["TTL", "SFD", "FCS", "EtherType"], "answer": 2,
     "explain": "Çerçeve = MAC başlığı + paket + **FCS** (Frame Check Sequence, CRC-32 ile hata saptar)."},
    {"week": "ag-h3", "q": "OSI modelinin Oturum, Sunum ve Uygulama katmanları TCP/IP modelinde hangi katmana karşılık gelir?",
     "options": ["Taşıma katmanı", "İnternet katmanı", "Ağ erişim katmanı", "Uygulama katmanı"], "answer": 3,
     "explain": "OSI 5-6-7 → TCP/IP Uygulama · OSI 4 → Taşıma · OSI 3 → İnternet · OSI 1-2 → Ağ Erişimi."},
    {"week": "ag-h3", "q": "Packet Tracer PDU uygulamasında PC1'den Server1'e HTTP isteği giderken TCP başlığındaki hedef port hangisidir?",
     "options": ["1025", "443", "53", "80"], "answer": 3,
     "explain": "Kaynak port rastgele istemci portu (1025), **hedef port 80 (HTTP varsayılan)**."},
    {"week": "ag-h3", "q": "Packet Tracer'da çerçeve switch'e ulaştığında PDU penceresinde yalnız L1 ve L2 dolu görünür. Neden?",
     "options": ["Switch üst katman verisini çerçeveden sildiği için", "Switch iletim kararını MAC adresine bakarak verdiği için", "Çerçevede henüz IP başlığı bulunmadığı için", "Simülasyon üst katmanları ancak routerda hesapladığı için"], "answer": 1,
     "explain": "L2 switch IP ve port bilgisini **okumaz**; veri çerçevenin içinde olduğu gibi durur."},
    {"week": "ag-h3", "q": "Otomotiv fabrikasında robotların elektromanyetik paraziti nedeniyle UTP bağlantıları kopuyordu. Uygulanan mühendislik çözümü neydi?",
     "options": ["Bütün hattı kablosuza taşımak", "Kabloları Cat6 UTP ile yenilemek", "Kritik omurgayı fibere çevirmek", "Omurgaya ek bir switch koymak"], "answer": 2,
     "explain": "Fiber ışık kullanır; manyetik alanlar ışığı bükemez → EMI %100 engellendi."},
    {"week": "ag-h3", "q": "Alıcı cihazda dekapsülleme sırasında veri bağlantısı katmanında hangi kontrol yapılır?",
     "options": ["Hedef MAC'in kendisine ait olup olmadığı", "Hedef portun açık bir servise ait olup olmadığı", "Hedef IP'nin yerel ağda olup olmadığı", "TTL değerinin sıfırlanıp sıfırlanmadığı"], "answer": 0,
     "explain": "L2'de hedef MAC kendi MAC'iyle eşleşirse çerçeve başlığı ve FCS sökülür, paket L3'e iletilir. Eşleşmezse paket düşürülür."},
    {"week": "ag-h3", "q": "Fiziksel ve veri bağlantısı katmanı standartlarını (802.3 Ethernet, 802.11 Wi‑Fi) yazan kuruluş hangisidir?",
     "options": ["IANA", "IEEE", "IETF", "ISO"], "answer": 1,
     "explain": "IEEE donanım kurallarını yazar; IANA/ICANN adresleme ve DNS; ISO/ITU-T OSI modelini tanımlar."},
    {"week": "ag-h4", "q": "Ethernet II çerçevesinin minimum boyutu (preamble/SFD hariç) kaç bayttır?",
     "options": ["46", "60", "64", "1518"], "answer": 2,
     "explain": "6 (hedef MAC) + 6 (kaynak MAC) + 2 (EtherType) + 46 (min payload) + 4 (FCS) = **64 bayt**. Maksimum 1518."},
    {"week": "ag-h4", "q": "Bir Ethernet çerçevesinde taşınacak veri 20 bayt ise kaç bayt padding eklenir?",
     "options": ["26", "0", "20", "44"], "answer": 0,
     "explain": "Minimum payload 46 bayt; 46 − 20 = **26 bayt padding**."},
    {"week": "ag-h4", "q": "EtherType alanında 0x0806 değeri neyi belirtir?",
     "options": ["IPv4", "IPv6", "VLAN", "ARP"], "answer": 3,
     "explain": "0x0800 IPv4 · **0x0806 ARP** · 0x86DD IPv6."},
    {"week": "ag-h4", "q": "00:60:2F:AA:BB:CC adresine bakarak cihazın hangi bilgisine ulaşılabilir?",
     "options": ["00:60:2F kısmından üreticisine", "AA:BB:CC kısmından üreticisine", "00:60 kısmından bulunduğu ağa", "BB:CC kısmından alt ağ maskesine"], "answer": 0,
     "explain": "48 bitin **ilk 24 biti OUI**'dir ve üreticiyi gösterir. MAC adresi cihazın ağını söylemez."},
    {"week": "ag-h4", "q": "Switch, dinamik MAC tablosuna hangi bilgiyi yazar?",
     "options": ["Hedef MAC adresi ile çıkış portunu", "Kaynak IP adresi ile giriş portunu", "Kaynak MAC adresi ile giriş portunu", "Hedef IP adresi ile VLAN numarasını"], "answer": 2,
     "explain": "Öğrenme: gelen çerçevenin **kaynak MAC**'i ve giriş portu tabloya yazılır. Tablo IP değil MAC–port eşleşmesi tutar."},
    {"week": "ag-h4", "q": "PC-A, PC-B'ye ilk kez çerçeve gönderiyor ve switch PC-B'nin MAC'ini henüz bilmiyor. Switch ne yapar?",
     "options": ["Çerçeveyi atar ve göndericiden tekrar ister", "Geldiği port dışındaki portlara yollar", "Çerçeveyi varsayılan ağ geçidine yönlendirir", "Hedef için kendisi bir ARP isteği yayınlar"], "answer": 1,
     "explain": "Adım 1: ÖĞREN (Kaynak …:01 → Fa0/1), KARAR (hedef …:02 yok → Flood). Flood geldiği porta geri gönderilmez."},
    {"week": "ag-h4", "q": "5 portlu bir switch'te 1–3. portlar VLAN 10'a, 4–5. portlar VLAN 20'ye alınırsa kaç yayın alanı (broadcast domain) olur?",
     "options": ["1", "3", "5", "2"], "answer": 3,
     "explain": "Her **VLAN ayrı bir yayın alanıdır**. VLAN ayrılmasaydı 1 olurdu; 5 ise çarpışma alanı sayısıdır."},
    {"week": "ag-h4", "q": "Çerçevenin tamamını alıp FCS denetimi yaparak hatalı çerçeveleri iletmeden atan switch iletim yöntemi hangisidir?",
     "options": ["Cut-through", "Fragment-free switching", "Store-and-forward", "Fast-forward"], "answer": 2,
     "explain": "Store-and-forward hata kontrolü yapar ama gecikme alma süresine bağlıdır; cut-through düşük gecikmeli ama hatalı çerçeveyi iletebilir."},
    {"week": "ag-h4", "q": "Port Security'de 'switchport port-security violation shutdown' yapılandırılmış bir porta izinsiz MAC'li cihaz bağlanırsa port ne olur?",
     "options": ["err-disabled olur, trafik tamamen kesilir", "Yalnız günlüğe uyarı düşer, trafik sürer", "Port kendiliğinden VLAN 1'e aktarılır", "İzinsiz cihaz engellenir, port açık kalır"], "answer": 0,
     "explain": "İhlalde port err-disabled olur; izinli cihaza dönüp `shutdown` + `no shutdown` ile geri alınır."},
    {"week": "ag-h4", "q": "PC-A ile PC-B arasında bir router var. PC-A'dan çıkan çerçeve routerı geçtikten sonra hangi alanlar değişmiştir?",
     "options": ["Kaynak ve hedef IP", "Yalnız hedef IP", "Kaynak ve hedef port", "Kaynak ve hedef MAC"], "answer": 3,
     "explain": "Her atlamada çerçeve yeniden kurulur: MAC A → R1, sonra R1 → MAC B. **IP adresleri uçtan uca aynı kalır** (NAT yoksa)."},
    {"week": "ag-h4", "q": "PC-A, aynı ağdaki 192.168.1.11'e ping atmadan önce simülasyonda neden ARP mesajı görülür?",
     "options": ["Hedefin IP adresini DHCP'den alacağı için", "Hedef IP'nin MAC adresini bilmediği için", "Hedefin adını DNS'ten çözeceği için", "Varsayılan ağ geçidini arayacağı için"], "answer": 1,
     "explain": "PC-A hedefin MAC'ini bilmez → 'Kimde?' ARP Request (broadcast) → PC-B ARP Reply → sonra ICMP Echo Request."},
    {"week": "ag-h5", "q": "Aşağıdakilerden hangisi RFC 1918 özel (private) IP aralığında DEĞİLDİR?",
     "options": ["10.20.30.40", "172.20.1.1", "192.168.50.5", "172.32.1.1"], "answer": 3,
     "explain": "B sınıfı özel blok 172.16.0.0–**172.31**.255.255'tir. 172.32.1.1 bu aralığın dışındadır (public)."},
    {"week": "ag-h5", "q": "Bir Windows bilgisayar DHCP sunucusuna ulaşamazsa kendisine hangi aralıktan adres atar?",
     "options": ["127.0.0.0/8", "192.168.0.0/16", "169.254.0.0/16", "0.0.0.0/0"], "answer": 2,
     "explain": "APIPA / link-local: 169.254.0.0/16. 127.0.0.1 loopback'tir."},
    {"week": "ag-h5", "q": "192.168.1.0/24, dört eşit alt ağa bölünecek. Maske ve alt ağ başına host sayısı ne olur?",
     "options": ["255.255.255.192 ve 64", "255.255.255.192 ve 62", "255.255.255.128 ve 126", "255.255.255.224 ve 30"], "answer": 1,
     "explain": "2ⁿ = 4 → n = 2 bit ödünç → /26 = 255.255.255.192; h = 6 → 2⁶ − 2 = **62** (ağ ve broadcast adresleri çıkarılır)."},
    {"week": "ag-h5", "q": "192.168.1.0/24'ün /26 ile bölünmesinde 2. alt ağın (192.168.1.64) broadcast adresi nedir?",
     "options": ["192.168.1.127", "192.168.1.126", "192.168.1.128", "192.168.1.191"], "answer": 0,
     "explain": "Blok 64: 2. alt ağ .64–.127 → ilk host .65, son host .126, **broadcast .127**."},
    {"week": "ag-h5", "q": "IP adresi 192.168.1.130, maske 255.255.255.0 ise AND işlemi sonucu ağ adresi nedir?",
     "options": ["192.168.1.0", "192.168.1.128", "192.168.1.130", "192.168.0.0"], "answer": 0,
     "explain": "Son oktet: 10000010 AND 00000000 = 0 → **192.168.1.0** (slayttaki AND örneği)."},
    {"week": "ag-h5", "q": "Muhasebe PC'sine 172.16.10.15 IP'si /24 yerine yanlışlıkla 255.255.0.0 maskesiyle girildi. Sunucu 172.16.20.50'ye neden erişilemedi?",
     "options": ["Sunucu ile aynı IP adresini kullandığı için", "Sunucuyu yerel sanıp gateway'e göndermediği için", "Gateway yanlış maskeyi görüp paketi attığı için", "DNS sunucu adını yanlış adrese çevirdiği için"], "answer": 1,
     "explain": "/16 ile her iki adresin AND sonucu 172.16.0.0 çıktı → yerel sanıldı. /24 ile 172.16.10.0 ≠ 172.16.20.0 → router'a yönlendirilir."},
    {"week": "ag-h5", "q": "2001:0db8:0000:0000:0008:0800:200c:417a adresinin kurallara uygun en kısa yazımı hangisidir?",
     "options": ["2001:db8::8:8:200c:417a", "2001:db8:0::8:800::417a", "2001:db8::0008:800:200c:417a", "2001:db8::8:800:200c:417a"], "answer": 3,
     "explain": "Kural 1: baştaki sıfırlar atılır (0db8→db8, 0008→8, 0800→800 — sondaki sıfırlar atılamaz). Kural 2: ardışık sıfır hekstetleri bir kez '::'."},
    {"week": "ag-h5", "q": "IPv6 için hangisi YANLIŞTIR?",
     "options": ["Adresleri 128 bit uzunluğundadır", "Adreste `::` en çok bir kez kullanılır", "Yayın için broadcast adresi kullanır", "Sekiz hekstetle yazılır"], "answer": 2,
     "explain": "IPv6'da **broadcast tamamen kaldırılmıştır**; yerine multicast ve anycast vardır."},
    {"week": "ag-h5", "q": "500 abone aynı canlı maçı izliyor; sunucu akışı bir kez yolluyor, ağ yalnız isteyenlere çoğaltıyor. Bu hangi iletim türüdür?",
     "options": ["Unicast", "Multicast", "Broadcast", "Anycast"], "answer": 1,
     "explain": "**Multicast** gruba üye olanlara ulaşır (D sınıfı adresler). Broadcast ilgisiz cihazlara da giderdi."},
    {"week": "ag-h5", "q": "5 host biti kalan bir alt ağda kaç kullanılabilir host adresi vardır?",
     "options": ["30", "32", "31", "62"], "answer": 0,
     "explain": "2⁵ − 2 = 32 − 2 = **30** (/27)."},
    {"week": "ag-h6", "q": "DORA sürecinin doğru sırası hangisidir?",
     "options": ["Discover, Request, Offer, Ack", "Offer, Discover, Request, Ack", "Request, Offer, Discover, Ack", "Discover, Offer, Request, Ack"], "answer": 3,
     "explain": "Discover (istemci broadcast) → Offer (sunucu teklif) → Request (istemci broadcast kabul) → Ack (sunucu onay)."},
    {"week": "ag-h6", "q": "DHCPDISCOVER mesajında kaynak ve hedef IP adresleri nedir?",
     "options": ["192.168.1.1 → 192.168.1.255", "169.254.1.1 → 0.0.0.0", "0.0.0.0 → 255.255.255.255", "127.0.0.1 → 255.255.255.255"], "answer": 2,
     "explain": "İstemcinin henüz IP'si olmadığı için kaynak 0.0.0.0; hedef yerel broadcast 255.255.255.255; port 68 → 67."},
    {"week": "ag-h6", "q": "DHCP istemcisi kiralama süresinin %50'si dolduğunda ne yapar?",
     "options": ["Herhangi bir sunucuya broadcast isteği yollar", "Adresi hemen bırakıp yeniden Discover başlatır", "Süre tamamen dolana kadar hiçbir şey yapmaz", "Kiralayan sunucuya unicast yenileme isteği yollar"], "answer": 3,
     "explain": "T1 (%50) → unicast yenileme; T2 (%87,5) → broadcast rebinding; %100 → IP düşer, DORA baştan."},
    {"week": "ag-h6", "q": "DHCP sunucusu 10.0.0.5, istemciler routerın öbür tarafındaki alt ağda. İstemci tarafındaki arayüze hangi komut yazılır?",
     "options": ["`ip default-gateway 10.0.0.5`", "`ip dhcp excluded-address 10.0.0.5`", "`ip helper-address 10.0.0.5`", "`ip nat inside source 10.0.0.5`"], "answer": 2,
     "explain": "Router broadcast'i geçirmez; **helper-address** DHCP isteğini unicast olarak sunucuya aktarır (relay)."},
    {"week": "ag-h6", "q": "İç ağdaki cihazın kendi lokal ağındaki RFC 1918 özel IP adresine NAT terminolojisinde ne denir?",
     "options": ["Inside Global", "Inside Local", "Outside Local", "Outside Global"], "answer": 1,
     "explain": "Inside Local: iç cihazın özel IP'si (192.168.1.10). Inside Global: dışarıya çıkarken dönüştüğü public IP (203.0.113.1)."},
    {"week": "ag-h6", "q": "Binlerce iç cihazı TEK bir public IP üzerinden, kaynak port numaralarını değiştirerek internete çıkaran yöntem hangisidir?",
     "options": ["PAT (NAT overload)", "Statik NAT (bire bir)", "Dinamik NAT (havuz)", "DHCP relay (aktarma)"], "answer": 0,
     "explain": "PAT soket çifti (IP + port) ile cihazları ayırır; internetin %99'u bunu kullanır; teorik sınır 65.535 port."},
    {"week": "ag-h6", "q": "Şirket içindeki web sunucusunun dışarıdan sürekli erişilebilir olması için en uygun NAT türü hangisidir?",
     "options": ["Statik NAT", "PAT", "Dinamik NAT", "NAT64"], "answer": 0,
     "explain": "Statik NAT 1:1 kalıcı eşleme yapar, dışarıdan başlatılan erişime izin verir: `ip nat inside source static 192.168.10.254 203.0.113.10`."},
    {"week": "ag-h6", "q": "`ip nat inside source list 1 interface g0/0/1 overload` komutunun sonundaki `overload` neyi sağlar?",
     "options": ["Her cihaza havuzdan ayrı bir genel IP verilmesini", "Dışarıdaki istemcilerin içeriye bağlanabilmesini", "Cihazların tek IP'yi portlarla paylaşmasını", "Hattın dolduğunda trafiğin yedeğe aktarılmasını"], "answer": 2,
     "explain": "`overload` **PAT**'ı (M:1) açar: bağlantılar kaynak port numarasıyla ayırt edilir."},
    {"week": "ag-h6", "q": "Çağrı merkezinde bazı PC'lerin 192.168.0.x adresi alıp internete çıkamamasının nedeni ve switch tarafındaki çözüm hangisidir?",
     "options": ["Adresler çakışıyor; bütün IP'ler elle verilir", "Yayın fırtınası var; switch'te STP etkinleştirilir", "PAT portları tükendi; statik NAT tanımlanır", "Ağda sahte DHCP sunucusu var; DHCP Snooping açılır"], "answer": 3,
     "explain": "Çalışanın getirdiği modem sahte DHCP olarak hatalı gateway dağıttı. Access switch'lerde DHCP Snooping yetkisiz DHCP yanıtlarını engeller."},
    {"week": "ag-h6", "q": "Router üzerinde hangi MAC adresine hangi IP'nin kiralandığını gösteren komut hangisidir?",
     "options": ["`show ip nat translations`", "`show ip dhcp binding`", "`show mac address-table`", "`ipconfig /all`"], "answer": 1,
     "explain": "`show ip dhcp binding` kiralama tablosunu gösterir. `show ip nat translations` NAT tablosudur."},
    {"week": "ag-h6", "q": "Bir istemcide default gateway tanımlanmamışsa ne olur?",
     "options": ["Hiçbir cihazla haberleşemez, IP'si silinir", "Yerel ağda haberleşir, internete çıkamaz", "İnternete çıkar, yerel ağı göremez", "Kendine 169.254.x.x aralığından adres verir"], "answer": 1,
     "explain": "Gateway eksikliği riski: cihaz yerel ağda kusursuz haberleşir ama farklı ağlara/internete ASLA çıkamaz."},
    # ───────────────────────── 7. Hafta · ARP ve Routing ─────────────────────────
    {"week": "ag-h7", "q": "Dizüstünü evden ofise götürdün. Ağ kartının MAC adresi ile IP adresinden hangisi değişir?",
     "options": ["Yalnız IP adresi", "Yalnız MAC adresi", "İkisi de değişir", "İkisi de aynı kalır"], "answer": 0,
     "explain": "MAC karta aittir ve **yer değiştirince aynı kalır**; IP bulunulan ağa göre verilir."},
    {"week": "ag-h7", "q": "Paketin kaynaktan nihai hedefe (end-to-end) ulaşmasını sağlayan adres ile yerel segmentte hop-by-hop teslimi sağlayan adres sırasıyla hangisidir?",
     "options": ["MAC – IP", "Port – IP", "IP – MAC", "MAC – Port"], "answer": 2,
     "explain": "Katman 3 IP uçtan uca, Katman 2 MAC yerel segmentte cihazdan cihaza teslimat yapar."},
    {"week": "ag-h7", "q": "PC, 192.168.1.20'ye paket gönderecek ama çerçevenin hedef MAC alanını dolduramıyor. Hangi protokolü kullanır?",
     "options": ["DNS", "DHCP", "ICMP", "ARP"], "answer": 3,
     "explain": "**ARP**: bilinen IP → bilinmeyen MAC. DNS ad → IP, DHCP ise otomatik IP içindir."},
    {"week": "ag-h7", "q": "ARP Request herkese gittiği hâlde ARP Reply neden yalnız bir cihaza gider?",
     "options": ["Yanıt switch tarafından filtrelenip tek porta verildiği için", "Yanıt gateway üzerinden geri yönlendirildiği için", "ARP Reply bir TCP bağlantısı üzerinden taşındığı için", "Yanıtlayan, soranın MAC'ini istekten öğrendiği için"], "answer": 3,
     "explain": "Request **broadcast**, Reply **unicast**. İsteğin içinde soranın MAC ve IP adresi vardır."},
    {"week": "ag-h7", "q": "ARP Request çerçevesinin hedef MAC adresi nedir?",
     "options": ["00:00:00:00:00:00", "FF:FF:FF:FF:FF:FF", "Router'ın MAC adresi", "01:00:5E:00:00:01"], "answer": 1,
     "explain": "Broadcast MAC adresi FF:FF:FF:FF:FF:FF'tir; aynı yayın etki alanındaki tüm cihazlar alır."},
    {"week": "ag-h7", "q": "Windows komut satırında ARP tablosunu görüntülemek için hangi komut kullanılır?",
     "options": ["`arp -d`", "`show ip route`", "`arp -a`", "`ipconfig /arp`"], "answer": 2,
     "explain": "arp -a görüntüler, arp -d siler/temizler (arp -d * hepsini). Öğrenilen eşleşmeler RAM'deki ARP cache'te belirli süre tutulur."},
    {"week": "ag-h7", "q": "IPv6 ağlarında ARP'nin yerini alan mekanizma hangisidir?",
     "options": ["ICMPv6 Neighbor Discovery", "DHCPv6 Prefix Delegation", "IPv6 Broadcast Resolution", "Reverse ARP version 6"], "answer": 0,
     "explain": "IPv6'da broadcast yoktur. Neighbor Solicitation (Tip 135) ARP Request'in, Neighbor Advertisement (Tip 136) ARP Reply'ın karşılığıdır."},
    {"week": "ag-h7", "q": "IPv4'teki ARP Request mesajının IPv6'daki karşılığı ve ICMPv6 tip numarası hangisidir?",
     "options": ["Neighbor Advertisement – 136", "Neighbor Solicitation – 135", "Router Solicitation – 133", "Router Advertisement – 134"], "answer": 1,
     "explain": "NS Tip 135 = ARP Request karşılığı (solicited-node multicast'e gider). NA Tip 136 = ARP Reply karşılığı (unicast)."},
    {"week": "ag-h7", "q": "IPv6 Neighbor Solicitation mesajı broadcast yerine nereye gönderilir?",
     "options": ["Bütün düğümlerin broadcast adresine", "Yerel routerın unicast adresine", "Solicited-node multicast adresine", "DNS sunucusunun anycast adresine"], "answer": 2,
     "explain": "IPv6 tüm cihazları rahatsız eden broadcast yerine yalnızca ilgili cihazın dinlediği solicited-node multicast grubunu kullanır."},
    {"week": "ag-h7", "q": "192.168.1.10/24 adresli PC, 8.8.8.8 adresine ping atıyor. PC hangi IP için ARP isteği yapar?",
     "options": ["192.168.1.1 (ağ geçidi)", "8.8.8.8 (hedef sunucu)", "192.168.1.255 (yayın adresi)", "192.168.1.10 (kendisi)"], "answer": 0,
     "explain": "AND işlemi hedefin uzak ağda olduğunu gösterir. ARP hedef için DEĞİL, router'ın LAN arayüz MAC'i (default gateway) için yapılır."},
    {"week": "ag-h7", "q": "Uzak ağdaki bir sunucuya giden çerçeve PC'den çıkarken hedef MAC ve hedef IP alanlarında ne yazar?",
     "options": ["Hedef MAC: sunucu · Hedef IP: router", "Hedef MAC: router · Hedef IP: router", "Hedef MAC: sunucu · Hedef IP: sunucu", "Hedef MAC: router · Hedef IP: sunucu"], "answer": 3,
     "explain": "Çerçevenin hedef MAC'ine router MAC yazılır, fakat hedef IP değişmez (uçtan uca hedef sunucudur)."},
    {"week": "ag-h7", "q": "Kaynak cihaz hedefin aynı yerel ağda olup olmadığına nasıl karar verir?",
     "options": ["Hedef IP'yi DNS sunucusuna sorup ağını öğrenir", "Hedef IP'yi maskesiyle AND'leyip karşılaştırır", "Hedef MAC adresinin ilk 24 bitini karşılaştırır", "Hedefe ping atıp dönen TTL değerine bakar"], "answer": 1,
     "explain": "AND sonucu ağ adresi kendi ağıyla aynıysa yerel (ARP hedefe), farklıysa uzak (ARP gateway'e) iletişim yapılır."},
    {"week": "ag-h7", "q": "Router'ın paket iletim adımlarının doğru sırası hangisidir?",
     "options": ["Rotayı bul, çerçeveyi aç, TTL'yi azalt, yeniden çerçevele", "TTL'yi azalt, yeniden çerçevele, rotayı bul, çerçeveyi aç", "Çerçeveyi aç, yeniden çerçevele, TTL'yi azalt, rotayı bul", "Çerçeveyi aç, TTL'yi azalt, rotayı bul, yeniden çerçevele"], "answer": 3,
     "explain": "1) Çerçeveyi al, FCS denetle, L2 başlığını sök · 2) hedef IP'ye bak, TTL'yi 1 azalt · 3) longest prefix match ile rota bul · 4) yeni MAC'lerle kapsülleyip ilet."},
    {"week": "ag-h7", "q": "TTL değeri 1 olan bir paket router'a ulaştığında ne olur?",
     "options": ["TTL 0'a düşer ama paket son kez iletilir", "TTL 255'e yenilenip paket iletilir", "TTL 0'a düşer ve paket atılır", "TTL olduğu gibi kalır, paket iletilir"], "answer": 2,
     "explain": "Router TTL'yi 1 azaltır; TTL 0 olursa paket düşürülür. Bu, döngüdeki paketlerin sonsuza dek dolaşmasını önler."},
    {"week": "ag-h7", "q": "Routing table'da 10.1.0.0/16 ve 10.1.5.0/24 rotaları var. 10.1.5.20 hedefli paket hangi rotayı kullanır?",
     "options": ["10.1.5.0/24, ön eki daha uzun olduğu için", "10.1.0.0/16, daha çok adresi kapsadığı için", "10.1.0.0/16, tabloda önce yazıldığı için", "İkisi de, trafik ikiye bölündüğü için"], "answer": 0,
     "explain": "Longest Prefix Match: ikisi de eşleşir ama /24 daha uzun (daha spesifik) prefix'tir, o seçilir."},
    {"week": "ag-h7", "q": "`show ip route` çıktısında elle `ip route ...` komutuyla yazılmış rotanın kodu nedir?",
     "options": ["C", "S", "L", "O"], "answer": 1,
     "explain": "S = Static. C doğrudan bağlı, L arayüzün kendi /32 IP'si, O OSPF, D EIGRP ile öğrenilmiş rotadır."},
    {"week": "ag-h7", "q": "Routing table'daki \"L\" kodlu satır neyi gösterir?",
     "options": ["Elle yazılmış uzak ağ rotasını", "Son çare olarak kullanılan rotayı", "Arayüze doğrudan bağlı ağın tamamını", "Routerın kendi arayüz adresini (/32)"], "answer": 3,
     "explain": "L (Local): arayüzün kendi IP'si /32 olarak. Aynı arayüzün bağlı olduğu ağın tamamı ise C (Directly Connected) satırıdır."},
    {"week": "ag-h7", "q": "Bilinmeyen tüm dış trafik için kullanılan \"Gateway of Last Resort\" hangi rotadır?",
     "options": ["C 192.168.1.0/24", "L 192.168.1.1/32", "S* 0.0.0.0/0", "S 255.255.255.255/32"], "answer": 2,
     "explain": "Varsayılan rota (default route) S* 0.0.0.0/0: tabloda daha spesifik eşleşme yoksa paket buraya gönderilir."},
    {"week": "ag-h7", "q": "Aşağıdakilerden hangisi broadcast domain'i (yayın etki alanını) böler?",
     "options": ["Router", "Hub", "Layer 2 switch", "Repeater"], "answer": 0,
     "explain": "Switch collision domain'i port bazında ayırır ama broadcast'leri tüm portlara iletir. Router arayüzü broadcast'i asla diğer ağa geçirmez."},
    {"week": "ag-h7", "q": "2.000 cihazı tek bir düz LAN'a koyan bir yöneticinin en önce karşılaşacağı sorun hangisidir?",
     "options": ["Yayın trafiğinin ağı boğması", "IP adreslerinin çakışması", "MAC adreslerinin yetmemesi", "DNS sorgularının engellenmesi"], "answer": 0,
     "explain": "Her ARP ve DHCP yayını bütün cihazlara gider: **broadcast storm** riski. Çözüm router veya VLAN ile bölmektir."},
    {"week": "ag-h7", "q": "Bir istemcide `arp -a` çıktısında 192.168.1.1 (gateway) karşısında router'ın değil, ağa kaçak bağlanmış bir bilgisayarın MAC adresi görülüyor. Bu hangi saldırıdır?",
     "options": ["MAC flooding", "DNS spoofing", "ARP spoofing", "DHCP starvation"], "answer": 2,
     "explain": "Saldırgan sahte ARP Reply'larla kendini router gibi tanıtıp trafiği üzerine çekmiştir (MitM)."},
    {"week": "ag-h7", "q": "ARP spoofing saldırısını engellemek için switch'lerde hangi özellikler etkinleştirilir?",
     "options": ["Port Mirroring ve Spanning Tree Protocol", "VLAN Trunking ve Port Channel", "NAT Overload ve Access List", "Dynamic ARP Inspection ve DHCP Snooping"], "answer": 3,
     "explain": "DAI sahte ARP yanıtlarını DHCP Snooping'in tuttuğu IP-MAC bağlama tablosuyla karşılaştırıp engeller; ardından ARP tabloları arp -d * ile temizlenir."},
    {"week": "ag-h7", "q": "PC0'da ilk kez `ping 192.168.1.20` yazılınca Packet Tracer'da biri ARP, biri ICMP iki paket görülüyor. ARP neden gerekti?",
     "options": ["Hedefin IP adresi henüz alınmadığı için", "Hedefin MAC adresi henüz bilinmediği için", "Ping paketinin yedeği gönderildiği için", "Switch MAC tablosunu ARP ile istediği için"], "answer": 1,
     "explain": "ARP tablosu başta boştur; ICMP çerçevesi kurulmadan önce ARP çözümlemesi yapılır. İkinci pingde ARP gerekmez."},
    {"week": "ag-h7", "q": "R1 ile R2 arası 10.0.0.0/30 (R1 = .1, R2 = .2). R1'in, R2'nin arkasındaki 192.168.20.0/24 ağına ulaşması için hangi komut yazılır?",
     "options": ["`ip route 10.0.0.2 255.255.255.0 192.168.20.0`", "`ip route 192.168.20.0 255.255.255.0 10.0.0.2`", "`ip route 192.168.20.0 255.255.255.0 10.0.0.1`", "`ip route 192.168.20.0 10.0.0.2 255.255.255.0`"], "answer": 1,
     "explain": "Söz dizimi: `ip route <hedef ağ> <maske> <next-hop>`. Next-hop, karşı routerın bağlantı IP'si 10.0.0.2'dir. R2'de dönüş için `ip route 192.168.10.0 255.255.255.0 10.0.0.1` gerekir."},
    {"week": "ag-h7", "q": "İki router arasındaki 10.0.0.0/30 bağlantısında kaç kullanılabilir host adresi vardır?",
     "options": ["2", "1", "4", "6"], "answer": 0,
     "explain": "/30 → 2 host biti → 2² − 2 = 2 (10.0.0.1 ve 10.0.0.2). Maske 255.255.255.252; noktadan noktaya bağlantılar için idealdir."},
    # ── 8. Hafta ──
    {"week": "ag-h8", "q": "Aşağıdakilerden hangisi TCP'nin özelliği DEĞİLDİR?",
     "options": ["Segmentlere sıra numarası verir", "Alındı onayı (ACK) ister", "Kaybolan veriyi tekrar iletir", "\"Best effort\" ile çalışır"], "answer": 3,
     "explain": "Best effort (onaysız, tekrar iletimsiz) çalışma **UDP**'ye aittir."},
    {"week": "ag-h8", "q": "Canlı sesli görüşmede kaybolan bir paketi yeniden göndermek neden işe yaramaz?",
     "options": ["Yeniden gönderim UDP başlığını bozup bağlantıyı koparır", "Ses paketleri port numarası taşımadığından eşleştirilemez", "Yeniden gelen ses, konuşmanın o anı geçtikten sonra ulaşır", "Alıcı aynı sıra numarasını ikinci kez kabul etmez"], "answer": 2,
     "explain": "Bu yüzden gerçek zamanlı seste **UDP** kullanılır: küçük kayıp, gecikmeden daha az rahatsız eder."},
    {"week": "ag-h8", "q": "Bir istemci web sunucusuna bağlanıyor. İstemcinin kaynak portu için en olası değer hangisidir?",
     "options": ["8080", "443", "53", "51324"], "answer": 3,
     "explain": "İstemci dinamik aralıktan (49152–65535) port seçer. 443 ve 53 bilinen, 8080 tescilli aralıktadır."},
    {"week": "ag-h8", "q": "\"192.168.1.5:1305\" ifadesi neyi gösterir?",
     "options": ["Alt ağ maskesini", "Soketi", "MAC adresini", "URN'yi"], "answer": 1,
     "explain": "IP adresi + port numarası = **soket**."},
    {"week": "ag-h8", "q": "Bir bilgisayar aynı ağdaki yazıcıya erişiyor ama hiçbir internet sitesine (IP ile bile) ulaşamıyor. İlk şüphelenilecek ayar hangisidir?",
     "options": ["Varsayılan ağ geçidi", "Yazıcının ağ portu", "Alan adı sunucusu", "Ağ kartının hızı"], "answer": 0,
     "explain": "Yerel iletişim gateway gerektirmez; uzak ağa çıkış **default gateway** üzerinden yapılır."},
    {"week": "ag-h8", "q": "https://www.example.com/author/book.html#page155 adresinde \"#page155\" hangi bileşendir?",
     "options": ["Path", "Hostname", "Fragment", "Scheme"], "answer": 2,
     "explain": "**Fragment** sayfa içindeki yeri gösterir. /author/book.html dosya yoludur."},
    {"week": "ag-h8", "q": "Tarayıcıya www.cisco.com yazıldığında ilk olarak hangi işlem gerçekleşir?",
     "options": ["Sunucuya HTTP GET isteği gönderilir", "DNS'e sitenin IP adresi sorulur", "Sunucuyla TLS anahtarı paylaşılır", "Sayfanın HTML'i ekrana çizilir"], "answer": 1,
     "explain": "IP bilinmeden sunucuya bağlanılamaz; önce **DNS sorgusu (UDP 53)**, sonra HTTP isteği yapılır."},
    {"week": "ag-h8", "q": "Port numarası 3306 hangi aralığa girer?",
     "options": ["Tescilli (registered)", "Bilinen (well-known)", "Dinamik (private/dynamic)", "Ayrılmış (reserved)"], "answer": 0,
     "explain": "1024–49151 arası **tescilli** portlardır."},
    {"week": "ag-h8", "q": "Yalnızca kaynağın adını belirten, nerede olduğunu söylemeyen tanımlayıcı hangisidir (örn. ISBN)?",
     "options": ["URL", "DNS", "Soket", "URN"], "answer": 3,
     "explain": "**URN** adı, **URL** konumu tanımlar; ikisi de URI'dır."},
    {"week": "ag-h8", "q": "\"IP paketi doğru binaya getirir\" benzetmesinde doğru daireyi bulan nedir?",
     "options": ["MAC adresi", "Yönlendirme tablosu", "Port numarası", "Alt ağ maskesi"], "answer": 2,
     "explain": "Cihazdaki doğru uygulamayı taşıma katmanındaki **port numarası** belirler."},
    # ── 9. Hafta ──
    {"week": "ag-h9", "q": "ping 8.8.8.8 başarılı, ping www.google.com \"ana bilgisayar bulunamadı\" hatası veriyor. Sorun nerededir?",
     "options": ["DNS", "Ağ kartı", "Default gateway", "TCP/IP yığını"], "answer": 0,
     "explain": "IP ile internete çıkılabiliyor; yalnız **ad çözümleme** başarısız."},
    {"week": "ag-h9", "q": "Aşamalı ağ testinde doğru sıra hangisidir?",
     "options": ["Gateway, 127.0.0.1, 8.8.8.8, yerel IP", "8.8.8.8, gateway, yerel IP, 127.0.0.1", "Yerel IP, 8.8.8.8, 127.0.0.1, gateway", "127.0.0.1, yerel IP, gateway, 8.8.8.8"], "answer": 3,
     "explain": "İçeriden dışarıya: 127.0.0.1 → yerel IP → gateway → uzak sunucu/DNS."},
    {"week": "ag-h9", "q": "E-postaların telefon ve bilgisayarda eşzamanlı görünmesi isteniyor. Hangi protokol seçilmelidir?",
     "options": ["SMTP", "IMAP4", "POP3", "FTP"], "answer": 1,
     "explain": "**IMAP4** postaları sunucuda tutup eşitler; POP3 indirir ve varsayılan olarak sunucudan siler."},
    {"week": "ag-h9", "q": "PC'nin IP adresi 169.254.10.7 görünüyor. Ne olmuştur ve ilk adım nedir?",
     "options": ["DNS yanıt vermemiş; tarayıcı değiştirilir", "IP elle girilmiş; MAC adresi değiştirilir", "DHCP yanıt vermemiş; IP yenilenir", "Bağlantı normal; bir şey yapılmaz"], "answer": 2,
     "explain": "169.254.x.x **APIPA** adresidir. Laboratuvar 17.1.3/17.1.6'da çözüm IP yenilemedir (ipconfig /renew)."},
    {"week": "ag-h9", "q": "tracert, hedefe giden yoldaki ilk routerı nasıl öğrenir?",
     "options": ["TTL=1 paketine gelen Time Exceeded yanıtından", "Hedefin yolladığı Echo Reply içindeki listeden", "Yerel ağa yaptığı ARP yayınının yanıtından", "Routerın DNS'teki PTR kaydını sorgulayarak"], "answer": 0,
     "explain": "TTL ilk routerda 0'a düşer ve router **ICMP Time Exceeded** yollar. Sonra TTL 2, 3… yapılır."},
    {"week": "ag-h9", "q": "Alan adının e-posta sunucusunu gösteren DNS kaydı hangisidir?",
     "options": ["A", "NS", "AAAA", "MX"], "answer": 3,
     "explain": "MX = Mail Exchange. A IPv4, AAAA IPv6, NS yetkili ad sunucusudur."},
    {"week": "ag-h9", "q": "\"ping -n 5 -l 1000 10.0.0.1\" komutu ne yapar?",
     "options": ["1000 paket, 5 bayt gönderir", "5 saniye boyunca sürekli gönderir", "1000 bayt verili 5 paket gönderir", "5 routerdan geçer, 1000 ms bekler"], "answer": 2,
     "explain": "**-n** paket sayısı, **-l** veri boyutudur (bayt). Süreklilik -t, bekleme süresi -w."},
    {"week": "ag-h9", "q": "FTP oturumunda sunucudan bilgisayara dosya indirmek için hangi komut kullanılır?",
     "options": ["put", "get", "dir", "quit"], "answer": 1,
     "explain": "**get** indirir, **put** yükler, dir listeler, quit çıkar."},
    {"week": "ag-h9", "q": "netstat çıktısında \"LISTENING\" durumu ne demektir?",
     "options": ["Bağlantı kurulmuş, veri akıyor", "Bağlantı kapanmak üzere bekliyor", "Port gelen bağlantı bekliyor", "Port güvenlik duvarınca kapatılmış"], "answer": 2,
     "explain": "LISTENING: servis portu dinliyor. Kurulu bağlantı **ESTABLISHED** ile gösterilir."},
    {"week": "ag-h9", "q": "Aşağıdaki protokol – port eşleştirmelerinden hangisi YANLIŞTIR?",
     "options": ["HTTPS – 443", "SSH – 23", "SMTP – 25", "DNS – 53"], "answer": 1,
     "explain": "SSH **22**, Telnet **23** numaralı portu kullanır."},
    {"week": "ag-h9", "q": "ping komutu hangi ICMP mesaj çiftini kullanır?",
     "options": ["Tip 8 (Request) ve Tip 0 (Reply)", "Tip 3 ve Tip 11", "Tip 0 (Request) ve Tip 8 (Reply)", "Tip 5 ve Tip 8"], "answer": 0,
     "explain": "**Echo Request Tip 8**, **Echo Reply Tip 0**."},
    {"week": "ag-h9", "q": "VoIP'te ses verisini taşıyan protokol hangisidir?",
     "options": ["SIP", "H.323", "SMTP", "RTP"], "answer": 3,
     "explain": "SIP ve H.323 çağrı **kontrolü**, **RTP** ses **taşıması** içindir."},
    {"week": "ag-h9", "q": "Ağ kartının MAC adresini ve DHCP sunucusunu görmek için hangi komut kullanılır?",
     "options": ["`netstat -ano`", "`ping -a 127.0.0.1`", "`tracert -d`", "`ipconfig /all`"], "answer": 3,
     "explain": "Ayrıntılı adaptör çıktısı **ipconfig /all** ile alınır; yalın ipconfig IP, maske ve gateway gösterir."},
]
