# Koşullu ifadeler ödevi

Soruların aslı [PDF dosyasında](kosullu_ifadeler_soru_seti.pdf).

## 1. Kütüphane iade takibi

a) 15, 16, 30 ve 31 girilirse ne yazılır? b) 10 girilince neden elif çalışmaz?

| Gün | Ekran çıktısı |
| --- | --- |
| 15 | Teşekkürler, zamanında iade ettiniz. |
| 16 | 2 gün boyunca yeni kitap alamazsınız. |
| 30 | 30 gün boyunca yeni kitap alamazsınız. |
| 31 | Kütüphane sorumlusu ile görüşünüz. |

10 için ilk if doğru olur. Python aynı if–elif–else grubunda ilk doğru bölümü çalıştırır ve elif bölümüne geçmez.

## 2. 3B yazıcı sıcaklık kontrolü

a) Akış şemasını çiz. b) Kontrol tamamlandı mesajı ne zaman yazılır?

![3B yazıcı akış şeması](../v0.1/yazici.svg)

[Flowtexa çizimi](../v0.1/flowtexa.md)

190 altındaysa beklenir. 190–220 arasında (sınırlar dâhil) baskı başlar. 220 üstünde yazıcı durdurulur. Son print satırı girintisiz olduğu için her sıcaklıkta “Kontrol tamamlandı.” yazılır.

## 3. Şehir içi ulaşım kartı

a) Boşlukları doldur. b) İlk boşluğa and yazılırsa hangi örnekte hata olur?

Boşluklar sırasıyla **or, elif, ==, else**.

Örneğin 5 yaşındaki ve öğrenci kartı olmayan yolcu ücretsiz binmelidir. and yazılırsa yaşın hem 6'dan küçük hem de 65 veya üzerinde olması istenir. Bu mümkün değildir. Bu örnekte 20 TL hesaplanır.

## 4. Dönem sonu belgeleri

a) Belge programını yaz. b) 85/6 ve 70/5 için çıktıları bul.



Python dosyası

```python
ortalama = float(input("Ortalama: "))
devamsizlik = int(input("Özürsüz devamsızlık: "))
if devamsizlik > 5:
    print("Belge verilmez")
elif ortalama >= 85:
    print("Takdir Belgesi")
elif ortalama >= 70:
    print("Teşekkür Belgesi")
else:
    print("Belge verilmez")
```


85 ortalama ve 6 gün devamsızlık → Belge verilmez.

70 ortalama ve 5 gün devamsızlık → Teşekkür Belgesi.

## 5. Sera iklimlendirme

a) Sera programındaki hataları düzelt. b) 28 girilirse ne yazılır?

| Satır | Hata ve nedeni | Düzeltme |
| --- | --- | --- |
| 1 | input metin döndürür, sıcaklığı sayıyla karşılaştırmak için dönüşüm gerekir. | sicaklik = float(input(...)) |
| 2 | if sonunda iki nokta eksik. | if sicaklik < 18: |
| 4 | <= yerine =< yazılmış. | elif sicaklik <= 28: |
| 5 | print satırı girintisiz. | print satırını dört boşluk içeri al. |
| 6 | else koşul almaz. | else: |

28 girilirse “Sıcaklık ideal.” yazılır. Düzeltilmiş program

```python
sicaklik = float(input("Sera sıcaklığı: "))
if sicaklik < 18:
    print("Isıtıcı açıldı.")
elif sicaklik <= 28:
    print("Sıcaklık ideal.")
else:
    print("Havalandırma açıldı.")
```


## 6. Teknoloji fuarı gezisi

a) Dört öğrencinin sonucunu bul. b) Parantezler kaldırılınca kimin sonucu değişir?

| Öğrenci | Sonuç | Neden |
| --- | --- | --- |
| Elif | True | İzin var ve kulüp üyesi. |
| Mert | False | Veli izni yok. |
| Zeynep | True | İzin var ve ortalama 70. |
| Can | False | İzin var ama diğer iki koşul da sağlanmıyor. |

Parantezler kaldırılınca Mert için sonuç True olur. and, or işleminden önce yapılır. Kulüp üyeliği tek başına sonucu doğru yapar.

