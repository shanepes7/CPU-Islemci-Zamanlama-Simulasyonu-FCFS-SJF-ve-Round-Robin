# CPU Çizelgeleme Simülasyonu — UYB207

Python ile FCFS (First Come First Served), kesmesiz SJF (Shortest Job First) ve Round Robin algoritmalarını karşılaştıran bir işletim sistemleri simülasyonu.

## Çalıştırma

1. Python 3 kurulu olmalıdır.
2. `app.py` ve `index.html` aynı klasörde bulunmalıdır.
3. Bu klasörde terminal açın. Windows: `python app.py` (veya `py app.py`).
4. Tarayıcı otomatik açılır. Açılmazsa `http://127.0.0.1:8000` adresini açın.
5. Süreç sayısını, geliş zamanını, CPU süresini ve Round Robin kuantumunu düzenleyip **Simülasyonu çalıştır** düğmesine basın. Algoritma sekmelerinden Gantt şemasını görüntüleyin.

Ek Python kütüphanesi gerekmez. Programı durdurmak için terminalde Ctrl+C kullanın.

## Hesaplamalar

- Dönüş zamanı = bitiş zamanı − geliş zamanı.
- Bekleme zamanı = dönüş zamanı − CPU süresi.
- Yanıt zamanı = ilk çalışma zamanı − geliş zamanı.
- İşlemci kullanımı = toplam CPU süresi / toplam simülasyon süresi × 100.
- Eşit öncelik durumunda önce gelen süreç, ardından listedeki sıra kullanılır. Round Robin'de bir zaman dilimi sonunda hazır kuyruğuna yeni gelen süreçler, kuantumu dolan süreçten önce eklenir. Bağlam değiştirme süresi sıfır kabul edilir.

Örnek veri: P1 (0,5), P2 (1,3), P3 (2,8), P4 (3,6); kuantum 2.

## Örnek çıktıyı dışa aktarma

`python export.py` komutu, yukarıdaki örnek verilerin üç algoritmadaki gerçek hesaplama sonucunu `simulasyon_ciktisi.svg` dosyasına kaydeder. Bu dosyayı herhangi bir tarayıcıda açabilirsiniz. Rapor görseli bu çalışan komutun çıktısından oluşturulmuştur.
