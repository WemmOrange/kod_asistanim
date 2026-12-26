# Koşullu ifadeler – Çözümler

## 1. Kütüphane iade takibi

| Gün | Ekran çıktısı |
| --- | --- |
| 15 | Teşekkürler, zamanında iade ettiniz. |
| 16 | 2 gün boyunca yeni kitap alamazsınız. |
| 30 | 30 gün boyunca yeni kitap alamazsınız. |
| 31 | Kütüphane sorumlusu ile görüşünüz. |

10 için ilk if koşulu doğrudur. Python bu dalı çalıştırır ve aynı zincirdeki elif ile else dallarını atlar. Bu yüzden elif koşuluna ayrıca gun > 15 yazmak gerekmez. [Python](sorular/soru_01.py)

## 2. 3B yazıcı sıcaklık kontrolü

Akış şemasında oval başlangıç ve bitişi, paralelkenar giriş ve çıkışı, eşkenar dörtgen kararı gösterir.

~~~mermaid
flowchart TD
    A([Başla]) --> B[/Sıcaklığı oku/]
    B --> C{Sıcaklık 190'dan küçük mü?}
    C -- Evet --> D[/Isıtılıyor, bekleyiniz./]
    C -- Hayır --> E{Sıcaklık 220 veya altında mı?}
    E -- Evet --> F[/Baskı başlatıldı./]
    E -- Hayır --> G[/Aşırı ısınma! Yazıcı durduruldu./]
    D --> H[/Kontrol tamamlandı./]
    F --> H
    G --> H
    H --> I([Bitir])
~~~

Kontrol tamamlandı. mesajı her sıcaklıkta yazılır. Son print satırı girintisizdir ve if–elif–else zincirinden sonra çalışır. [Python](sorular/soru_02.py)

## 3. Şehir içi ulaşım kartı

a) Boşluklar sırasıyla **or, elif, ==, else:** biçimindedir. Dördüncü boşluğa iki noktayla birlikte else: gelir. [Python](sorular/soru_03.py)

b) and yazılırsa yaşın aynı anda 6'dan küçük ve 65 veya üzerinde olması gerekir. Bu mümkün değildir. Örneğin 5 yaşında ve kartı olmayan yolcu ücretsiz binmelidir. Hatalı koşulla 20 TL hesaplanır. 65 ve üzerindeki yolcular da ücretsiz koşulunu sağlayamaz. Kartları varsa 9 TL, yoksa 20 TL çıkar.

## 4. Dönem sonu belgeleri

a) [Python programı](sorular/soru_04.py) ortalamayı float, devamsızlığı int ile alır. Önce devamsızlık sınırını kontrol eder. Ardından 85 ve 70 eşiklerini sırayla denetler.

b) 85 ve 6 gün için **Belge verilmez**. 70 ve 5 gün için **Teşekkür Belgesi**.

## 5. Sera iklimlendirme

a) Düzeltmeler aşağıdadır. Girinti hataları aynı başlıkta gösterilmiştir.

| Satır | Hata ve nedeni | Doğru yazım |
| --- | --- | --- |
| 1 | input metin döndürür, sıcaklık sayıya çevrilmelidir. | sicaklik = float(input("Sera sıcaklığı: ")) |
| 2 | if sonunda iki nokta eksik. | if sicaklik < 18: |
| 3, 5, 7 | print satırları ilgili dalın içine girintilenmelidir. | Her print önüne 4 boşluk eklenir. |
| 4 | =< geçerli karşılaştırma operatörü değildir. | elif sicaklik <= 28: |
| 6 | else koşul almaz. | else: |

b) 28 için **Sıcaklık ideal.** yazılır. [Düzeltilmiş Python](sorular/soru_05.py)

## 6. Teknoloji fuarı gezisi

| Öğrenci | Sonuç | Gerekçe |
| --- | --- | --- |
| Elif | True | Veli izni var, kulüp üyesi. |
| Mert | False | Veli izni yok. |
| Zeynep | True | Veli izni var, ortalaması 70. |
| Can | False | İzni var, ortalaması 70'in altında ve üye değil. |

Parantezler kaldırılınca and, or işleminden önce değerlendirilir. İfade (veli_izni == "E" and ortalama >= 70) or kulup_uyesi == "E" olur. Mert'in kulüp üyeliği True olduğundan sonucu False yerine True olur. [Python](sorular/soru_06.py)

## 7. Kıyafet önerisi

| Sıcaklık | Program A çıktıları | Program B çıktısı |
| --- | --- | --- |
| 32 | Bol su için. / Tişört yeterli. / Ceket alın. | Bol su için. |
| 22 | Tişört yeterli. / Ceket alın. | Tişört yeterli. |
| 5 | Mont giyin. | Mont giyin. |

B programı yalnız bir öneri verir. A programında ayrı if koşulları sırayla kontrol edilir. else yalnız son if ile ilişkilidir. B programında ilk doğru dal çalışır ve diğer dallar atlanır. [B programı](sorular/soru_07.py)

## 8. Elektrik faturası

a) [Python programı](sorular/soru_08.py) geçersiz abone türünü ve negatif tüketimi denetler. Mesken için ilk 240 kWh ile kalan kısmı ayrı hesaplar. T için tüm tüketimi 4 ile çarpar. 1000 TL üzerindeki tutarlarda tasarruf notunu gösterir.

b) 300 kWh mesken için 240 × 2 = 480 TL. Kalan 300 − 240 = 60 kWh için 60 × 3 = 180 TL. Toplam **660 TL**.

c) 900 TL, 300 kWh'nin tamamının 3 TL ile çarpılması sonucu çıkar. İlk 240 kWh için 2 TL uygulanması unutulmuş olabilir.

