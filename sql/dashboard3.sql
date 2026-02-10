
-- Dashboard veri seti
SELECT
kategori,
COUNT(*) AS total_count,
AVG(deger) AS avg_value,
SUM(deger) AS total_value
FROM tablo_adi
GROUP BY kategori;

-- En yüksek değerler
SELECT *
FROM tablo_adi
ORDER BY deger DESC
LIMIT 10;
