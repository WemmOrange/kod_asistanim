# Kod-Asistan v0.1

Amacım günlük işlemlerde hesaplama ve selamlama yapabilen bir asistan hazırlamak.

## Girdi, işlem, çıktı

- Girdi: Kullanıcının adı veya sıcaklık gibi bir değer.
- İşlem: Veriyi birleştirme, hesaplama veya koşulu kontrol etme.
- Çıktı: Sonucu ekrana yazdırma.

## Kritik eşik

1. Başla, saat = 1 yap.
2. Su seviyesini oku.
3. Seviye 50'den büyükse saati ve seviyeyi yazıp bitir.
4. Değilse saati 1 artır ve 2. adıma dön.

42, 48 ve 55 metre örneğinde 3. saatte durur.

## Akış şeması

![Kritik eşik](kritik_esik.svg)

[3B yazıcı çizimini Flowtexa'da aç](flowtexa.md)

Kaynak: Programlama Temelleri 9, s. 22–46.
