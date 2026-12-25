# 🎓 ESTÜ Final Kampı — Bulut Bilişim Operatörlüğü

4 Ocak 2027 finalleri için Streamlit çalışma platformu + derslerdeki C / C# kodlarının arşivi.
İçerik, `canvas_materyalleri/` klasöründeki tüm PDF, PPTX, DOCX ve PNG dosyalarından (görüntü tabanlı slaytlar dahil) derlenmiştir.

| Ders | Kaynak | Hafta | Soru | Kart |
|---|---|---|---|---|
| 🖥️ Bilgi Teknolojileri (Erkut Bölükbaş) | 1–4.hafta PDF, 5.Hafta-html, 8.Hafta-word, 9.hafta-excel + İleri Excel notları, 12.hafta | 9 | 119 | 68 |
| 🧮 BTP239 · Bilgisayar Donanımı | BTP239_Hafta01–03, dönüşümler, İşlemci + Özellikler, Bellek Düzeni, Bellekler, Disk Arabirimleri/RAID/NAS | 9 | 169 | 92 |
| 🌐 Bilgisayar Ağları (Cisco BNET) | hafta_1…7, Erişim Katmanı, PDU docx, kapsülleme PNG, hafta8 (24 Kasım), BBO1001 (1 Aralık) | 9 | 97 | 57 |
| ⚙️ İşletim Sistemleri ve Güvenliği (C) | Hafta01/02_C_Giris, Hafta03_OS, Process, BBO103_Threads, BBO103_CPU_Sche, fasikül + ders notu | 6 | 156 | 94 |
| 🟣 Programlama 1 (C#) | Degiskenler, Whiledan_Fora, veri türleri & operatör PNG'leri, Diziler | 4 | 40 | 24 |
| 📐 Matematik (MAT1001 / MAT1005) | Kümeler ve Sayılar, Çarpanlara Ayırma, Denklemler-Eşitsizlikler, Fonksiyonlar, Limit I + alıştırma PDF'leri, Vektörler, Düzlemde ve Uzayda Doğru, Lineer Denklem Sistemleri | 8 | 125 | 51 |

## Sekmeler
- **📊 Final Kokpiti** — geri sayım, ders kartları, konu tamamlama takibi, deneme istatistikleri, ilerleme yedeği.
- **📚 Ders Özetleri** — hafta bazlı konu anlatımı, "🎯 Sınavda Kesin Çıkar" kutuları, kavram kartları, ders diyagramları (`assets/`),
  cheat sheet tabloları, ezber kartları ve her örnek kod için **💻 Editörde Aç**.
- **💻 Ders Kodları** — derslerde anlatılan 86 C / C# kodu, ortalanmış ve geniş salt-okunur kod editöründe
  (satır numaraları, sözdizimi renklendirme, kopyala/indir, önceki/sonraki, ilgili konu özetine dönüş).
  Uygulama hafif kalsın diye kod çalıştırma yoktur.
- **📝 Sınav & Yanlışlarım** — ders/hafta filtreli deneme, anında çözüm açıklaması, kalıcı **Tekrar Çözülecekler** havuzu.
  Sınav sekmesinden ayrılıp dönünce aktif deneme otomatik **Soru 1'e sıfırlanır** (`reset_exam_state`).

## Çalıştırma
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Testler
```bash
python tests/verify_content.py          # veri bütünlüğü + kod sorularının cevapları gerçek derleyicide (tests/code_runner.py, ağ gerekir)
python -m pytest tests/test_app.py -q   # 4 sayfa, Ders Kodları, sınav sıfırlama, yanlışlar havuzu
```

## Streamlit Cloud'a yayınlama
Repoyu GitHub'a gönderin (`canvas_materyalleri/` `.gitignore` ile dışarıda kalır), share.streamlit.io'da `app.py`'yi seçin.
`requirements.txt` yalnızca `streamlit` ve `pandas` kurar; sistem paketi gerekmez.
İlerleme `.progress/progress.json`'da tutulur; Cloud yeniden başlatılınca silinebileceği için Kokpit'teki **İlerlemeyi indir/yükle** ile yedekleyin.
