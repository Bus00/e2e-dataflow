import pandas as pd
import sqlite3

# ----------------------
# 1️⃣ Excel'i oku
# ----------------------
df = pd.read_excel("raw_data.xlsx")

print("Kolonlar:", df.columns)

# ----------------------
# 2️⃣ Pandas analiz (CSV output)
# ----------------------
report = {}

report["avg_session"] = df["session_time"].mean()
report["total_users"] = df["user_id"].nunique()
report["total_revenue"] = df["purchase_amount"].sum()

country_stats = df.groupby("country")["purchase_amount"].sum()

report_df = pd.DataFrame(list(report.items()), columns=["metric","value"])
report_df.to_csv("analysis_report.csv", index=False)

country_stats.to_csv("country_revenue.csv")

# ----------------------
# 3️⃣ Database oluştur
# ----------------------
conn = sqlite3.connect("project.db")

# raw tabloyu yaz
df.to_sql("raw_data", conn, if_exists="replace", index=False)

# ----------------------
# 4️⃣ SQL Analiz tabloları
# ----------------------

# Ortalama session analizi
conn.execute("DROP TABLE IF EXISTS avg_analysis")
conn.execute("""
CREATE TABLE avg_analysis AS
SELECT AVG(session_time) AS avg_session
FROM raw_data;
""")

# Ülke bazlı gelir analizi
conn.execute("DROP TABLE IF EXISTS country_analysis")
conn.execute("""
CREATE TABLE country_analysis AS
SELECT country,
SUM(purchase_amount) AS total_revenue
FROM raw_data
GROUP BY country;
""")

# Device analizi (yeni ekledim 🔥)
conn.execute("DROP TABLE IF EXISTS device_analysis")
conn.execute("""
CREATE TABLE device_analysis AS
SELECT device,
COUNT(*) AS total_sessions,
AVG(session_time) AS avg_session
FROM raw_data
GROUP BY device;
""")

# ----------------------
# 5️⃣ Kaydet & kapat
# ----------------------
conn.commit()
conn.close()

print("✅ Pandas analiz + SQL database pipeline tamamlandı!")
