"""İşletim Sistemleri ve Güvenliği — C ile Giriş (Hafta 1 & 2) + İşletim Sistemine Giriş ve Derleme Zinciri (Hafta 3)
+ Process (Hafta 4) + Threads / İş Parçacıkları (Hafta 5) + CPU Scheduling / Zamanlama (Hafta 6).

Kaynaklar: Hafta01_C_Giris.pdf, Hafta02_C_Giris_II.pdf, Hafta03_OS.pdf, Process.pdf, BBO103_Threads.pdf, BBO103_CPU_Sche.pdf,
C_Programlamaya_Giris_Kapsamli.pdf (çalışma fasikülü), output.pdf (Hafta 1–2 kapsamlı ders notu) (diyagram sayfaları görsel olarak okundu).
Kod soruları `run` alanında tam program ve `expect` alanında beklenen çıktıyla saklanır;
tests/verify_content.py bunları gerçek derleyicide doğrular.
"""


def c_prog(body, includes=("stdio.h",)):
    """Bir main() gövdesini derlenebilir tam programa çevirir."""
    head = "".join(f"#include <{h}>\n" for h in includes)
    lines = "\n".join("    " + ln if ln else "" for ln in body.strip("\n").split("\n"))
    return f"{head}\nint main() {{\n{lines}\n    return 0;\n}}\n"


