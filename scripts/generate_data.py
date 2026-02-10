import pandas as pd
import random

data = []

countries = ["TR", "DE", "US", "UK"]
activities = ["login", "view", "purchase", "logout"]
devices = ["mobile", "desktop", "tablet"]

for i in range(200):
    row = {
        "user_id": i,
        "age": random.randint(18,60),
        "country": random.choice(countries),
        "activity_type": random.choice(activities),
        "session_time": random.randint(1,120),
        "device": random.choice(devices),
        "purchase_amount": random.randint(0,500)
    }
    data.append(row)

df = pd.DataFrame(data)
df.to_excel("raw_data.xlsx", index=False)

print("raw_data.xlsx oluşturuldu")

#fake-demo veri oluşturma