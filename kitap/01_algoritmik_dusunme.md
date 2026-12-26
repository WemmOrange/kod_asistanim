# Algoritmik düşünme ve tasarım

## Hazırlık çalışması, s. 18

Yemek tarifinde adımlar karışırsa yemek istenen şekilde pişmeyebilir. Su koymadan makarnayı ısıtmak makarnanın yanmasına yol açabilir.

Problem çözme için beş kelime önerim: girdi, işlem, çıktı, sıra, kontrol. Bir problemi çözerken girdileri belirler, işlemleri sıraya koyar ve sonucu kontrol ederim.

## Otomatı parçalara ayırma, s. 22–23

| Bölüm | Örnek adımlar |
| --- | --- |
| Girdi | Seçilen ürün, atılan para, stok ve fiyat |
| İşlem | Stok var mı kontrol et. Para yeterli mi karşılaştır. Para üstünü hesapla ve stoğu azalt. |
| Çıktı | Ürün, para üstü, gerekirse uyarı ve para iadesi |

[Otomat şeması](../sema/otomat.svg)

Karşılaştırma için hazırladığım akışta stok ve para ayrı kontrol ediliyor. Sadece “ödemeyi kontrol et” demek hangi şartın önce inceleneceğini açıklamaz. Önce stok kontrol edilirse ürün yokken para iade edilir. Bu sıra işlemi anlamayı kolaylaştırır.

## Akıllı otopark, s. 24

Girdiler örnek plaka, giriş saati, çıkış saati, boş yer sayısı ve üyelik durumudur. Kalış süresi çıkış saatinden giriş saati çıkarılarak bulunur. Üyelik ve süreye göre ücret hesaplanır. Çıktı ödenecek tutar ve bariyerin açılması ya da bekleme mesajı olabilir.

## İki sayı ve sıcaklık örnekleri, s. 25–28

İki sayı 7 ve 3 ise toplam 10 olur. Önce iki sayı okunur, toplamları bulunur ve sonuç yazılır. Yaş örneğinde 2026 − 2005 = 21 olur ve 21 >= 18 koşulu doğrudur.

Sıcaklık kontrolü sözde kodu

1. Başla.
2. Sıcaklığı oku.
3. Sıcaklık 20'den küçükse ısıtıcıyı çalıştır.
4. Değilse ısıtıcıyı beklet.
5. Bitir.

[Python örneği](../ornekler/sicaklik_kontrolu.py)

## Pozitif, negatif ve sıfır, s. 35–36

| Hata | Nedeni | Düzeltme |
| --- | --- | --- |
| Evet kolu negatif yazıyor. | Pozitif sayı yanlış sınıflanıyor. | Evet kolunda pozitif yaz. |
| Hayır kolu pozitif yazıyor. | Sıfır ve negatif sayılar yanlış sınıflanıyor. | İkinci kararda sayı < 0 kontrol et. |
| Sıfır durumu yok. | 0 iki koşulu da sağlamaz. | İkisi de yanlışsa sıfır yaz. |
| Bitişe giden yollar eksik veya ters. | Ok yönü akışı karıştırıyor. | Her sonuçtan DUR'a doğru ok çiz. |

[Düzeltilmiş şema](../sema/pozitif.svg) · [Python örneği](../ornekler/pozitif_negatif.py)

## Ardışık sayıların toplamı, s. 38–39

Başla. n değerini oku. toplam = 0 ve sayac = 1 yap. Sayaç n'den küçük veya eşitken sayacı toplama ekle, sayacı 1 artır ve koşula dön. Koşul yanlışsa toplamı yaz ve bitir.

| Adım | Eklenen sayı | Yeni toplam | Yeni sayaç |
| --- | --- | --- | --- |
| Başlangıç | – | 0 | 1 |
| 1 | 1 | 1 | 2 |
| 2 | 2 | 3 | 3 |
| 3 | 3 | 6 | 4 |
| 4 | 4 | 10 | 5 |
| 5 | 5 | 15 | 6 |

