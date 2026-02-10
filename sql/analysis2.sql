
-- Ortalama analiz
SELECT AVG(deger) AS avg_value
FROM tablo_adi;

-- Kategori bazlı analiz
SELECT kategori,
COUNT(*) AS total,
AVG(deger) AS average_value
FROM tablo_adi
GROUP BY kategori;

-- Zaman trendi
SELECT tarih,
COUNT(*) AS total
FROM tablo_adi
GROUP BY tarih
ORDER BY tarih;
