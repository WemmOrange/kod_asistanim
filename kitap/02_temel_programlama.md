# Temel programlama yapıları

## Hazırlık, s. 56

Telefon numarasını akılda tutarken dikkat dağılabilir. Bilgisayarda veriler bellekte adreslerle bulunur. Kütüphanede kitapları türlerine göre ayırmak aramayı kolaylaştırır. Python'da da sayılarla metinleri ayırmak doğru işlemi seçmemizi sağlar.

Programlama için beş kelime önerim Python, kod, değişken, girdi, çıktı. Programlama yaparken kodla veriyi alır, değişkenlerde tutar ve çıktıyı gösteririm.

## Kurulum ve çalışma ortamı, s. 60–67

Python kurulumunu terminalde python --version ile kontrol edebilirim. IDLE kabuğunda 15 + 25 işleminin sonucu 40 olur. [toplama_islemi.py](../toplama_islemi.py) dosyası da 40 yazdırır. VS Code'da proje klasörü açılır ve Python eklentisiyle dosyalar çalıştırılabilir. Kurulumun kendi bilgisayarımda yapıldığını bu dosya tek başına göstermez.

## Değişken ve türler, s. 68–75

int tam sayı, float ondalıklı sayı, str metin, bool mantıksal değerdir. Python'da aynı isme farklı türde değer atanabilir. [Tür örneği](../ornekler/veri_turleri.py) sırasıyla str, int, float, bool gösterir.

Değişkenlerde snake_case, sabitlerde BÜYÜK_HARF kullanmak yaygın bir adlandırma önerisidir. Bu öneriler PEP 8 ile ilişkilidir. Python büyük harfle yazılan değerin değiştirilmesini teknik olarak engellemez.

| Hatalı ad | Neden | Düzeltilmiş ad |
| --- | --- | --- |
| 1_asistan_ismi | Rakamla başlıyor. | asistan_ismi_1 |
| asistan_bellek-kapasitesi | Tire değişken adında kullanılamaz. | asistan_bellek_kapasitesi |
| while | Python anahtar kelimesi. | yil |
| Kullanıcı Adı | Boşluk var. | kullanici_adi |
| sistem_durumu$ | $ işareti kullanılamaz. | sistem_durumu |

## Girdi ve çıktı, s. 75–80

input her zaman str döndürür. Doğum yılını çıkarmadan önce int ile dönüştürürüm. [Yaş hesaplayıcı](../yas_hesaplayici.py) 2008 girildiğinde 2026 − 2008 = 18 sonucunu verir.

print virgülle ayrılan değerlerin arasına boşluk koyar. + iki metni birleştirir. Sayı ile metni doğrudan + ile birleştirmek TypeError oluşturabilir. f-string ile değişkenler metnin içine yazılabilir. sep ayırıcıyı, end satır sonunu değiştirir.

[Çıktı biçimlendirme örneği](../ornekler/cikti_bicimlendirme.py)

## Kumbara, s. 81

[Kumbara asistanı](../kumbara_asistani.py) TL ve kuru float ile alır. Örneğin 345.5 TL ve 34.55 kur için 10 dolar hesaplar. Kur sıfırdan büyük olmalıdır.

int(float("250.75")) sonucu 250 olur. Ondalık 0.75 kaybolur. int('99.9') hata verir, int(float('99.9')) ise 99 verir. bool(0) ve bool('') False, bool(' ') True olur.

## Operatörler, s. 83–89

10 / 4 sonucu 2.5, 10 // 4 sonucu 2, 10 % 4 sonucu 2 olur. Çift yıldız üs alır. and iki koşulun da doğru olmasını, or en az birinin doğru olmasını ister. not sonucu tersine çevirir.

[Operatör analizi](../operator_analizi.py)

Önce parantez, sonra üs, çarpma ve bölme, toplama ve çıkarma, karşılaştırma, ardından not, and ve or değerlendirilir. Üç notun ortalaması (not1 + not2 + not3) / 3 ile bulunur. Parantez olmazsa yalnız son not 3'e bölünür. [İşlem önceliği örneği](../ornekler/islem_onceligi.py)

## Yapay zekâ kod denetimi, s. 90–91

İki girdiyi metin olarak alıp ikinci girdiyi 2'ye bölmek TypeError verir. Önce float dönüşümü yapılır. Toplama parantez içine alınır, sonra 2'ye bölünür. [Düzeltilmiş ortalama](../yapay_zeka_denetimi.py)

Yapay zekânın olmayan bir komut uydurması halüsinasyon örneğidir. İnsan denetiminde kodu okuyup işlemleri ve örnek çıktıları kontrol etmek gerekir. Değişken adlarında boşluk veya başlangıçta rakam varsa uygun adlarla düzeltirim.

## Sıra sizde, s. 92 — örnek kişisel değerlendirme

input ile veri almayı, int ve float dönüşümünü, işlem önceliğini açıklayabilirim. and ile or birlikte kullanıldığında parantezleri bazen karıştırıyorum. Yardımla yazılan kodun sonucunu kendim kontrol etmem gerektiğini öğrendim. Bu örneği kendi deneyimime göre düzenleyebilirim.

## Ölçme ve değerlendirme, s. 93–99

Dallanmış ağaçta ilk ifade doğru, input'un doğrudan int döndürdüğü ifade yanlış, aritmetik ve ilişkisel işlemlerin önce yapıldığı ifade doğrudur. Bu yol 3. çıkışa gider.

Grid cevapları

1. Temel türler 1, 5, 7, 9.
2. Sayısal türler 1, 7.
3. Mantıksal operatörler 2, 3, 6.
4. Bölmeyle ilgili operatörler 4, 8.
5. Mantıksal karar ile ilgili 2, 3, 6, 9.

Çoktan seçmeli cevaplar sırasıyla 1 B, 2 B, 3 D, 4 A, 5 B, 6 E, 7 C, 8 D, 9 B, 10 C, 11 C, 12 B.

### Açık uçlu cevaplar

1. type çıktıları str, int ve float olur. Aynı isme yeni değer atandığında tür yeni değere göre belirlenir.
2. 1_urun rakamla başlıyor, ekran-karti-kapasitesi tire içeriyor, def anahtar kelime. Uygun adlar urun_1, ekran_karti_kapasitesi ve yil olabilir.
3. 10 / 4 → 2.5 float, 10 // 4 → 2 int, 10 % 4 → 2 int.
4. [Yaş hesaplayıcı](../yas_hesaplayici.py)
5. 10 + 5 * 2 önce çarpma sonra toplama ile 20 olur. 10 + 5 > 12 doğru, 3 == 4 yanlış, not ile doğru olur. and sonucu True olur.
6. Satırların yürütülürken hataya kadar ilerlemesi yorumlayıcı yaklaşımına benzer. Python uygulamaları ara kod derlemesi de yapabilir.
7. input metin döndürür. Tam sayı için int, ondalıklı sayı için float kullanılır. Sayı olmayan metin dönüşümde hata verebilir.
8. Halüsinasyon, yapay zekânın gerçek olmayan bilgi üretmesidir. İnsan denetimi üretilen sonucu inceleyip doğrulamaktır.
9. [Biçimlendirme örneğindeki](../ornekler/cikti_bicimlendirme.py) f-string satırı Mustafa ve 5 değerleriyle istenen çıktıyı verir.
10. Sistem başladı... [BAŞARILI] Veri tabanı aktif. end parametresi ilk print sonunda yeni satıra geçilmesini engeller.