## 7. Kıyafet önerisi

a) A ve B programlarında 32, 22, 5 çıktılarını bul. b) Hangisi doğru çalışır?

| Girdi | Program A | Program B |
| --- | --- | --- |
| 32 | Bol su için. / Tişört yeterli. / Ceket alın. | Bol su için. |
| 22 | Tişört yeterli. / Ceket alın. | Tişört yeterli. |
| 5 | Mont giyin. | Mont giyin. |

B doğru çalışır. A'daki ayrı if satırları ayrı ayrı kontrol edilir. A'daki else yalnızca son if'e aittir. B'de ilk doğru koşuldan sonra diğerleri çalışmaz.

## 8. Elektrik faturası

a) Fatura programını yaz. b) 300 kWh için tutarı bul. c) 900 TL neden yanlış olabilir?



Python dosyası

```python
abone = input("Abone türü (M/T): ")
tuketim = float(input("Tüketim (kWh): "))
if (abone != "M" and abone != "T") or tuketim < 0:
    print("Hatalı giriş")
else:
    if abone == "M":
        if tuketim <= 240:
            tutar = tuketim * 2
        else:
            tutar = 240 * 2 + (tuketim - 240) * 3
    else:
        tutar = tuketim * 4
    print("Fatura:", tutar, "TL")
    if tutar > 1000:
        print("Tasarruf önerilerimizi inceleyiniz.")
```


300 kWh mesken tüketimi için 240 × 2 = 480 TL, kalan 60 × 3 = 180 TL olur. Toplam 660 TL'dir. 900 TL sonucu, tüm 300 kWh için 3 TL alınırsa çıkar.

## 9. Burs başvuruları

a) İki hata örneği bul. b) Tam burs neden yazılmaz? c) Programı düzelt.

| Ortalama / ceza / gün | Programın çıktısı | Doğru sonuç |
| --- | --- | --- |
| 90 / E / 0 | Yarım burs | Burs verilemez. |
| 90 / H / 0 | Yarım burs | Tam burs |

Ceza veya devamsızlıktan biri yeterli olduğundan ilk koşulda or gerekir. 85 ve üzeri değerler de 70 ve üzeri olduğu için önce 70 kontrol edilirse tam burs bölümüne ulaşılamaz.



Düzeltilmiş program

```python
ortalama = float(input("Ortalama: "))
ceza = input("Disiplin cezası var mı? (E/H): ")
devamsizlik = int(input("Özürsüz devamsızlık: "))
if ceza == "E" or devamsizlik > 10:
    print("Burs verilemez.")
elif ortalama >= 85:
    print("Tam burs")
elif ortalama >= 70:
    print("Yarım burs")
else:
    print("Burs verilemez.")
```


## 10. Otopark bariyer sistemi

a) İç içe if kullanmadan yaz. b) Dört sonuç için test yap. c) Saat 17 kuralını ekle.



İç içe if kullanılmayan program

```python
plaka_kayitli = input("Plaka kayıtlı mı? (E/H): ")
saat = int(input("Saat: "))
bos_yer = int(input("Boş yer sayısı: "))
if plaka_kayitli != "E":
    print("Giriş izniniz yok.")
elif saat < 7 or saat >= 19:
    print("Otopark kapalı.")
elif bos_yer <= 0:
    print("Otopark dolu.")
else:
    print("Bariyer açıldı.")
```


| Kayıt | Saat | Boş yer | Beklenen çıktı |
| --- | --- | --- | --- |
| H | 17 | 1 | Giriş izniniz yok. |
| E | 6 | 1 | Otopark kapalı. |
| E | 7 | 0 | Otopark dolu. |
| E | 7 | 1 | Bariyer açıldı. |
| E | 19 | 1 | Otopark kapalı. |

Yeni kural için program

```python
plaka_kayitli = input("Plaka kayıtlı mı? (E/H): ")
saat = int(input("Saat: "))
bos_yer = int(input("Boş yer sayısı: "))
if plaka_kayitli != "E" and not (saat >= 17 and saat < 19 and bos_yer > 0):
    print("Giriş izniniz yok.")
elif saat < 7 or saat >= 19:
    print("Otopark kapalı.")
elif bos_yer <= 0:
    print("Otopark dolu.")
else:
    print("Bariyer açıldı.")
```

