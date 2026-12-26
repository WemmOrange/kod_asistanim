# Koşullu ifadeler soru seti

## 1. Kütüphane iade takibi

| Gün | Ekran çıktısı |
| --- | --- |
| 15 | Teşekkürler, zamanında iade ettiniz. |
| 16 | 2 gün boyunca yeni kitap alamazsınız. |
| 30 | 30 gün boyunca yeni kitap alamazsınız. |
| 31 | Kütüphane sorumlusu ile görüşünüz. |

10 için ilk if doğru olur. Python aynı if–elif–else grubunda ilk doğru bölümü çalıştırır ve elif bölümüne geçmez.

## 2. 3B yazıcı sıcaklık kontrolü

[Akış şeması](../sema/yazici.svg)

190 altındaysa beklenir. 190–220 arasında (sınırlar dâhil) baskı başlar. 220 üstünde yazıcı durdurulur. Son print satırı girintisiz olduğu için her sıcaklıkta “Kontrol tamamlandı.” yazılır.

## 3. Şehir içi ulaşım kartı

Boşluklar sırasıyla **or, elif, ==, else**.

Örneğin 5 yaşındaki ve öğrenci kartı olmayan yolcu ücretsiz binmelidir. and yazılırsa yaşın hem 6'dan küçük hem de 65 veya üzerinde olması istenir. Bu mümkün değildir. Bu örnekte 20 TL hesaplanır.

## 4. Dönem sonu belgeleri

[Python dosyası](soru_04.py)

85 ortalama ve 6 gün devamsızlık → Belge verilmez.

70 ortalama ve 5 gün devamsızlık → Teşekkür Belgesi.

## 5. Sera iklimlendirme

| Satır | Hata ve nedeni | Düzeltme |
| --- | --- | --- |
| 1 | input metin döndürür, sıcaklığı sayıyla karşılaştırmak için dönüşüm gerekir. | sicaklik = float(input(...)) |
| 2 | if sonunda iki nokta eksik. | if sicaklik < 18: |
| 4 | <= yerine =< yazılmış. | elif sicaklik <= 28: |
| 5 | print satırı girintisiz. | print satırını dört boşluk içeri al. |
| 6 | else koşul almaz. | else: |

28 girilirse “Sıcaklık ideal.” yazılır. Düzeltilmiş program [burada](soru_05.py).

## 6. Teknoloji fuarı gezisi

| Öğrenci | Sonuç | Neden |
| --- | --- | --- |
| Elif | True | İzin var ve kulüp üyesi. |
| Mert | False | Veli izni yok. |
| Zeynep | True | İzin var ve ortalama 70. |
| Can | False | İzin var ama diğer iki koşul da sağlanmıyor. |

Parantezler kaldırılınca Mert için sonuç True olur. and, or işleminden önce yapılır. Kulüp üyeliği tek başına sonucu doğru yapar.

## 7. Kıyafet önerisi

| Girdi | Program A | Program B |
| --- | --- | --- |
| 32 | Bol su için. / Tişört yeterli. / Ceket alın. | Bol su için. |
| 22 | Tişört yeterli. / Ceket alın. | Tişört yeterli. |
| 5 | Mont giyin. | Mont giyin. |

B doğru çalışır. A'daki ayrı if satırları ayrı ayrı kontrol edilir. A'daki else yalnızca son if'e aittir. B'de ilk doğru koşuldan sonra diğerleri çalışmaz.

## 8. Elektrik faturası

[Python dosyası](soru_08.py)

300 kWh mesken tüketimi için 240 × 2 = 480 TL, kalan 60 × 3 = 180 TL olur. Toplam 660 TL'dir. 900 TL sonucu, tüm 300 kWh için 3 TL alınırsa çıkar.

## 9. Burs başvuruları

| Ortalama / ceza / gün | Programın çıktısı | Doğru sonuç |
| --- | --- | --- |
| 90 / E / 0 | Yarım burs | Burs verilemez. |
| 90 / H / 0 | Yarım burs | Tam burs |

Ceza veya devamsızlıktan biri yeterli olduğundan ilk koşulda or gerekir. 85 ve üzeri değerler de 70 ve üzeri olduğu için önce 70 kontrol edilirse tam burs bölümüne ulaşılamaz.

[Düzeltilmiş program](soru_09.py)

## 10. Otopark bariyer sistemi

[İç içe if kullanılmayan program](soru_10.py)

| Kayıt | Saat | Boş yer | Beklenen çıktı |
| --- | --- | --- | --- |
| H | 17 | 1 | Giriş izniniz yok. |
| E | 6 | 1 | Otopark kapalı. |
| E | 7 | 0 | Otopark dolu. |
| E | 7 | 1 | Bariyer açıldı. |
| E | 19 | 1 | Otopark kapalı. |

Yeni kural için [ayrı program](soru_10_ek.py) hazırlanmıştır. Kayıtsız araçlar 17.00–19.00 arasında boş yer varsa girebilir.

## 11. Etkinlik takvimi

[Python dosyası](soru_11.py)

| Ay / yıl | Çıktı |
| --- | --- |
| 2 / 2024 | 29 gün |
| 2 / 1900 | 28 gün |
| 2 / 2000 | 29 gün |
| 13 / 2026 | Geçersiz ay |

Yalnızca 4'e bölünmeyi kontrol etmek 1900 için yanlış sonuç verir. 1900, 100'e bölünür ama 400'e bölünmez.

## 12. Kargo ücreti

| Girdi | Ücretin değişimi | Çıktı |
| --- | --- | --- |
| 3 kg / 80 km / E | 40 → 65 | 65 TL |
| 10 kg / 300 km / H | 40 → 80 → 110 | 110 TL |
| 25 kg / 600 km / E | 40 → 200 → 250 → 500 | 500 TL |

80 TL için örnekler 3 kg / 600 km / H ve 10 kg / 80 km / H olur. İlkinde 40 iki katına çıkar. İkincisinde 5 kg üstündeki 5 kg için 40 TL eklenir.

elif yerine ayrı if yazılırsa 25 kg / 600 km / E için iki katına çıktıktan sonra 30 TL de eklenir. Yeni ücret 530 TL olur.

## 13. Akıllı sulama sistemi

| Koşul | Karar |
| --- | --- |
| Nem 30 veya üzeri | Sulama gerekmiyor. |
| Nem 10 altı, sıcaklık 30 veya üzeri | 20 dakika sulama |
| Nem 10 altı, sıcaklık 30 altı | 10 dakika sulama |
| Nem 10–30 arası, yağmur E | Yağmur bekleniyor, sulama iptal. |
| Nem 10–30 arası, yağmur H, saat 11 dâhil 16 hariç | Sulama ertelendi. |
| Diğer durumlar | Sıcaklığa göre 20 veya 10 dakika sulama |

[Python dosyası](soru_13.py)

8 / 33 / E / 13 → Sulama başladı: 20 dakika.

25 / 20 / H / 11 → Sulama ertelendi.

Acil durum kuralı çıkarılırsa çok kuru toprakta bile sulama ertelenebilir. Bu su kullanımını azaltabilir ama bitkinin susuz kalmasına yol açabilir.
