
-Proje Özeti
Bu proje, ham satış verilerinden başlayarak analitik raporlar üreten tam otomatik çalışan uçtan uca (End-to-End) bir Veri Pipeline sistemidir.
Amaç:
Gerçek bir veri mühendisliği iş akışını simüle etmek
Modüler ETL mimarisi kurmak
SQL analitik katmanı oluşturmak
Otomatik raporlama sistemi geliştirmek
Pipeline tamamen otomatik çalışacak şekilde tasarlanmıştır.

-Pipeline Akışı
Pipeline aşağıdaki aşamalardan oluşur:
1-Sentetik veri üretimi
2-Veri çıkarma (Extraction)
3- Veri dönüşümü (Transformation)
4-Veri doğrulama (Validation)
5-SQLite veri tabanına yükleme
6-SQL analitik tablo oluşturma
7-Otomatik CSV rapor üretimi

-Kullanılan Teknolojiler
Python
Pandas
SQLite
SQL
YAML Konfigürasyon Dosyası
Modüler ETL Pipeline Tasarımı
Veri Doğrulama (Data Validation)
Otomatik Raporlama (CSV Export)

-Pipeline Çıktıları
Pipeline çalıştırıldığında:
Veritabanı:
raw_transactions - Ham veri tablosu
analytics_sales - Analitik satış tablosu
Raporlar:
analysis_report.csv
Ülke & kategori bazlı satış analizi
country_revenue.csv
Ülke bazlı toplam gelir raporu

Proje sentetik veri kullanmasına rağmen gerçek bir satış analiz
senaryosunu taklit etmektedir.
Pipeline sonucunda:
Ülke bazında gelir dağılımı incelenmiştir
Ürün kategorisi performansları analiz edilmiştir
Sipariş hacimleri karşılaştırılmıştır
Kategori bazlı gelir dağılımı çıkarılmıştır
SQL üzerinden analitik tablo oluşturulmuştur
Veri seti gerçek bir veri seti değildir.İstenilen durumlarda pipeline istenilen veri setine uyarlanabilir.