Kayıtsız araçlar 17.00–19.00 arasında boş yer varsa girebilir.

## 11. Etkinlik takvimi

a) Ayın gün sayısını bulan kodu yaz. b) Verilen dört girdiyi dene. c) 1900 neden farklıdır?



Python dosyası

```python
ay = int(input("Ay numarası: "))
yil = int(input("Yıl: "))
if ay < 1 or ay > 12:
    print("Geçersiz ay")
elif ay == 2:
    if (yil % 4 == 0 and yil % 100 != 0) or yil % 400 == 0:
        print("29 gün")
    else:
        print("28 gün")
elif ay == 4 or ay == 6 or ay == 9 or ay == 11:
    print("30 gün")
else:
    print("31 gün")
```


| Ay / yıl | Çıktı |
| --- | --- |
| 2 / 2024 | 29 gün |
| 2 / 1900 | 28 gün |
| 2 / 2000 | 29 gün |
| 13 / 2026 | Geçersiz ay |

Yalnızca 4'e bölünmeyi kontrol etmek 1900 için yanlış sonuç verir. 1900, 100'e bölünür ama 400'e bölünmez.

## 12. Kargo ücreti

a) Üç kargo ücretini bul. b) 80 TL için iki örnek ver. c) elif yerine if yazılınca ne değişir?

| Girdi | Ücretin değişimi | Çıktı |
| --- | --- | --- |
| 3 kg / 80 km / E | 40 → 65 | 65 TL |
| 10 kg / 300 km / H | 40 → 80 → 110 | 110 TL |
| 25 kg / 600 km / E | 40 → 200 → 250 → 500 | 500 TL |

80 TL için örnekler 3 kg / 600 km / H ve 10 kg / 80 km / H olur. İlkinde 40 iki katına çıkar. İkincisinde 5 kg üstündeki 5 kg için 40 TL eklenir.

elif yerine ayrı if yazılırsa 25 kg / 600 km / E için iki katına çıktıktan sonra 30 TL de eklenir. Yeni ücret 530 TL olur.

## 13. Akıllı sulama sistemi

a) Karar tablosu hazırla. b) Kodu yaz. c) İki örneği dene. d) Acil durum kuralı çıkarsa ne olur?

| Koşul | Karar |
| --- | --- |
| Nem 30 veya üzeri | Sulama gerekmiyor. |
| Nem 10 altı, sıcaklık 30 veya üzeri | 20 dakika sulama |
| Nem 10 altı, sıcaklık 30 altı | 10 dakika sulama |
| Nem 10–30 arası, yağmur E | Yağmur bekleniyor, sulama iptal. |
| Nem 10–30 arası, yağmur H, saat 11 dâhil 16 hariç | Sulama ertelendi. |
| Diğer durumlar | Sıcaklığa göre 20 veya 10 dakika sulama |



Python dosyası

```python
nem = float(input("Toprak nemi (%): "))
sicaklik = float(input("Hava sıcaklığı: "))
yagmur = input("Yağmur bekleniyor mu? (E/H): ")
saat = int(input("Saat: "))
if nem >= 30:
    print("Sulama gerekmiyor.")
elif nem < 10:
    if sicaklik >= 30:
        print("Sulama başladı: 20 dakika")
    else:
        print("Sulama başladı: 10 dakika")
elif yagmur == "E":
    print("Yağmur bekleniyor, sulama iptal.")
elif saat >= 11 and saat < 16:
    print("Sulama ertelendi.")
else:
    if sicaklik >= 30:
        print("Sulama başladı: 20 dakika")
    else:
        print("Sulama başladı: 10 dakika")
```


8 / 33 / E / 13 → Sulama başladı: 20 dakika.

25 / 20 / H / 11 → Sulama ertelendi.

Acil durum kuralı çıkarılırsa çok kuru toprakta bile sulama ertelenebilir. Bu su kullanımını azaltabilir ama bitkinin susuz kalmasına yol açabilir.