COURSE = {
    "id": "c",
    "name": "İşletim Sistemleri ve Güvenliği (C)",
    "short": "C",
    "icon": "⚙️",
    "color": "#f59e0b",
    "teacher": "",
    "sources": ["Hafta01_C_Giris.pdf", "Hafta02_C_Giris_II.pdf", "Hafta03_OS.pdf", "Process.pdf",
                "BBO103_Threads.pdf", "BBO103_CPU_Sche.pdf", "C_Programlamaya_Giris_Kapsamli.pdf", "output.pdf"],
    "weeks": [
        {
            "id": "c-h1",
            "title": "Hafta 1 — C Programlamaya Giriş I",
            "sources": ["Hafta01_C_Giris.pdf", "C_Programlamaya_Giris_Kapsamli.pdf", "output.pdf (Hafta 1–2 kapsamlı ders notu)"],
            "summary": """
#### 1. Bu ders neden C ile işleniyor?
İşletim sistemi; donanım (CPU, RAM, disk) ile kullanıcı uygulamaları arasındaki **köprüdür**. Linux çekirdeği, Windows kernel'i ve macOS'un büyük kısmı **C** ile yazılmıştır. Bunun üç nedeni vardır:

| Neden | Açıklama | Bu derse etkisi |
|---|---|---|
| **Düşük seviye bellek kontrolü** | C doğrudan bellek adresleriyle çalışır (`&`, `*`). | Process, stack, heap gibi OS kavramları "görünür" olur. |
| **POSIX API desteği** | OS'in ortak arayüzü C fonksiyonlarıdır: `fork()`, `pthread_create()`, `sem_wait()`. | İleriki haftalarda process/thread/semafor bu fonksiyonlarla yazılacak. |
| **Sistem seviyesi performans** | Python, Java gibi üst seviye diller de arka planda bu C çağrılarını kullanır. | C öğrenmek, tüm dillerin altındaki katmanı anlamaktır. |

> *Bu ders bir C programlama dersi değildir; C'yi işletim sistemini anlamak ve yönetmek için bir **araç** olarak kullanma dersidir.*

#### 2. Bir C programının anatomisi
```c
#include <stdio.h>      // 1) Ön işlemci direktifi: printf/scanf'in bildirimlerini koda ekler
                        //    (# ile başlayan satırlar derlemeden ÖNCE işlenir)
int main() {            // 2) Başlangıç noktası: OS programı çalıştırınca main'i çağırır
    printf("Merhaba\\n");  // 3) İfade (komut) — her ifade ';' ile biter
    return 0;           // 4) Çıkış durumu (exit status): 0 = "başarıyla bitti" bilgisi OS'e gider
}                       // 5) Blok kapanışı
```
**Neden-sonuç:** `#include <stdio.h>` yazılmazsa derleyici `printf`'in ne olduğunu bilmez → **`implicit declaration of function 'printf'`** uyarısı/hatası.
`return 0` kabuğa (bash) programın başarıyla bittiğini söyler; `echo $?` komutu bu değeri gösterir.

#### 3. printf, kaçış dizileri ve format belirteçleri
`printf` ilk argümandaki metni yazar; metindeki her **format belirteci** sıradaki argümanın **nasıl yorumlanacağını** söyler.

| Belirteç | Tip | Örnek | Çıktı |
|---|---|---|---|
| `%d` (veya `%i`) | `int` | `printf("%d", 42)` | `42` |
| `%ld` | `long` | `printf("%ld", fakt)` | `720` |
| `%f` | `float` / `double` (printf'te) | `printf("%f", 3.14)` | `3.140000` (varsayılan 6 basamak) |
| `%.2f` | ondalık, 2 basamak | `printf("%.2f", 3.14159)` | `3.14` |
| `%lf` | `double` (**scanf** ile okurken şart) | `scanf("%lf", &d)` | — |
| `%c` | `char` | `printf("%c", 'A')` | `A` |
| `%s` | string (`char[]`) | `printf("%s", "OS")` | `OS` |
| `%p` | adres (pointer) | `printf("%p", (void*)&x)` | `0x7ffc…` |
| `%%` | yüzde işaretinin kendisi | `printf("%%50")` | `%50` |

Kaçış dizileri: `\\n` yeni satır · `\\t` sekme · `\\\\` ters bölü · `\\"` çift tırnak · `\\0` null karakter.
**Tuzak:** `printf("%d\\n", 3.14);` → `%d` bir **int** bekler ama argüman **double**'dır; bellekteki bitler yanlış yorumlanır → **tanımsız davranış**, ekrana anlamsız bir sayı basılır (gcc `-Wall` ile `format '%d' expects argument of type 'int'` uyarısı verir). Derleyici sayıyı **otomatik çevirmez**.

#### 4. Değişkenler ve veri tipleri
Değişken, RAM'de değer saklayan **isimli bir kutudur**. C'de her değişkenin bir **tipi** vardır ve **kullanılmadan önce tanımlanmalıdır** (yoksa `undeclared identifier` hatası).

| Tip | Ne tutar? | Boyut (tipik, 64-bit Linux) | Belirteç | Örnek |
|---|---|---|---|---|
| `char` | tek karakter (aslında 1 baytlık sayı, ASCII) | 1 bayt | `%c` | `char harf = 'A';` (`'A'` = 65) |
| `int` | tam sayı | 4 bayt (≈ ±2,1 milyar) | `%d` | `int yas = 20;` |
| `long` | büyük tam sayı | 8 bayt | `%ld` | `long fakt = 1;` |
| `float` | ondalık (≈ 6-7 basamak hassasiyet) | 4 bayt | `%f` | `float boy = 1.75;` |
| `double` | ondalık (≈ 15-16 basamak, daha hassas) | 8 bayt | `%f` / scanf `%lf` | `double pi = 3.14159265;` |

```c
int sayi;            // tanımlama (declaration) — değeri henüz belirsiz (çöp değer!)
sayi = 10;           // atama (assignment)
int x = 5;           // tanımlama + ilk değer verme (initialization)
int a = 3, b = 4;    // aynı satırda birden fazla
int toplam = a + b;  // 7
```
**Dikkat:** `char` **tek** karakter tutar ve **tek tırnak** kullanır (`'A'`). Metin (string) için **`char[]` dizisi** ve **çift tırnak** gerekir (`"Ali"`) → 2. hafta.
Boyutlar `sizeof` ile öğrenilir: `sizeof(int)` → 4, `sizeof(char)` → 1 (C standardı `char`'ı her zaman 1 bayt tanımlar).

#### 5. Operatörler
**Aritmetik:** `+ - * / %`

| İfade | Sonuç | Neden? |
|---|---|---|
| `10 / 3` | **3** | **int / int → int**: ondalık kısım **atılır** (yuvarlanmaz, kesilir) |
| `10 / 3.0` | 3.333333 | Bir taraf ondalık olunca işlem ondalık yapılır |
| `(float)10 / 3` | 3.333333 | **Tür dönüşümü (type casting)** bölmeden ÖNCE yapılır |
| `(float)(10 / 3)` | 3.000000 | Bölme önce int olarak yapılır (3), sonra çevrilir → **yanlış!** |
| `10 % 3` | 1 | Mod = bölümden kalan (sadece tam sayılarda) |
| `15 % 4` | 3 | 15 = 4·3 + **3** |

**Klasik ortalama tuzağı:** `int a = 10, b = 3; float ort = (a + b) / 2;` → `13 / 2` int bölmesi = **6** → `ort` **6.0** olur (6.5 değil!). Doğrusu: `(a + b) / 2.0` veya `(float)(a + b) / 2`.

**Karşılaştırma:** `==  !=  <  >  <=  >=` → sonuç **1 (doğru)** veya **0 (yanlış)**'dır (`printf("%d", 3 == 3)` → `1`).
**`=` atama, `==` karşılaştırma!** `if (x = 5)` yazılırsa x'e 5 **atanır**, ifadenin değeri 5 (sıfırdan farklı = doğru) olur → koşul **her zaman doğru** sayılır ve x'in eski değeri kaybolur.

**Mantık:** `&&` VE (iki koşul da doğruysa) · `||` VEYA (en az biri doğruysa) · `!` DEĞİL.
Aralık kontrolü: `if (yas >= 18 && yas <= 65)` (18 ve 65 dahil). `||` ile yazılırsa (`yas >= 18 || yas <= 65`) **her sayı** koşulu sağlar → mantık hatası.
**`&` ≠ `&&`:** tek `&` **bitwise AND**'dir, bitleri tek tek karşılaştırır: `6 & 3` → `110 & 011 = 010` → **2**. (Ayrıca `&x` biçiminde "adresini al" anlamına gelir.)

#### 6. Kontrol yapıları
```c
if (not >= 90)       printf("AA\\n");
else if (not >= 80)  printf("BA\\n");   // buraya gelindiyse not < 90 demektir
else if (not >= 70)  printf("BB\\n");
else if (not >= 60)  printf("CC\\n");
else                 printf("FF\\n");
```
Koşullar **yukarıdan aşağı** denenir; **ilk doğru koşulun bloğu çalışır, zincirin kalanı atlanır**. Bu yüzden **en dar / en yüksek koşul en başa** yazılır.
Sıra ters olsaydı (`if (not >= 60)` en üstte) 95 alan öğrenci de "CC" alırdı.

**Mini alıştırma (x = 15):** `if (x > 10) printf("A");` ve ayrı bir `if (x > 20) printf("B"); else printf("C");` → iki **bağımsız** if vardır.
İlki "A" basar; ikincide 15 > 20 yanlış olduğu için else çalışır, "C" basar → çıktı **AC**. *(else her zaman kendisine en yakın if'e aittir.)*

#### 7. Döngüler
```
for ( başlangıç ;  koşul  ;  artış )
        ①            ②↺        ④↺        ① bir kez çalışır
      i = 1        i <= 5     i++        ② her turdan ÖNCE kontrol edilir (yanlışsa çıkılır)
                                         ③ gövde çalışır
                                         ④ her turdan SONRA çalışır, sonra tekrar ②
```
| Döngü | Koşul nerede kontrol edilir? | En az kaç kez çalışır? | Ne zaman kullanılır? |
|---|---|---|---|
| `for` | turun **başında** | 0 | Tekrar sayısı önceden belli (sayaçlı) |
| `while` | turun **başında** | 0 | Tekrar sayısı belirsiz, koşula bağlı |
| `do-while` | turun **sonunda** | **1** | Gövde en az bir kez çalışmalı (ör. menü) |

* `for (int i = 0; i < n; i++)` → **n tur** (0 … n−1) · `for (int i = 1; i <= n; i++)` → **n tur** (1 … n) · `for (int i = 0; i <= n; i++)` → **n+1 tur**.
* **İç içe döngü:** dış döngünün **her bir** turu için iç döngü baştan sona döner → toplam = dış × iç (3 × 4 = **12** kez).
* `while` içinde sayaç güncellenmezse (`i++` unutulursa) koşul hep doğru kalır → **sonsuz döngü**.
* `do { printf("%d\\n", i); i++; } while (i <= 5);` (i = 10) → koşul yanlış olsa da gövde bir kez çalışır → **10** basılır.
* **`break`** döngüyü **tamamen** bitirir: `if (i == 5) break;` → `1 2 3 4` · **`continue`** sadece **o turu atlar**: `if (i == 3) continue;` → `1 2 4 5`.

#### 8. Fonksiyonlar, prototip ve kapsam
```c
int kare(int x);              // PROTOTİP: dönüş tipi + ad + parametreler (gövde yok, ';' ile biter)

int main() {
    printf("%d\\n", kare(4));  // 16 — derleyici kare'yi prototipten tanıyor
    return 0;
}

int kare(int x) {             // TANIM (gövde)
    return x * x;
}
```
* Fonksiyon: belirli bir işi yapan, **bir kez yazılıp defalarca çağrılan** blok. Parametre alır, `return` ile değer döndürür; **`void`** fonksiyon değer döndürmez.
* **Neden prototip?** C derleyicisi dosyayı **yukarıdan aşağı** okur. `main` içinde, henüz görmediği bir fonksiyon çağrılırsa ne döndürdüğünü bilemez → uyarı/hata. Prototip, fonksiyonun **imzasını** önceden bildirir.
* **Kapsam (scope):** **global** değişken tüm fonksiyonların dışında tanımlanır, her yerden erişilir · **yerel (local)** değişken yalnızca tanımlandığı `{ }` bloğunda yaşar; blok bitince yok olur.

#### 9. scanf: neden `&`?
```c
int yas;
scanf("%d", &yas);   // "klavyeden okunan sayıyı yas'ın ADRESİNE yaz"
```
C'de fonksiyonlara değişkenin **kopyası** gider (2. haftada "değer ile aktarım"). scanf'in değeri **asıl değişkene** yazabilmesi için değişkenin **bellek adresini** (`&yas`) alması gerekir.
`scanf("%d", yas);` yazılırsa scanf, yas'ın içindeki **çöp değeri adres sanıp** oraya yazmaya çalışır → genellikle **Segmentation fault**.

#### 10. GCC ile derleme ve hata okuma
```bash
nano merhaba.c                     # kodu yaz (Ctrl+O kaydet, Ctrl+X çık)
gcc merhaba.c -o merhaba           # derle; -o çıktı dosyasının adı
gcc merhaba.c                      # -o yoksa çıktı: a.out
gcc -Wall merhaba.c -o merhaba     # Warnings ALL: şüpheli durumları raporla
gcc -g merhaba.c -o merhaba        # hata ayıklayıcı (gdb) bilgisi ekle
./merhaba                          # ./ = "bulunduğum dizindeki" dosyayı çalıştır
```
Aşamalar (3. haftada ayrıntılı): **Ön işleme → Derleme → Assembly → Bağlama**.

**Hata mesajı okuma:** `merhaba.c:3:22: error: expected ';' before '}' token` → **dosya** merhaba.c · **satır 3** · **sütun 22** · sorun: noktalı virgül eksik.
Derleyici eksikliği genellikle **bir sonraki** token'da fark eder; bu yüzden hatayı **gösterilen satırda veya bir üstünde** ara. **İlk hatayı düzelt, tekrar derle** — tek bir eksik `;` onlarca zincirleme hataya yol açabilir.

| Hata / uyarı | Anlamı | Çözüm |
|---|---|---|
| `expected ';' before …` | Noktalı virgül eksik | Gösterilen satırın veya bir üstünün sonuna `;` |
| `'x' undeclared` | Değişken tanımlanmamış | Kullanmadan önce `int x;` |
| `implicit declaration of function 'printf'` | Başlık dosyası eksik | `#include <stdio.h>` |
| `format '%d' expects argument of type 'int'` | Belirteç ile tip uyuşmuyor | Doğru belirteci kullan (`%f`, `%ld` …) |

#### 11. Yorumlar ve kodlama stili
`// tek satır` · `/* çok satırlı */` — yorumlar **ön işleme aşamasında silinir**, derleyici görmez. Anlamlı isimler (`x` yerine `yas`), tutarlı girinti (4 boşluk) ve boşluk kullanımı okunabilirliği artırır.

#### ⚠️ Sınav Tuzakları & Dikkat Edilecekler
| Tuzak | Hatalı | Doğru / sonuç |
|---|---|---|
| Atama ile karşılaştırma | `if (x = 5)` → her zaman doğru | `if (x == 5)` |
| int bölmesi | `float c = 5 / 2;` → **2.0** | `5 / 2.0` veya `(float)5 / 2` → 2.5 |
| Cast'in yeri | `(float)(a + b) / 2` doğru, `(float)((a + b) / 2)` yanlış | Önce çevir, sonra böl |
| scanf'te `&` | `scanf("%d", yas);` → çökme | `scanf("%d", &yas);` |
| Sonsuz döngü | `while (i <= 5) { printf(…); }` | Gövdede `i++` |
| Tur sayısı | `i <= n` ile `i < n` farkı | 0'dan başlayıp `<= n` → n+1 tur |
| do-while | "koşul yanlışsa hiç çalışmaz" sanmak | En az **1** kez çalışır |
| Yanlış belirteç | `printf("%d", 3.14)` | Tanımsız davranış; `%f` kullan |
| Taşma | `int` ile 13! hesaplamak | 13! > 2,1 milyar → `long` + `%ld` |
| `-o` yok | — | Çıktı `a.out` olur |
| `./` yok | `merhaba` → command not found | `./merhaba` |
""",
            "concepts": [
                ('%d / %f / %c / %s / %p', "int / ondalık / karakter / string / adres format belirteçleri; %ld long, scanf'te double için %lf."),
                ('int / int', 'Sonuç tam sayıdır, ondalık kısım kesilir: 10/3 = 3. Ondalık için 10/3.0 veya (float)10/3.'),
                ('Tür dönüşümü (cast)', '(float)a / b — değeri işlemden önce geçici olarak başka tipe çevirir.'),
                ('= ve ==', '= atama yapar, == karşılaştırır (sonuç 1/0). if (x = 5) her zaman doğrudur.'),
                ('&& ve &', '&& mantıksal VE; & bitwise AND (6 & 3 = 2) ya da adres operatörü.'),
                ('else if zinciri', 'İlk doğru koşul çalışır, kalanı atlanır; en dar koşul en başa.'),
                ('do-while', 'Koşul sonda kontrol edilir; gövde en az bir kez çalışır.'),
                ('break / continue', 'break döngüyü bitirir; continue yalnızca o turu atlar.'),
                ('Prototip', "int kare(int x); — fonksiyonun imzası main'den önce derleyiciye bildirilir."),
                ('Kapsam (scope)', 'Global her yerden erişilir; yerel yalnızca tanımlandığı { } bloğunda yaşar.'),
                ('&değişken', 'Değişkenin bellek adresi; scanf değeri bu adrese yazar.'),
                ('-Wall / -g / -o', 'Tüm uyarılar / hata ayıklama bilgisi / çıktı dosyasının adı (yoksa a.out).'),
            ],
            "must": [
                'Format belirteçleri: %d int, %ld long, %f float/double, %c char, %s string, %p adres',
                'printf("%d", 3.14) → tanımsız davranış (otomatik çevrilmez)',
                'int / int → int: 10/3 = 3, 10 % 3 = 1, 15 % 4 = 3; (float)a/b ile ondalık',
                '(a + b) / 2 tuzağı: 13/2 = 6 → 6.0; doğrusu (a + b) / 2.0',
                '= atama, == karşılaştırma; if (x = 5) her zaman doğru',
                'Aralık: yas >= 18 && yas <= 65 (|| ile yazmak mantık hatası)',
                'Mini alıştırma x = 15 → AC',
                'for/while başta kontrol (0 tur olabilir), do-while sonda (en az 1 tur)',
                'break → 1 2 3 4 · continue → 1 2 4 5 · iç içe 3×4 = 12',
                "Prototip main'den önce; global/yerel kapsam",
                'scanf("%d", &yas) — & adres verir',
                'gcc -o (yoksa a.out), -Wall uyarılar, -g gdb; ./program ile çalıştır',
                'Hata mesajı dosya:satır:sütun; ilk hatayı düzelt, implicit declaration → #include eksik',
            ],
            "cheat": [
                {"title": 'Format belirteçleri', "columns": ['Belirteç', 'Tip', 'Örnek'], "rows": [
                    ['%d / %i', 'int', 'printf("%d", 42)'],
                    ['%ld', 'long', 'printf("%ld", fakt)'],
                    ['%f / %.2f', 'float / double', 'printf("%.2f", 3.14159) → 3.14'],
                    ['%lf', 'double (scanf)', 'scanf("%lf", &d)'],
                    ['%c', 'char', 'printf("%c", \'A\')'],
                    ['%s', 'string (char[])', 'printf("%s", "OS")'],
                    ['%p', 'adres', 'printf("%p", (void*)&x)'],
                    ['%%', '% karakteri', 'printf("%%")'],
                ]},
                {"title": 'Veri tipleri', "columns": ['Tip', 'Boyut', 'Belirteç', 'Not'], "rows": [
                    ['char', '1 bayt', '%c', 'Tek karakter, tek tırnak'],
                    ['int', '4 bayt', '%d', '≈ ±2,1 milyar'],
                    ['long', '8 bayt', '%ld', '13! ve üzeri'],
                    ['float', '4 bayt', '%f', '≈ 6-7 basamak'],
                    ['double', '8 bayt', '%f (scanf: %lf)', '≈ 15-16 basamak'],
                ]},
                {"title": 'Bölme ve tür dönüşümü', "columns": ['İfade', 'Sonuç'], "rows": [
                    ['10 / 3', '3'],
                    ['10 / 3.0', '3.333333'],
                    ['(float)10 / 3', '3.333333'],
                    ['(float)(10 / 3)', '3.000000'],
                    ['10 % 3', '1'],
                    ['(10 + 3) / 2', '6'],
                    ['(10 + 3) / 2.0', '6.5'],
                ]},
                {"title": 'Döngü karşılaştırması', "columns": ['Döngü', 'Kontrol', 'En az', 'Kullanım'], "rows": [
                    ['for', 'Başta', '0', 'Tekrar sayısı belli'],
                    ['while', 'Başta', '0', 'Koşula bağlı'],
                    ['do-while', 'Sonda', '1', 'En az bir kez çalışmalı'],
                ]},
                {"title": 'GCC', "columns": ['Komut', 'Anlam'], "rows": [
                    ['gcc a.c -o a', 'Derle, çıktı adı a'],
                    ['gcc a.c', 'Çıktı a.out'],
                    ['gcc -Wall a.c -o a', 'Tüm uyarılar'],
                    ['gcc -g a.c -o a', 'Hata ayıklama (gdb) bilgisi'],
                    ['./a', 'Çalıştır'],
                    ['echo $?', 'Son programın return değeri'],
                ]},
                {"title": 'Derleme hataları', "columns": ['Mesaj', 'Çözüm'], "rows": [
                    ["expected ';' before …", 'Satır sonuna ;'],
                    ["'x' undeclared", 'Değişkeni tanımla'],
                    ["implicit declaration of 'printf'", '#include <stdio.h>'],
                    ["format '%d' expects 'int'", 'Doğru belirteç'],
                ]},
            ],
            "images": [("c_program_yapisi.jpg", "Bir C programının yapısı (Hafta01 s.4)"), ("c_for_anatomi.jpg", "for döngüsünün üç parçası (s.18)"),
                       ("c_derleme_asamalari.jpg", "Kaynak koddan çalıştırılabilir dosyaya: ön işleme → derleme → assembly → bağlama (s.30)"),
                       ("c_if_else_akisi.jpg", "if / else karar akışı (Hafta01 s.14)"), ("c_dongu_secimi.jpg", "Döngü tipi seçimi: for / while / do-while (s.23)")],
            "templates": ["c_merhaba", "c_printf", "c_operatorler", "c_mini_alistirma", "c_harf_notu", "c_for", "c_ic_ice_for", "c_while",
                          "c_do_while", "c_break_continue", "c_fonksiyon", "c_prototip", "c_scope", "c_toplam_n", "c_faktoriyel", "c_hatali_noktali_virgul",
                          "c_tur_donusumu", "c_atama_tuzagi"],
        },
        {
            "id": "c-h2",
            "title": "Hafta 2 — C Programlamaya Giriş II (Dizi, String, Pointer, struct, getpid)",
            "sources": ["Hafta02_C_Giris_II.pdf", "output.pdf (Hafta 1–2 kapsamlı ders notu)"],
            "summary": """
#### 1. Diziler (arrays): bellekte yan yana duran kutular
Dizi, **aynı tipteki** birden çok değeri bellekte **ardışık (contiguous)** olarak tutar. İndeks **0'dan** başlar, boyut tanımlanırken **sabittir**.
```c
int a[5];                    // 5 eleman, değer atanmamış (yerel dizide ÇÖP değerler)
int b[5] = {1, 2, 3, 4, 5};  // hepsi atanmış
int c[5] = {1, 2};           // c[2], c[3], c[4] → 0 (eksik kalanlar sıfırlanır)
int d[] = {10, 20, 30};      // boyutu derleyici sayar → 3
```
`int sayilar[5] = {10, 20, 30, 40, 50};` bellekte şöyle durur (int = 4 bayt, başlangıç adresi örnek: 1000):
```
 indeks :   [0]     [1]     [2]     [3]     [4]   |  [5] ← DİZİNİN DIŞI!
 değer  :   10      20      30      40      50    |  ??   (başka bir değişkenin alanı)
 adres  :  1000    1004    1008    1012    1016   |  1020
            ↑
     sayilar (dizinin adı) = &sayilar[0] = 1000
```
* `i`. elemanın adresi = **başlangıç + i × sizeof(tip)** → bu yüzden indeksleme çok hızlıdır.
* Tüm elemanları gezmek: `for (int i = 0; i < 5; i++)` — **`i < 5`**, `i <= 5` değil!
* Ortalama: `toplam / 5.0` (int/int'ten kaçınmak için) ve `%.2f` → `150 / 5.0 = 30.00`.
* **C sınır kontrolü YAPMAZ:** `a[5] = 99;` derlenir, çoğu zaman uyarı bile vermez; ama 1020 adresindeki **başka bir veriyi ezer** → **tanımsız davranış (undefined behavior)**: program çökebilir, yanlış sonuç verebilir ya da "çalışıyor gibi" görünebilir.
* Eleman sayısı: `sizeof(dizi) / sizeof(dizi[0])` → `20 / 4 = 5` (yalnızca dizinin tanımlandığı yerde çalışır).

#### 2. String = char dizisi + `'\\0'`
C'de ayrı bir **string tipi yoktur**. String, sonunda **`'\\0'` (null terminator, ASCII 0)** bulunan bir `char` dizisidir. `printf("%s")`, `strlen` gibi fonksiyonlar **`'\\0'` görene kadar** okumaya devam eder; `'\\0'` yoksa nerede duracaklarını bilemezler.
```c
char isim[] = "Ali";          // derleyici '\\0' ekler → 4 bayt
```
```
 indeks :  [0]   [1]   [2]   [3]
 içerik :  'A'   'l'   'i'   '\\0'
            ↑ isim[0] → printf("%c", isim[0]) = A
```
| İfade | Değer | Neden? |
|---|---|---|
| `strlen("Ali")` | **3** | `'\\0'` **sayılmaz** |
| `sizeof(isim)` (`char isim[] = "Ali"`) | **4** | Dizinin bellekte kapladığı bayt, `'\\0'` **dahil** |
| `char sehir[20] = "Ankara"; sizeof(sehir)` | **20** | Dizinin boyutu (kullanılan kısım değil) |
| `strlen(sehir)` | **6** | Sadece "Ankara" |
| `strlen("Merhaba")` | **7** | 7 harf |

**string.h fonksiyonları:**
* **`strlen(s)`** → uzunluk (`'\\0'` hariç). Dönüş tipi `size_t`; `%zu` ile (ya da `(int)` cast ile `%d`) yazdırılır.
* **`strcpy(hedef, kaynak)`** → kaynağı `'\\0'` dahil hedefe kopyalar. **Hedef yeterince büyük olmalı**, yoksa taşar.
* **`strcmp(a, b)`** → **0 = eşit**; negatif: a sözlükte önce, pozitif: a sonra (`strcmp("abc", "abd") < 0`). `if (a == b)` iki **adresi** karşılaştırır, içeriği değil → string karşılaştırmada **strcmp** kullan.
* Bir diziye **`=` ile metin atanamaz**: `isim = "Veli";` **derleme hatası** → `strcpy(isim, "Veli");`. (İlk tanımda `char isim[] = "Ali";` serbesttir; bu atama değil **ilk değer verme**dir.)
* Kapasite: `char s[5] = "Merhaba";` → 7 harf + `'\\0'` = **8 bayt** gerekir, 5'e sığmaz · `char s[4] = "Test";` → 4 harf + `'\\0'` = 5 bayt gerekir → `'\\0'` için yer kalmaz, string bozulur.

#### 3. Pointer: adres tutan değişken
Normal değişken bir **değer** tutar; pointer bir değerin **bellekteki adresini** tutar.
```c
int x = 42;
int *p = &x;     // p, "int işaret eden pointer"; içinde x'in ADRESİ var
```
```
   değişken      adres       içerik
   ┌──────┐
   │  x   │      0x1000      42        ← x'in kendisi
   └──────┘
   ┌──────┐
   │  p   │      0x2000      0x1000    ← p'nin içinde x'in adresi var
   └──────┘                    │
                               └────────► 0x1000 adresindeki değer = *p = 42
```
| İfade | Anlamı | Örnek değer |
|---|---|---|
| `x` | x'in değeri | 42 |
| `&x` | x'in **adresi** ("adresini al") | 0x1000 |
| `p` | p'nin içindeki değer = x'in adresi | 0x1000 |
| `*p` | p'nin **gösterdiği adresteki değer** (dereference) | 42 |
| `&p` | p'nin kendi adresi | 0x2000 |
| `*p = 100;` | 0x1000'e 100 yaz → **x de 100 olur** | x = 100 |

* `*` **iki farklı yerde** kullanılır: tanımda (`int *p`) "p bir pointer'dır" demektir; ifadede (`*p`) "p'nin gösterdiği yerdeki değer" demektir.
* Adres yazdırma: `printf("%p", (void*)&x);` → adresler her çalıştırmada değişebilir.
* Neden önemli? `dizi[i] ≡ *(dizi+i)` · parametre aktarımı · OS API'leri pointer alır (`fork`, `pthread_create`) · `malloc()` pointer döndürür · string'ler `char*`.

**Pointer aritmetiği:** pointer'a 1 eklemek adresi **1 bayt değil, 1 eleman** (sizeof(tip) kadar) ilerletir.
```c
int a[5] = {10, 20, 30, 40, 50};
int *p = a;              // p → a[0]   (a tek başına &a[0] gibidir)
```
| İfade | Adres (a = 1000) | Değer |
|---|---|---|
| `p` | 1000 | — |
| `*p` | 1000 | 10 |
| `p + 1` | **1004** (int 4 bayt) | — |
| `*(p + 1)` | 1004 | 20 |
| `*(a + 2)` ≡ `a[2]` | 1008 | 30 |
| `*p + 1` | — | **11** (önce `*p`=10, sonra +1) |
| `p++` sonrası `*p` | 1004 | 20 |
| `(p + 2) - p` | — | **2** (iki pointer farkı eleman sayısıdır) |

`char *` pointer'da `+1` 1 bayt, `int *`'da 4 bayt, `double *`'da 8 bayt ilerler.

#### 4. Fonksiyonlara parametre aktarımı
C **varsayılan olarak değeri KOPYALAR** (pass by value).
```
DEĞER İLE: arttir(a)                       ADRES İLE: arttir(&a)
main:  a = 10  ──kopya──►  x = 10          main:  a = 10 (adres 0x1000)
                           x = 11                      ▲
main:  a = 10  (DEĞİŞMEDİ)                 fonksiyon: x = 0x1000 → *x = *x + 1
                                           main:  a = 11  (DEĞİŞTİ)
```
| Özellik | Değer ile (`void f(int x)`) | Adres ile (`void f(int *x)`) |
|---|---|---|
| Fonksiyona giden | Değişkenin **kopyası** | Değişkenin **adresi** (`&a`) |
| Parametre | Normal değişken | Pointer |
| Orijinale etkisi | **Etkilemez** (içeride 11, dışarıda 10) | **Doğrudan değiştirir** (11) |
| Kullanım | Hesaplama, sadece okuma | `swap()`, `scanf()`, birden çok sonuç döndürme |

**swap:** `void swap(int *a, int *b) { int t = *a; *a = *b; *b = t; }` → `swap(&x, &y);` ile x=3, y=7 → **x=7 y=3**. Pointersız (`swap(int a, int b)`) yazılsaydı sadece kopyalar yer değiştirir, x ve y aynı kalırdı.
*scanf'te `&` kullanmamızın nedeni budur: scanf değeri değişkenin adresine yazar.*

#### 5. struct: kendi veri tipini tanımlamak
`struct`, **farklı tipteki** verileri tek çatı altında toplar.
```c
struct Ogrenci {
    int   no;        // 4 bayt
    char  ad[20];    // 20 bayt
    float ort;       // 4 bayt
};                   // ← noktalı virgül şart!

struct Ogrenci o1;
o1.no = 12345;
strcpy(o1.ad, "Ali");    // o1.ad = "Ali";  → DERLEME HATASI (dizi atanamaz)
o1.ort = 3.45;
struct Ogrenci o2 = {12345, "Ali", 3.45};   // tanımda ilk değer vermek serbest
```
| Erişim | Ne zaman? | Örnek |
|---|---|---|
| `.` (nokta) | Elimizde struct **değişkeninin kendisi** varsa | `o1.no` |
| `->` (ok) | Elimizde struct'ın **adresi (pointer)** varsa | `p->no` |
| `(*p).no` | `->`'nun açık yazımı (parantez **şart**: `*p.no` yanlış okunur) | `(*p).no` |

* `struct Ogrenci sinif[3];` → struct dizisi: `sinif[0].no = 101; strcpy(sinif[1].ad, "Ayşe");`
* `p.no` (p pointer iken) **hatalıdır** → `p->no`.
* **OS'te her şey struct'tır:** **PCB (Process Control Block)** process bilgileri, thread yapıları, dosya tanımlayıcıları, ağ paketleri.

#### 6. İşletim sistemiyle ilk bağlantı: process ve getpid()
**Program ≠ Process:** program diskte duran çalıştırılabilir **dosyadır**; process o programın **çalışan** hâlidir. Aynı program iki kez çalıştırılırsa **iki ayrı process** (iki farklı PID) oluşur.
* **PID** (Process ID): OS'in her process'e verdiği **benzersiz** numara. **PID 1 = init / systemd**; küçük PID'ler (1–1000) genelde sistem, kullanıcı process'leri 1000+.
* Her process'in bir **parent**'ı vardır: terminalden çalıştırılan programın parent'ı genellikle **bash**'tir.
```c
#include <stdio.h>
#include <unistd.h>      // getpid, getppid, sleep — POSIX başlığı
#include <sys/types.h>   // pid_t

int main() {
    pid_t pid = getpid();     // bu process'in PID'i
    pid_t ppid = getppid();   // parent'ın (çoğunlukla bash) PID'i
    printf("PID: %d  Parent PID: %d\\n", (int)pid, (int)ppid);
    return 0;
}
```
* **`pid_t`**: POSIX'in PID tipi; Linux'ta `int` gibidir → `%d`; taşınabilirlik için `(int)` cast daha güvenli.
* `sleep(1)` → 1 saniye bekle (unistd.h). Bekleme sırasında başka terminalde `ps -ef | grep pid` ile process görülebilir.
* **`/proc/<PID>/`**: çalışan process'in bilgileri → `status`, `cmdline`, `fd/` (açık dosyalar), `maps` (bellek haritası).

**`./pid` yazınca ne olur?** 1) bash komutu okur → 2) dosyayı diskte bulur → 3) OS yeni process yaratır (**fork + exec**) → 4) bellek ayrılır, kod yüklenir → 5) `main()` başlar → 6) printf çıktısı terminale gider → 7) `return 0` → process biter → 8) bash yeniden komut bekler.

**Bir process'in bellek haritası** (yüksek adresten düşüğe):
```
 yüksek adres ┌──────────────────────────┐
              │ Stack  ↓  yerel değişken, │  fonksiyon çağrıları, dönüş adresleri
              │          fonksiyon param. │
              ├──────────────────────────┤
              │        (boş alan)         │
              ├──────────────────────────┤
              │ Heap   ↑  malloc()        │  dinamik bellek
              ├──────────────────────────┤
              │ Veri: .data / .bss        │  global ve static değişkenler
              ├──────────────────────────┤
 düşük adres  │ Kod: .text                │  makine kodu (main, fonksiyonlar)
              └──────────────────────────┘
```

#### 7. Güvenlik: buffer overflow
C dizi sınırlarını kontrol etmediği için bir arabelleğe (buffer) **kapasitesinden fazla veri** yazılabilir. Stack'teki bir dizi taşarsa yanındaki değişkenler ve hatta **fonksiyonun dönüş adresi (return address)** ezilir. Saldırgan bu adrese kendi kodunun adresini yazarak **programın akışını ele geçirebilir** → OS güvenliğindeki en klasik zafiyet. `strcpy` ve sınır kontrolsüz `scanf("%s")` bu yüzden risklidir.

#### ⚠️ Sınav Tuzakları & Dikkat Edilecekler
| Tuzak | Hatalı | Neden / doğru |
|---|---|---|
| Sınır aşımı | `int a[5]; a[5] = 99;` | Son indeks 4; C kontrol etmez → tanımsız davranış |
| Döngü sınırı | `for (i = 0; i <= 5; i++) a[i]` | 6. tur dizi dışı → `i < 5` |
| Kısmi ilk değer | "`int c[5] = {1,2}` kalanı çöp" sanmak | Kalanlar **0** |
| `sizeof` vs `strlen` | `"Ali"` için ikisini aynı sanmak | sizeof 4 (`'\\0'` dahil), strlen 3 |
| Kapasite | `char s[4] = "Test";` | `'\\0'` için 5 bayt gerekir |
| Diziye atama | `o.ad = "Ali";` / `isim = "Veli";` | `strcpy(o.ad, "Ali");` |
| String karşılaştırma | `if (s1 == s2)` | Adresleri karşılaştırır → `strcmp(s1, s2) == 0` |
| Başlatılmamış pointer | `int *p; *p = 5;` | Rastgele adrese yazar → Segmentation fault; `int *p = &x;` |
| `*p + 1` vs `*(p + 1)` | — | Değer+1 (11) ile sonraki eleman (20) farklıdır |
| Pointer aritmetiği | `p + 1` = adres+1 sanmak | adres + **sizeof(tip)** |
| struct pointer | `p.no` | `p->no` veya `(*p).no` |
| Değer ile aktarım | `void arttir(int x)` ile a'yı değiştirmeyi beklemek | Kopya değişir; `int *x` + `arttir(&a)` |
| unistd.h | getpid/sleep'i başlıksız kullanmak | `#include <unistd.h>` |
""",
            "concepts": [
                ('Dizi', "Aynı tipte elemanlar bellekte ardışık; indeks 0'dan, boyut sabit; C sınır kontrolü yapmaz."),
                ("'\\0'", 'String sonlandırıcı (null terminator); "Ali" bellekte 4 bayt.'),
                ('sizeof / strlen', "sizeof: bellekte kaplanan bayt ('\\0' dahil); strlen: karakter sayısı ('\\0' hariç)."),
                ('strcpy / strcmp', 'Kopyalama (diziye = ile metin atanamaz) / karşılaştırma (eşitse 0).'),
                ('&x', "x'in bellek adresi (adresini al operatörü)."),
                ('*p', "p'nin gösterdiği adresteki değer (dereference); *p = 100 → x de değişir."),
                ('Pointer aritmetiği', 'p + 1 adresi sizeof(tip) kadar ilerletir; dizi[i] ≡ *(dizi + i).'),
                ('Değer / adres ile aktarım', 'Kopya gider, orijinal değişmez / adres gider, orijinal değişir (swap, scanf).'),
                ('->', 'Pointer üzerinden struct alanına erişim: p->no ≡ (*p).no.'),
                ('PID / PPID', "Process'in benzersiz numarası / parent'ının numarası; getpid(), getppid() — unistd.h."),
                ('pid_t', "POSIX PID tipi; Linux'ta int gibi, (int) cast ile %d."),
                ('Buffer overflow', 'Sınır dışına yazılan veri komşu alanları ve dönüş adresini ezer; klasik güvenlik zafiyeti.'),
            ],
            "must": [
                'int c[5] = {1,2} → kalanlar 0; int d[] = {10,20,30} → boyut 3',
                'C sınır kontrolü yapmaz: a[5] → undefined behavior / buffer overflow',
                '"Ali" 4 bayt; strlen 3, sizeof 4; char s[5] = "Merhaba" sığmaz (8 bayt)',
                'strcpy ile kopyala, strcmp eşitse 0; dizilere = ile metin atanamaz',
                '&x adres, *p adresteki değer; *p = 100 → x = 100',
                "dizi[i] ≡ *(dizi + i); a ≡ &a[0]; p + 1 → bir sonraki eleman (int'te +4 bayt)",
                '*p + 1 (değer + 1) ≠ *(p + 1) (sonraki eleman)',
                'Değer ile: içeride 11, dışarıda 10 · adres ile: 11 · swap → x=7 y=3',
                'struct: nokta (o1.no) / ok (p->no ≡ (*p).no)',
                'int *p; *p = 5 → başlatılmamış pointer (segfault)',
                'Program ≠ Process; PID 1 = init/systemd; getpid/getppid → unistd.h',
                'Bellek haritası: Stack (yerel) · Heap (malloc) · Veri (.data/.bss) · Kod (.text)',
            ],
            "cheat": [
                {"title": 'Pointer hızlı tablo', "columns": ['İfade', 'Anlam'], "rows": [
                    ['int *p = &x;', "p, x'in adresini tutar"],
                    ['*p', 'Adresteki değer'],
                    ['*p = 10;', "x'i 10 yapar"],
                    ['&p', "p'nin kendi adresi"],
                    ['p + 1', 'Bir sonraki elemanın adresi (+sizeof)'],
                    ['a[i] ≡ *(a+i)', 'Dizi erişimi'],
                    ['*p + 1', 'Değer + 1'],
                    ['`p->alan` ≡ `(*p).alan`', 'struct pointer erişimi'],
                ]},
                {"title": 'string.h ve boyutlar', "columns": ['İfade', 'Sonuç', 'Not'], "rows": [
                    ['strlen("Merhaba")', '7', "'\\0' hariç"],
                    ['sizeof("Ali") / char s[] = "Ali"', '4', "'\\0' dahil"],
                    ['char t[20] = "Ankara"; sizeof(t)', '20', 'Dizinin tamamı'],
                    ['strcpy(d, s)', 'Kopyala', 'Hedef yeterince büyük olmalı'],
                    ['strcmp(a, b)', '0 → eşit', '<0 önce, >0 sonra'],
                ]},
                {"title": 'Parametre aktarımı', "columns": ['Özellik', 'Değer ile', 'Adres ile'], "rows": [
                    ['Giden', 'Kopya', 'Adres (&a)'],
                    ['Parametre', 'int x', 'int *x'],
                    ['Orijinal', 'Değişmez', 'Değişir'],
                    ['Örnek', 'kare(x)', 'swap, scanf'],
                ]},
                {"title": 'struct erişimi', "columns": ['Operatör', 'Ne zaman?', 'Örnek'], "rows": [
                    ['.', 'struct değişkeni', 'o1.no'],
                    ['`->`', 'struct pointer', '`p->no`'],
                    ['`(*p).`', '`->` ile aynı', '`(*p).no`'],
                ]},
                {"title": 'Process bellek haritası', "columns": ['Bölge', 'İçerik'], "rows": [
                    ['Stack', 'Yerel değişkenler, fonksiyon çağrıları, dönüş adresi'],
                    ['Heap', 'malloc ile ayrılan dinamik bellek'],
                    ['Veri (.data / .bss)', 'Başlatılmış / başlatılmamış global ve static'],
                    ['Kod (.text)', 'Makine kodu'],
                ]},
                {"title": 'Process komutları', "columns": ['Komut / fonksiyon', 'İş'], "rows": [
                    ['getpid()', 'Kendi PID'],
                    ['getppid()', 'Parent PID'],
                    ['sleep(n)', 'n saniye bekle'],
                    ['ps -ef', "Tüm process'ler"],
                    ['cat /proc/<PID>/status', 'Process durumu'],
                    ['ls /proc/<PID>/fd', 'Açık dosyalar'],
                ]},
            ],
            "images": [("c_pointer_mantigi.jpg", "Pointer = adres tutan değişken (Hafta02 s.12)"), ("c_ampersand_yildiz.jpg", "& ve * işlemleri özeti (s.15)"),
                       ("c_parametre_aktarimi.jpg", "Değer ile (kopya) ve adres ile (pointer) aktarım (s.18)"), ("c_bellek_haritasi.jpg", "Bir process'in bellek haritası (s.34)")],
            "templates": ["c_dizi", "c_dizi_tuzak", "c_string", "c_pointer", "c_dizi_pointer", "c_deger_aktarim", "c_adres_aktarim", "c_swap",
                          "c_struct", "c_struct_dizi", "c_struct_pointer", "c_getpid", "c_process_sleep", "c_kod_okuma",
                          "c_sizeof_strlen", "c_pointer_aritmetigi"],
        },
        {
            "id": "c-h3",
            "title": "Hafta 3 — İşletim Sistemine Giriş + Derleme Zinciri (Kernel, User/Kernel Mode, System Call, gcc -E/-S/-c)",
            "sources": ["Hafta03_OS.pdf"],
            "summary": """
### Bölüm A — İşletim Sistemine Giriş

#### 1. İşletim sistemi nedir, ne yapar?
İşletim sistemi (OS), **donanım ile uygulama arasındaki aracıdır**. Uygulamalar diske, ekrana, ağa doğrudan değil, **OS üzerinden** ulaşır.
* **Kaynakları yönetir:** CPU, bellek, disk, ağ.
* **Hizmet verir:** process oluşturma, dosya açma, ağ bağlantısı.
* **Güvenlik ve izolasyon sağlar:** process'ler birbirinin belleğine karışmaz.
* **Arayüz sunar:** kabuk (bash) veya grafik arayüz (GUI).

| Görev | Ne yapar? | Örnek |
|---|---|---|
| Process yönetimi | Oluşturma, sonlandırma, senkronizasyon | `fork()`, `exit()` |
| Bellek yönetimi | Tahsis, serbest bırakma, koruma | `malloc` → `brk`/`mmap` |
| Dosya sistemi | Dosya, klasör, izin | `open()`, `chmod` |
| G/Ç (I/O) yönetimi | Klavye, ekran, disk, ağ | `read()`, `write()` |
| CPU zamanlaması | Hangi process ne zaman çalışacak? | Zamanlayıcı (scheduler) |
| Güvenlik ve koruma | Yetkisiz erişimi engelleme | Kullanıcı/izin denetimi |

**Katmanlar** (yukarıdan aşağı; her katman yalnızca altındakiyle konuşur):
```
 ┌───────────────────────────────┐
 │ Kullanıcı uygulamaları        │  ./merhaba, firefox, bash
 ├───────────────────────────────┤
 │ Kütüphaneler (libc, pthread)  │  printf, malloc, pthread_create
 ├───────────────────────────────┤  ← USER MODE
 │ Sistem çağrıları (syscall)    │  write, read, fork, brk  ← kontrollü kapı
 ├───────────────────────────────┤  ← KERNEL MODE
 │ Çekirdek (kernel)             │  zamanlayıcı, bellek, sürücüler
 ├───────────────────────────────┤
 │ Donanım (CPU, RAM, disk)      │
 └───────────────────────────────┘
```

#### 2. Kernel (çekirdek)
* OS'in çekirdeğidir; bilgisayar açılırken **ilk yüklenen** yazılımdır ve **sürekli bellekte** kalır.
* **Donanıma doğrudan erişebilen tek yazılımdır**; tüm kritik kararlar burada verilir. Linux'ta kernel dosyası **`vmlinuz`**'dur.
* Görevleri: process zamanlaması · bellek yönetimi (sanal bellek, paging, koruma) · dosya sistemi · **cihaz sürücüleri** · **sistem çağrılarını işleme** · **kesmeleri (interrupt) yönetme**.

#### 3. User mode ve kernel mode
CPU iki yetki seviyesinde çalışır:

| | User mode (kısıtlı) | Kernel mode (yetkili) |
|---|---|---|
| Kim çalışır? | Uygulama programları | Çekirdek |
| Donanım erişimi | **Doğrudan erişemez** | Tam erişim |
| Bellek | Sadece kendi alanı | Tüm bellek |
| Hata olursa | Sadece o process çöker | Tüm sistem etkilenebilir |
| Diğer moda geçiş | **Sadece syscall ile** | — |

**Neden iki mod?** **Güvenlik** (uygulama kernel'i bozamaz) · **Kararlılık** (uygulama çökse bile kernel ayakta kalır) · **İzolasyon** (process'ler birbirinin belleğine erişemez) · **Yetkilendirme** (kritik işlemler sadece kernel'da).

#### 4. Sistem çağrısı (system call)
Uygulamanın kernel'dan hizmet istemesinin **tek yolu**; user mode'dan kernel mode'a **kontrollü bir kapı**dır. Uygulama "şu dosyaya yaz" der; işi kernel yapar, sonucu döndürür. **libc** bu çağrıları sarmalar; syscall = uygulama ile kernel arasındaki **sözleşme**.

| Syscall | Görev | Syscall | Görev |
|---|---|---|---|
| `open()` | Dosya aç | `fork()` | **Yeni process oluştur** |
| `read()` | Dosyadan oku | `exec()` | **Çalışan programı değiştir** |
| `write()` | Dosyaya yaz | `wait()` | Child process'i bekle |
| `close()` | Dosya kapat | `exit()` | Process'i sonlandır |
| `brk()` | **Heap büyüt** | `mmap()` | Bellek haritala |
| `socket()` | Ağ soketi aç | `bind()` / `listen()` | Porta bağla / bağlantı bekle |

**`printf("Merhaba\\n")` arka planda adım adım:**
```
 [user mode]   main()  ──►  printf()  (libc: metni biçimlendir, tampona koy)
                                │
                                ▼
                        write(1, "Merhaba\\n", 8)     ← sistem çağrısı
 ───────────────────────────── mod geçişi ─────────────────────────────
 [kernel mode]          kernel write()  ──►  terminal sürücüsü  ──►  ekran
```
`write(fd, veri, n)`: **fd 1 = stdout**, 2 = stderr, 0 = stdin; **n = yazılacak bayt sayısı**; dönüş değeri yazılan bayt sayısıdır. `write(1, "Merhaba\\n", 3)` sadece **"Mer"** yazar.
**Tamponlama tuzağı:** printf çıktıyı önce libc tamponunda biriktirir; write ise doğrudan kernel'a gider. Çıktı bir dosyaya/boruya yönlendirilmişse printf ile write'ın sırası **karışabilir** → `fflush(stdout)` tamponu hemen boşaltır.

#### 5. Kernel mimarileri
| Mimari | Yapı | Örnek | Artı | Eksi |
|---|---|---|---|---|
| **Monolithic** | Tüm servisler (sürücü, dosya sistemi…) **aynı adres alanında**, kernel içinde | **Linux** | Hızlı (servisler arası çağrı ucuz) | Bir sürücü hatası **tüm sistemi** çökertebilir |
| **Microkernel** | Minimal kernel; servisler **ayrı process'lerde** (user mode) | **Minix** | Güvenli, hata izole | Daha yavaş (mesajlaşma maliyeti) |
| **Hybrid** | Karma yaklaşım | **Windows, macOS** | Denge | — |

### Bölüm B — Derleme Zinciri: kaynak koddan çalıştırılabilir dosyaya

#### 6. Dört adım ve ürettikleri dosyalar
```
 merhaba.c ──gcc -E──► merhaba.i ──gcc -S──► merhaba.s ──gcc -c──► merhaba.o ──gcc──► merhaba
  kaynak kod    cpp      ön işlenmiş   cc1     assembly      as      obje (ELF      ld    çalıştırılabilir
  (5-7 satır)            (800+ satır)          (metin)               relocatable)        (ELF executable)
```
| Adım | Komut | Araç | Girdi → Çıktı | Ne olur? | Çıktı insan okuyabilir mi? |
|---|---|---|---|---|---|
| 1. Ön işleme | `gcc -E merhaba.c -o merhaba.i` | **cpp** | `.c` → **`.i`** | `#include` dosyaları **kopyalanır**, `#define` makroları yerleştirilir, **yorumlar silinir** | Evet (C kodu) |
| 2. Derleme | `gcc -S merhaba.i -o merhaba.s` | **cc1** | `.i` → **`.s`** | C kodu **assembly**'ye çevrilir; sözdizimi hataları burada yakalanır | Evet (assembly) |
| 3. Assembly | `gcc -c merhaba.s -o merhaba.o` | **as** | `.s` → **`.o`** | Assembly **makine koduna** çevrilir | Hayır (ikili) |
| 4. Bağlama | `gcc merhaba.o -o merhaba` | **ld** | `.o` + kütüphaneler → **çalıştırılabilir** | Tanımsız semboller (printf/puts) çözülür, başlangıç kodu (crt) eklenir | Hayır (ikili) |

Tek adımda: `gcc merhaba.c -o merhaba` (dört adımı arka planda yapar, ara dosyaları siler). Kısa yol: `gcc -c merhaba.c` doğrudan `.o` üretir.
**Hangi hata hangi aşamada?** Eksik `;` veya yanlış tip → **derleme** (cc1) · `#include <yok.h>` bulunamadı → **ön işleme** · `undefined reference` / `multiple definition` → **bağlama** (ld).

#### 7. Assembly'yi okumak
```
  int x = 5;           movl  $5, -4(%rbp)      # x stack'te rbp-4 adresinde; oraya 5 yaz
  x = x + 3;           movl  -4(%rbp), %eax    # eax = x        (bellekten register'a)
                       addl  $3, %eax          # eax += 3
                       movl  %eax, -4(%rbp)    # x = eax        (register'dan belleğe)
```
`$5` sabit sayı · `%eax` register · `-4(%rbp)` stack'teki yerel değişken · `movl` taşı, `addl` topla (`l` = 32 bit).
`printf("Merhaba!\\n")` assembly'de **`call puts@PLT`** olur: metin sabit, **format belirteci yok ve `\\n` ile bitiyor** → gcc daha basit ve hızlı **puts**'u seçer (puts zaten satır sonu ekler). `@PLT` = fonksiyon çalışma anında paylaşımlı kütüphaneden bulunacak.

#### 8. Obje dosyası ve nm çıktısını okumak
```
$ file merhaba.o
merhaba.o: ELF 64-bit LSB relocatable, x86-64       ← "relocatable" = obje, henüz adresleri kesin değil
$ nm merhaba.o
                 U puts                              ← U = Undefined: burada YOK, bağlamada aranacak
0000000000000000 T main                              ← T = Text: .text bölümünde TANIMLI fonksiyon
```
| nm harfi | Anlamı |
|---|---|
| **T** / t | `.text`'te tanımlı fonksiyon (global / yerel-static) |
| **U** | **Tanımsız** — başka bir dosyadan/kütüphaneden gelecek |
| **D** / d | `.data`'da başlatılmış global / static değişken |
| **B** / b | `.bss`'te başlatılmamış global / static değişken |
| R | `.rodata` salt-okunur veri (string sabitleri) |

Obje dosyası = makine kodu + semboller (main) + **tanımsız semboller** (printf) + yeniden konumlandırma bilgisi → **çalıştırılabilir DEĞİLDİR** (`./merhaba.o` → `cannot execute binary file`).

#### 9. Bağlama (linking), linker hataları, statik ve dinamik bağlama
Linker (**ld**) `merhaba.o` + **libc.so** + başlangıç kodu (**crt0.o** / crt1.o: `_start`, main'i çağıran kod) dosyalarını birleştirir.
```c
int topla(int a, int b);   // sadece prototip
int main() { return topla(2, 3); }
```
→ derleme **geçer** (prototip yeterli) ama bağlamada: **`undefined reference to 'topla'`** → tanım yok ya da kütüphane eksik (pthread fonksiyonları için **`-pthread`**).
`gcc a.c b.c -o prog` → **`multiple definition of 'yardimci'`** → aynı fonksiyon iki dosyada tanımlı; birinde tanım, diğerinde sadece prototip olmalı.

| | Dinamik bağlama (varsayılan) | Statik bağlama (`gcc -static`) |
|---|---|---|
| Kütüphane kodu | Çalıştırılabilire **kopyalanmaz**; çalışırken `libc.so.6` yüklenir | Çalıştırılabilirin **içine kopyalanır** (`libc.a`) |
| Dosya boyutu | Küçük | Büyük |
| `ldd` çıktısı | Kütüphane listesi | `not a dynamic executable` |
| Güncelleme | libc güncellenince tüm programlar faydalanır | Yeniden derlemek gerekir |
| `nm` | `U puts@GLIBC_2.2.5` | puts tanımlı (T) |

#### 10. ELF formatı
Linux'un çalıştırılabilir/obje dosya biçimi **ELF**'tir (Executable and Linkable Format).
```
 ┌──────────────────────┐
 │ ELF Header           │  mimari (x86-64), tip (relocatable / executable), giriş noktası
 ├──────────────────────┤
 │ .text                │  makine kodu (main, fonksiyonlar)
 │ .rodata              │  salt-okunur sabitler ("Merhaba!")
 │ .data                │  BAŞLATILMIŞ global/static:   int sayac = 5;
 │ .bss                 │  BAŞLATILMAMIŞ global/static: int toplam;  (dosyada yer kaplamaz, 0 ile başlar)
 ├──────────────────────┤
 │ Sembol tablosu       │  main, printf … gibi isim → adres eşleşmeleri
 └──────────────────────┘
```
Yerel (fonksiyon içi) değişkenler ELF'te değil, çalışma anında **stack**'te oluşur.

#### 11. Loader: dosyadan process'e
```
  Disk: ./program (ELF)  ──exec()──►  RAM: kod yüklendi, veri hazır  ──►  Process (PID, çalışıyor)
```
Kabuk `fork()` ile kendini kopyalar, kopya **`execve()`** ile yerine programı yükler; **loader** ELF bölümlerini belleğe yerleştirir, dinamik bağlayıcı (`ld-linux-x86-64.so.2`) paylaşımlı kütüphaneleri bağlar, `_start` → `main` çağrılır.

#### 12. ldd ve strace çıktılarını okumak
```
$ ldd merhaba
    linux-vdso.so.1                                     ← kernel'in sağladığı sanal kütüphane (hızlı syscall)
    libc.so.6 => /lib/x86_64-linux-gnu/libc.so.6        ← C kütüphanesi (printf burada)
    /lib64/ld-linux-x86-64.so.2                         ← dinamik bağlayıcı/yükleyici
```
```
$ strace ./merhaba
execve("./merhaba", ...) = 0           ← program belleğe yüklendi (exec)
brk(NULL)              = 0x55a4...     ← heap sınırı soruldu
mmap(NULL, 8192, ...)  = 0x7f3c...     ← bellek haritalandı (libc yükleniyor)
write(1, "Merhaba, dünya!\\n", 17) = 17 ← printf'in asıl işi: fd 1'e 17 bayt yazıldı
exit_group(0)          = ?             ← return 0 → process bitti
+++ exited with 0 +++
```
Her satır: **`syscall_adı(argümanlar) = dönüş değeri`**. "Merhaba, dünya!\\n" 17 bayttır çünkü UTF-8'de **'ü' 2 bayt**tır. → *"Bir program çalıştırmak, bir dizi sistem çağrısı yapmaktır."*

#### 13. Linux gözlem komutları
| Komut | Ne gösterir? | Çıktıda bak |
|---|---|---|
| `uname -a` | Kernel ve sistem bilgisi | Kernel sürümü (5.15.0), mimari (x86_64) |
| `ps -ef` | Tüm process'ler (**anlık, statik** liste) | UID, **PID**, **PPID**, CMD — PID 1 `/sbin/init` |
| `top` | **Canlı** process izleme | %CPU, %MEM, Tasks (running/sleeping) |
| `free -h` | Bellek kullanımı | Mem total/used/free, Swap |
| `df -h` | Disk kullanımı | Size, Used, Avail, Use%, **Mounted on** (bağlandığı yer) |
| `lsblk` | Blok cihazlar (diskler, bölümler) | sda, sda1 … |
| `uptime` | Sistem ne kadar süredir açık | up 2 days |

#### 14. Yaygın hatalar
| Mesaj | Neden | Çözüm |
|---|---|---|
| `command not found: gcc` | Derleyici kurulu değil | `sudo apt install build-essential` |
| `undefined reference to X` | Fonksiyon tanımlı değil / kütüphane eksik | Tanımı ekle; pthread için `-pthread` |
| `cannot execute binary file` | Yanlış mimari ya da **.o dosyası** çalıştırılıyor | Önce bağla (`gcc x.o -o x`) |
| `No such file or directory` / `command not found` | `./` olmadan çalıştırılıyor | `./program` |

**Neden önemli?** Hata ayıklama (derleme mi, linker mı?) · performans (gereksiz include derlemeyi uzatır) · güvenlik (çalıştırılabilir format bilinmeli) · process kavramı (loader → process) · bağımlılıklar (ldd) · sistem yöneticiliği (paketler, .so dosyaları).

#### ⚠️ Sınav Tuzakları & Dikkat Edilecekler
| Tuzak | Doğrusu |
|---|---|
| `-S`'i obje sanmak | `-E` → .i · **`-S` → .s (assembly)** · **`-c` → .o (obje)** |
| `.o` dosyasını çalıştırmak | Relocatable; bağlanmadan çalışmaz |
| `U` harfini "unused" sanmak | **U = Undefined** (bağlamada çözülecek) |
| "Prototip varsa link de geçer" | Prototip derlemeyi geçirir; **tanım yoksa bağlama** hatası |
| `.data` / `.bss` karıştırmak | `int a = 5;` → .data · `int b;` → .bss (global için) |
| Yerel değişkeni ELF bölümü sanmak | Yerel değişken stack'te, çalışma anında |
| printf'i "doğrudan ekrana yazar" sanmak | printf → libc → **write** syscall → kernel |
| `write(1, s, 3)` | Sadece ilk **3 bayt** yazılır |
| strace'teki 1 | PID değil, **stdout dosya tanımlayıcısı** |
| Kernel mimarisi örnekleri | Monolithic = Linux · Microkernel = Minix · Hybrid = Windows/macOS |
| `fork` / `exec` | fork **yeni process** yaratır; exec mevcut process'in **programını değiştirir** |
| `ps -ef` / `top` | ps anlık liste, top canlı |
| Statik / dinamik | Dinamik: ldd kütüphaneleri listeler · Statik (`-static`): kütüphane dosyanın içinde, ldd "not a dynamic executable" |
""",
            "concepts": [
                ('Kernel', "Donanıma doğrudan erişebilen tek yazılım; açılışta ilk yüklenir, bellekte kalır; Linux'ta vmlinuz."),
                ('User / Kernel mode', 'Kısıtlı uygulama modu / donanıma tam erişimli yetkili mod; geçiş yalnızca syscall ile.'),
                ('System call', "User mode'dan kernel mode'a kontrollü kapı (open, read, write, fork, exec, brk…)."),
                ('libc', "printf, malloc gibi fonksiyonlarla syscall'ları sarmalayan C kütüphanesi (libc.so.6)."),
                ('fork / exec', "Yeni process oluştur / mevcut process'in çalıştırdığı programı değiştir."),
                ('Monolithic / Microkernel', "Tüm servisler kernel'de, hızlı (Linux) / minimal kernel, güvenli ama yavaş (Minix)."),
                ('cpp → cc1 → as → ld', 'Ön işleme (.i) → derleme (.s) → assembly (.o) → bağlama (çalıştırılabilir).'),
                ('.o (obje)', 'ELF relocatable; tanımsız semboller içerir, tek başına çalışmaz.'),
                ('nm: U / T', "U tanımsız sembol (bağlamada çözülür) / T .text'te tanımlı fonksiyon."),
                ('ld (linker)', "Obje dosyalarını, libc'yi ve crt başlangıç kodunu birleştirir; undefined reference burada çıkar."),
                ('Statik / dinamik bağlama', 'Kütüphane dosyaya kopyalanır (-static) / çalışırken .so olarak yüklenir (varsayılan).'),
                ('ELF', 'Header, .text, .rodata, .data (başlatılmış), .bss (başlatılmamış), sembol tablosu.'),
                ('Loader', "exec ile ELF'i belleğe yükleyip process'e dönüştüren mekanizma."),
                ('ldd / strace', 'Paylaşımlı kütüphaneleri listeler / programın sistem çağrılarını izler.'),
            ],
            "must": [
                "Kernel = donanıma doğrudan erişen tek yazılım; Linux'ta vmlinuz",
                "User mode donanıma erişemez → syscall ile kernel'a istek; iki mod: güvenlik, kararlılık, izolasyon, yetkilendirme",
                'printf → libc → write syscall → kernel → ekran; write(1, s, n): fd 1 stdout, n bayt',
                "fork = yeni process · exec = programı değiştir · wait = child'ı bekle · brk = heap büyüt · mmap = bellek haritala",
                'Monolithic (Linux) · Microkernel (Minix) · Hybrid (Windows, macOS)',
                'gcc -E → .i (cpp, 800+ satır) · -S → .s (cc1, assembly) · -c → .o (as, obje) · gcc → çalıştırılabilir (ld)',
                'printf("…\\n") → assembly\'de call puts@PLT',
                'nm: U = tanımsız, T = .text, D = .data, B = .bss',
                'undefined reference / multiple definition = linker (bağlama) hatası',
                ".data başlatılmış, .bss başlatılmamış global; yerel değişken stack'te",
                'Dinamik bağlama varsayılan (ldd → libc.so.6); -static ile kütüphane dosyaya gömülür',
                'strace: execve → brk → mmap → write(1, …, 17) = 17 → exit_group(0)',
                'uname -a · ps -ef (statik) · top (canlı) · free -h (bellek) · df -h (disk) · lsblk · uptime',
            ],
            "cheat": [
                {"title": 'Derleme zinciri', "columns": ['Adım', 'Komut', 'Araç', 'Çıktı'], "rows": [
                    ['1. Ön işleme', 'gcc -E merhaba.c -o merhaba.i', 'cpp', '.i (800+ satır)'],
                    ['2. Derleme', 'gcc -S merhaba.i -o merhaba.s', 'cc1', '.s (assembly)'],
                    ['3. Assembly', 'gcc -c merhaba.s -o merhaba.o', 'as', '.o (ELF relocatable)'],
                    ['4. Bağlama', 'gcc merhaba.o -o merhaba', 'ld', 'ELF executable'],
                ]},
                {"title": 'Hata hangi aşamada?', "columns": ['Hata', 'Aşama'], "rows": [
                    ['yok.h: No such file', 'Ön işleme'],
                    ["expected ';' / tip hatası", 'Derleme'],
                    ['undefined reference to X', 'Bağlama'],
                    ['multiple definition of X', 'Bağlama'],
                    ['cannot execute binary file', 'Çalıştırma (.o çalıştırıldı)'],
                ]},
                {"title": 'Yaygın sistem çağrıları', "columns": ['Syscall', 'İş'], "rows": [
                    ['open / close', 'Dosya aç / kapat'],
                    ['read / write', 'Oku / yaz'],
                    ['fork', 'Yeni process'],
                    ['exec', 'Programı değiştir'],
                    ['wait', "Child'ı bekle"],
                    ['exit', 'Sonlandır'],
                    ['brk', 'Heap büyüt'],
                    ['mmap', 'Bellek haritala'],
                    ['socket / bind / listen', 'Soket aç / porta bağla / bağlantı bekle'],
                ]},
                {"title": 'nm harfleri ve ELF bölümleri', "columns": ['Harf / bölüm', 'Anlam'], "rows": [
                    ['T / .text', 'Fonksiyon kodu'],
                    ['U', 'Tanımsız (bağlamada çözülecek)'],
                    ['D / .data', 'Başlatılmış global/static'],
                    ['B / .bss', 'Başlatılmamış global/static'],
                    ['R / .rodata', 'Salt-okunur sabitler'],
                ]},
                {"title": 'İnceleme ve gözlem komutları', "columns": ['Komut', 'Ne gösterir?'], "rows": [
                    ['file', 'Dosya türü (relocatable / executable)'],
                    ['nm', 'Semboller'],
                    ['ldd', 'Paylaşımlı kütüphaneler'],
                    ['objdump -d', 'Makine kodunu assembly olarak'],
                    ['strace', 'Sistem çağrıları'],
                    ['uname -a', 'Kernel bilgisi'],
                    ['ps -ef / top', "Process'ler (statik / canlı)"],
                    ['free -h / df -h', 'Bellek / disk'],
                    ['lsblk / uptime', 'Blok cihazlar / açık kalma süresi'],
                ]},
                {"title": 'Kernel mimarileri', "columns": ['Mimari', 'Örnek', 'Artı / eksi'], "rows": [
                    ['Monolithic', 'Linux', 'Hızlı / bir hata tüm sistemi çökertebilir'],
                    ['Microkernel', 'Minix', 'Güvenli / daha yavaş'],
                    ['Hybrid', 'Windows, macOS', 'Karma'],
                ]},
                {"title": 'Yaygın hatalar', "columns": ['Mesaj', 'Çözüm'], "rows": [
                    ['command not found: gcc', 'sudo apt install build-essential'],
                    ['undefined reference to X', 'Tanım / kütüphane ekle (-pthread)'],
                    ['cannot execute binary file', 'Yanlış mimari ya da .o çalıştırılıyor'],
                    ['No such file or directory', './program'],
                ]},
            ],
            "images": [("c_os_katmanlari.jpg", "İşletim sistemi katmanları (Hafta03 s.4)"),
                       ("c_user_kernel_mode.jpg", "User mode (kısıtlı) ve kernel mode (yetkili); syscall geçişi (s.8)"),
                       ("c_printf_syscall.jpg", "printf çağrısı arka planda: libc → write syscall → kernel → terminal (s.12)"),
                       ("c_derleme_zinciri.jpg", "Derleme zinciri: .c → .i → .s → .o → çalıştırılabilir (s.15)"),
                       ("c_elf_formati.jpg", "ELF dosya formatı: header, .text, .data, .bss, sembol tablosu (s.25)"),
                       ("c_strace.jpg", "strace ./merhaba çıktısı (s.28)")],
            "templates": ["c_derleme_zinciri", "c_assembly_karsilik", "c_write_syscall", "c_elf_bolumler", "c_linker_hata"],
        },
        {
            "id": "c-h4",
            "title": "Hafta 4 — Process (Program vs Process, PCB, Durumlar, fork / wait / exec, Zombi & Yetim)",
            "sources": ["Process.pdf"],
            "summary": """
**Geçen hafta:** OS'in görevleri, kernel ve user/kernel mode, system call, derleme zinciri (.c → .i → .s → .o → binary), ELF ve loader, strace.
**Bu hafta:** program vs process · PCB · process durumları · `fork()` · `getpid()/getppid()` · `wait()` · `exec()` · zombi ve yetim process.

#### 1. Program ≠ Process
* **Program:** diskte duran dosya (`./merhaba`) — **statik**.
* **Process:** çalışan program, OS'teki canlı karşılığı (PID: 4521) — **dinamik**. Aynı program iki kez çalıştırılırsa **iki ayrı process** (iki PID) olur.

**Her process'in kendine ait olanları:** PID · bellek alanı (**kod, veri, heap, stack**) · program counter (**PC** — hangi komutta kaldı?) ·
CPU register'ları · açık dosyaları (stdin, stdout, dosyalar) · bir **parent**'ı (kendisini yaratan process) · bir **durumu**.

#### 2. PCB — Process Control Block
Kernel her process için bir PCB tutar; process'i durdurup sonra kaldığı yerden devam ettirebilmek (**context switch**) için gereken her şey buradadır:

| Alan | Örnek |
|---|---|
| Process ID (PID) | 4521 |
| Process State | RUNNING |
| Program Counter | 0x4005A0 |
| CPU Registers | rax, rbx, rcx… |
| Memory Info | text, data, heap, stack |
| Open Files | stdin, stdout, fd=3… |
| Parent PID (PPID) | 3120 |
| Scheduling Info | priority, time slice |

#### 3. Process durumları (state diagram)
**NEW → (admitted) → READY → (dispatch) → RUNNING → (exit) → TERMINATED**
* RUNNING → **(interrupt)** → READY: zaman dilimi bitti, CPU başkasına verildi
* RUNNING → **(I/O wait)** → WAITING: disk/klavye/ağ bekleniyor
* WAITING → **(I/O done)** → READY: beklenen olay gerçekleşti (doğrudan RUNNING'e değil!)

**Tek çekirdekli CPU'da bir anda SADECE 1 process çalışır**; birden fazlası READY olabilir. OS saniyede yüzlerce kez değiştirir →
kullanıcı **paralel** sanır ama bu **eşzamanlılıktır (concurrency)**. Gerçek paralellik çok çekirdekli CPU'da mümkündür.

#### 4. fork() — yeni process yaratma
`fork()` çağıran process'in (**parent**) **kopyası** olan yeni bir process (**child**) yaratır. İkisi de `fork()`'tan **sonraki satırdan** devam eder.
```c
printf("fork'tan önce\\n");
pid_t pid = fork();
printf("fork'tan sonra\\n");   // iki kez yazılır: parent + child
```
**Dönüş değeri — aynı kod, farklı davranış:**
* **Parent'ta:** child'ın PID'i (**> 0**) · **Child'da:** **0** · **Hata:** **−1** (< 0)
```c
pid_t pid = fork();
if (pid < 0)       { printf("fork başarısız!\\n"); return 1; }
else if (pid == 0) { printf("CHILD: PID=%d, Parent=%d\\n", getpid(), getppid()); }
else               { printf("PARENT: PID=%d, Child=%d\\n", getpid(), pid); }
```
Gerekli başlıklar: `<unistd.h>` (fork, getpid, getppid, exec, sleep), `<sys/types.h>` (pid_t), `<sys/wait.h>` (wait, WIFEXITED, WEXITSTATUS).

**fork sonrası bellek:** child, parent'ın kod/veri/heap/stack'inin **kopyasını** alır; **ayrı bellek alanları** vardır.
`int x = 100;` → fork → child `x = 200` yapar → child **200**, parent hâlâ **100** yazar. Biri değişince diğeri etkilenmez.

**Process ağacı:** her process'in bir parent'ı vardır: `init/systemd (PID 1) → sshd → bash (3120) → ./program (4521), ps (4522)`.
`ps -ef --forest` ağacı girintili gösterir (PPID sütunu parent'ın PID'i).

#### 5. wait() — child process'i bekleme
`wait(&status)` parent'ı **child bitene kadar bloke eder**; child bitince parent devam eder ve child'ın **çıkış durumunu** alır,
biten child **toplanır (reap)** — kaynakları serbest kalır.
```c
int status;
wait(&status);
if (WIFEXITED(status))                       // normal mi bitti?
    printf("child %d ile bitti\\n", WEXITSTATUS(status));   // return 42 → 42
```
**wait vs sleep:** `sleep(n)` kör bekleme — süreye bağlı, çocuk erken bitse de beklersin · `wait` akıllı bekleme — duruma bağlı, çocuk biter bitmez devam eder ve
**çıkış kodunu verir**. Doğrusu `wait` veya `waitpid` kullanmak.

#### 6. Zombi ve yetim process
| | **Zombi (zombie)** | **Yetim (orphan)** |
|---|---|---|
| Durum | Çocuk öldü ama parent **wait() çağırmadı** | **Parent öldü**, çocuk yaşıyor |
| Sonuç | Kaynak yok, sadece PID (süreç tablosu girdisi) kalır | **init (PID 1) evlat edinir** |
| Gözlem | `ps`'te **`<defunct>`** görünür | Yeni **PPID = 1**, sistem çalışmaya devam eder |

#### 7. exec() — program değiştirme
`exec` ailesi (`execl`, `execv`, `execvp`…) mevcut process'in **programını tamamen değiştirir**: kod, veri, bellek yenisiyle değişir, **PID aynı kalır**.
**Başarılı olursa geri DÖNMEZ** — exec'ten sonraki satır sadece exec **başarısız** olursa çalışır.
```c
printf("exec öncesi\\n");
execl("/bin/ls", "ls", "-l", NULL);   // argüman listesi NULL ile biter
printf("exec başarısız!\\n");          // sadece hata durumunda
```
Önce: PID 4521, çalışan bash → exec → Sonra: PID 4521, çalışan ls.

#### 8. fork + exec + wait = klasik shell modeli
Shell bir komutu şöyle çalıştırır: **parent fork() → child exec(ls) → parent wait(&status) → ls biter → parent devam eder.**
```c
pid_t pid = fork();
if (pid == 0) { execl("/bin/ls", "ls", "-l", NULL); perror("exec başarısız"); return 1; }
else          { int status; wait(&status); printf("Komut bitti, çıkış kodu: %d\\n", WEXITSTATUS(status)); }
```
**fork nerelerde kullanılır?** shell komutları (en yaygın) · sunucular — her bağlantı için bir child (Apache, nginx fork modu) · paralel veri işleme · test araçları (izole ortam).
Web sunucusu: `accept` → `fork()`; child `close(server)`, `handle_client`, `exit(0)`; parent `close(client)` ve zombi kalmasın diye `waitpid(-1, NULL, WNOHANG)`.

#### 9. Yaygın fork hataları
1. **Dönüş değerini kontrol etmemek** — parent/child ayrımı yapılmazsa iki process aynı kodu çalıştırır.
2. **Child'da exec'i unutmak** — child aynı programı çalıştırmaya devam eder.
3. **Parent'ta wait'i unutmak** — **zombi process** oluşur.
4. **Döngü içinde fork** — `for (int i = 0; i < 3; i++) fork();` → her turda process sayısı ikiye katlanır: **2³ = 8 process** (1 orijinal + 7 yeni).

**Kod okuma alıştırması:** `printf("A"); fork(); printf("B"); fork(); printf("C");` → **1 A, 2 B, 4 C** (n fork → 2ⁿ process).
*Not:* çıktı terminal yerine dosyaya/boruya yönlendirilirse printf tamponu fork'la kopyalandığından satırlar tekrar görünebilir; `fflush(stdout)` bunu önler.

**Uygulama görevleri:** 1) parent/child PID karşılaştır · 2) fork sonrası bellek izolasyonu · 3) wait ile çıkış kodu · 4) exec ile başka program ·
5) mini shell (fork + exec + wait) · 6) fork döngüsü kaç process yaratır?
""",
            "concepts": [
                ("Process", "Çalışan program; kendi PID'i, belleği, PC'si, register'ları ve açık dosyaları vardır."),
                ("PCB", "Kernel'in her process için tuttuğu kayıt: PID, durum, PC, register'lar, bellek, dosyalar, PPID, zamanlama."),
                ("Concurrency", "Tek çekirdekte hızlı geçişlerle eşzamanlılık; gerçek paralellik çok çekirdekte."),
                ("fork()", "Çağıranın kopyası olan child'ı yaratır; parent'ta child PID, child'da 0, hatada −1 döner."),
                ("wait()", "Parent'ı child bitene kadar bloke eder; çıkış durumunu alır ve child'ı toplar."),
                ("exec()", "Process'in programını değiştirir, PID aynı kalır; başarılıysa geri dönmez."),
                ("Zombi", "Bitmiş ama parent'ı wait() yapmamış process; ps'te <defunct>."),
                ("Yetim", "Parent'ı ölmüş process; init (PID 1) evlat edinir."),
                ("WEXITSTATUS", "wait'ten gelen status içinden child'ın çıkış kodunu çıkarır."),
            ],
            "must": [
                "Program statik (diskte), process dinamik (çalışan, PID'li)",
                "PCB: PID, state, PC, register'lar, memory info, open files, PPID, scheduling info",
                "Durumlar: new → ready → running → waiting / terminated; I/O done → READY'ye döner",
                "Tek çekirdekte aynı anda 1 process çalışır (concurrency ≠ parallelism)",
                "fork() dönüşü: parent'ta child PID (> 0), child'da 0, hata −1",
                "fork sonrası bellek kopyadır: child'daki değişiklik parent'ı etkilemez",
                "wait(&status) + WIFEXITED / WEXITSTATUS → çıkış kodu; wait yoksa zombi",
                "Zombi: child öldü, parent wait yapmadı (<defunct>) · Yetim: parent öldü, PPID = 1",
                "exec başarılıysa geri dönmez, PID değişmez",
                "Shell modeli: fork + exec + wait · n kez fork → 2ⁿ process (for i<3 → 8)",
            ],
            "cheat": [
                {"title": "Sistem çağrıları", "columns": ["Çağrı", "Ne yapar?", "Dönüş / not"], "rows": [
                    ["fork()", "Çağıranın kopyası child'ı yaratır", "Parent: child PID · Child: 0 · Hata: −1"],
                    ["getpid() / getppid()", "Kendi PID'i / parent'ın PID'i", "<unistd.h>"],
                    ["wait(&status)", "Child bitene kadar bekler", "Biten child'ın PID'i; WEXITSTATUS(status) çıkış kodu"],
                    ["waitpid(-1, NULL, WNOHANG)", "Beklemeden biten child'ları toplar", "Sunucularda zombi önleme"],
                    ["execl(yol, ad, arg…, NULL)", "Programı değiştirir", "Başarılıysa dönmez; PID aynı"],
                    ["sleep(n)", "n saniye kör bekleme", "Çıkış kodu vermez"]]},
                {"title": "Process durum geçişleri", "columns": ["Geçiş", "Olay"], "rows": [
                    ["NEW → READY", "admitted"], ["READY → RUNNING", "dispatch (zamanlayıcı seçti)"], ["RUNNING → READY", "interrupt (zaman dilimi bitti)"],
                    ["RUNNING → WAITING", "I/O wait"], ["WAITING → READY", "I/O done"], ["RUNNING → TERMINATED", "exit"]]},
                {"title": "Zombi vs yetim", "columns": ["", "Zombi", "Yetim"], "rows": [
                    ["Kim öldü?", "Child", "Parent"], ["Neden?", "Parent wait() çağırmadı", "Parent child'dan önce bitti"],
                    ["Belirti", "ps'te `<defunct>`", "PPID = 1 (init evlat edinir)"]]},
                {"title": "fork sayma", "columns": ["Kod", "Process sayısı"], "rows": [
                    ["fork(); (1 kez)", "2"], ["fork(); fork(); (2 kez)", "4 → A×1, B×2, C×4"], ["for (i = 0; i < 3; i++) fork();", "2³ = 8"],
                    ["n kez fork", "2ⁿ (2ⁿ − 1 yeni)"]]},
            ],
            "images": [("c_program_process.jpg", "Program (statik) ≠ Process (dinamik) (Process.pdf s.4)"),
                       ("c_pcb.jpg", "PCB — Process Control Block alanları (s.6)"),
                       ("c_process_durumlari.jpg", "Process durum diyagramı (s.7)"),
                       ("c_fork_bellek.jpg", "fork sonrası parent ve child'ın ayrı bellek kopyaları (s.13)"),
                       ("c_wait_zaman.jpg", "wait(): parent child bitene kadar bloke olur (s.17)"),
                       ("c_zombi_yetim.jpg", "Zombi ve yetim process (s.19)"),
                       ("c_shell_modeli.jpg", "fork + exec + wait: klasik shell modeli (s.23)")],
            "templates": ["c_fork_basit", "c_fork_pid", "c_fork_bellek", "c_wait", "c_exec", "c_fork_exec_wait", "c_fork_sayma"],
        },
        {
            "id": "c-h5",
            "title": "Hafta 5 — Threads / İş Parçacıkları (pthread, Bellek Modeli, Concurrency, Paralel Toplam, Race Condition)",
            "sources": ["BBO103_Threads.pdf"],
            "summary": """
**Geçen hafta:** Process kavramı, PCB, process durumları, `fork()`, `wait()`, `exec()`, zombi ve yetim process'ler.
**Bu hafta:** Neden thread? · Process vs Thread bellek modeli · Concurrency vs Parallelism · POSIX `pthread` API'si (`pthread_create`, `pthread_join`, `pthread_self`, `pthread_detach`, `pthread_exit`) · `struct` ile çoklu argüman · döngüde thread ve `&i` tuzağı · fork-join paralel toplam · **Race Condition** ve thread-safe (`_r`) fonksiyonlar.

#### 1. Neden Thread? Process'in sınırları ve Thread tanımı
* **Process (hatırlatma):** çalışan programın bellekteki izole örneği; kendi adres alanı (kod, veri, heap, stack), PID'i, dosya tanımlayıcıları ve sinyal handler'ları vardır.
  * `fork()` ile yeni process oluşturmak **pahalıdır (~ms mertebesi)**.
  * İki process arasında veri paylaşımı zordur: **pipe, shared memory, socket** gibi IPC mekanizmaları gerekir.
* **Thread (iş parçacığı):** bir process'in **içinde** çalışan **hafif (lightweight)** yürütme birimidir — **"işletim sisteminin planladığı en küçük birim"**.
  * Her process başladığında içinde **en az bir thread** vardır: **`main thread`**.
  * Thread oluşturmak çok hızlıdır: **`pthread_create` ~µs (mikrosaniye)** mertebesindedir.

#### 2. Thread'lerin bellek modeli: ne paylaşılır, ne özeldir?
| Bölge / Kaynak | Durum | Sonuç |
|---|---|---|
| **Kod (`.text`)** | **PAYLAŞILAN** | Tüm thread'ler aynı fonksiyon kodlarını çalıştırabilir |
| **Veri (`.data`, `.bss`)** | **PAYLAŞILAN** | **Global ve `static` değişkenleri tüm thread'ler doğrudan görür ve değiştirebilir** |
| **Heap (`malloc`)** | **PAYLAŞILAN** | Pointer'ı bilen her thread dinamik belleğe erişebilir |
| **Açık dosyalar (fd)** | **PAYLAŞILAN** | Bir thread'in açtığı dosyayı diğeri okuyup yazabilir |
| **Stack (yığın)** | **HER THREAD'E ÖZEL** | Her thread'in **yerel değişkenleri** ve fonksiyon çağrı zinciri kendine özeldir |
| **CPU Register'ları & PC** | **HER THREAD'E ÖZEL** | Her thread hangi komutta kaldığını (**Program Counter**) ayrı tutar |

> **Kritik sınav sorusu:** *Bir process içindeki tek bir thread çökerse (örneğin geçersiz pointer ile Segmentation Fault üretirse) ne olur?*
> Aynı adres alanını paylaştıkları ve hata izolasyonu düşük olduğu için **tüm process (içindeki bütün thread'lerle birlikte) çöker!**

#### 3. Process vs Thread karşılaştırma tablosu (s.26)
| Özellik | Process | Thread |
|---|---|---|
| **Adres alanı** | Ayrı (izole) | **Paylaşılan** |
| **Oluşturma hızı** | Yavaş (**~ms**, `fork`) | Hızlı (**~µs**, `pthread_create`) |
| **Bellek tüketimi** | Ağır | Hafif (yalnız ek stack, tipik ~8 MB sanal) |
| **İletişim** | Pipe, shared memory, socket | **Doğrudan bellek** (global / heap) |
| **Hata izolasyonu** | **Yüksek** (biri çökerse diğeri yaşar) | **Düşük** (biri çökerse tüm process çöker) |
| **Context switch** | Pahalı (sayfa tablosu/TLB değişir) | **Ucuz** (aynı adres alanı korunur) |

#### 4. Concurrency vs Parallelism ve Thread yaşam döngüsü
* **Concurrency (Eş zamanlılık):** birden fazla işin **aynı zaman aralığında ilerlemesi**. Tek çekirdekte de hızlı geçişlerle (interleaving: `T1 → T2 → T1 → T2`) gerçekleşir.
* **Parallelism (Paralellik):** birden fazla işin **farklı çekirdeklerde gerçekten aynı anda** çalışmasıdır. Thread'ler concurrency sağlar; paralellik donanıma (çok çekirdek) ve tasarıma bağlıdır.
* **Thread yaşam döngüsü (s.8):** **`Yeni (create) → Çalışır (runnable) ⇄ Bekliyor (join / block / kilit bekliyor) → Bitti (terminated)`**.

#### 5. POSIX Threads (`pthread`) kütüphanesi
* Başlık dosyası: **`#include <pthread.h>`**
* Derleme komutu: **`gcc program.c -o program -pthread`**
  * **`-pthread`** hem derleme hem bağlama (linker) seçeneğidir; unutulursa bağlama aşamasında `undefined reference to 'pthread_create'` hatası alınır.
* **Thread fonksiyonunun zorunlu imzası:** **`void *fonksiyon_adi(void *arg)`**
  * `void *` tipinde tek bir genel pointer alır, `void *` döndürür (`return NULL;` veya bir adres ya da `pthread_exit(deger);`).
```c
int pthread_create(
    pthread_t *thread,              // 1) oluşturulan thread'in kimliği buraya yazılır (çıktı)
    const pthread_attr_t *attr,     // 2) öznitelikler (NULL = varsayılan ayarlar)
    void *(*start_routine)(void *), // 3) thread'in çalıştıracağı fonksiyon
    void *arg                       // 4) fonksiyona gönderilecek argüman (yoksa NULL)
);  // Dönüş: 0 = BAŞARILI, 0 dışı = hata kodu (strerror(rc) ile metne çevrilir)
```
* **`pthread_join(pthread_t thread, void **retval)`:** belirtilen thread bitene kadar çağıran thread'i **bloke eder** (process'teki `wait()`'in karşılığı).
  * Dönüş değeri istenmiyorsa ikinci parametreye `NULL` verilir.
  * **`join` çağrılmazsa:** `main` fonksiyonu `return 0` ile bittiği anda **tüm process sonlanır**, çalışan thread'ler yarıda kesilir! Ya da uzun çalışan programlarda biten ama `join` edilmeyen thread kaynak sızıntısına ("zombie thread") yol açar.
* **`pthread_detach(t)` ve `pthread_exit(NULL)`:**
  * `pthread_detach(t)`: thread'i "ayrık (detached)" yapar; bitince kaynakları **otomatik** serbest bırakılır, artık ona `pthread_join` yapılmaz.
  * `pthread_exit(deger)`: thread fonksiyonunun içinden erken çıkış sağlar.
* **`pthread_self()` ve `pthread_equal(t1, t2)`:**
  * `pthread_self()` çağıran thread'in kendi `pthread_t` kimliğini döndürür (`main` thread'in de kimliği vardır).
  * `pthread_t` opak bir tiptir (**`int` sanılmamalıdır!**); iki kimlik `==` ile değil **`pthread_equal(t1, t2)`** ile karşılaştırılır (eşitse sıfırdan farklı döner).

#### 6. Argüman geçirme, `struct` paketi ve döngüde `&i` tuzağı
* **Tek argüman:** `int sayi = 42; pthread_create(&t, NULL, yazdir, &sayi);` → içeride `int deger = *(int *)arg;`.
* **Birden fazla argüman:** `pthread_create` tek `void *` aldığı için veriler bir **`struct`** içinde paketlenir ve struct'ın adresi (`&g`) gönderilir.
* **Döngüde thread oluşturma — iki altın kural (s.17, s.33):**
```c
pthread_t t[N];
int id[N];
for (int i = 0; i < N; i++) {
    id[i] = i;                                // KURAL 1: her thread'e AYRI bellek gözü (&id[i]) ver!
    pthread_create(&t[i], NULL, is, &id[i]);  // YANLIŞ: &i geçirmek -> tüm thread'ler değişen aynı i'yi okur!
}
for (int i = 0; i < N; i++) {                 // KURAL 2: join AYRI döngüde yapılır!
    pthread_join(t[i], NULL);                 // Aynı döngüde create+join yapılırsa sırayla çalışırlar.
}
```
* *Not:* Döngüyle açılan 10 thread'in ekrana yazma sırası (`Ben T0`, `Ben T3`, `Ben T1`…) **her çalıştırmada değişebilir**; zamanlayıcıya bağlıdır ve bu normaldir.

#### 7. Thread sayısını sınırlamak ve Fork-Join paralel hesaplama
* Her thread kendi stack'ini ayırır (Linux'ta varsayılan **~8 MB sanal bellek** → 1000 thread = **8 GB sanal bellek**).
* Pratik ideal thread sayısı: **`çekirdek sayısı × 2`** civarıdır (`nproc` komutu Linux'ta çekirdek sayısını gösterir). Çok sayıda küçük iş için sürekli thread açıp kapatmak yerine **thread havuzu (thread pool)** kullanılır.
* **Fork-Join modeli (Paralel Toplam, s.22–23, s.31):** `1.000.000` elemanlı diziyi `T = 4` parçaya böl (`bas = i*(N/T)`, `son = (i+1)*(N/T)`), her thread kendi `p[i].top` alanına yazsın (**farklı bellek gözleri → yarış yok!**), `main` tüm thread'leri `pthread_join` ile bekleyip `p[i].top` değerlerini birleştirsin.
* **Matris çarpımı (`C = A × B`, s.24):** `N×N` matriste her thread bir satırı hesaplar; her hücre bağımsız olduğu için **veri yarışı oluşmaz**.

#### 8. Race Condition (Veri Yarışı), Thread-Safe fonksiyonlar, I/O ve Debug
* **Race Condition (s.6, s.21, s.34):** İki thread paylaşılan global `int x = 0;` değişkenini döngüde `1.000.000` kez `x++` yaparsa sonuç her zaman `2.000.000` **çıkmaz**, çoğu zaman **2.000.000'den az** çıkar!
  * Nedeni: `x++` makine dilinde tek adım (atomik) değildir; **1) `x`'i oku → 2) `1` ekle → 3) `x`'e yaz** adımlarından oluşur. İki thread aynı anda eski değeri okursa **bir güncelleme kaybolur**. *(Çözüm: kilit / **mutex**.)*
* **Thread-Safe ve Reentrant (`_r`) fonksiyonlar (s.36):**
  * Kendi içinde gizli `static` tampon tutan **`strtok`, `localtime`, `asctime`** fonksiyonları **thread-safe değildir**!
  * Çok thread'li kodda **`_r` (reentrant)** son ekli güvenli karşılıkları kullanılır: **`strtok_r`, `localtime_r`, `asctime_r`**.
  * `printf` genellikle thread-safe'tir (çökmez) ancak farklı thread'lerin çıktıları satır bazında iç içe karışabilir.
* **I/O ve Async farkı (s.27, s.37, s.39):** Disk/ağ I/O CPU harcamaz; bir thread I/O beklerken diğer thread'ler CPU'da çalışmaya devam eder (web sunucusu, duyarlı UI). **Async / event loop** (Node.js, Python `asyncio`) ise tek thread içinde olay döngüsü kullanır; OS thread'lerinden farklı olarak her işin ayrı OS stack'i yoktur.
* **Debug ipuçları (s.32):** loglara `pthread_self()` eklemek, **`gcc -g -fsanitize=thread`** (ThreadSanitizer) ile yarış yakalamak, `gdb` içinde **`info threads`** komutu.

#### ⚠️ Sınav Tuzakları & Dikkat Edilecekler
| Tuzak | Doğrusu |
|---|---|
| "Her thread'in kendi heap'i / global verisi vardır" | **Yanlış!** Kod, global/static veri ve heap **ortaktır**; yalnız **stack, register ve PC** thread'e özeldir |
| "Bir thread segfault alırsa sadece o thread ölür" | **Tüm process çöker** (aynı adres alanı paylaşılır) |
| `gcc a.c -o a` ile pthread derlemek | Bağlama hatası (`undefined reference`); **`-pthread`** şart |
| Döngüde `pthread_create(..., &i)` geçirmek | Tüm thread'ler aynı `i` adresini paylaşır → **`id[i] = i; &id[i]`** kullan |
| Aynı `for` içinde `create` ve hemen `join` | Thread'ler sırayla (seri) çalışır; paralellik için **iki ayrı döngü** gerekir |
| `pthread_create` dönüşünü `fork` gibi sanmak | `pthread_create` başarıda **0**, hatada hata kodu döndürür (`strerror(rc)`) |
| `2` thread × `1.000.000` kez `x++` → hep `2.000.000` | **Race condition!** Bazen `2.000.000`'den **az** çıkar |
| `strtok` / `localtime` thread-safe sanmak | Değildir; **`strtok_r` / `localtime_r` / `asctime_r`** (reentrant) kullan |
""",
            "concepts": [
                ("Thread", "Process içinde çalışan hafif iş parçacığı; OS'in planladığı en küçük birim."),
                ("Paylaşılan vs Özel", "Paylaşılan: kod, veri (.data/.bss), heap, dosyalar · Özel: stack, register'lar, PC."),
                ("-pthread", "POSIX thread kodlarını derlerken ve bağlarken zorunlu gcc bayrağı."),
                ("pthread_create", "Yeni thread başlatır; 0 döndürürse başarılı, aksi hâlde hata kodudur."),
                ("void *fn(void *)", "Thread fonksiyonunun zorunlu imzası: void* alır, void* döndürür."),
                ("pthread_join", "Belirtilen thread bitene kadar bekler ve kaynaklarını toplar (wait karşılığı)."),
                ("pthread_detach", "Thread'i ayrık yapar; join gerekmez, bitince kaynakları otomatik temizlenir."),
                ("pthread_self / equal", "Çağıran thread'in kimliğini verir / iki pthread_t kimliğini karşılaştırır."),
                ("&i tuzağı", "Döngü değişkeninin adresini thread'lere vermek veri yarışına yol açar; id[i] dizisi kullanılır."),
                ("Fork-Join modeli", "İşi N parçaya bölüp N thread'e dağıtma, join sonrası kısmi sonuçları birleştirme."),
                ("Race Condition", "Paylaşılan veriye eş zamanlı korumasız yazmada güncellemelerin kaybolması (x++)."),
                ("Reentrant (_r)", "strtok_r, localtime_r, asctime_r — aynı anda birden çok thread'in güvenle çağırabileceği sürümler."),
            ],
            "must": [
                "Thread'ler kod (.text), veri (.data/.bss) ve heap'i PAYLAŞIR; her thread'in STACK, register ve PC'si kendine özeldir",
                "Process oluşturma ~ms (fork), thread oluşturma ~µs (pthread_create); bir thread çökerse TÜM process çöker",
                "Derleme: #include <pthread.h> ve gcc prog.c -o prog -pthread (-pthread hem derleme hem bağlama)",
                "Thread fonksiyonu imzası: void *fonk(void *arg); pthread_create başarıda 0 döndürür",
                "pthread_join(t, NULL) çağrılmazsa main erken çıkıp tüm thread'leri sonlandırabilir veya kaynak sızıntısı olur",
                "Döngüde thread'e &i değil &id[i] geçirilir; create ve join iki ayrı döngüde yazılır",
                "Çoklu argüman struct içine paketlenip &gorev adresi olarak gönderilir",
                "Her thread ~8 MB sanal stack ayırır (1000 thread ≈ 8 GB sanal); ideal sayı ≈ çekirdek × 2 (nproc), fazlası için thread pool",
                "Paylaşılan global x++ atomik değildir (oku → +1 → yaz): 2 thread ile sonuç bazen 2.000.000'den AZ çıkar (race condition)",
                "pthread_t int değildir; pthread_self() ile alınır, pthread_equal(t1, t2) ile karşılaştırılır",
                "strtok, localtime, asctime thread-safe değildir → strtok_r, localtime_r, asctime_r (_r = reentrant)",
                "Debug: -g -fsanitize=thread ve gdb'de info threads",
            ],
            "cheat": [
                {"title": "Process vs Thread", "columns": ["Özellik", "Process", "Thread"], "rows": [
                    ["Adres alanı", "Ayrı (izole)", "Paylaşılan (kod, veri, heap)"],
                    ["Özel alan", "Tüm bellek", "Yalnız stack (~8 MB sanal), register, PC"],
                    ["Oluşturma hızı", "Yavaş (~ms, fork)", "Hızlı (~µs, pthread_create)"],
                    ["İletişim", "Pipe, shm, socket", "Doğrudan global / heap bellek"],
                    ["Hata izolasyonu", "Yüksek", "Düşük (biri çökerse tümü çöker)"],
                    ["Context switch", "Pahalı", "Ucuz"],
                ]},
                {"title": "Temel pthread fonksiyonları", "columns": ["Fonksiyon", "Görevi / Dönüşü"], "rows": [
                    ["pthread_create(&t, NULL, fn, arg)", "Yeni thread başlatır (0 = başarı, !=0 hata kodu)"],
                    ["pthread_join(t, &ret)", "Thread bitene kadar bekler, kaynakları toplar"],
                    ["pthread_detach(t)", "Ayrık yapar; bitince kaynaklar otomatik silinir (join yapılmaz)"],
                    ["pthread_exit(val)", "Thread içinden erken çıkış"],
                    ["pthread_self()", "Çağıran thread'in kendi pthread_t kimliği"],
                    ["pthread_equal(t1, t2)", "İki thread kimliği eşit mi? (eşitse != 0)"],
                ]},
                {"title": "Thread-safe olmayan vs Reentrant (_r)", "columns": ["Güvensiz", "Thread-Safe (_r)", "Neden?"], "rows": [
                    ["strtok", "strtok_r", "İçeride gizli static konum pointer'ı tutar"],
                    ["localtime", "localtime_r", "Paylaşılan tek static struct tm döndürür"],
                    ["asctime", "asctime_r", "Paylaşılan static karakter tamponu kullanır"],
                ]},
                {"title": "Yaygın thread hataları", "columns": ["Hata", "Sonucu", "Çözüm"], "rows": [
                    ["join unutmak", "main erken çıkar, thread'ler yarıda kesilir", "Her create için join (veya detach)"],
                    ["Döngüde &i geçirmek", "Tüm thread'ler aynı değişen i'yi okur", "id[i] = i dizisiyle &id[i] geçir"],
                    ["Paylaşılan x++ (kilitsiz)", "Race condition: güncelleme kaybolur", "Ayrı parça toplamı veya mutex"],
                    ["-pthread unutmak", "undefined reference to pthread_create", "gcc ... -pthread"],
                    ["Yanlış fonksiyon imzası", "Derleme uyarısı / tanımsız davranış", "void *fn(void *arg)"],
                ]},
                {"title": "İnceleme ve sınır komutları", "columns": ["Komut / Seçenek", "Ne işe yarar?"], "rows": [
                    ["nproc", "Sistemdeki mantıksal CPU çekirdeği sayısını gösterir"],
                    ["gcc -g -fsanitize=thread", "ThreadSanitizer ile veri yarışlarını yakalar"],
                    ["gdb: `info threads`", "Çalışan tüm thread'leri listeler"],
                ]},
            ],
            "images": [
                ("c_thread_bellek.jpg", "Process (ayrı bellek) vs Thread (paylaşılan kod/veri/heap, ayrı stack) (BBO103_Threads s.5)"),
                ("c_thread_concurrency.jpg", "Concurrency (tek çekirdek hızlı geçiş) vs Parallelism (çok çekirdek aynı anda) (s.7)"),
                ("c_thread_yasam.jpg", "Thread yaşam döngüsü: Yeni → Çalışır ⇄ Bekliyor → Bitti (s.8)"),
                ("c_thread_create_join.jpg", "pthread_create() → paralel çalışma → pthread_join() akışı (s.14)"),
                ("c_thread_artilar_eksiler.jpg", "Thread kullanmanın avantajları ve dezavantajları (s.19)"),
                ("c_thread_race.jpg", "Race condition'ın doğuşu: oku → sayac+1 → yaz adımlarının çakışması (s.21)"),
                ("c_thread_paralel_toplam.jpg", "Fork-join iş bölümü: main → N thread → sonuçları birleştir (s.22)"),
            ],
            "templates": ["c_thread_merhaba", "c_thread_arguman_struct", "c_thread_dongu",
                          "c_thread_paralel_toplam", "c_thread_race_condition", "c_thread_faktoriyel"],
        },
        {
            "id": "c-h6",
            "title": "Hafta 6 — CPU Scheduling / Zamanlama (Gantt, Metrikler, FCFS, SJF/SRTF, Priority, Round Robin)",
            "sources": ["BBO103_CPU_Sche.pdf"],
            "summary": """
**Geçen hafta:** Thread kavramı, paylaşılan bellek modeli, `pthread_create` / `pthread_join`, concurrency ve race condition.
**Bu hafta:** Hazır kuyrukta (Ready Queue) birden fazla process/thread beklerken **CPU'yu hangisine ve ne kadar süreyle vereceğiz?** — Context switch maliyeti · Gantt şeması · Turnaround / Waiting / Response / Throughput formülleri · Preemptive vs Non-preemptive · **FCFS, SJF, SRTF, Priority, Round Robin** algoritmaları ve adım adım sayısal çözümleri · Açlık (Starvation) & Yaşlandırma (Aging) · Gerçek sistemler (Linux CFS, Windows, macOS, RTOS).

#### 1. CPU Scheduling nedir ve karar ne zaman verilir?
* **Scheduler (Zamanlayıcı):** işletim sisteminin **"trafik polisi"**dir. Üç temel hedefi dengelemeye çalışır: **Adalet + Verimlilik + Duyarlılık**.
* **Kuyruk yapısı (s.5):** Çalışmaya hazır işler **Ready Queue**'da bekler; scheduler birini seçip CPU'ya verir. İş **I/O isterse** **I/O Queue**'ya geçer ve I/O bitince tekrar **Ready Queue**'ya döner; zaman dilimi (quantum) dolan iş de Ready Queue'ya geri konur.
* **Scheduling kararının verildiği 4 durum (s.7):**
  1. Çalışan process **bittiğinde** (exit)
  2. Çalışan process **I/O için bloklandığında** (RUNNING → WAITING)
  3. Yeni bir process **Ready Queue'ya eklendiğinde** *(yalnızca Preemptive ise)*
  4. Donanım/saat **kesmesi (interrupt)** geldiğinde *(yalnızca Preemptive ise)*

| Yaklaşım | Çalışma biçimi | Algoritmalar |
|---|---|---|
| **Non-Preemptive (Kesintisiz)** | CPU'yu alan iş, **kendi bırakana** (bitene veya I/O isteyene) kadar kesilmez | **FCFS**, **SJF (klasik)**, **Non-Preemptive Priority** |
| **Preemptive (Kesintili)** | Scheduler daha öncelikli/kısa iş geldiğinde veya süre dolduğunda çalışan işi **zorla kesebilir** | **SRTF**, **Preemptive Priority**, **Round Robin (RR)** *(modern OS'lerin tercihi)* |

#### 2. Context Switch — Bedava Değil! (s.6)
CPU bir işten diğerine geçerken: **`P1 çalışıyor → P1 context kaydet (PCB'ye) → scheduler (kernel) → P2 context yükle → P2 çalışıyor`**.
* **Maliyet:** CPU register'ları + Program Counter (PC) + stack pointer + sayfa tablosu değişimi. Bu süre boyunca **hiçbir kullanıcı işi yapılmaz** (saf ek yük / overhead). Çok sık geçiş sistemi yavaşlatır.

#### 3. Gantt şeması ve 4 temel metrik (s.8–11)
* **Gantt şeması:** yatay eksende zaman (`0, 1, 2… ms`), kutularda hangi zaman aralığında hangi işin CPU'da çalıştığını gösteren çizelgedir (boşluklar = CPU `idle`).
* **Sınavda kesin çıkacak 4 metrik ve formülleri:**
  1. **Turnaround (Dönüş / Tamamlanma) Süresi** = **`Bitiş Zamanı − Geliş Zamanı`** *(işin sistemde kuyruk + CPU dahil toplam kaldığı süre)*
  2. **Bekleme (Waiting) Süresi** = **`Turnaround Süresi − Burst (CPU) Süresi`** *(işin Ready Queue'da bekleyerek geçirdiği toplam süre; kesintisiz algoritmalarda `Başlama − Geliş`'e eşittir)*
  3. **Response (Yanıt) Süresi** = **`İlk CPU'ya Giriş Zamanı − Geliş Zamanı`** *(etkileşimli sistemlerde kullanıcının ilk tepkiyi ne kadar beklediği)*
  4. **Throughput (İş Hacmi)** = **`Birim zamanda tamamlanan iş sayısı`**

#### 4. Dersin ortak iş yükü ile tüm algoritmaların adım adım çözümü (s.13–34)
Tüm algoritmaları karşılaştırmak için slaytlarda kullanılan ortak tablo (**Önemli kural: Öncelikte küçük sayı = yüksek öncelik, yani `1 > 2 > 3`!**):

| Process | Geliş Zamanı | Burst (CPU Süresi) | Öncelik (`1` en yüksek) |
|---|---|---|---|
| **P1** | 0 | 8 | 3 |
| **P2** | 1 | 4 | 2 |
| **P3** | 2 | 7 | 1 |

##### A) FCFS (First-Come First-Served — İlk Gelen İlk Hizmet Alır, Non-Preemptive)
* **Gantt:** `| P1 (0–8) | P2 (8–12) | P3 (12–19) |`
* **Bekleme:** `P1 = 0−0 = 0` · `P2 = 8−1 = 7` · `P3 = 12−2 = 10` → **Ortalama Bekleme = `(0 + 7 + 10) / 3 = 5,67`**
* **Turnaround:** `P1 = 8−0 = 8` · `P2 = 12−1 = 11` · `P3 = 19−2 = 17` → **Ortalama Turnaround = `36 / 3 = 12,00`**
* **En büyük zayıflığı — Convoy (Konvoy) Etkisi:** CPU burst'ü çok uzun bir iş (`burst=100`) sıranın başına geçerse, arkasındaki kısa işler (`burst=1`) onun bitmesini bekler ve ortalama bekleme süresi fırlar.

##### B) SJF (Shortest Job First — En Kısa İş Önce, Klasik = Non-Preemptive)
> *Slayt notu (s.24): Bu derste ve sınavlarda **"SJF"** denildiğinde aksi belirtilmedikçe **Non-preemptive** anlaşılır; kesintili hâline **SRTF** denir.*
* **Durum 1 — Geliş zamanları `0, 1, 2` iken (s.19–20):** `t=0`'da kuyrukta yalnız `P1` olduğu için `P1` başlar ve kesilmez (`0–8`). `t=8`'de hazır bekleyen `P2(burst=4)` ve `P3(burst=7)` arasından kısa olan **`P2`** seçilir (`8–12`), sonra `P3` (`12–19`).
  * Gantt: `| P1 (0–8) | P2 (8–12) | P3 (12–19) |` → **Ort. Bekleme = `5,67`** (bu örnekte FCFS ile aynı çıkar).
* **Durum 2 — Tüm işler `t=0`'da hazır varsayılırsa (s.21–22):** Sıra doğrudan `P2(4) → P3(7) → P1(8)` olur:
  * Gantt: `| P2 (0–4) | P3 (4–11) | P1 (11–19) |` → Bekleme: `P2=0, P3=4, P1=11` → **Ort. Bekleme = `15 / 3 = 5,00`**, **Ort. Turnaround = `(4+11+19)/3 = 11,33`**.
* **Artı / Eksi:** Ortalama bekleme süresini **minimize eden optimal** yaklaşımdır; fakat **gelecekteki burst süresi kesin bilinemez** (tahmin gerekir) ve sürekli kısa iş gelirse uzun işler **açlık (starvation)** yaşar.

##### C) SRTF (Shortest Remaining Time First — Preemptive SJF, s.23)
Yeni iş geldiğinde **kalan süresi (remaining time)** çalışan işin kalan süresinden **daha kısaysa** çalışan iş kesilir:
* `t=0`: `P1(8)` başlar.
* `t=1`: `P2(4)` gelir → `P2 kalan (4) < P1 kalan (7)` → **P1 kesilir, P2 başlar!**
* `t=2`: `P3(7)` gelir → `P3 kalan (7) > P2 kalan (3)` → `P2` devam eder ve `t=5`'te biter.
* `t=5`: Kuyrukta `P3(7)` ve `P1(kalan 7)` var → `P3` çalışır (`5–12`), ardından `P1` kalan 7 birimi tamamlar (`12–19`).
* **Gantt:** `| P1 (0–1) | P2 (1–5) | P3 (5–12) | P1 (12–19) |`
* **Bekleme (`Turnaround − Burst`):** `P1 = (19−0)−8 = 11` · `P2 = (5−1)−4 = 0` · `P3 = (12−2)−7 = 3` → **Ort. Bekleme = `14 / 3 = 4,67`** *(tüm algoritmalar içinde en düşük!)*.

##### D) Priority (Öncelikli Zamanlama — `P3(1) > P2(2) > P1(3)`, s.25–29)
* **Non-Preemptive Priority (s.26–27):** `t=0`'da `P1` başlar, kesilmez (`0–8`). `t=8`'de hazır olan `P2(pri=2)` ve `P3(pri=1)` içinden en yüksek öncelikli **`P3`** seçilir (`8–15`), en son `P2` çalışır (`15–19`).
  * Gantt: `| P1 (0–8) | P3 (8–15) | P2 (15–19) |` → Bekleme: `P1=0, P3=8−2=6, P2=15−1=14` → **Ort. Bekleme = `20 / 3 = 6,67`**.
* **Preemptive Priority (s.28):** `t=0` `P1(pri=3)` başlar → `t=1` `P2(pri=2)` gelince `P1`'i keser → `t=2` `P3(pri=1)` gelince `P2`'yi keser ve `t=9`'a dek biter → sonra `P2` kalan 3 birimini (`9–12`), en son `P1` kalan 7 birimini (`12–19`) tamamlar.
  * Gantt: `| P1 (0–1) | P2 (1–2) | P3 (2–9) | P2 (9–12) | P1 (12–19) |`
  * Bekleme: `P1 = (19−0)−8 = 11` · `P2 = (12−1)−4 = 7` *(slaytta 1+7=8 yazılmış; formülle `(12-1)-4 = 7`, slayt özeti P1=11, P2=8, P3=0 → 6,33 notunu da aklında tut)* · `P3 = 0`.
* **Sorun ve Çözüm — Starvation & Aging (s.29):** Sürekli yüksek öncelikli iş gelirse düşük öncelikli iş hiç CPU alamaz (**açlık / starvation**). Çözüm: **Yaşlandırma (Aging)** — kuyrukta bekleyen işin önceliğini bekleme süresi arttıkça kademeli yükseltmek (örn. her 10 birimde öncelik kademesini +1 artırmak).

##### E) Round Robin (RR — Zaman Dilimli, Preemptive, `q = 4`, s.30–33)
Her işe eşit bir **zaman dilimi (quantum `q`)** verilir; `q` sürede bitmeyen iş CPU'dan alınıp Ready Queue'nun **en arkasına** konur.
* **`q = 4` ile Gantt:** `| P1 (0–4) | P2 (4–8) | P3 (8–12) | P1 (12–16) | P3 (16–19) |`
  * `P1` 4 birim çalışır (`kalan=4`), `P2` 4 birim çalışıp **biter** (`t=8`), `P3` 4 birim çalışır (`kalan=3`), `P1` kalan 4 birimini bitirir (`t=16`), `P3` kalan 3 birimini bitirir (`t=19`).
* **Bekleme (`Turnaround − Burst`):** `P1 = (16−0)−8 = 8` · `P2 = (8−1)−4 = 3` · `P3 = (19−2)−7 = 10` → **Ort. Bekleme = `21 / 3 = 7,00`**.
* **Response (`İlk CPU − Geliş`):** `P1 = 0−0 = 0` · `P2 = 4−1 = 3` · `P3 = 8−2 = 6` → **Ort. Response = `9 / 3 = 3,00`** *(etkileşimli sistemler için harika!)*.
* **Quantum (`q`) seçimi dengesi (s.33):**
  * **`q` çok küçükse (örn. 1 ms):** duyarlılık yüksek ama **çok fazla context switch** olur, overhead sistemi boğar.
  * **`q` çok büyükse (örn. 1000 ms):** az context switch olur ama algoritma **FCFS gibi davranır**, duyarlılık düşer.
  * **Pratik kural:** **`q = 10–100 ms`** arası (veya `q ≥ 2 × context switch maliyeti`).

#### 5. Genel karşılaştırma ve gerçek işletim sistemleri (s.34–36)
| Algoritma | Slayt Örneği Ort. Bekleme | Açlık (Starvation) | Duyarlılık | En Uygun Kullanım |
|---|---|---|---|---|
| **FCFS** | 5,67 | **Yok** | Kötü | Basit / toplu (batch) işler |
| **SJF (Non-Pre)** | 5,67 *(t=0 ise 5,00)* | **Var** | Kötü | Optimum ortalama bekleme |
| **SRTF (Pre SJF)** | **4,67** *(en düşük)* | **Var** | Orta | Kısa işlere anında öncelik |
| **Priority (Non-Pre / Pre)** | 6,67 / 6,33 | **Var** *(çözüm: Aging)* | Orta / İyi | Önem derecesi farklı işler |
| **Round Robin (`q=4`)** | 7,00 | **Yok** | **Çok İyi** | **Etkileşimli (interactive)** sistemler |

* **Gerçek sistemlerde zamanlayıcılar (s.36):**
  * **Linux:** **CFS (Completely Fair Scheduler)** — sanal çalışma süresini (`vruntime`) **kırmızı-siyah ağaç (red-black tree)** veri yapısında tutar.
  * **Windows:** **Priority-based preemptive** (çok seviyeli öncelik kuyrukları).
  * **macOS:** **Mach scheduler + QoS (Quality of Service)** sınıfları.
  * **Gerçek zamanlı (Real-Time) sistemler:** **RM** (Rate Monotonic) ve **EDF** (Earliest Deadline First).

#### ⚠️ Sınav Tuzakları & Dikkat Edilecekler
| Tuzak | Doğrusu |
|---|---|
| Kesintili işte `Bekleme = Son Başlama − Geliş` yapmak | Yanlış! Kesilen işin önceki çalıştığı süreleri de düşmelisin: en güvenlisi **`Bekleme = (Bitiş − Geliş) − Burst`** |
| Öncelikte büyük sayıyı yüksek öncelik sanmak | Slayt kuralı: **küçük sayı = yüksek öncelik** (`1 > 2 > 3`); soru metnindeki notu mutlaka oku |
| Sınavda "SJF" yazarken preemptive çözmek | Aksi belirtilmedikçe **SJF = Non-preemptive**, kesintili hâli **SRTF**'dir |
| "Round Robin ort. bekleme süresini minimize eder" | Yanlış! Ort. beklemeyi **SJF / SRTF** minimize eder; RR **response süresini ve adaleti** iyileştirir |
| "`q` sonsuza giderse RR hızlanır" | `q` çok büyürse Round Robin **FCFS'e dönüşür** |
""",
            "concepts": [
                ("Scheduler", "Hazır kuyruktaki (Ready Queue) işlerden hangisinin CPU'yu alacağına karar veren OS bileşeni."),
                ("Context Switch", "Çalışan işin durumunu PCB'ye kaydedip yeni işin durumunu yükleme; saf zaman maliyetidir."),
                ("Preemptive / Non-Preemptive", "CPU zorla geri alınabilir (SRTF, RR) / iş kendi bırakana dek çalışır (FCFS, klasik SJF)."),
                ("Turnaround Süresi", "Bitiş − Geliş: işin kabulden tamamlanana kadar sistemde geçirdiği toplam süre."),
                ("Waiting (Bekleme) Süresi", "Turnaround − Burst: işin Ready Queue'da CPU bekleyerek geçirdiği toplam süre."),
                ("Response (Yanıt) Süresi", "İlk CPU'ya Giriş − Geliş: ilk tepkiye kadar geçen süre."),
                ("Throughput", "Birim zamanda tamamlanan toplam iş sayısı."),
                ("Convoy Etkisi", "FCFS'te uzun bir işin önde olup arkasındaki tüm kısa işleri bekletmesi."),
                ("SJF / SRTF", "En kısa burst'lü işi seçen optimal algoritma (kesintisiz SJF / kesintili kalan süre SRTF)."),
                ("Starvation & Aging", "Düşük öncelikli/uzun işin hiç sıra alamaması (açlık) ve bekledikçe önceliğini artırma çözümü (yaşlandırma)."),
                ("Round Robin (Quantum q)", "Her işe q süre verip bitmeyeni kuyruk sonuna atan adil, etkileşimli zamanlayıcı."),
                ("CFS (Linux)", "Completely Fair Scheduler; kırmızı-siyah ağaç (red-black tree) kullanan Linux zamanlayıcısı."),
            ],
            "must": [
                "Turnaround = Bitiş − Geliş · Bekleme = Turnaround − Burst · Response = İlk CPU − Geliş · Throughput = birim zamanda biten iş",
                "Non-preemptive: FCFS, klasik SJF · Preemptive: SRTF, Round Robin (Priority her iki modda olabilir)",
                "Context switch maliyeti: register + PC + stack pointer + sayfa tablosu kaydet/yükle (faydalı iş yapılmaz)",
                "FCFS'in temel zayıflığı: Convoy (Konvoy) etkisi — uzun iş öndeyse kısa işler yığılır, açlık yoktur",
                "Ortalama bekleme süresini minimize eden optimal algoritma: SJF / SRTF (dezavantaj: burst bilinemez + açlık riski)",
                "Sınavda 'SJF' denince Non-preemptive, kesintili hâli için 'SRTF' (Shortest Remaining Time First) anlaşılır",
                "Priority'de genellikle küçük sayı = yüksek öncelik (1 > 5); açlık (starvation) çözümü Yaşlandırma (Aging)",
                "Round Robin: her işe q quantum verilir; açlık yoktur, response (duyarlılık) çok iyidir",
                "RR'de q çok küçük → aşırı context switch overhead · q çok büyük → FCFS gibi davranır (pratik: 10–100 ms)",
                "Slayt örneği (P1:0,8,3 · P2:1,4,2 · P3:2,7,1): Ort. bekleme SRTF 4,67 < FCFS/SJF 5,67 < Pri-Pre 6,33 < Pri-NP 6,67 < RR(q=4) 7,00",
                "Linux: CFS (kırmızı-siyah ağaç) · Windows: priority-based preemptive · macOS: Mach + QoS · Gerçek zamanlı: RM, EDF",
            ],
            "cheat": [
                {"title": "Scheduling metrik formülleri", "columns": ["Metrik", "Formül", "Anlamı"], "rows": [
                    ["Turnaround", "Bitiş − Geliş", "Sistemde toplam kalış süresi"],
                    ["Waiting (Bekleme)", "Turnaround − Burst", "Ready Queue'da beklenen toplam süre"],
                    ["Response (Yanıt)", "İlk CPU − Geliş", "İlk kez CPU alana dek geçen süre"],
                    ["Throughput", "Tamamlanan iş / Zaman", "Birim zamanda biten iş sayısı"],
                ]},
                {"title": "Algoritma özellikleri", "columns": ["Algoritma", "Kesinti", "Açlık", "Duyarlılık", "Öne Çıkan Not"], "rows": [
                    ["FCFS", "Non-preemptive", "Yok", "Kötü", "En basit; Convoy etkisi var"],
                    ["SJF (Klasik)", "Non-preemptive", "Var", "Kötü", "Ort. beklemeyi minimize eder"],
                    ["SRTF", "Preemptive", "Var", "Orta", "Kalan süresi en kısa olan keser"],
                    ["Priority", "Her ikisi", "Var (Aging çözer)", "Orta / İyi", "Küçük sayı = yüksek öncelik"],
                    ["Round Robin", "Preemptive", "Yok", "Çok iyi", "Quantum q; etkileşimli sistemler"],
                ]},
                {"title": "Slayt iş yükü (P1:0,8,3 · P2:1,4,2 · P3:2,7,1) sonuçları", "columns": ["Algoritma", "Gantt Sırası", "Ort. Bekleme"], "rows": [
                    ["FCFS", "P1(0-8) → P2(8-12) → P3(12-19)", "5,67 (TA: 12,00)"],
                    ["SJF (geliş 0,1,2)", "P1(0-8) → P2(8-12) → P3(12-19)", "5,67"],
                    ["SJF (hepsi t=0'da)", "P2(0-4) → P3(4-11) → P1(11-19)", "5,00 (TA: 11,33)"],
                    ["SRTF", "P1(0-1) → P2(1-5) → P3(5-12) → P1(12-19)", "4,67 (en iyi)"],
                    ["Priority (Non-Pre)", "P1(0-8) → P3(8-15) → P2(15-19)", "6,67"],
                    ["Priority (Pre)", "P1(0-1) → P2(1-2) → P3(2-9) → P2(9-12) → P1(12-19)", "6,33 (slayt)"],
                    ["Round Robin (q=4)", "P1(0-4) → P2(4-8) → P3(8-12) → P1(12-16) → P3(16-19)", "7,00 (Resp: 3,00)"],
                ]},
                {"title": "Round Robin quantum (q) seçimi", "columns": ["Durum", "Etkisi"], "rows": [
                    ["q çok küçük (örn. 1 ms)", "Duyarlılık yüksek ama çok fazla context switch → yüksek overhead"],
                    ["q çok büyük (örn. 1000 ms)", "Context switch az ama FCFS'e dönüşür → duyarlılık düşer"],
                    ["İdeal pratik aralık", "10–100 ms arası (veya q ≥ 2 × context switch maliyeti)"],
                ]},
                {"title": "Gerçek sistemlerde zamanlama", "columns": ["Sistem", "Zamanlayıcı"], "rows": [
                    ["Linux", "CFS (Completely Fair Scheduler) — kırmızı-siyah ağaç"],
                    ["Windows", "Priority-based preemptive"],
                    ["macOS", "Mach scheduler + QoS sınıfları"],
                    ["Gerçek zamanlı (RTOS)", "RM (Rate Monotonic), EDF (Earliest Deadline First)"],
                ]},
            ],
            "images": [
                ("c_sche_ready_queue.jpg", "Ready Queue, CPU ve I/O Queue — zamanlayıcının sahnesi (BBO103_CPU_Sche s.5)"),
                ("c_sche_context_switch.jpg", "Context switch adımları ve maliyeti: kaydet → scheduler → yükle (s.6)"),
                ("c_sche_metrikler.jpg", "Dört temel zamanlama metriği: Bekleme, Turnaround, Response, Throughput (s.10)"),
                ("c_sche_fcfs.jpg", "FCFS Gantt şeması: P1(0–8), P2(8–12), P3(12–19) → ort. bekleme 5,67 (s.15)"),
                ("c_sche_srtf.jpg", "SRTF (Preemptive SJF) Gantt şeması: P2, t=1'de P1'i keser (s.23)"),
                ("c_sche_rr_gantt.jpg", "Round Robin (q = 4) Gantt şeması (s.31)"),
                ("c_sche_rr_quantum.jpg", "Round Robin'de q küçük vs q büyük dengesi (s.33)"),
                ("c_sche_karsilastirma.jpg", "Zamanlama algoritmalarının genel karşılaştırma tablosu (s.35)"),
            ],
            "templates": ["c_sche_fcfs_sjf", "c_sche_srtf_rr"],
        },
    ],
    "flashcards": [
        ("int/int sonucu?", "int — ondalık kısım atılır (10/3 = 3)."),
        ("= ile == farkı?", "= atama, == karşılaştırma."),
        ("do-while kaç kez çalışır?", "Koşul yanlış olsa bile en az bir kez."),
        ("gcc'de -o verilmezse çıktı adı?", "a.out"),
        ("'implicit declaration of printf' hatası?", "#include <stdio.h> eksik."),
        ("scanf'te neden & kullanılır?", "scanf değeri değişkenin ADRESİNE yazar."),
        ("Fonksiyon prototipi neden gerekir?", "main'den sonra tanımlanan fonksiyonu derleyicinin önceden tanıması için."),
        ("Derleme aşamaları?", "Ön işleme → Derleme → Assembly → Bağlama."),
        ("int c[5] = {1, 2}; c[3] = ?", "0 — atanmayan elemanlar 0 olur."),
        ("char isim[] = \"Ali\"; kaç bayt?", "4 ('A','l','i','\\0')."),
        ("strcmp eşit stringlerde ne döndürür?", "0"),
        ("dizi[i] neye eşittir?", "*(dizi + i)"),
        ("p->no neye eşittir?", "(*p).no"),
        ("Struct'taki char ad[20]'ye string nasıl atanır?", "strcpy(o.ad, \"Ali\");"),
        ("getpid() hangi başlıkta?", "<unistd.h>"),
        ("PID 1 kimdir?", "init / systemd."),
        ("Program ile process farkı?", "Program diskteki dosya; process çalışan programın OS'teki karşılığı."),
        ("Buffer overflow neden olur?", "C dizi sınırlarını kontrol etmediği için sınır dışına yazılır."),
        ("Donanıma doğrudan erişebilen tek yazılım?", "Kernel (Linux'ta vmlinuz)."),
        ("User mode'daki uygulama donanıma nasıl erişir?", "Doğrudan erişemez; sistem çağrısı (syscall) ile kernel'dan ister."),
        ("printf arka planda hangi syscall'a dönüşür?", "write (printf → libc → write → kernel → ekran)."),
        ("fork / exec / wait?", "Yeni process oluştur / programı değiştir / child'ı bekle."),
        ("Monolithic, microkernel, hybrid örnekleri?", "Linux · Minix · Windows/macOS."),
        ("gcc -E / -S / -c çıktıları?", ".i (ön işlenmiş) · .s (assembly) · .o (obje)."),
        ("nm çıktısında 'U puts' ne demek?", "puts tanımsız (undefined) sembol; bağlamada libc'den çözülür."),
        ("'undefined reference to topla' hangi aşamanın hatası?", "Bağlama (linker); topla tanımlı değil ya da kütüphane eksik."),
        (".data ile .bss farkı?", ".data başlatılmış, .bss başlatılmamış global değişkenler."),
        ("ldd ne gösterir?", "Programın bağlı olduğu paylaşımlı kütüphaneler (libc.so.6 …)."),
        ("strace'te write(1, …) içindeki 1?", "Dosya tanımlayıcı 1 = stdout (standart çıktı)."),
        ("Bellek / disk kullanımını gösteren komutlar?", "free -h / df -h."),
        ("(float)(10 / 3) ile (float)10 / 3 farkı?", "İlki 3.000000 (bölme önce int yapılır); ikincisi 3.333333 (önce çevrilir)."),
        ("int a = 10, b = 3; float ort = (a + b) / 2; → ort?", "6.0 — 13/2 int bölmesi 6; doğrusu (a + b) / 2.0 → 6.5."),
        ("if (x = 5) neden her zaman doğrudur?", "x'e 5 atanır; ifadenin değeri 5 (sıfırdan farklı) → doğru."),
        ("long ve double için format belirteçleri?", "long: %ld · double: printf'te %f, scanf'te %lf."),
        ("char / int / long / float / double boyutları?", "1 / 4 / 8 / 4 / 8 bayt (tipik 64-bit Linux)."),
        ("İç içe döngü: dış 3, iç 4 tur → iç gövde kaç kez?", "12 (3 × 4)."),
        ("char isim[] = \"Ali\"; sizeof ve strlen?", "sizeof 4 ('\\0' dahil), strlen 3."),
        ("char s[4] = \"Test\"; neden sorunlu?", "4 harf + '\\0' = 5 bayt gerekir; '\\0' sığmaz, string bozulur."),
        ("*p + 1 ile *(p + 1) farkı?", "Gösterilen değer + 1 / bir sonraki elemanın değeri."),
        ("int *p için p + 1 adresi kaç bayt ilerletir?", "sizeof(int) = 4 bayt (bir eleman)."),
        ("İki string nasıl karşılaştırılır?", "strcmp(a, b) == 0; a == b adresleri karşılaştırır."),
        ("Buffer overflow neyi ezebilir?", "Komşu değişkenleri ve fonksiyonun dönüş adresini (return address)."),
        ("Hangi hata hangi aşamada: expected ';' / undefined reference?", "Derleme (cc1) / bağlama (ld)."),
        ("Statik ve dinamik bağlama farkı?", "Statik (-static): kütüphane dosyaya kopyalanır; dinamik: çalışırken libc.so.6 yüklenir (ldd listeler)."),
        ("nm'de D ve B harfleri?", "D: .data (başlatılmış global) · B: .bss (başlatılmamış global)."),
        ("fork ile exec farkı?", "fork yeni process yaratır; exec mevcut process'in programını değiştirir."),
        ("PCB'de neler tutulur?", "PID, durum, program counter, CPU register'ları, bellek bilgisi, açık dosyalar, PPID, zamanlama bilgisi."),
        ("Process durumları?", "new, ready, running, waiting, terminated."),
        ("WAITING durumundaki process I/O bitince nereye geçer?", "READY (doğrudan RUNNING'e değil)."),
        ("Tek çekirdekte aynı anda kaç process çalışır?", "1 — diğerleri READY; hızlı geçişle eşzamanlılık (concurrency)."),
        ("fork() parent'ta, child'da ve hatada ne döndürür?", "Parent: child'ın PID'i (> 0) · Child: 0 · Hata: −1."),
        ("fork'tan sonra child x'i değiştirirse parent'taki x?", "Değişmez — bellek kopyalanır, alanlar ayrıdır."),
        ("wait(&status) ne yapar?", "Child bitene kadar parent'ı bekletir, çıkış durumunu alır, child'ı toplar."),
        ("Child'ın çıkış kodunu hangi makro verir?", "WEXITSTATUS(status) (önce WIFEXITED ile kontrol)."),
        ("Zombi process?", "Bitmiş ama parent'ı wait() çağırmamış child; ps'te <defunct>."),
        ("Yetim process?", "Parent'ı ölmüş child; init (PID 1) evlat edinir, PPID = 1."),
        ("exec başarılı olursa ne olur?", "Program değişir, PID aynı kalır, exec'ten geri dönülmez."),
        ("Shell bir komutu nasıl çalıştırır?", "fork + exec + wait."),
        ("for (i = 0; i < 3; i++) fork(); kaç process?", "2³ = 8."),
        ("printf A; fork; printf B; fork; printf C → kaç A/B/C?", "1 A, 2 B, 4 C."),
        ("wait ile sleep farkı?", "sleep süreye bağlı kör bekleme; wait child bitince döner ve çıkış kodunu verir."),
        ("Parent'ta wait'i unutmanın sonucu?", "Zombi process."),
        ("Process ağacını gösteren komut?", "ps -ef --forest (veya pstree)."),
        # ── Hafta 5: Threads ──
        ("İşletim sisteminin planladığı en küçük yürütme birimi?", "Thread (iş parçacığı)."),
        ("Aynı process'teki thread'ler hangi bellek bölgelerini paylaşır?", "Kod (.text), veri (.data/.bss) ve heap (açık dosyalar dahil)."),
        ("Her thread'in kendine özel olan kaynakları nelerdir?", "Stack (yerel değişkenler), CPU register'ları ve Program Counter (PC)."),
        ("Bir process içindeki tek bir thread çökerse (segfault) ne olur?", "Aynı adres alanını paylaştıkları için tüm process çöker."),
        ("Process ve thread oluşturma hız mertebeleri?", "Process (fork): ~ms · Thread (pthread_create): ~µs."),
        ("POSIX thread programı gcc ile nasıl derlenir?", "gcc program.c -o program -pthread"),
        ("Thread fonksiyonunun zorunlu C imzası nedir?", "void *fonksiyon(void *arg)"),
        ("pthread_create başarılı olduğunda ne döndürür?", "0 (hata varsa 0'dan farklı hata kodu)."),
        ("pthread_join çağrılmazsa ne olur?", "main erken çıkıp tüm thread'leri yarıda kesebilir veya kaynak sızıntısı olur."),
        ("Döngüde thread oluştururken neden &i yerine &id[i] verilir?", "Tüm thread'ler aynı değişen i adresini okumasın (veri yarışı olmasın) diye."),
        ("Her thread varsayılan olarak yaklaşık ne kadar sanal stack ayırır?", "Yaklaşık 8 MB sanal bellek (1000 thread ≈ 8 GB sanal)."),
        ("Pratik ideal thread sayısı ve çekirdek sayısını gösteren komut?", "Çekirdek sayısı × 2 civarı; Linux'ta nproc komutu."),
        ("Paylaşılan global x değişkenini 2 thread 1.000.000 kez x++ yaparsa sonuç?", "Race condition nedeniyle bazen 2.000.000'den AZ çıkar."),
        ("pthread_detach(t) ne işe yarar?", "Thread'i ayrık yapar; join gerekmez, bitince kaynakları otomatik temizlenir."),
        ("İki pthread_t kimliği nasıl karşılaştırılır?", "pthread_equal(t1, t2) ile (== kullanılmaz)."),
        ("strtok ve localtime'ın thread-safe (reentrant) sürümleri?", "strtok_r ve localtime_r (ayrıca asctime_r)."),
        ("gcc'de veri yarışlarını (race condition) yakalayan derleme seçeneği?", "-fsanitize=thread (gdb'de thread listesi: info threads)."),
        # ── Hafta 6: CPU Scheduling ──
        ("Turnaround süresi formülü?", "Bitiş Zamanı − Geliş Zamanı (sistemde toplam kalış süresi)."),
        ("Waiting (bekleme) süresi formülü?", "Turnaround Süresi − Burst Süresi (Ready Queue'da beklenen süre)."),
        ("Response (yanıt) süresi formülü?", "İlk CPU'ya Giriş Zamanı − Geliş Zamanı."),
        ("Throughput nedir?", "Birim zamanda tamamlanan iş sayısı."),
        ("Preemptive ve Non-preemptive zamanlama farkı?", "Preemptive'de CPU çalışan işten zorla alınabilir; Non-preemptive'de iş kendi bırakır."),
        ("FCFS algoritmasının en büyük zayıflığı nedir?", "Convoy (konvoy) etkisi: öndeki uzun işin arkasındaki kısa işleri bekletmesi."),
        ("Ortalama bekleme süresini minimize eden optimal algoritma?", "SJF (kesintisiz) / SRTF (kesintili kalan süre)."),
        ("SJF ve Priority zamanlamadaki açlık (starvation) sorunu nasıl çözülür?", "Yaşlandırma (Aging): bekleyen işin önceliğini zamanla artırmak."),
        ("Round Robin'de zaman dilimi (quantum q) çok büyük seçilirse ne olur?", "FCFS gibi davranır ve duyarlılık düşer."),
        ("Round Robin'de quantum q çok küçük (örn. 1 ms) seçilirse ne olur?", "Çok fazla context switch olur ve overhead (ek yük) artar."),
        ("Round Robin için pratik quantum (q) aralığı nedir?", "10–100 ms arası (veya q ≥ 2 × context switch maliyeti)."),
        ("Hangi zamanlama algoritmalarında açlık (starvation) YOKTUR?", "FCFS ve Round Robin."),
        ("Linux çekirdeğinin varsayılan zamanlayıcısı ve veri yapısı?", "CFS (Completely Fair Scheduler) — kırmızı-siyah ağaç (red-black tree)."),
        ("Gerçek zamanlı (Real-Time) işletim sistemlerinde kullanılan algoritmalar?", "RM (Rate Monotonic) ve EDF (Earliest Deadline First)."),
    ],
}

