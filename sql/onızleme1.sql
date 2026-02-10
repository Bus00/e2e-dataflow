
--Veri Önizleme
SELECT * FROM raw_data LIMIT 10;

--Toplam Kayıt
SELECT COUNT(*) AS total_rows
FROM raw_data;

--Ülke Dağılımı
SELECT country,
COUNT(*) AS total_users
FROM raw_data
GROUP BY country;

--Device Dağılımı
SELECT device,
COUNT(*) AS total_sessions
FROM raw_data
GROUP BY device;

--Aktivite Dağılımı
SELECT activity_type,
COUNT(*) AS total
FROM raw_data
GROUP BY activity_type;

--NULL Kontrolü
SELECT
COUNT(*) AS total,
COUNT(user_id) AS user_not_null,
COUNT(session_time) AS session_not_null,
COUNT(purchase_amount) AS purchase_not_null
FROM raw_data;

--User Segmentation
DROP TABLE IF EXISTS user_segments;
CREATE TABLE user_segments AS
SELECT *,
CASE
WHEN purchase_amount >= 500 THEN 'high_spender'
WHEN purchase_amount BETWEEN 100 AND 499 THEN 'medium_spender'
ELSE 'low_spender'
END AS segment
FROM raw_data;

--Session Bucket Analizi
DROP TABLE IF EXISTS session_buckets;
CREATE TABLE session_buckets AS
SELECT *,
CASE
WHEN session_time < 30 THEN 'short'
WHEN session_time BETWEEN 30 AND 60 THEN 'medium'
ELSE 'long'
END AS session_bucket
FROM raw_data;

--Dashboard View
DROP VIEW IF EXISTS dashboard_view;
CREATE VIEW dashboard_view AS
SELECT
country,
COUNT(*) AS total_users,
AVG(session_time) AS avg_session,
SUM(purchase_amount) AS total_revenue
FROM raw_data
GROUP BY country;
