import pandas as pd
import random
from datetime import datetime

food_types = ["Rice", "Bread", "Curry", "Vegetables"]
donor_types = ["Restaurant", "Household", "Event"]
urgency_levels = ["High", "Medium", "Low"]

donations = []
for i in range(200):
    donations.append([
        f"D{i}",
        random.choice(donor_types),
        random.choice(food_types),
        random.randint(1, 50),
        random.randint(2, 24),
        round(random.uniform(12.8, 13.1), 4),
        round(random.uniform(77.5, 77.7), 4),
        datetime.now()
    ])

donor_df = pd.DataFrame(donations, columns=[
    "donation_id","donor_type","food_type","quantity_kg",
    "expiry_hrs","location_lat","location_lon","donation_time"
])

donor_df.to_csv("food_donations.csv", index=False)

ngos = []
for i in range(200):
    ngos.append([
        f"N{i}",
        f"NGO_{i}",
        random.choice(food_types),
        random.randint(1, 50),
        random.choice(urgency_levels),
        round(random.uniform(12.8, 13.1), 4),
        round(random.uniform(77.5, 77.7), 4),
        datetime.now()
    ])

ngo_df = pd.DataFrame(ngos, columns=[
    "ngo_id","ngo_name","required_food_type","quantity_required_kg",
    "urgency_level","location_lat","location_lon","request_time"
])

ngo_df.to_csv("ngo_demand.csv", index=False)

print("✅ Dataset created")