QUESTIONS = [
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a = 10, b = 3;\nprintf(\"%d %d\\n\", a / b, a % b);",
     "options": ["3 1", "3.33 1", "3 0", "4 1"], "answer": 0,
     "explain": "int / int → int: 10/3 = **3** (ondalık atılır); 10 % 3 = **1** (kalan).",
     "run": c_prog('int a = 10, b = 3;\nprintf("%d %d\\n", a / b, a % b);'), "expect": "3 1"},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int x = 15;\nif (x > 10)\n    printf(\"A\");\nif (x > 20)\n    printf(\"B\");\nelse\n    printf(\"C\");",
     "options": ["AB", "A", "AC", "C"], "answer": 2,
     "explain": "İki ayrı if vardır. 15 > 10 → 'A'. İkinci if'te 15 > 20 yanlış → else → 'C'. Çıktı **AC**.",
     "run": c_prog('int x = 15;\nif (x > 10)\n    printf("A");\nif (x > 20)\n    printf("B");\nelse\n    printf("C");\nprintf("\\n");'), "expect": "AC"},
    {"week": "c-h1", "q": "Aşağıdaki do-while döngüsünün çıktısı nedir?", "lang": "c",
     "code": "int i = 10;\ndo {\n    printf(\"%d\\n\", i);\n    i++;\n} while (i <= 5);",
     "options": ["5", "10", "10 11 12 …", "Hiçbir şey yazmaz"], "answer": 1,
     "explain": "do-while gövdeyi koşulu kontrol etmeden **en az bir kez** çalıştırır: 10 yazılır, i=11 olur, `11 <= 5` yanlış → biter.",
     "run": c_prog('int i = 10;\ndo {\n    printf("%d\\n", i);\n    i++;\n} while (i <= 5);'), "expect": "10"},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "for (int i = 1; i <= 10; i++) {\n    if (i == 5) break;\n    printf(\"%d \", i);\n}",
     "options": ["1 2 3 4 5", "5 6 7 8 9 10", "1 2 3 4 6 7 8 9 10", "1 2 3 4"], "answer": 3,
     "explain": "i == 5 olduğunda **break** döngüden tamamen çıkar; 5 yazılmaz.",
     "run": c_prog('for (int i = 1; i <= 10; i++) {\n    if (i == 5) break;\n    printf("%d ", i);\n}\nprintf("\\n");'), "expect": "1 2 3 4"},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "for (int i = 1; i <= 5; i++) {\n    if (i == 3) continue;\n    printf(\"%d \", i);\n}",
     "options": ["1 2", "1 2 3 4 5", "1 2 4 5", "3"], "answer": 2,
     "explain": "**continue** sadece o turu atlar; 3 yazılmaz ama döngü devam eder.",
     "run": c_prog('for (int i = 1; i <= 5; i++) {\n    if (i == 3) continue;\n    printf("%d ", i);\n}\nprintf("\\n");'), "expect": "1 2 4 5"},
    {"week": "c-h1", "q": "Aşağıdaki iç içe döngünün ekrana yazdığı 2. satır hangisidir?", "lang": "c",
     "code": "for (int i = 1; i <= 3; i++) {\n    for (int j = 1; j <= 3; j++) {\n        printf(\"%d%d \", i, j);\n    }\n    printf(\"\\n\");\n}",
     "options": ["21 22 23", "12 22 32", "22 22 22", "21 31 41"], "answer": 0,
     "explain": "Dış döngü `i = 2` iken iç döngü `j`'yi 1'den 3'e götürür: **21 22 23**. Tam çıktı: 11 12 13 / 21 22 23 / 31 32 33.",
     "run": c_prog('for (int i = 1; i <= 3; i++) {\n    for (int j = 1; j <= 3; j++) {\n        printf("%d%d ", i, j);\n    }\n    printf("\\n");\n}'),
     "expect": "11 12 13 \n21 22 23 \n31 32 33"},
    {"week": "c-h1", "q": "`for (int i = 0; i < 5; i++)` döngüsü kaç kez döner?",
     "options": ["4", "5", "6", "Sonsuz"], "answer": 1,
     "explain": "i = 0, 1, 2, 3, 4 → **5 tur**. `i <= 5` olsaydı 6 tur dönerdi (`i <= n` ile `i < n` farkı)."},
    {"week": "c-h1", "q": "Aşağıdaki while döngüsünde `i++;` satırı unutulursa ne olur?", "lang": "c",
     "code": "int i = 1;\nwhile (i <= 5) {\n    printf(\"%d\\n\", i);\n}",
     "options": ["1'den 5'e kadar yazar", "Hiçbir şey yazmaz", "Derleme hatası verir", "Durmadan 1 yazar"], "answer": 3,
     "explain": "i hiç artmadığı için koşul hep doğrudur → **sonsuz döngü**. Sık hatalar: 'Sonsuz döngü → i++ unutmayın'."},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int kare(int x) {\n    return x * x;\n}\nint main() {\n    int sonuc = kare(5);\n    printf(\"%d\\n\", sonuc);\n    return 0;\n}",
     "options": ["5", "10", "25", "x*x"], "answer": 2,
     "explain": "kare(5) = 5 × 5 = 25.",
     "run": "#include <stdio.h>\n\nint kare(int x) {\n    return x * x;\n}\n\nint main() {\n    int sonuc = kare(5);\n    printf(\"%d\\n\", sonuc);\n    return 0;\n}\n", "expect": "25"},
    {"week": "c-h1", "q": "`kare` fonksiyonu main'in altında tanımlı. main'in üstüne `int kare(int x);` satırı eklenmezse ne olur?",
     "options": ["Derleyici çağrıyı gördüğünde kare'yi henüz tanımaz", "Bağlayıcı kare'nin tanımını iki kez bulup durur", "Program derlenir ama kare hep 0 değerini döndürür", "kare fonksiyonu global değişken olarak yorumlanır"], "answer": 0,
     "explain": "Derleyici dosyayı **yukarıdan aşağıya** okur. Prototip, fonksiyonun tipini önceden bildirir."},
    {"week": "c-h1", "q": "Derleyici şu hatayı verdi: `merhaba.c:3:22: error: expected ';' before '}' token`. Bu mesajdan ne anlaşılır?",
     "options": ["22. satır, 3. sütun civarında `;` eksik", "3. satır, 22. sütun civarında `;` eksik", "3. satırda 22 kez tanımsız değişken var", "22. satırdaki fonksiyon bağlanamamış"], "answer": 1,
     "explain": "Biçim `dosya:satır:sütun: error: mesaj` şeklindedir → merhaba.c, satır 3, sütun 22, noktalı virgül eksik."},
    {"week": "c-h1", "q": "Derleme sırasında `warning: implicit declaration of function 'printf'` uyarısı alınıyorsa sebebi nedir?",
     "options": ["`printf` satırının sonunda `;` unutulmuş", "`main` fonksiyonunun dönüş tipi yazılmamış", "`gcc` komutuna `-o` seçeneği yazılmamış", "`#include <stdio.h>` satırı unutulmuş"], "answer": 3,
     "explain": "Derleyici `printf`'in bildirimini görmemiş. Çözüm: `#include <stdio.h>`."},
    {"week": "c-h1", "q": "Aşağıdaki programı derleyince hata alınıyor. Düzeltilmesi gereken satır hangisidir?", "lang": "c",
     "code": "1  #include <stdio.h>\n2  int main() {\n3      int not = 75\n4      if (not >= 70) printf(\"BB\\n\");\n5      return 0;\n6  }",
     "options": ["2. satır", "4. satır", "3. satır", "5. satır"], "answer": 2,
     "explain": "3. satırın sonunda `;` yok. gcc hatayı genelde bir sonraki satırı gösterir (`4:5: error: expected ',' or ';' before 'if'`) — hata mesajı satırının bir öncesine de bak!",
     "run": "#include <stdio.h>\nint main() {\n    int not = 75\n    if (not >= 70) printf(\"BB\\n\");\n    return 0;\n}\n", "expect_error": True},
    {"week": "c-h1", "q": "Aşağıdaki kod ne yazar?", "lang": "c",
     "code": "int yas = 15;\nif (yas = 18) {\n    printf(\"Yetiskin\\n\");\n} else {\n    printf(\"Cocuk\\n\");\n}",
     "options": ["Cocuk", "Yetiskin", "Derleme hatası", "Hiçbir şey"], "answer": 1,
     "explain": "`yas = 18` karşılaştırma değil **atamadır**; ifadenin değeri 18 ≠ 0 → doğru. Doğrusu `yas == 18` (veya `>=`).",
     "run": c_prog('int yas = 15;\nif (yas = 18) {\n    printf("Yetiskin\\n");\n} else {\n    printf("Cocuk\\n");\n}'), "expect": "Yetiskin"},
    {"week": "c-h1", "q": "`scanf(\"%d\", &yas);` ifadesinde `&` işaretinin görevi nedir?",
     "options": ["İki koşulu mantıksal VE ile bağlar", "yas değişkenini sabit hâle getirir", "Okunan değeri ikilik tabana çevirir", "scanf'e değerin yazılacağı adresi verir"], "answer": 3,
     "explain": "& = adresini al. scanf değeri değiştirebilmek için değişkenin adresine ihtiyaç duyar (adres ile aktarım)."},
    {"week": "c-h1", "q": "gcc ile kaynak koddan çalıştırılabilir dosyaya giden aşamaların doğru sırası hangisidir?",
     "options": ["Ön işleme, derleme, assembly, bağlama", "Derleme, ön işleme, assembly, bağlama", "Ön işleme, assembly, derleme, bağlama", "Bağlama, ön işleme, derleme, assembly"], "answer": 0,
     "explain": "merhaba.c → Ön işleme (#include) → Derleme → Assembly → Bağlama → merhaba."},
    {"week": "c-h1", "q": "`int fakt` ile yazılan faktöriyel programı 12! için doğru, 13! için saçma sonuç veriyor. Neden?",
     "options": ["13! değeri int'in üst sınırını aşar", "13! hesabında döngü bir tur eksik döner", "13! ondalıklı sonuç ürettiği için yuvarlanır", "13! için scanf değeri yanlış okur"], "answer": 0,
     "explain": "12! = 479.001.600 sığar; 13! = 6.227.020.800 > **2.147.483.647**. Bu yüzden `long` kullanılır."},
    {"week": "c-h1", "q": "Kullanıcı 4 girerse çıktı nedir?", "lang": "c", "stdin": "4",
     "code": "int n, toplam = 0;\nscanf(\"%d\", &n);\nfor (int i = 1; i <= n; i++) {\n    toplam += i;\n}\nprintf(\"Toplam: %d\\n\", toplam);",
     "options": ["Toplam: 4", "Toplam: 10", "Toplam: 6", "Toplam: 24"], "answer": 1,
     "explain": "1 + 2 + 3 + 4 = **10**. (24 olsaydı faktöriyel olurdu.)",
     "run": c_prog('int n, toplam = 0;\nscanf("%d", &n);\nfor (int i = 1; i <= n; i++) {\n    toplam += i;\n}\nprintf("Toplam: %d\\n", toplam);'), "expect": "Toplam: 10"},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int c[5] = {1, 2};\nprintf(\"%d %d\\n\", c[1], c[3]);",
     "options": ["1 0", "2 çöp değer", "2 0", "Derleme hatası"], "answer": 2,
     "explain": "Kısmi başlatmada atanmayan elemanlar **0** olur: c = {1, 2, 0, 0, 0}. c[1] = 2, c[3] = 0.",
     "run": c_prog('int c[5] = {1, 2};\nprintf("%d %d\\n", c[1], c[3]);'), "expect": "2 0"},
    {"week": "c-h2", "q": "`int a[5];` tanımından sonra `a[5] = 99;` yazılırsa ne olur?",
     "options": ["Derleyici hata verir ve durur", "Dizi kendiliğinden 6 elemana çıkar", "Değer a[0] elemanına yazılır", "Dizinin dışındaki belleğe yazılır"], "answer": 3,
     "explain": "Geçerli indeksler 0–4'tür. C sınır kontrolü YAPMAZ; program çökmezse bile undefined behavior. Saldırganların kullandığı buffer overflow'un temeli."},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "char isim[] = \"Ali\";\nprintf(\"%d %d\\n\", (int)sizeof(isim), (int)strlen(isim));",
     "options": ["3 3", "4 3", "3 4", "4 4"], "answer": 1,
     "explain": "sizeof '\\0' dahil 4 bayt ('A','l','i','\\0'); strlen '\\0' hariç 3.",
     "run": c_prog('char isim[] = "Ali";\nprintf("%d %d\\n", (int)sizeof(isim), (int)strlen(isim));', ("stdio.h", "string.h")), "expect": "4 3"},
    {"week": "c-h2", "q": "`strcmp(\"abc\", \"abc\")` ifadesi ne döndürür?",
     "options": ["1", "-1", "0", "true"], "answer": 2,
     "explain": "strcmp eşit stringlerde **0** döndürür; farklıysa pozitif/negatif bir değer.",
     "run": c_prog('printf("%d\\n", strcmp("abc", "abc"));', ("stdio.h", "string.h")), "expect": "0"},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int x = 42;\nint *p = &x;\n*p = 100;\nprintf(\"%d\\n\", x);",
     "options": ["100", "42", "x'in adresi", "Derleme hatası"], "answer": 0,
     "explain": "p, x'in adresini tutar; `*p = 100` o adresteki değeri yani **x'i** değiştirir.",
     "run": c_prog('int x = 42;\nint *p = &x;\n*p = 100;\nprintf("%d\\n", x);'), "expect": "100"},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a[5] = {10, 20, 30, 40, 50};\nint *p = a;\nprintf(\"%d %d %d\\n\", a[2], *(a+2), *(p+1));",
     "options": ["20 30 20", "30 32 11", "30 30 10", "30 30 20"], "answer": 3,
     "explain": "`a[2]` ile `*(a+2)` aynıdır → 30. `p = a` olduğundan p, a[0]'ı gösterir; `*(p+1)` = a[1] = 20.",
     "run": c_prog('int a[5] = {10, 20, 30, 40, 50};\nint *p = a;\nprintf("%d %d %d\\n", a[2], *(a+2), *(p+1));'), "expect": "30 30 20"},
    {"week": "c-h2", "q": "Aşağıdaki programın çıktısı nedir?", "lang": "c",
     "code": "void arttir(int x) {\n    x = x + 1;\n    printf(\"Iceride: %d\\n\", x);\n}\nint main() {\n    int a = 10;\n    arttir(a);\n    printf(\"Disarida: %d\\n\", a);\n}",
     "options": ["Iceride: 11 / Disarida: 10", "Iceride: 11 / Disarida: 11", "Iceride: 10 / Disarida: 10", "Iceride: 10 / Disarida: 11"], "answer": 0,
     "explain": "C varsayılan olarak **değeri kopyalar**; fonksiyondaki x, a'nın kopyasıdır. a değişmez.",
     "run": "#include <stdio.h>\n\nvoid arttir(int x) {\n    x = x + 1;\n    printf(\"Iceride: %d\\n\", x);\n}\n\nint main() {\n    int a = 10;\n    arttir(a);\n    printf(\"Disarida: %d\\n\", a);\n    return 0;\n}\n",
     "expect": "Iceride: 11\nDisarida: 10"},
    {"week": "c-h2", "q": "Aşağıdaki swap programının çıktısı nedir?", "lang": "c",
     "code": "void swap(int *a, int *b) {\n    int t = *a;\n    *a = *b;\n    *b = t;\n}\nint main() {\n    int x = 3, y = 7;\n    swap(&x, &y);\n    printf(\"x=%d y=%d\\n\", x, y);\n}",
     "options": ["x=3 y=7", "x=7 y=7", "x=3 y=3", "x=7 y=3"], "answer": 3,
     "explain": "Adresler aktarıldığı için fonksiyon orijinal değişkenleri değiştirir → x=7 y=3.",
     "run": "#include <stdio.h>\n\nvoid swap(int *a, int *b) {\n    int t = *a;\n    *a = *b;\n    *b = t;\n}\n\nint main() {\n    int x = 3, y = 7;\n    swap(&x, &y);\n    printf(\"x=%d y=%d\\n\", x, y);\n    return 0;\n}\n",
     "expect": "x=7 y=3"},
    {"week": "c-h2", "q": "`struct Ogrenci *p = &o1;` tanımında `p->no` ifadesi hangisine eşittir?",
     "options": ["`*p.no`", "`&p.no`", "`(*p).no`", "`*(p.no)`"], "answer": 2,
     "explain": "`->` pointer üzerinden alana erişir: `p->no`, `(*p).no` ve `o1.no` aynı şeydir. `*p.no` yanlıştır, çünkü nokta önceliklidir."},
    {"week": "c-h2", "q": "Aşağıdaki kodda derleme hatası veren satır hangisidir?", "lang": "c",
     "code": "1  struct Ogrenci { int no; char ad[20]; float ort; };\n2  struct Ogrenci o;\n3  o.no = 12345;\n4  o.ad = \"Ali\";\n5  o.ort = 3.45;",
     "options": ["2. satır", "4. satır", "3. satır", "5. satır"], "answer": 1,
     "explain": "Diziler `=` ile atanamaz (error: assignment to expression with array type). Doğrusu `strcpy(o.ad, \"Ali\");`.",
     "run": c_prog('struct Ogrenci { int no; char ad[20]; float ort; };\nstruct Ogrenci o;\no.no = 12345;\no.ad = "Ali";\no.ort = 3.45;'), "expect_error": True},
    {"week": "c-h2", "q": "`int *p; *p = 5;` kodunun sorunu nedir?",
     "options": ["p geçerli bir adres tutmadan ona yazılıyor", "p'nin adresi & ile alınmadan yazılıyor", "p'ye 5 yerine 5'in adresi atanmış oluyor", "p sıfır olduğundan 5 değeri yok sayılıyor"], "answer": 0,
     "explain": "Yaygın hata: initialize edilmemiş pointer. p bir adres göstermediği için *p = 5 bilinmeyen belleğe yazar; çökme/güvenlik açığı."},
    {"week": "c-h2", "q": "`\"Merhaba\"` metnini saklayacak char dizisi en az kaç elemanlı olmalıdır?",
     "options": ["7", "5", "8", "9"], "answer": 2,
     "explain": "7 harf + sondaki `'\\0'` = **8**. `char s[5]` yazılırsa metin sığmaz."},
    {"week": "c-h2", "q": "getpid() ve getppid() fonksiyonlarını kullanmak için hangi POSIX başlık dosyası eklenmelidir?",
     "options": ["`<stdlib.h>`", "`<string.h>`", "`<process.h>`", "`<unistd.h>`"], "answer": 3,
     "explain": "`unistd.h` POSIX başlık dosyasıdır; getpid, getppid ve sleep burada tanımlıdır. pid_t için `<sys/types.h>`."},
    {"week": "c-h2", "q": "Linux'ta genellikle PID'i 1 olan process hangisidir?",
     "options": ["bash / zsh", "init / systemd", "kthreadd", "login / sshd"], "answer": 1,
     "explain": "1 numaralı PID genelde init/systemd'dir; küçük PID'ler (1–1000) sistem process'leri, kullanıcı process'leri genelde 1000+."},
    {"week": "c-h2", "q": "Hesap makinesini üç kez açtın. Diskteki program dosyası ve bellekteki process sayısı kaçtır?",
     "options": ["3 program, 3 process", "3 program, 1 process", "1 program, 3 process", "1 program, 1 process"], "answer": 2,
     "explain": "Program diskteki dosyadır; **her çalıştırma yeni bir process** yaratır, her birinin PID'i ayrıdır."},
    {"week": "c-h2", "q": "Kod okuma alıştırması: çıktı nedir?", "lang": "c",
     "code": "int a[3] = {1, 2, 3};\nint *p = a;\nprintf(\"%d\\n\", *p);\nprintf(\"%d\\n\", *(p+1));\nprintf(\"%d\\n\", a[2]);",
     "options": ["1 2 3", "0 1 2", "1 1 1", "2 3 4"], "answer": 0,
     "explain": "Slayttaki cevaplar: 1, 2, 3.",
     "run": c_prog('int a[3] = {1, 2, 3};\nint *p = a;\nprintf("%d\\n", *p);\nprintf("%d\\n", *(p+1));\nprintf("%d\\n", a[2]);'), "expect": "1\n2\n3"},
    {"week": "c-h2", "q": "Bir process'in bellek haritasında `malloc` ile ayrılan alan hangi bölgededir?",
     "options": ["Stack", "Kod (.text)", "Veri (.data/.bss)", "Heap"], "answer": 3,
     "explain": "Stack: yerel değişkenler ve fonksiyon çağrıları · **Heap: malloc/new** · Veri: global/static · Kod: makine kodu."},
    # ───────────────────────── Hafta 3 · İşletim Sistemine Giriş + Derleme Zinciri ─────────────────────────
    {"week": "c-h3", "q": "Aşağıdakilerden hangisi işletim sisteminin görevlerinden biri DEĞİLDİR?",
     "options": ["Process'lere CPU zamanı paylaştırmak", "Kaynak kodu makine koduna derlemek", "Programlara bellek alanı ayırmak", "Aygıtlarla veri alışverişini yönetmek"], "answer": 1,
     "explain": "OS görevleri: process, bellek, dosya sistemi, G/Ç, CPU zamanlaması, güvenlik. Derleme işini gcc gibi derleyiciler yapar, OS değil."},
    {"week": "c-h3", "q": "Kernel (çekirdek) için hangisi YANLIŞTIR?",
     "options": ["Açılışta belleğe yüklenir ve hep orada kalır", "Uygulamalar gibi user mode'da çalışır", "Donanıma doğrudan erişebilir", "Sistem çağrılarına yanıt verir"], "answer": 1,
     "explain": "Kernel **kernel mode**'da (yetkili) çalışır. Uygulamalar user mode'dadır. Linux'ta kernel dosyası `vmlinuz`'dur."},
    {"week": "c-h3", "q": "Linux'ta kernel hangi dosyadır?",
     "options": ["vmlinuz", "/sbin/init", "libc.so.6", "a.out"], "answer": 0,
     "explain": "Slayt: \"Linux'ta 'vmlinuz' dosyasıdır\". /sbin/init PID 1'dir, libc.so.6 C kütüphanesidir."},
    {"week": "c-h3", "q": "User mode'da çalışan bir uygulama diske yazmak istediğinde ne olur?",
     "options": ["Kendini kısa süre kernel mode'a alır", "Disk denetleyicisine doğrudan yazar", "Yetki için önce root kullanıcısı olur", "Sistem çağrısıyla işi kernel'a yaptırır"], "answer": 3,
     "explain": "User mode donanıma doğrudan erişemez. Syscall user mode → kernel mode geçişini sağlayan kontrollü kapıdır."},
    {"week": "c-h3", "q": "Tarayıcı çöküyor ama müzik çalmaya ve sistem çalışmaya devam ediyor. User/kernel ayrımının hangi yararı görülmektedir?",
     "options": ["Yetkilendirme", "Taşınabilirlik", "Kararlılık", "Hız"], "answer": 2,
     "explain": "User mode'daki hata kernel'a bulaşmaz; **sistem ayakta kalır**."},
    {"week": "c-h3", "q": "Yeni bir process oluşturan sistem çağrısı hangisidir?",
     "options": ["exec()", "wait()", "brk()", "fork()"], "answer": 3,
     "explain": "fork yeni process oluşturur · exec çalışan programı değiştirir · wait child'ı bekler · brk heap'i büyütür."},
    {"week": "c-h3", "q": "Heap alanını büyütmek için kullanılan sistem çağrısı hangisidir?",
     "options": ["mmap()", "brk()", "socket()", "exit()"], "answer": 1,
     "explain": "brk() heap büyütür; mmap() bellek haritalar. (malloc arka planda bunları kullanır.)"},
    {"week": "c-h3", "q": "printf(\"Merhaba\") çağrısının arka plandaki sırası hangisidir?",
     "options": ["printf, write, libc, kernel, ekran", "printf, kernel, libc, write, ekran", "printf, libc, write, kernel, ekran", "printf, libc, kernel, write, ekran"], "answer": 2,
     "explain": "Uygulama printf() → kütüphane libc → syscall (write) → kernel mod geçişi → kernel write() → terminale yaz."},
    {"week": "c-h3", "q": "Bir aygıt sürücüsündeki hata bütün Linux sistemini çökertebiliyor. Bunun mimari nedeni nedir?",
     "options": ["Sürücünün kernel ile aynı adres alanında çalışması", "Sürücünün ayrı bir process olarak çalıştırılması", "Sürücünün her istekte diskten yeniden yüklenmesi", "Sürücünün kernel'a yalnız mesaj göndererek erişmesi"], "answer": 0,
     "explain": "Linux **monolitik**tir: hızlıdır ama servisler kernel içindedir. Microkernel'de sürücü ayrı process olurdu."},
    {"week": "c-h3", "q": "Microkernel mimarisinde dosya sistemi servisi çökerse genellikle ne olur?",
     "options": ["Kernel de çöker, sistem kapanır", "Bütün process'ler zombi olur", "Kernel dosya sistemini içine alır", "Yalnız o servis yeniden başlatılır"], "answer": 3,
     "explain": "Servisler **ayrı process'lerde** çalışır: daha güvenli, mesajlaşma yüzünden daha yavaştır."},
    {"week": "c-h3", "q": "5 satırlık merhaba.c, `gcc -E` ile 800 satırlık merhaba.i dosyasına dönüştü. Bu satırlar nereden geldi?",
     "options": ["libc'nin makine kodundan", "Üretilen assembly komutlarından", "stdio.h dosyasının içeriğinden", "Hata ayıklama bilgilerinden"], "answer": 2,
     "explain": "`-E` yalnız **ön işleme** yapar: `#include` satırının yerine başlık dosyasını koyar."},
    {"week": "c-h3", "q": "Derleme zincirinin doğru sırası hangisidir?",
     "options": [".c, .s, .i, .o", ".c, .i, .s, .o", ".c, .o, .i, .s", ".c, .i, .o, .s"], "answer": 1,
     "explain": "Ön işleme (.i) → derleme (.s, assembly) → assembly (.o, obje) → bağlama (ELF çalıştırılabilir). Tek adımda: gcc merhaba.c -o merhaba."},
    {"week": "c-h3", "q": "Assembly (.s) dosyası üreten gcc seçeneği hangisidir?",
     "options": ["-S", "-E", "-c", "-o"], "answer": 0,
     "explain": "-E → .i · **-S → .s** · -c → .o · -o çıktı dosyasının adını belirler."},
    {"week": "c-h3", "q": "`./merhaba.o` yazınca program çalışmıyor; `file` ise \"relocatable\" diyor. Eksik olan adım hangisidir?",
     "options": ["Bağlama (linking)", "Ön işleme (preprocessing)", "Derleme (compilation)", "Assembly (assembling)"], "answer": 0,
     "explain": "Obje dosyasında `printf` gibi semboller **henüz çözülmemiştir**; bunu linker yapar."},
    {"week": "c-h3", "q": "`nm merhaba.o` çıktısındaki \"U puts\" satırı ne anlama gelir?",
     "options": ["puts kodda hiç kullanılmamış, linker onu silecek", "puts bu dosyada tanımsız, libc'den bağlanacak", "puts bu dosyanın .text bölümünde tanımlı", "puts user mode'da çalışan bir fonksiyon"], "answer": 1,
     "explain": "nm'de **U = undefined**, **T = text** (kodda tanımlı, örn. `T main`). puts libc'dedir; linker bağlar."},
    {"week": "c-h3", "q": "Kodda `printf(\"Merhaba!\\n\");` yazılmasına rağmen assembly'de neden `call puts@PLT` görülür?",
     "options": ["Ön işlemci printf adını puts ile değiştirir", "Linker libc içinde printf fonksiyonunu bulamaz", "Derleyici sabit metin için daha basit olanı seçer", "puts, printf'in assembly dilindeki eski adıdır"], "answer": 2,
     "explain": "gcc optimizasyonu: biçimlendirme gerektirmeyen ve satır sonu ile biten printf çağrısını puts ile değiştirir (puts zaten \\n ekler)."},
    {"week": "c-h3", "q": "Assembly'deki `addl $3, %eax` satırı C'deki hangi işleme karşılık gelir?",
     "options": ["x = 3", "x = x * 3", "x = x - 3", "x = x + 3"], "answer": 3,
     "explain": "`int x = 5; x = x + 3;` için sıra: `movl $5,-4(%rbp)` (x = 5), `movl -4(%rbp),%eax` (eax = x), `addl $3,%eax` (eax += 3), `movl %eax,-4(%rbp)` (x = eax)."},
    {"week": "c-h3", "q": "Aşağıdaki kod `gcc main.c -o main` ile derlenirse hangi aşamada durur?", "lang": "c",
     "code": "#include <stdio.h>\n\nint topla(int a, int b);   // sadece prototip\n\nint main() {\n    printf(\"%d\\n\", topla(2, 3));\n    return 0;\n}",
     "options": ["Ön işleme", "Bağlama", "Derleme", "Çalışma"], "answer": 1,
     "explain": "Prototip derleyiciyi tatmin eder ama topla'nın **tanımı** hiçbir obje dosyasında yok → linker (ld) hatası: undefined reference to 'topla'.",
     "run": "#include <stdio.h>\n\nint topla(int a, int b);\n\nint main() {\n    printf(\"%d\\n\", topla(2, 3));\n    return 0;\n}\n", "expect_error": True},
    {"week": "c-h3", "q": "`gcc a.c b.c -o prog` \"multiple definition of 'yardimci'\" diyor. Kodda ne aranmalıdır?",
     "options": ["yardimci'nin iki dosyada da tanımlanmış olması", "yardimci'nin iki dosyada da tanımsız olması", "yardimci'nin yalnız prototipinin yazılması", "yardimci'nin iki kez çağrılmış olması"], "answer": 0,
     "explain": "Linker aynı sembolün iki tanımını birleştiremez. Çözüm: tanımı tek dosyada bırak, diğerinde yalnızca prototip kullan."},
    {"week": "c-h3", "q": "ELF dosyasında başlatılmamış global değişkenler hangi bölümde tutulur?",
     "options": [".data", ".text", ".bss", ".rodata"], "answer": 2,
     "explain": ".text makine kodu · .data **başlatılmış** globaller · **.bss başlatılmamış** globaller · sembol tablosu main/printf gibi semboller."},
    {"week": "c-h3", "q": "Bir programın bağlı olduğu paylaşımlı kütüphaneleri (libc.so.6 vb.) listeleyen komut hangisidir?",
     "options": ["nm", "file", "strace", "ldd"], "answer": 3,
     "explain": "ldd → linux-vdso.so.1, libc.so.6, ld-linux-x86-64.so.2. nm semboller, file dosya türü, strace sistem çağrıları."},
    {"week": "c-h3", "q": "strace çıktısındaki `write(1, \"Merhaba, dünya!\\n\", 17) = 17` satırında 1 ve sondaki 17 neyi ifade eder?",
     "options": ["1 process kimliği, 17 geçen süre", "1 stdout, 17 yazılan bayt sayısı", "1 satır numarası, 17 karakter kodu", "1 başarı kodu, 17 açık dosya sayısı"], "answer": 1,
     "explain": "fd 1 standart çıktıdır. \"Merhaba, dünya!\\n\" UTF-8'de 17 bayttır ('ü' 2 bayt). Syscall yazılan bayt sayısını döndürür."},
    {"week": "c-h3", "q": "Aşağıdaki programın çıktısı nedir?", "lang": "c",
     "code": "#include <unistd.h>\n\nint main() {\n    write(1, \"Merhaba\\n\", 3);\n    write(1, \"\\n\", 1);\n    return 0;\n}",
     "options": ["Merhaba", "Merhab", "Derleme hatası", "Mer"], "answer": 3,
     "explain": "write'ın üçüncü parametresi yazılacak bayt sayısıdır: yalnızca ilk 3 bayt (\"Mer\") yazılır, ardından satır sonu.",
     "run": "#include <unistd.h>\n\nint main() {\n    write(1, \"Merhaba\\n\", 3);\n    write(1, \"\\n\", 1);\n    return 0;\n}\n", "expect": "Mer"},
    {"week": "c-h3", "q": "Çalıştırılabilir dosyayı diskten belleğe yükleyip process hâline getiren mekanizma hangisidir?",
     "options": ["Loader – exec()", "Linker – ld", "Assembler – as", "Preprocessor – cpp"], "answer": 0,
     "explain": "Loader: Disk (./program, ELF) → exec() → RAM (kod yüklendi, veri hazır) → Process (PID, çalışıyor)."},
    {"week": "c-h3", "q": "Linux'ta canlı (sürekli güncellenen) process izleme için kullanılan komut hangisidir?",
     "options": ["ps -ef", "df -h", "top", "uname -a"], "answer": 2,
     "explain": "top canlı izler; ps -ef statik liste verir; df -h disk, free -h bellek, uname -a kernel bilgisi."},
    {"week": "c-h3", "q": "Disk kullanımını ve dosya sistemlerinin bağlandığı yeri (Mounted on) gösteren komut hangisidir?",
     "options": ["free -h", "lsblk", "uptime", "df -h"], "answer": 3,
     "explain": "df -h: Filesystem, Size, Used, Avail, Use%, Mounted on. free -h bellek kullanımını gösterir."},
    {"week": "c-h3", "q": "`gcc merhaba.c -o merhaba` başarılı oldu, ama `merhaba` yazınca \"command not found\" çıkıyor. Ne yapılmalıdır?",
     "options": ["`./merhaba` yazmak", "`gcc -run merhaba` yazmak", "`merhaba.o` yazmak", "`sudo merhaba` yazmak"], "answer": 0,
     "explain": "Bulunduğun dizin PATH'te değildir; çalıştırılabilir dosya `./program` ile çağrılır. 'command not found: gcc' ise build-essential kurulumu gerektirir."},
    # ───────────── Hafta 1–2 ek sorular (C_Programlamaya_Giris_Kapsamli.pdf, output.pdf) — id'ler kaymasın diye sona eklendi ─────────────
    {"week": "c-h1", "q": "İşletim sistemi çekirdeklerinin (Linux, macOS vb.) ağırlıklı olarak C ile yazılmasının en temel sebebi hangisidir?",
     "options": ["Nesne yönelimli programlanabilmesi", "Çöp toplayıcısının hızlı çalışması", "Belleğe düşük seviyede erişebilmesi", "Sözdiziminin öğrenilmesinin kolay olması"], "answer": 2,
     "explain": "C doğrudan bellek adresleriyle çalışır ve POSIX API'leri (fork, pthread_create, sem_wait) C ile çağrılır. C nesne yönelimli değildir."},
    {"week": "c-h1", "q": "Ondalıklı bir float değeri printf ile yazdırmak için hangi format belirteci kullanılır?",
     "options": ["%d", "%f", "%s", "%c"], "answer": 1,
     "explain": "%f float/double · %d int · %s string · %c char. Basamak sınırı için %.2f."},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a = 10, b = 3;\nfloat ort = (a + b) / 2;\nprintf(\"%.1f\\n\", ort);",
     "options": ["6.5", "7.0", "Derleme hatası", "6.0"], "answer": 3,
     "explain": "(a + b) / 2 → 13 / 2 iki int'in bölümüdür = **6**; sonra float'a 6.0 olarak atanır. Doğrusu: (a + b) / 2.0 veya (float)(a + b) / 2 → 6.5.",
     "run": c_prog('int a = 10, b = 3;\nfloat ort = (a + b) / 2;\nprintf("%.1f\\n", ort);'), "expect": "6.0"},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a = 10, b = 4;\nprintf(\"%.2f %.2f\\n\", (float)a / b, (float)(a / b));",
     "options": ["2.50 2.50", "2.50 2.00", "2.00 2.50", "2.00 2.00"], "answer": 1,
     "explain": "(float)a / b: önce a float'a çevrilir, bölme ondalık yapılır → 2.50. (float)(a / b): önce int bölmesi 10/4 = 2, sonra çevrilir → 2.00.",
     "run": c_prog('int a = 10, b = 4;\nprintf("%.2f %.2f\\n", (float)a / b, (float)(a / b));'), "expect": "2.50 2.00"},
    {"week": "c-h1", "q": "`gcc -Wall program.c -o program` komutundaki -Wall seçeneğinin görevi nedir?",
     "options": ["Kodu hızlı çalışacak biçimde optimize eder", "Hata ayıklama bilgisi ekler", "Yaygın uyarıları açar", "Çıktı dosyasının adını belirler"], "answer": 2,
     "explain": "-Wall (Warnings All) uyarıları açar · -g gdb için hata ayıklama bilgisi · -O3 optimizasyon · -o çıktı adı."},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int x = 3;\nif (x = 5)\n    printf(\"A %d\\n\", x);\nelse\n    printf(\"B %d\\n\", x);",
     "options": ["A 5", "B 3", "A 3", "Derleme hatası"], "answer": 0,
     "explain": "`x = 5` bir **atamadır**: x 5 olur ve ifadenin değeri 5 (sıfırdan farklı = doğru) → if bloğu çalışır: \"A 5\". Karşılaştırma için `==` gerekir (gcc -Wall uyarı verir).",
     "run": c_prog('int x = 3;\nif (x = 5)\n    printf("A %d\\n", x);\nelse\n    printf("B %d\\n", x);'), "expect": "A 5"},
    {"week": "c-h1", "q": "yas değişkeni 18 ile 65 arasında (ikisi de dahil) ise doğru olan ifade hangisidir?",
     "options": ["`yas >= 18 || yas <= 65`", "`yas > 18 && yas < 65`", "`18 <= yas <= 65`", "`yas >= 18 && yas <= 65`"], "answer": 3,
     "explain": "`||` her sayı için doğru çıkar. `18 <= yas <= 65` C'de derlenir ama soldan sağa işlenip **hep doğru** olur."},
    {"week": "c-h1", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "printf(\"%d %d %d\\n\", 15 % 4, 6 & 3, 6 && 3);",
     "options": ["3 1 1", "3 2 1", "3.75 2 1", "1 2 6"], "answer": 1,
     "explain": "15 % 4 = 3 (kalan) · 6 & 3: 110 & 011 = 010 = 2 (bitwise) · 6 && 3: iki taraf da sıfırdan farklı → 1 (mantıksal).",
     "run": c_prog('printf("%d %d %d\\n", 15 % 4, 6 & 3, 6 && 3);'), "expect": "3 2 1"},
    {"week": "c-h1", "q": "Dış döngü 3 kez, iç döngü 4 kez dönecek şekilde iç içe iki for yazılmıştır. İç döngünün gövdesi toplam kaç kez çalışır?",
     "options": ["7", "3", "12", "4"], "answer": 2,
     "explain": "Dış döngünün her turu için iç döngü baştan sona döner: 3 × 4 = 12."},
    {"week": "c-h1", "q": "`for (int i = 0; i <= 10; i++)` döngüsü kaç kez döner?",
     "options": ["11", "10", "9", "Sonsuz"], "answer": 0,
     "explain": "i = 0, 1, …, 10 → 11 tur. 0'dan başlayıp `<= n` kullanmak n+1 tur verir; n tur için `i < n`."},
    {"week": "c-h1", "q": "`main` içinde tanımlanan `sayac`, `arttir()` fonksiyonunda \"undeclared\" hatası veriyor. Her iki fonksiyondan da erişilebilmesi için nerede tanımlanabilir?",
     "options": ["main fonksiyonunun ilk satırında", "arttir fonksiyonunun son satırında", "main içindeki bir for döngüsünde", "Fonksiyonların dışında, en üstte"], "answer": 3,
     "explain": "Fonksiyonların dışında tanımlanan **global** değişkene hepsi erişir."},
    {"week": "c-h1", "q": "double tipindeki bir değişkene scanf ile değer okurken hangi belirteç kullanılmalıdır?",
     "options": ["%d", "%f", "%lf", "%ld"], "answer": 2,
     "explain": "scanf'te double için %lf şarttır (%f float içindir). %ld long tam sayı belirtecidir."},
    {"week": "c-h1", "q": "`scanf(\"%d\", yas);` (& unutulmuş) satırı çalıştığında genellikle ne olur?",
     "options": ["Çöp değer adres sanılır, program çökebilir", "Derleyici & işaretini kendisi tamamlar", "Okunan değer ekrana yazılıp kaybolur", "yas değişkeni 0 değerini alıp devam eder"], "answer": 0,
     "explain": "scanf değeri yazacağı ADRESİ bekler; &yas yerine yas verilince rastgele bir adrese yazmaya çalışır. gcc -Wall bunun için uyarı verir."},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "void arttir(int *x) {\n    *x = *x + 5;\n}\n\nint main() {\n    int a = 10;\n    arttir(&a);\n    printf(\"a = %d\\n\", a);\n    return 0;\n}",
     "options": ["a = 10", "a = 15", "a = 5", "Adres değeri yazılır"], "answer": 1,
     "explain": "Fonksiyon a'nın **adresini** alır; `*x = *x + 5` doğrudan a'yı değiştirir → 15.",
     "run": "#include <stdio.h>\n\nvoid arttir(int *x) {\n    *x = *x + 5;\n}\n\nint main() {\n    int a = 10;\n    arttir(&a);\n    printf(\"a = %d\\n\", a);\n    return 0;\n}\n", "expect": "a = 15"},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "char isim[10] = \"Ali\";\nprintf(\"%d %d\\n\", (int)sizeof(isim), (int)strlen(isim));",
     "options": ["10 3", "4 3", "10 4", "3 3"], "answer": 0,
     "explain": "sizeof dizinin ayrılan boyutunu verir (10 bayt); strlen `'\\0'` işaretine kadar olan karakterleri sayar (3).",
     "run": c_prog('char isim[10] = "Ali";\nprintf("%d %d\\n", (int)sizeof(isim), (int)strlen(isim));', ("stdio.h", "string.h")), "expect": "10 3"},
    {"week": "c-h2", "q": "`char s[4] = \"Test\";` satırı gcc'de derlenir. `printf(\"%s\", s)` neden yine de tehlikelidir?",
     "options": ["Harfler ASCII'ye çevrilmediği için", "Dizi sabit bellekte durduğu için", "`%s` yalnız pointer kabul ettiği için", "Sondaki `'\\0'` sığmadığı için"], "answer": 3,
     "explain": "\"Test\" 4 harf + `'\\0'` = 5 bayt ister. Sonlandırıcı olmayınca printf **dizinin dışını** okumayı sürdürür."},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a[5] = {10, 20, 30, 40, 50};\nint *p = a;\nprintf(\"%d %d\\n\", *p + 1, *(p + 1));",
     "options": ["20 20", "11 11", "11 20", "20 11"], "answer": 2,
     "explain": "`*p + 1`: önce `*p` = 10, sonra +1 → 11. `*(p + 1)`: bir sonraki elemanın değeri → 20.",
     "run": c_prog('int a[5] = {10, 20, 30, 40, 50};\nint *p = a;\nprintf("%d %d\\n", *p + 1, *(p + 1));'), "expect": "11 20"},
    {"week": "c-h2", "q": "`int *p` bir int dizisini gösteriyor ve int 4 bayttır. p'nin adresi 1000 ise `p + 1` hangi adresi gösterir?",
     "options": ["1001", "1004", "1008", "2000"], "answer": 1,
     "explain": "Pointer aritmetiği eleman bazındadır: p + 1 = adres + sizeof(int) = 1004. char* olsaydı 1001 olurdu."},
    {"week": "c-h2", "q": "Aşağıdaki kodun çıktısı nedir?", "lang": "c",
     "code": "int a[] = {4, 8, 15};\nint n = sizeof(a) / sizeof(a[0]);\nprintf(\"%d %d\\n\", n, a[n - 1]);",
     "options": ["12 15", "3 8", "4 15", "3 15"], "answer": 3,
     "explain": "sizeof(a) = 12 bayt, sizeof(a[0]) = 4 bayt → n = 3 eleman. Son eleman `a[n - 1]` = a[2] = 15.",
     "run": c_prog('int a[] = {4, 8, 15};\nint n = sizeof(a) / sizeof(a[0]);\nprintf("%d %d\\n", n, a[n - 1]);'), "expect": "3 15"},
    {"week": "c-h2", "q": "İki string'in içeriğinin aynı olup olmadığını doğru şekilde kontrol eden ifade hangisidir?",
     "options": ["`if (strcmp(s1, s2) == 1)`", "`if (strcmp(s1, s2) == 0)`", "`if (strcpy(s1, s2) == 0)`", "`if (strlen(s1) == strlen(s2))`"], "answer": 1,
     "explain": "== iki dizinin ADRESLERİNİ karşılaştırır. strcmp içerikleri karşılaştırır, eşitse 0 döndürür. Uzunluk eşitliği içerik eşitliği değildir."},
    {"week": "c-h2", "q": "`struct Ogrenci *p = &o1;` iken aşağıdakilerden hangisi HATALIDIR?",
     "options": ["`p.no = 5;`", "`p->no = 5;`", "`(*p).no = 5;`", "`o1.no = 5;`"], "answer": 0,
     "explain": "p bir pointer olduğu için nokta ile erişilemez; `p->no` ya da `(*p).no` yazılmalıdır. `o1.no` doğrudan struct değişkeni üzerinden erişimdir."},
    {"week": "c-h2", "q": "Buffer overflow (arabellek taşması) neden OS güvenliğinde tehlikelidir?",
     "options": ["Taşan veri diske yazılıp dosyaları silebilir", "Taşan dizi derleyicinin uyarılarını kapatabilir", "Taşan veri fonksiyonun dönüş adresini ezebilir", "Taşan dizi programı yalnızca yavaşlatabilir"], "answer": 2,
     "explain": "C dizilerde sınır kontrolü yapmaz; stack'te taşan veri dönüş adresine ulaşırsa saldırgan kendi kodunu çalıştırabilir."},
    {"week": "c-h2", "q": "Terminalde `./prog` iki kez çalıştırıldı ve getpid() ile getppid() yazdırıldı. Beklenen sonuç nedir?",
     "options": ["PID'ler farklı, PPID'ler aynı", "PID'ler aynı, PPID'ler farklı", "PID'ler de PPID'ler de aynı", "PID'ler de PPID'ler de farklı"], "answer": 0,
     "explain": "Her çalıştırma **yeni process**tir; ikisinin de ebeveyni aynı kabuktur (bash)."},
    {"week": "c-h3", "q": "Aşağıdaki hata mesajlarından hangisi BAĞLAMA (linking) aşamasında ortaya çıkar?",
     "options": ["stdio.h: No such file or directory", "undefined reference to 'topla'", "expected ';' before '}' token", "'x' undeclared (first use)"], "answer": 1,
     "explain": "undefined reference / multiple definition → ld (bağlama). Eksik ; ve tanımsız değişken → derleme (cc1). Bulunamayan başlık dosyası → ön işleme (cpp)."},
    {"week": "c-h3", "q": "Dinamik derlenen program 16 KB, `-static` ile derlenen aynı program 800 KB. Fark nereden gelir?",
     "options": ["Kaynak kod dosyanın içine eklenmiştir", "Program her işlemci için ayrı derlenmiştir", "libc kodu dosyanın içine kopyalanmıştır", "Başlık dosyaları ikiliye gömülmüştür"], "answer": 2,
     "explain": "**Statik** programın libc.so'ya ihtiyacı yoktur; `ldd` \"not a dynamic executable\" der."},
    {"week": "c-h3", "q": "`int sayac = 5;` ve `int toplam;` global değişkenleri ELF dosyasında sırasıyla hangi bölümlerde tutulur?",
     "options": [".text – .data", ".bss – .data", ".rodata – .text", ".data – .bss"], "answer": 3,
     "explain": "Başlatılmış global → .data (nm'de D) · başlatılmamış global → .bss (nm'de B, 0 ile başlar). Fonksiyon kodu .text'tedir."},
    # ── Hafta 4: Process ──
    {"week": "c-h4", "q": "`ls` komutunu çalıştırmadan önce ve çalışırken `/bin/ls` dosyası diskte aynı kalır. Çalışırken fazladan ne oluşur?",
     "options": ["Dosyanın ikinci kopyası", "Yeni bir kaynak kod", "Yeni bir kabuk", "PID'i olan bir process"], "answer": 3,
     "explain": "Program **statik dosya**, process onun belleği, register'ları ve PID'i olan **çalışan hâlidir**."},
    {"week": "c-h4", "q": "Aşağıdakilerden hangisi PCB (Process Control Block) içinde tutulan bilgilerden DEĞİLDİR?",
     "options": ["Açık dosyaların listesi", "Program sayacının değeri", "Programın kaynak kodu", "Ebeveyn process'in PID'i"], "answer": 2,
     "explain": "PCB: PID, state, PC, CPU register'ları, bellek bilgisi, açık dosyalar, PPID, zamanlama bilgisi. Kaynak kod PCB'de yer almaz."},
    {"week": "c-h4", "q": "Disk okuması bekleyen (WAITING) bir process'in okuma bittiğinde geçtiği durum hangisidir?",
     "options": ["RUNNING", "READY", "NEW", "TERMINATED"], "answer": 1,
     "explain": "I/O done → READY. CPU'ya tekrar zamanlayıcı (dispatch) ile geçer; doğrudan RUNNING'e gitmez."},
    {"week": "c-h4", "q": "Çalışan (RUNNING) bir process'in zaman dilimi dolduğunda (interrupt) geçtiği durum hangisidir?",
     "options": ["READY", "WAITING", "TERMINATED", "NEW"], "answer": 0,
     "explain": "interrupt: RUNNING → READY. RUNNING → WAITING ise I/O beklerken olur."},
    {"week": "c-h4", "q": "Tek çekirdekli bilgisayarda müzik çalarken yazı yazabiliyorsun. İşletim sistemi bunu nasıl sağlar?",
     "options": ["İki process'i aynı saat darbesinde yürüterek", "Müziği ekran kartının işlemcisine vererek", "Yazı bitene kadar müziği bellekten çalarak", "İki process arasında hızla geçiş yaparak"], "answer": 3,
     "explain": "Buna **concurrency** denir. Gerçek paralellik için birden çok çekirdek gerekir."},
    {"week": "c-h4", "q": "pid_t pid = fork(); satırından sonra CHILD process'te pid değişkeninin değeri nedir?",
     "options": ["Child'ın kendi PID'i", "0", "Parent'ın PID'i", "−1"], "answer": 1,
     "explain": "fork child'da 0, parent'ta child'ın PID'ini (> 0), hata durumunda −1 döndürür. Child kendi PID'ini getpid() ile öğrenir."},
    {"week": "c-h4", "q": "fork() çağrısı −1 döndürürse bu ne anlama gelir?",
     "options": ["Kod şu an child'da çalışıyor", "Child oluştu ve hemen bitti", "Yeni process oluşturulamadı", "Parent process sonlandırıldı"], "answer": 2,
     "explain": "pid < 0 → hata (örn. process sınırı). Bu yüzden slayttaki örnek önce if (pid < 0) kontrol eder."},
    {"week": "c-h4", "q": "Aşağıdaki kod çalıştırıldığında ekrana kaç satır 'fork'tan sonra' yazılır?", "lang": "c",
     "code": "printf(\"fork'tan önce\\n\");\npid_t pid = fork();\nprintf(\"fork'tan sonra\\n\");",
     "options": ["2", "1", "3", "4"], "answer": 0,
     "explain": "fork'tan sonra iki process (parent + child) vardır ve ikisi de sonraki satırdan devam eder → 2 kez."},
    {"week": "c-h4", "q": "int x = 100; fork sonrası child x = 200 yapıp yazdırıyor, parent 1 saniye bekleyip x'i yazdırıyor. Çıktı nedir?",
     "options": ["CHILD 200, PARENT 200", "CHILD 200, PARENT 100", "CHILD 100, PARENT 200", "CHILD 100, PARENT 100"], "answer": 1,
     "explain": "fork belleği kopyalar; child kendi kopyasını değiştirir. Parent'taki x 100 kalır (ayrı bellek alanları)."},
    {"week": "c-h4", "q": "Aşağıdaki programın çıktısı nedir?", "lang": "c",
     "code": "pid_t pid = fork();\nif (pid == 0) {\n    return 42;\n} else {\n    int status;\n    wait(&status);\n    if (WIFEXITED(status))\n        printf(\"%d\\n\", WEXITSTATUS(status));\n}",
     "options": ["42", "0", "Child'ın PID'i", "Hiçbir şey"], "answer": 0,
     "explain": "Child 42 ile çıkar; parent wait ile bekler ve WEXITSTATUS(status) çıkış kodunu (42) verir.",
     "run": c_prog('pid_t pid = fork();\nif (pid == 0) {\n    return 42;\n} else {\n    int status;\n    wait(&status);\n    if (WIFEXITED(status))\n        printf("%d\\n", WEXITSTATUS(status));\n}', ("stdio.h", "unistd.h", "sys/wait.h")), "expect": "42"},
    {"week": "c-h4", "q": "Aşağıdaki programın çıktısı nedir? (child önce yazar, parent wait ile bekler)", "lang": "c",
     "code": "int x = 100;\npid_t pid = fork();\nif (pid == 0) {\n    x = 200;\n    printf(\"C %d\\n\", x);\n    return 0;\n}\nwait(NULL);\nprintf(\"P %d\\n\", x);",
     "options": ["C 200 / P 200", "P 100 / C 200", "C 200 / P 100", "C 100 / P 100"], "answer": 2,
     "explain": "wait, parent'ı child bitene kadar bekletir → önce 'C 200'. Bellek kopyalandığı için parent'taki x 100 kalır.",
     "run": c_prog('int x = 100;\npid_t pid = fork();\nif (pid == 0) {\n    x = 200;\n    printf("C %d\\n", x);\n    return 0;\n}\nwait(NULL);\nprintf("P %d\\n", x);', ("stdio.h", "unistd.h", "sys/wait.h")), "expect": "C 200\nP 100"},
    {"week": "c-h4", "q": "Child process bitmiş ancak parent wait() çağırmamışsa child hangi duruma düşer?",
     "options": ["Yetim", "Daemon", "Hazır", "Zombi"], "answer": 3,
     "explain": "Zombi: kaynakları yok, sadece PID/süreç tablosu girdisi kalır; ps'te <defunct> görünür. Önlemek için wait/waitpid."},
    {"week": "c-h4", "q": "Parent process child'dan önce sonlanırsa child için ne olur?",
     "options": ["init (PID 1) tarafından evlat edinilir", "Parent ile birlikte hemen sonlandırılır", "Sonlanana kadar zombi durumunda bekler", "PID değeri 0 yapılıp askıya alınır"], "answer": 0,
     "explain": "Yetim (orphan): child çalışmaya devam eder, yeni PPID = 1 (init/systemd)."},
    {"week": "c-h4", "q": "execl'den hemen sonraki satırda `printf(\"bitti\");` var ve ls başarıyla çalışıyor. \"bitti\" yazılır mı?",
     "options": ["Yazılır, exec ls bitince geri döner", "Yazılır, ls ayrı bir process'te çalıştı", "Yazılmaz, parent process sonlandırıldı", "Yazılmaz, process'in kodu ls ile değişti"], "answer": 3,
     "explain": "exec **başarılıysa geri dönmez**; PID aynı kalır, program değişir. Satır ancak exec başarısızsa çalışır."},
    {"week": "c-h4", "q": "Bir shell (bash) kullanıcının yazdığı komutu çalıştırmak için hangi üçlüyü kullanır?",
     "options": ["exec + fork + sleep", "getpid + exec + exit", "fork + exec + wait", "wait + fork + kill"], "answer": 2,
     "explain": "Parent fork() eder, child exec ile komutu yükler, parent wait ile bitmesini bekler ve çıkış kodunu alır."},
    {"week": "c-h4", "q": "for (int i = 0; i < 3; i++) fork(); kodu sonunda toplam kaç process olur (orijinal dahil)?",
     "options": ["3", "8", "6", "4"], "answer": 1,
     "explain": "Her fork process sayısını ikiye katlar: 2³ = 8 (1 orijinal + 7 yeni)."},
    {"week": "c-h4", "q": "`printf(\"A\\n\"); fork(); printf(\"B\\n\"); fork(); printf(\"C\\n\");` kodu terminalde çalıştırılırsa kaç A, B ve C yazılır?",
     "options": ["1 A, 2 B, 3 C", "1 A, 1 B, 1 C", "1 A, 2 B, 4 C", "4 A, 4 B, 4 C"], "answer": 2,
     "explain": "A'yı 1, B'yi 2, C'yi 4 process yazar. `\\n` önemlidir: olmasaydı \"A\" tamponda bekler, fork tamponu da **kopyalar** ve ekranda 4 A, 4 B, 4 C görünürdü."},
    {"week": "c-h4", "q": "Child'ın ne kadar süreceği bilinmiyor. Parent'ta `sleep(5)` yerine `wait()` kullanmanın yararı nedir?",
     "options": ["Child'ı 5 saniyenin sonunda zorla sonlandırması", "Child çalışırken parent'ın da işini sürdürmesi", "Child'ın önceliğini yükseltip hızlandırması", "Child biter bitmez devam edip çıkış kodunu alması"], "answer": 3,
     "explain": "sleep **kör beklemedir**: child erken biterse boşuna bekler, geç biterse kaçırır."},
    {"week": "c-h4", "q": "fork tabanlı bir web sunucusunda parent'ın döngüde waitpid(-1, NULL, WNOHANG) çağırmasının amacı nedir?",
     "options": ["Biten child'ları beklemeden toplamak", "Çalışan child'ları zorla durdurmak", "Yeni gelen istemciyi kabul etmek", "Child bitene kadar sunucuyu bekletmek"], "answer": 0,
     "explain": "WNOHANG beklemeden döner; biten child'lar toplanır (reap), zombi birikmez."},
    {"week": "c-h4", "q": "wait() ve WEXITSTATUS makrosu hangi başlık dosyasında tanımlıdır?",
     "options": ["`<sys/types.h>`", "`<sys/wait.h>`", "`<unistd.h>`", "`<signal.h>`"], "answer": 1,
     "explain": "wait, waitpid, WIFEXITED ve WEXITSTATUS `<sys/wait.h>` içindedir. fork, getpid, exec ve sleep `<unistd.h>`, pid_t `<sys/types.h>` içindedir."},
    # ── Hafta 5: Threads (BBO103_Threads.pdf) ──
    {"week": "c-h5", "q": "Aynı process içinde çalışan thread'ler (iş parçacıkları) aşağıdaki kaynaklardan hangisini PAYLAŞMAZ?",
     "options": ["Heap'te ayrılan bellek", "Global değişkenler", "Makine kodu (.text)", "Stack ve register'lar"], "answer": 3,
     "explain": "Kod (.text), veri (.data/.bss), heap ve açık dosyalar tüm thread'ler arasında **ortaktır**; her thread'in **stack'i, register'ları ve Program Counter'ı** kendine özeldir."},
    {"week": "c-h5", "q": "Bir process içindeki dört thread'den biri geçersiz bellek erişimi (Segmentation Fault) nedeniyle çökerse ne olur?",
     "options": ["Yalnız o thread sonlanır", "Kernel o thread'i yeniden başlatır", "Bütün process çöker", "Yalnız main thread sonlanır"], "answer": 2,
     "explain": "Thread'ler aynı adres alanını paylaştığı için hata izolasyonu düşüktür: bir thread çökerse **tüm process çöker**."},
    {"week": "c-h5", "q": "Process ve Thread karşılaştırması için aşağıdakilerden hangisi YANLIŞTIR?",
     "options": ["Thread oluşturmak process'ten hızlıdır", "Thread'ler ancak pipe ile haberleşir", "Thread geçişi process geçişinden ucuzdur", "Process'lerde hata yalıtımı daha iyidir"], "answer": 1,
     "explain": "Thread'ler aynı adres alanını (global veri ve heap) paylaştıkları için **doğrudan bellek** üzerinden iletişim kurabilir; pipe/socket zorunlu değildir."},
    {"week": "c-h5", "q": "POSIX thread (`#include <pthread.h>`) kullanan `program.c` dosyasını derlemek ve bağlamak için doğru komut hangisidir?",
     "options": ["`gcc program.c -o program -pthread`", "`gcc program.c -o program`", "`gcc -E program.c -o program`", "`gcc -static-fork program.c -o program`"], "answer": 0,
     "explain": "`-pthread` hem derleme hem bağlama (linker) seçeneğidir; yazılmazsa `undefined reference to pthread_create` hatası alınabilir."},
    {"week": "c-h5", "q": "`pthread_create` fonksiyonuna geçirilecek bir thread başlangıç fonksiyonunun doğru C imzası hangisidir?",
     "options": ["`void fonk(void *arg)`", "`int fonk(int *arg)`", "`void *fonk(void *arg)`", "`pthread_t fonk(void *arg)`"], "answer": 2,
     "explain": "POSIX standardında her thread fonksiyonu `void *` tipinde tek bir argüman alır ve `void *` döndürür: `void *fonksiyon_adi(void *arg)`."},
    {"week": "c-h5", "q": "`int rc = pthread_create(&t, NULL, is, NULL);` çağrısı başarılı olduğunda `rc` değişkeninin değeri nedir?",
     "options": ["Oluşturulan thread'in TID numarası (> 0)", "0", "1", "-1"], "answer": 1,
     "explain": "`fork()`'un aksine `pthread_create` başarı durumunda **0**, hata durumunda pozitif bir hata kodu döndürür (kimliği `&t` parametresine yazar)."},
    {"week": "c-h5", "q": "`main` fonksiyonunda thread oluşturulduktan sonra `pthread_join` çağrılmazsa ve `main` hemen `return 0;` yaparsa ne olur?",
     "options": ["main thread'in bitmesini kendisi bekler", "Thread ayrı process'te sürer", "Derleyici eksik join için hata verir", "Process biter, thread yarıda kalabilir"], "answer": 3,
     "explain": "`main` fonksiyonundan `return` etmek tüm process'i sonlandırır; `pthread_join` çağrılmazsa thread işini bitiremeden kapanabilir."},
    {"week": "c-h5", "q": "Aşağıdaki programın ekran çıktısı nedir?", "lang": "c",
     "code": "#include <stdio.h>\n#include <pthread.h>\n\nvoid *iki_kati(void *arg) {\n    int *p = (int *)arg;\n    *p = (*p) * 2;\n    return NULL;\n}\n\nint main() {\n    int sayi = 21;\n    pthread_t t;\n    pthread_create(&t, NULL, iki_kati, &sayi);\n    pthread_join(t, NULL);\n    printf(\"%d\\n\", sayi);\n    return 0;\n}",
     "options": ["42", "21", "0", "Derleme hatası"], "answer": 0,
     "explain": "Thread aynı adres alanında çalışır ve kendisine `&sayi` adresi geçirilmiştir; `*p = (*p) * 2` doğrudan `sayi` değişkenini 42 yapar ve `join` sonrası güvenli şekilde yazdırılır.",
     "run": "#include <stdio.h>\n#include <pthread.h>\n\nvoid *iki_kati(void *arg) {\n    int *p = (int *)arg;\n    *p = (*p) * 2;\n    return NULL;\n}\n\nint main() {\n    int sayi = 21;\n    pthread_t t;\n    pthread_create(&t, NULL, iki_kati, &sayi);\n    pthread_join(t, NULL);\n    printf(\"%d\\n\", sayi);\n    return 0;\n}\n",
     "expect": "42"},
    {"week": "c-h5", "q": "Bir thread fonksiyonuna hem `id`, hem `baslangic`, hem `bitis` değerlerini göndermek için standart yöntem nedir?",
     "options": ["pthread_create'e üç ek parametre yazmak", "Thread fonksiyonunu üç parametreli tanımlamak", "Değerleri struct'a koyup adresini geçirmek", "Değerleri thread içinde scanf ile okumak"], "answer": 2,
     "explain": "`pthread_create` tek bir `void *arg` argümanı kabul eder; birden çok veri `struct gorev` içine konup `&g` adresi olarak geçirilir."},
    {"week": "c-h5", "q": "Döngü içinde 4 thread oluştururken yapılan aşağıdaki hatanın sonucu nedir?", "lang": "c",
     "code": "for (int i = 0; i < 4; i++) {\n    pthread_create(&t[i], NULL, is, &i);   // <-- Dikkat!\n}",
     "options": ["Thread'ler sırasıyla 0, 1, 2, 3 değerini görür", "Program bağlama aşamasında hata verir", "Yalnız ilk oluşturulan thread çalışır", "Thread'ler aynı ya da yanlış numarayı görebilir"], "answer": 3,
     "explain": "Yaygın thread hatası #2: `&i` geçirilirse tüm thread'ler aynı bellek adresine bakar. Doğrusu `int id[4]; id[i] = i;` ile `&id[i]` geçirmektir."},
    {"week": "c-h5", "q": "Aşağıdaki kod neden paralel çalışmanın avantajını KAYBEDER?", "lang": "c",
     "code": "for (int i = 0; i < 4; i++) {\n    id[i] = i;\n    pthread_create(&t[i], NULL, is, &id[i]);\n    pthread_join(t[i], NULL);\n}",
     "options": ["Her thread'in bitmesi beklenip sonraki açılıyor", "Her thread'e ayrı bir id adresi gönderiliyor", "Thread özniteliği NULL olarak bırakılıyor", "Thread sayısı çekirdek sayısını aşıyor"], "answer": 0,
     "explain": "Aynı döngü içinde `create` ardından hemen `join` yapılırsa `T0` bitmeden `T1` başlatılmaz. Paralellik için `create` ve `join` **iki ayrı döngüde** yazılmalıdır."},
    {"week": "c-h5", "q": "Aşağıdaki paralel toplam programının çıktısı nedir?", "lang": "c",
     "code": "#include <stdio.h>\n#include <pthread.h>\n\nstruct parca { int *d; int bas, son, top; };\n\nvoid *topla(void *arg) {\n    struct parca *p = (struct parca *)arg;\n    p->top = 0;\n    for (int i = p->bas; i < p->son; i++) p->top += p->d[i];\n    return NULL;\n}\n\nint main() {\n    int d[6] = {1, 2, 3, 4, 5, 6};\n    pthread_t th[2];\n    struct parca p[2] = {{d, 0, 3, 0}, {d, 3, 6, 0}};\n    for (int i = 0; i < 2; i++) pthread_create(&th[i], NULL, topla, &p[i]);\n    int toplam = 0;\n    for (int i = 0; i < 2; i++) { pthread_join(th[i], NULL); toplam += p[i].top; }\n    printf(\"%d %d %d\\n\", p[0].top, p[1].top, toplam);\n    return 0;\n}",
     "options": ["3 6 9", "6 15 21", "21 21 42", "0 0 0"], "answer": 1,
     "explain": "1. thread `d[0..2] = 1+2+3 = 6`, 2. thread `d[3..5] = 4+5+6 = 15` toplar; `join` sonrası `main` ikisini birleştirir: `6 + 15 = 21`.",
     "run": "#include <stdio.h>\n#include <pthread.h>\n\nstruct parca { int *d; int bas, son, top; };\n\nvoid *topla(void *arg) {\n    struct parca *p = (struct parca *)arg;\n    p->top = 0;\n    for (int i = p->bas; i < p->son; i++) p->top += p->d[i];\n    return NULL;\n}\n\nint main() {\n    int d[6] = {1, 2, 3, 4, 5, 6};\n    pthread_t th[2];\n    struct parca p[2] = {{d, 0, 3, 0}, {d, 3, 6, 0}};\n    for (int i = 0; i < 2; i++) pthread_create(&th[i], NULL, topla, &p[i]);\n    int toplam = 0;\n    for (int i = 0; i < 2; i++) { pthread_join(th[i], NULL); toplam += p[i].top; }\n    printf(\"%d %d %d\\n\", p[0].top, p[1].top, toplam);\n    return 0;\n}\n",
     "expect": "6 15 21"},
    {"week": "c-h5", "q": "Aşağıdaki kod 2 ayrı thread ile çalıştırılıp ikisi de `join` edildiğinde global `x` değişkeninin son değeri için hangisi doğrudur?", "lang": "c",
     "code": "int x = 0;\nvoid *arttir(void *a) {\n    for (int i = 0; i < 1000000; i++) x++;\n    return NULL;\n}",
     "options": ["Her zaman 2000000", "Bazen 2000000'den az", "Bazen 2000000'den çok", "Her zaman 1000000"], "answer": 1,
     "explain": "Slayt s.34 küçük sınav sorusu: `x++` (`oku → +1 → yaz`) atomik değildir; iki thread aynı anda okuduğunda güncellemeler kaybolur (**race condition**). Çözüm mutex kilididir."},
    {"week": "c-h5", "q": "Paralel toplam (`struct parca p[T]`) ve paralel matris çarpımı (her thread ayrı bir satırı hesaplar) örneklerinde neden race condition OLUŞMAZ?",
     "options": ["Her thread yazmadan önce malloc ile kilit aldığı için", "Thread sayısı çekirdek sayısından az olduğu için", "Thread'ler oluşturulma sırasıyla çalıştığı için", "Her thread yalnız kendi elemanına yazdığı için"], "answer": 3,
     "explain": "Veri yarışı birden fazla thread **aynı bellek adresine** eş zamanlı yazarken oluşur. Her thread kendi `p[i].top` alanına veya matrisin kendi satırına yazdığında çakışma olmaz."},
    {"week": "c-h5", "q": "Her thread'e 8 MB sanal stack ayrılıyorsa 1000 thread yalnız stack için ne kadar sanal bellek ister?",
     "options": ["800 MB", "80 GB", "8 GB", "8 MB"], "answer": 2,
     "explain": "1000 × 8 MB = **8 GB**. Pratikte thread sayısı çekirdek sayısının ~2 katında tutulur, fazlası için thread pool kullanılır."},
    {"week": "c-h5", "q": "Hangisi paralellik (parallelism) DEĞİL, yalnızca eşzamanlılıktır (concurrency)?",
     "options": ["Tek çekirdekte iki thread'in sırayla dilim alması", "Dört çekirdekte dört thread'in aynı anda çalışması", "İki çekirdekte iki process'in aynı anda çalışması", "GPU'da yüzlerce çekirdeğin birlikte hesap yapması"], "answer": 0,
     "explain": "**Concurrency** işlerin aynı dönemde ilerlemesidir; **paralellik** aynı anda çalışmasıdır ve çok çekirdek ister."},
    {"week": "c-h5", "q": "Bir thread'in bitmesini `pthread_join` ile beklemek istemiyorsak ve bittiğinde kaynaklarının otomatik temizlenmesini istiyorsak hangi fonksiyon kullanılır?",
     "options": ["`pthread_detach(t)`", "`pthread_cancel(t)`", "`pthread_equal(t, t)`", "`pthread_self()`"], "answer": 0,
     "explain": "`pthread_detach(t)` thread'i ayrık (detached) duruma alır; sonlandığında kaynakları OS tarafından otomatik serbest bırakılır."},
    {"week": "c-h5", "q": "Çağıran thread'in kendi kimliğini öğrenmek ve iki `pthread_t` kimliğinin aynı olup olmadığını kontrol etmek için hangi fonksiyon çifti kullanılır?",
     "options": ["`pthread_create() ve pthread_join()`", "`getpid() ve strcmp()`", "`pthread_self() ve pthread_equal()`", "`pthread_detach() ve memcmp()`"], "answer": 2,
     "explain": "`pthread_t` `int` sanılmamalıdır; kimlik `pthread_self()` ile alınır ve `pthread_equal(t1, t2)` ile karşılaştırılır."},
    {"week": "c-h5", "q": "Aşağıdaki standart C fonksiyonlarından hangisi çok thread'li ortamda GÜVENLİ (thread-safe / reentrant) sürümdür?",
     "options": ["`localtime()`", "`strtok_r()`", "`asctime()`", "`strtok()`"], "answer": 1,
     "explain": "`strtok`, `localtime`, `asctime` içeride paylaşılan `static` veri tutar ve thread-safe değildir. `_r` (reentrant) son ekli `strtok_r`, `localtime_r`, `asctime_r` güvenlidir."},
    {"week": "c-h5", "q": "Tek thread'li sunucuda bir istemci diski beklerken diğerleri donuyor; çok thread'lide donmuyor. Kazanılan nedir?",
     "options": ["Hata yalıtımı", "Disk hızı", "Bellek tasarrufu", "Duyarlılık"], "answer": 3,
     "explain": "Bir thread **I/O beklerken** diğerleri CPU'yu kullanmayı sürdürür."},
    {"week": "c-h5", "q": "Thread'ler arasındaki veri yarışını çalışma sırasında raporlayan gcc seçenekleri hangisidir?",
     "options": ["`-Wall -static -O3`", "`-E -fno-builtin -S`", "`-g -fsanitize=thread`", "`-c -shared -fPIC`"], "answer": 2,
     "explain": "Slayttaki öneri: `-fsanitize=thread` veri yarışını raporlar; gdb'de `info threads` thread'leri listeler."},
    {"week": "c-h5", "q": "`rc = pthread_create(...)` sıfırdan farklı döndü. Hata kodunu okunabilir metne hangi çağrı çevirir?",
     "options": ["`perror(rc, NULL)`", "`strerror(rc)`", "`atoi(rc)`", "`WEXITSTATUS(rc)`"], "answer": 1,
     "explain": "Slayt s.42: `if (rc != 0) fprintf(stderr, \"pthread_create: %s\\n\", strerror(rc));` — `strerror` için `<string.h>` gerekir."},
    {"week": "c-h5", "q": "Node.js tek thread ile binlerce bağlantıyı nasıl idare eder?",
     "options": ["Her bağlantı için ayrı bir işletim sistemi thread'i açarak", "Her bağlantı için fork ile yeni bir process oluşturarak", "Bağlantıları sıraya koyup birini bitirmeden ötekine bakmayarak", "Beklemek yerine olay döngüsünde sıradaki işe geçerek"], "answer": 3,
     "explain": "**Event loop**: I/O beklenirken thread bloke olmaz; ayrı thread stack'i gerekmez."},
    {"week": "c-h5", "q": "Aşağıdaki kodun derlenmesi için `pthread_create` çağrısında ne düzeltilmelidir?", "lang": "c",
     "code": "#include <stdio.h>\n#include <pthread.h>\n\nvoid *selam(void *arg) { return NULL; }\n\nint main() {\n    pthread_t t;\n    pthread_create(&t, selam);\n    return 0;\n}",
     "options": ["Dört parametre verilmelidir", "İkinci parametre silinmelidir", "Çağrı main dışına alınmalıdır", "Dönüş değeri saklanmalıdır"], "answer": 0,
     "explain": "İmza: `pthread_create(&t, attr, fonk, arg)`. Doğrusu `pthread_create(&t, NULL, selam, NULL);`.",
     "run": "#include <stdio.h>\n#include <pthread.h>\n\nvoid *selam(void *arg) { (void)arg; return NULL; }\n\nint main() {\n    pthread_t t;\n    pthread_create(&t, selam);\n    return 0;\n}\n",
     "expect_error": True},
    # ── Hafta 6: CPU Scheduling (BBO103_CPU_Sche.pdf) ──
    {"week": "c-h6", "q": "Bir iş 3. ms'de geldi, 5. ms'de ilk kez çalıştı, 14. ms'de bitti. Turnaround süresi kaç ms'dir?",
     "options": ["11", "9", "14", "2"], "answer": 0,
     "explain": "Turnaround = bitiş − **geliş** = 14 − 3 = 11. Response = 5 − 3 = 2."},
    {"week": "c-h6", "q": "Geliş zamanı 2 ms, CPU burst süresi 7 ms olan bir iş kesintili bir sistemde 8. ms'de ilk kez CPU'ya girip 19. ms'de tamamen bitmiştir. Turnaround, Bekleme ve Response süreleri sırasıyla kaçtır?",
     "options": ["19, 12, 8", "17, 6, 10", "17, 10, 6", "10, 17, 6"], "answer": 2,
     "explain": "Turnaround = `19 − 2 = 17` · Bekleme = `Turnaround − Burst = 17 − 7 = 10` · Response = `İlk CPU − Geliş = 8 − 2 = 6` (Slayt s.32'deki P3 örneği)."},
    {"week": "c-h6", "q": "Zamanlayıcı saniyede 10.000 kez bağlam değiştiriyor ve her biri 5 µs sürüyor. CPU'nun yüzde kaçı bu iş için harcanır?",
     "options": ["%0,5", "%15", "%50", "%5"], "answer": 3,
     "explain": "10.000 × 5 µs = 50 ms = saniyenin **%5'i**. Register ve bellek bağlamının saklanıp yüklenmesi saf ek yüktür."},
    {"week": "c-h6", "q": "Aşağıdaki algoritmalardan hangisi NON-PREEMPTIVE (kesintisiz) bir zamanlama algoritmasıdır?",
     "options": ["SRTF", "FCFS", "Round Robin", "Preemptive Priority"], "answer": 1,
     "explain": "FCFS ve klasik SJF **non-preemptive**'dir (iş bitene veya I/O isteyene dek CPU'yu bırakmaz). Round Robin ve SRTF **preemptive**'dir."},
    {"week": "c-h6", "q": "Non-preemptive (kesintisiz) bir zamanlayıcı aşağıdaki durumların hangisinde yeni bir zamanlama kararı VERMEZ?",
     "options": ["Çalışan iş sonlandığında", "Çalışan iş I/O için bloklandığında", "Kuyruğa daha kısa bir iş geldiğinde", "CPU boşken ilk iş geldiğinde"], "answer": 2,
     "explain": "Slayt s.7: Yeni iş geldiğinde veya saat kesmesi olduğunda çalışan işi kesip karar vermek **yalnızca preemptive** zamanlayıcılarda olur."},
    {"week": "c-h6", "q": "FCFS algoritmasında CPU süresi çok uzun bir işin kuyruğun başına geçerek arkasındaki tüm kısa işleri bekletmesine ne ad verilir?",
     "options": ["Starvation", "Convoy etkisi", "Thrashing", "Aging etkisi"], "answer": 1,
     "explain": "Convoy etkisi FCFS'in temel zayıflığıdır (örn. `P1 burst=100`, `P2..P10 burst=1`). FCFS'te açlık yoktur çünkü her iş sonunda sırasını alır."},
    {"week": "c-h6", "q": "`P1(geliş=0, burst=8)`, `P2(geliş=1, burst=4)`, `P3(geliş=2, burst=7)` iş yükü için FCFS algoritmasında ortalama bekleme ve ortalama turnaround süreleri kaçtır?",
     "options": ["5,00 ve 11,33", "4,67 ve 11,00", "7,00 ve 13,33", "5,67 ve 12,00"], "answer": 3,
     "explain": "Gantt: `P1(0–8), P2(8–12), P3(12–19)`. Bekleme: `0, 7, 10` → `17/3 = 5,67`. Turnaround: `8, 11, 17` → `36/3 = 12,00` (Slayt s.16)."},
    {"week": "c-h6", "q": "SJF en düşük ortalama beklemeyi verdiği hâlde gerçek sistemlerde neden saf hâliyle kullanılmaz?",
     "options": ["Bir işin ne kadar süreceği önceden bilinmez", "Kısa işler uzun işlerin arkasında bekler", "Her işte çok sayıda context switch gerekir", "Aynı anda yalnız tek iş kuyruğa alınabilir"], "answer": 0,
     "explain": "Burst süresi ancak **tahmin edilir**. Ayrıca kısa işler sürekli gelirse uzun işler aç kalır."},
    {"week": "c-h6", "q": "Tüm işlerin `t = 0` anında hazır olduğu varsayılırsa `P1(burst=8)`, `P2(burst=4)`, `P3(burst=7)` için klasik SJF çalışma sırası ve ortalama bekleme süresi nedir?",
     "options": ["P1, P2, P3 ve 6,67", "P2, P1, P3 ve 5,33", "P3, P2, P1 ve 6,00", "P2, P3, P1 ve 5,00"], "answer": 3,
     "explain": "Slayt s.22: En kısadan uzuna `P2(0–4) → P3(4–11) → P1(11–19)`. Beklemeler: `P2=0, P3=4, P1=11` → `(0+4+11)/3 = 5,00`."},
    {"week": "c-h6", "q": "`P1(geliş=0, burst=8)`, `P2(geliş=1, burst=4)`, `P3(geliş=2, burst=7)` iş yükü klasik (Non-Preemptive) SJF ile çalıştırılırsa ortalama bekleme süresi neden 5,67 çıkar?",
     "options": ["P1'in burst süresi üç işin en kısasıdır", "t = 0'da kuyrukta yalnız P1 vardır ve kesilmez", "SJF, işleri her zaman geliş sırasına göre seçer", "Quantum 8 ms olduğundan P1 bölünmez"], "answer": 1,
     "explain": "Slayt s.20: `t=0`'da tek hazır iş `P1`'dir; klasik SJF kesintisiz olduğundan `P1` bitene (`t=8`) kadar devam eder, sonra `P2`, sonra `P3` çalışır."},
    {"week": "c-h6", "q": "`P1(geliş=0, burst=8)`, `P2(1, 4)`, `P3(2, 7)` SRTF ile çalışıyor. t = 1'de ne olur?",
     "options": ["P1 bitene kadar sürer", "P1 kesilir, P3 başlar", "P1 kesilir, P2 başlar", "CPU, P3 gelene dek boş kalır"], "answer": 2,
     "explain": "t = 1'de P1'in kalanı 7, P2'nin 4 → **P1 kesilir**. Sıra: P1(0–1), P2(1–5), P1(5–12), P3(12–19). Ortalama bekleme (4 + 0 + 10)/3 = **4,67**."},
    {"week": "c-h6", "q": "Hangi durumda SJF ile SRTF aynı Gantt şemasını üretir?",
     "options": ["Bütün işler aynı anda geldiğinde", "İşler farklı zamanlarda geldiğinde", "En uzun iş en önce geldiğinde", "Quantum 1 ms seçildiğinde"], "answer": 0,
     "explain": "SRTF, SJF'nin **kesintili** hâlidir. Sonradan daha kısa iş gelmiyorsa kesilecek bir şey de olmaz."},
    {"week": "c-h6", "q": "`P1(geliş=0, burst=8, öncelik=3)`, `P2(1, 4, öncelik=2)`, `P3(2, 7, öncelik=1)` (küçük sayı = yüksek öncelik) için Non-Preemptive Priority Gantt sırası ve ortalama bekleme süresi nedir?",
     "options": ["P3, P2, P1 ve 4,67", "P1, P2, P3 ve 5,67", "P1, P3, P2 ve 6,67", "P2, P3, P1 ve 6,00"], "answer": 2,
     "explain": "Slayt s.27: `t=0`'da yalnız `P1` var (`0–8`). `t=8`'de hazır olan `P3(pri=1)` ve `P2(pri=2)` içinden önceliği yüksek olan `P3` seçilir (`8–15`), sonra `P2` (`15–19`). Bekleme: `P1=0, P3=6, P2=14` → `20/3 = 6,67`."},
    {"week": "c-h6", "q": "Düşük öncelikli bir yedekleme işi günlerdir hiç CPU alamıyor. Önceliği beklediği süreyle birlikte yükseltilirse hangi yöntem uygulanmış olur?",
     "options": ["Preemption", "Swapping", "Convoy", "Aging"], "answer": 3,
     "explain": "Sorunun adı **starvation** (açlık), çözümü **aging** (yaşlandırma)."},
    {"week": "c-h6", "q": "`P1(0, burst=8)`, `P2(1, burst=4)`, `P3(2, burst=7)` iş yükü `q = 4` Round Robin ile çalıştırıldığında Gantt şeması hangisidir?",
     "options": ["P1, P2, P3, P3, P1", "P1, P2, P3, P1, P3", "P1, P1, P2, P3, P3", "P2, P3, P1, P3, P1"], "answer": 1,
     "explain": "Slayt s.31–32: Her işe en fazla `q=4` verilir. `P1(0–4, kalan 4)`, `P2(4–8, bitti)`, `P3(8–12, kalan 3)`, `P1(12–16, bitti)`, `P3(16–19, bitti)`."},
    {"week": "c-h6", "q": "Yukarıdaki `q = 4` Round Robin örneğinde (`P1(0–4), P2(4–8), P3(8–12), P1(12–16), P3(16–19)`) ortalama Bekleme ve ortalama Response süreleri kaçtır?",
     "options": ["Bekleme: 7,00 | Response: 3,00", "Bekleme: 5,67 | Response: 5,67", "Bekleme: 4,67 | Response: 2,00", "Bekleme: 8,00 | Response: 4,00"], "answer": 0,
     "explain": "Slayt s.32: Bekleme `P1=(16−0)−8=8`, `P2=(8−1)−4=3`, `P3=(19−2)−7=10` → ort `21/3 = 7,00`. Response `P1=0−0=0`, `P2=4−1=3`, `P3=8−2=6` → ort `9/3 = 3,00`."},
    {"week": "c-h6", "q": "Round Robin algoritmasında zaman dilimi (quantum `q`) aşırı büyük (örn. 1000 ms) seçilirse ne olur?",
     "options": ["SRTF'ye benzer, kısa iş öne geçer", "Context switch sayısı hızla artar", "Uzun işler hiç CPU alamaz olur", "FCFS'ye benzer, yanıt süresi uzar"], "answer": 3,
     "explain": "Slayt s.30 & s.33: Her iş tek quantum içinde bitireceği için kuyruk FCFS sırasıyla ilerler ve response süresi kötüleşir."},
    {"week": "c-h6", "q": "Round Robin algoritmasında quantum `q` aşırı küçük (örn. 1 ms veya context switch süresine yakın) seçilirse ne olur?",
     "options": ["Algoritma FCFS gibi davranmaya başlar", "Zamanın çoğu context switch'e gider", "Uzun işler hiç CPU alamaz duruma gelir", "Kısa işlerin yanıt süresi çok uzar"], "answer": 1,
     "explain": "Slayt s.33: `q` çok küçük olursa CPU zamanının büyük kısmı bağlam değişimine (overhead) harcanır. Pratikte `q = 10–100 ms` seçilir."},
    {"week": "c-h6", "q": "Aşağıdaki zamanlama algoritması çiftlerinden hangisinde AÇLIK (starvation) riski YOKTUR?",
     "options": ["FCFS ve Round Robin", "SRTF ve Priority", "SJF ve Priority", "SRTF ve Klasik SJF"], "answer": 0,
     "explain": "Slayt s.34–35 karşılaştırma tablosu: FCFS ve Round Robin'de her iş sırası geldiğinde garantili CPU alır, açlık **yoktur**. SJF, SRTF ve Priority'de açlık **vardır**."},
    {"week": "c-h6", "q": "Etkileşimli (interactive) çok kullanıcılı sistemlerde yanıt (response) süresi ve adalet açısından en uygun algoritma hangisidir?",
     "options": ["FCFS", "Klasik SJF", "Round Robin", "Non-Preemptive Priority"], "answer": 2,
     "explain": "Slayt s.35: Round Robin kuantum tabanlıdır, açlık yoktur, duyarlılığı çok iyidir ve etkileşimli sistemler için idealdir."},
    {"week": "c-h6", "q": "Linux'un CFS zamanlayıcısı, sıradaki process'i hızlı bulmak için hangi veri yapısını kullanır?",
     "options": ["Kırmızı-siyah ağaç", "Çift yönlü bağlı liste", "Hash tablosu", "Yığın (stack)"], "answer": 0,
     "explain": "**CFS** (Completely Fair Scheduler) kırmızı-siyah ağaçta en az çalışmış process'i seçer. (Yeni çekirdeklerde, 6.6 sonrası, yerini EEVDF almıştır.)"},
    {"week": "c-h6", "q": "Gerçek zamanlı sistemde her an son teslim tarihi en yakın iş seçiliyor. Bu algoritma hangisidir?",
     "options": ["RM", "CFS", "EDF", "SJF"], "answer": 2,
     "explain": "**EDF** = Earliest Deadline First. RM (Rate Monotonic) ise önceliği periyoda göre sabit verir."},
    {"week": "c-h6", "q": "Bir Gantt şemasında iki process kutusu arasında kalan boş bölge neyi ifade eder?",
     "options": ["O sırada deadlock oluştuğunu", "O sırada hazır iş olmadığını", "İki işin birlikte çalıştığını", "Quantum süresinin dolduğunu"], "answer": 1,
     "explain": "Slayt s.8: Kutunun başı CPU'ya giriş, sonu çıkış zamanıdır; kutular arasındaki boşluklar CPU'nun **idle (boş)** kaldığı zamanlardır."},
    {"week": "c-h6", "q": "Aşağıdaki C kodu 3 işin FCFS bekleme sürelerini hesaplamaktadır. Çıktısı nedir?", "lang": "c",
     "code": "int gelis[3] = {0, 2, 5};\nint burst[3] = {6, 3, 4};\nint t = 0, toplam_bek = 0;\nfor (int i = 0; i < 3; i++) {\n    int bek = t - gelis[i];\n    toplam_bek += bek;\n    t += burst[i];\n}\nprintf(\"%d %d\\n\", toplam_bek, t);",
     "options": ["6 13", "0 13", "13 8", "8 13"], "answer": 3,
     "explain": "`i=0`: `t=0, bek=0, t=6` · `i=1`: `bek=6−2=4, t=9` · `i=2`: `bek=9−5=4, t=13`. Toplam bekleme = `0+4+4 = 8`, bitiş zamanı = `13`.",
     "run": c_prog('int gelis[3] = {0, 2, 5};\nint burst[3] = {6, 3, 4};\nint t = 0, toplam_bek = 0;\nfor (int i = 0; i < 3; i++) {\n    int bek = t - gelis[i];\n    toplam_bek += bek;\n    t += burst[i];\n}\nprintf("%d %d\\n", toplam_bek, t);'),
     "expect": "8 13"},
]