n = 5 için 6 > 5 olduğunda döngü biter. [Şema](../sema/ardisik_toplam.svg)

## Kritik eşik, s. 40

1. Başla, saat = 1 yap.
2. Su seviyesini oku.
3. Seviye 50 metreden büyükse saati ve seviyeyi yaz, bitir.
4. Değilse saati 1 artır ve sonraki seviyeyi oku.

| Saat | Seviye | 50'den büyük mü? |
| --- | --- | --- |
| 1 | 42 | Hayır |
| 2 | 48 | Hayır |
| 3 | 55 | Evet, dur |

[Kritik eşik şeması](../sema/kritik_esik.svg)

## Dijital depo ve kayıt akışı, s. 43–46

README dosyasında proje adı, amacı, hedefleri, kapsamı, şeması ve kaynakça bulunur. Bu deponun README dosyası proje vitrini olarak hazırlanmıştır. Basit kayıt akışında ad ve soyad ayrı alınır, araya boşluk konarak birleştirilir, selamlama gösterilir ve işlem biter.

[Ad soyad şeması](../sema/ad_soyad.svg)

## Sıra sizde, s. 47 — örnek kişisel değerlendirme

Üç kazanımım girdiyi işlemden ayırmak, karar kutusunu çizmek ve değişkenleri elle takip etmek. Karar oklarının yönünü bazen karıştırıyorum. Yardım aldığım çalışmaları kontrol etmeye ve kaynakları belirtmeye dikkat etmeliyim. Bu bölümdeki kişisel cevapları kendi deneyimime göre değiştirebilirim.

## Ölçme ve değerlendirme, s. 48–53

Grid soruları için ilgili kavramlar

- Girdi ve çıktı
- Sözde kod ve akış şeması
- Eşkenar dörtgen, oval ve dikdörtgen
- README.md ve eş geliştirici

Oval başlangıç ve bitişi, paralelkenar giriş ve çıkışı, dikdörtgen işlemi, eşkenar dörtgen kararı gösterir.

Çoktan seçmeli cevaplar sırasıyla 1 C, 2 D, 3 A, 4 B, 5 C, 6 E, 7 A, 8 B, 9 D, 10 E.

### Açık uçlu sorular

1. Otomat örneğinde para ve ürün seçimi girdidir. Stok ve para kontrolü işlemdir. Ürün ile para üstü çıktıdır.
2. Akış şeması kararların hangi yola gittiğini görmeyi ve eksik okları fark etmeyi kolaylaştırır.
3. Yapay zekâ yanlış hesap veya yazım hatası yapabilir. Kodu okuyup örnek girdilerle denemek ve yardımı belirtmek gerekir.
4. README proje adı, amaç, hedef, çalıştırma ve kaynakça bilgilerini sunar. İnceleyen kişi projenin ne yaptığını anlayabilir.
5. Usta ve çırak birlikte çalışıp hataları inceler. Sürüm notları ve kod incelemesi de çalışmanın gelişimini takip etmeye yardımcı olur.

### En büyük sayı, s. 52

A > B doğru kolunda B > C kontrolü tek başına yeterli değildir. A ile C de karşılaştırılmalıdır. A = 10, B = 5, C = 6 için hatalı şema A > B sorusuna evet, B > C sorusuna hayır der ve C en büyük mesajını verir. Gerçekte en büyük sayı 10'dur.

[Düzeltilmiş şema](../sema/en_buyuk.svg) · [Kod](../ornekler/en_buyuk_sayi.py)

### İz sürme, s. 53

Sayı 1'den başlar. Toplam sırasıyla 1, 3, 6, 10, 15 olur. Sayaç her turda bir artar. Toplam 10'dan büyük olduğunda 15 yazılır. Toplama işlemi 5 kez yapılır.
