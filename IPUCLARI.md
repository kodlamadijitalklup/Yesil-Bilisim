# İpuçları

> **Her ipucu 1 kova suya mal olur.** Açmadan önce takımca karar verin ve Su Sorumlusu'na söyleyin.
>
> İpuçları size cevabı vermez, nereye bakacağınızı gösterir. Soruları takımca tartışın.

<details>
<summary><b>İpucu 1: Görünmeyen yük</b> (1 kova)</summary>

Programı bir kez çalıştırın, sonra klasörünüze bakın. Daha önce olmayan bir dosya var mı? Ne kadar büyük?

- Bu dosyayı açın. İçindekiler raporda bir yerde kullanılıyor mu?
- Program bu dosyaya kaç kez yazıyor? Her yazışta kaç kez **açıp kapatıyor**?
- Bu dosya olmasaydı kim fark ederdi?
</details>

<details>
<summary><b>İpucu 2: Kaç kez okundu?</b> (1 kova)</summary>

`olcumleri_oku()` fonksiyonunun en başına geçici olarak şu satırı ekleyin ve programı çalıştırın:

```python
print("dosya okunuyor!")
```

- Ekranda kaç satır gördünüz? Sizce kaç tane görmeniz gerekirdi?
- `main()` dosyayı en başta zaten okuyor. O okunan veri sonra nereye gidiyor?
- Bir fonksiyon ihtiyaç duyduğu veriyi kendisi okumak yerine başka nasıl alabilir?
</details>

<details>
<summary><b>İpucu 3: Bunu zaten biliyorduk</b> (1 kova)</summary>

`main()` fonksiyonunun 2. ve 4. adımlarını yan yana okuyun.

- 4. adımda sorulan soru nedir? Bu sorunun cevabı 2. adımın sonunda elinizde var mıydı?
- Dikkat: elinizdeki değer **olduğu gibi mi**, yoksa bir işlemden geçmiş mi? 29.996 ile 30.0 aynı sayı mı? Kritik sensör listesi değişebilir mi?
</details>

<details>
<summary><b>İpucu 4: Tek tur (bonus)</b> (1 kova)</summary>

Bir öğretmenin sınav kâğıtlarını okuduğunu düşünün. Sınıf ortalamasını, en yüksek ve en düşük notu, kaç kişinin geçtiğini bulması gerekiyor. Kâğıtları dört kez mi okur, yoksa tek seferde mi?

- Ortalamayı bulmak için bütün notları aklınızda tutmanız gerekir mi? Yoksa iki sayı yeter mi?
- En yüksek notu bulmak için kaç sayıyı aklınızda tutmanız gerekir?
- Her sensör için ayrı ayrı "akılda tutulacak sayılar" nasıl saklanabilir? Python'da anahtar–değer çiftlerini tutan hangi yapıyı biliyorsunuz?
</details>
