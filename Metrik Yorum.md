2010-2020 yılları arasındaki MLB (Major League Baseball) maç verilerini kullanarak takımlar arasındaki ilişkileri inceledik. Amaç, takımların kimlerle maç yaptığını bir "sosyal ağ" gibi modelleyip ligin yapısını anlamaktı.

## Veri Hakkında Not
Analize başlarken normalde MLB'de 30 takım olmasını bekliyorduk. Ancak oluşturduğumuz ağda **109 düğüm (takım)** çıktı.
* **Sebep:** Veri setinde sadece normal sezon değil, "Preseason" (sezon öncesi) maçları ve bazı özel karma takımlar da var. Bu yüzden sayı beklediğimizden yüksek, kirli veri (dirty data) etkisi mevcut.

## Sonuçların Yorumu

Analiz sonucunda elde ettiğimiz metrikler ve ne anlama geldikleri aşağıdadır:

### 1. Ağın Genel Yapısı
* **Density (Yoğunluk): ~0.09**
  * Ağımız oldukça seyrek. Olası tüm maçların sadece %9'u gerçekleşmiş. Bu çok normal çünkü bir lig fikstüründe herkes herkesle oynamaz.
* **Clustering (Kümelenme): ~0.41**
  * Yoğunluk düşük olsa da kümelenme katsayısı yüksek. Bu şu demek: "A takımı B ile oynadıysa, B'nin oynadığı C takımıyla A'nın da oynama ihtimali yüksek."
  * **Yorum:** Takımlar kendi ligleri (Division) içinde sürekli birbirleriyle oynuyorlar, bu da yerel gruplaşmayı artırıyor.

### 2. Dünya Küçük (Small World)
* **Diameter (Çap): 3**
  * Ağın bir ucundaki takımdan en uzak diğer takıma ulaşmak için sadece 3 adım yetiyor.
  * **Yorum:** Takımlar birbirine çok uzak değil. Ligin yapısı gereği ortak rakipler üzerinden herkes birbirine çok hızlı bağlanabiliyor.

### 3. Gruplaşma Durumu
* **Modularity: ~0.13**
  * Değer pozitif ama çok yüksek değil.
  * **Yorum:** Ligde Amerikan Ligi ve Ulusal Lig gibi ayrımlar olsa da, "Interleague" (ligler arası) maçlar çok sık yapıldığı için takımlar birbirine karışmış durumda. Keskin, kopuk gruplar yok.

### 4. Kimler Merkezde? (Centrality)
* **Degree Centrality:** Arizona (ari), Texas (tex) ve Tampa Bay (tb) gibi takımlar en tepede çıktı.
  * Bu takımlar en çok **farklı** rakiple maç yapanlar. Sezon öncesi maçlarda çok aktif oldukları için öne çıkmış olabilirler.
* **PageRank:** Liderlik sıralamasında da benzer takımlar var. Yani sadece çok maç yapmamışlar, diğer popüler takımlarla da oynamışlar.

### 5. Derece Dağılımı
* Grafiğe baktığımızda, çoğu takımın benzer sayıda bağlantısı olduğunu görüyoruz. Sosyal medyadaki gibi birkaç kişinin milyonlarca takipçisi varken diğerlerinin 3 takipçisi olması gibi uçurumlar yok. Daha dengeli, standart bir lig yapısı var.

---
**Özet:** MLB ağı, tipik bir spor organizasyonu yapısına sahip; takımlar kendi grupları içinde sıkı bağlara sahip (yüksek clustering) ama ortak maçlar sayesinde tüm lig birbirine oldukça yakın (düşük diameter).
