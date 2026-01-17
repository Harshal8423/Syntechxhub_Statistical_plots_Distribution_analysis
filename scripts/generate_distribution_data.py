import pandas as pd
import random
from datetime import datetime, timedelta
import numpy as np

# -----------------------------
# Configuration
# -----------------------------
NUM_RECORDS = 1200

START_DATE = datetime(2023, 1, 1)
END_DATE = datetime(2024, 12, 31)

REGIONS = {
    "Region A": (15000, 5000),  # mean, std deviation
    "Region B": (12000, 4000)
}

CATEGORIES = ["Electronics", "Clothing", "Furniture", "Groceries", "Books"]

# -----------------------------
# Helper function
# -----------------------------
def random_date(start, end):
    return start + timedelta(days=random.randint(0, (end - start).days))

# -----------------------------
# Data Generation
# -----------------------------
data = []

for _ in range(NUM_RECORDS):
    region = random.choice(list(REGIONS.keys()))
    mean, std = REGIONS[region]

    sales = int(abs(np.random.normal(mean, std)))
    category = random.choice(CATEGORIES)

    data.append({
        "Date": random_date(START_DATE, END_DATE).strftime("%Y-%m-%d"),
        "Region": region,
        "Category": category,
        "Sales": sales
    })

# -----------------------------
# Create DataFrame
# -----------------------------
df = pd.DataFrame(data)

# Convert Date & sort (important for time-based analysis)
df["Date"] = pd.to_datetime(df["Date"])
df = df.sort_values("Date")

# -----------------------------
# Save CSV
# -----------------------------
df.to_csv("data/sales_distribution_data.csv", index=False)

print(f"✅ Dataset generated successfully with {len(df)} rows")