## 9. Burs başvuruları

| Ortalama / ceza / gün | Programın çıktısı | Doğru sonuç |
| --- | --- | --- |
| 75 / E / 0 | Yarım burs | Burs verilemez. |
| 90 / H / 0 | Yarım burs | Tam burs |

a) İlk örnekte ceza tek başına bursu engeller. Hatalı and koşulu iki engelin birlikte bulunmasını ister. İkinci örnekte 70 kontrolü 85 kontrolünden önce gelir.

b) 85 ve üzerindeki her ortalama 70 ve üzerindedir. Bu yüzden ilk elif bu değerleri yakalar ve tam burs dalına ulaşılmaz.

c) [Düzeltilmiş Python programı](sorular/soru_09.py) önce ceza veya 10 günü aşan devamsızlığı, sonra 85 ve 70 eşiklerini kontrol eder.

## 10. Otopark bariyer sistemi

a) [Tek if–elif–else zinciri](sorular/soru_10.py) önce kayıt durumunu, sonra saat aralığını ve boş yer sayısını kontrol eder.

b) İç içe program ve yeni program için beklenen sonuçlar aynıdır.

| Kayıt | Saat | Boş yer | Çıktı |
| --- | --- | --- | --- |
| H | 10 | 2 | Giriş izniniz yok. |
| E | 6 | 2 | Otopark kapalı. |
| E | 7 | 2 | Bariyer açıldı. |
| E | 18 | 0 | Otopark dolu. |
| E | 19 | 2 | Otopark kapalı. |

c) Kayıtsız araçlar yalnız 17 ≤ saat < 19 aralığında ve boş yer varken geçebilir. [Ek kurallı program](sorular/soru_10_ek.py) giriş izni koşuluna bu istisnayı ekler.

## 11. Etkinlik takvimi

a) [Python programı](sorular/soru_11.py) önce ayın geçerliliğini kontrol eder. Şubat için yılın 4'e, 100'e ve 400'e bölünmesini denetler. 4, 6, 9 ve 11. aylar 30 gündür, diğer geçerli aylar 31 gündür.

b) Sonuçlar sırasıyla

| Ay / yıl | Çıktı |
| --- | --- |
| 2 / 2024 | 29 gün |
| 2 / 1900 | 28 gün |
| 2 / 2000 | 29 gün |
| 13 / 2026 | Geçersiz ay |

c) Yalnız 4'e bölünme kontrol edilirse 1900 yanlışlıkla artık yıl sayılır. 1900, 100'e bölünür ve 400'e bölünmez.

## 12. Kargo ücreti hesaplama

a) [Python programı](sorular/soru_12.py) için ücret adımları

| Girdi (kg / km / hızlı) | Ücretin değişimi | Çıktı |
| --- | --- | --- |
| 3 / 80 / E | 40 → 65 | Kargo ücreti: 65 TL |
| 10 / 300 / H | 40 → 80 → 110 | Kargo ücreti: 110 TL |
| 25 / 600 / E | 40 → 200 → 250 → 500 | Kargo ücreti: 500 TL |

İlk örnekte 25 TL hızlı teslimat eklenir. İkinci örnekte 5 × 8 ve 30 TL eklenir. Üçüncü örnekte 20 × 8 ve 50 TL eklenir, sonra ücret iki katına çıkar. Mesafe 500'ü aştığı için hızlı teslimat ücreti eklenmez.

b) 1 kg / 600 km / H için 40 × 2 = 80 TL. 10 kg / 80 km / H için 40 + 5 × 8 = 80 TL.

c) 25 kg / 600 km / E için yeni ücret **530 TL** olur. elif bağımsız if yapılınca mesafe 100'den büyük olduğu için iki katına çıkarılan 500 TL'ye 30 TL daha eklenir. Diğer iki örneğin sonucu değişmez.

## 13. Akıllı sulama sistemi

a) Kuralların önceliğine göre karar tablosu

| Nem | Yağmur | Saat | Sıcaklık | Karar |
| --- | --- | --- | --- | --- |
| ≥ 30 | Fark etmez | Fark etmez | Fark etmez | Sulama gerekmiyor. |
| < 10 | Fark etmez | Fark etmez | ≥ 30 | Sulama başladı: 20 dakika |
| < 10 | Fark etmez | Fark etmez | < 30 | Sulama başladı: 10 dakika |
| 10 ≤ nem < 30 | E | Fark etmez | Fark etmez | Yağmur bekleniyor, sulama iptal. |
| 10 ≤ nem < 30 | H | 11 ≤ saat < 16 | Fark etmez | Sulama ertelendi. |
| 10 ≤ nem < 30 | H | 11–16 aralığı dışında | ≥ 30 | Sulama başladı: 20 dakika |
| 10 ≤ nem < 30 | H | 11–16 aralığı dışında | < 30 | Sulama başladı: 10 dakika |

b) [Python programı](sorular/soru_13.py) önce nemi, ardından acil durumu kontrol eder. Normal koşullarda yağmur ve saat denetlenir. Sulama süresi sıcaklığa göre belirlenir.

c) 8 / 33 / E / 13 için **Sulama başladı: 20 dakika**. Acil durum yağmur ve saat koşullarını geçersiz kılar. 25 / 20 / H / 11 için **Sulama ertelendi.**

d) K5 çıkarılırsa yağmur beklenen veya saat 11–16 arasındaki çok kuru toprakta sulama yapılmaz. Bu, bazı durumlarda su tüketimini azaltabilir. Ancak çok kuru toprakta bitkiler zarar görebilir. Acil sulama bitki sağlığını korumaya yardımcı olur, su tasarrufu için normal durumlarda yağmur ve saat denetimleri sürer.

