import pandas as pd
import random
from datetime import datetime, timedelta


# Make the generated data reproducible
random.seed(42)


# Phone brands and their model prefixes
brands = {
    "Samsung": ["Galaxy A", "Galaxy M", "Galaxy S"],
    "Apple": ["iPhone"],
    "Xiaomi": ["Redmi Note", "Redmi"],
    "OnePlus": ["Nord", "OnePlus"],
    "Vivo": ["V Series", "Y Series"],
    "Oppo": ["Reno", "A Series"],
    "Realme": ["Narzo", "Realme"],
    "Motorola": ["Moto G", "Edge"]
}


phones = []


# Create 60 phone models
for i in range(1, 61):

    # Randomly select a brand
    brand = random.choice(list(brands.keys()))

    # Select a model series for that brand
    model_series = random.choice(brands[brand])

    # Create a unique model name
    model_name = f"{brand} {model_series} {i}"

    # Select phone category
    category = random.choices(
        ["Budget", "Mid-range", "Premium", "Flagship"],
        weights=[40, 35, 15, 10]
    )[0]

    # Set price according to category
    if category == "Budget":
        price = random.randint(6000, 15000)

    elif category == "Mid-range":
        price = random.randint(15000, 30000)

    elif category == "Premium":
        price = random.randint(30000, 60000)

    else:
        price = random.randint(60000, 150000)

    # Generate a launch date within the previous 18 months
    days_ago = random.randint(0, 540)
    launch_date = datetime.now() - timedelta(days=days_ago)

    # Determine lifecycle stage
    if days_ago < 90:
        lifecycle_stage = "New"
    elif days_ago < 300:
        lifecycle_stage = "Growth"
    elif days_ago < 450:
        lifecycle_stage = "Mature"
    else:
        lifecycle_stage = "End-of-Life"

    # Set a realistic base weekly demand
    if category == "Budget":
        base_weekly_demand = random.randint(12, 30)
    elif category == "Mid-range":
        base_weekly_demand = random.randint(8, 22)
    elif category == "Premium":
        base_weekly_demand = random.randint(4, 12)
    else:
        base_weekly_demand = random.randint(2, 8)

    # Estimate unit cost
    unit_cost = round(price * random.uniform(0.75, 0.88), 2)

    # Calculate successor launch risk
    if lifecycle_stage == "End-of-Life":
        successor_launch_risk = "High"
    elif lifecycle_stage == "Mature":
        successor_launch_risk = "Medium"
    else:
        successor_launch_risk = "Low"

    # Add phone information
    phones.append({
        "phone_id": f"P{i:03}",
        "brand": brand,
        "model_name": model_name,
        "category": category,
        "price": price,
        "unit_cost": unit_cost,
        "launch_date": launch_date.strftime("%Y-%m-%d"),
        "lifecycle_stage": lifecycle_stage,
        "base_weekly_demand": base_weekly_demand,
        "successor_launch_risk": successor_launch_risk
    })


# Convert phone data into a DataFrame
phones_df = pd.DataFrame(phones)


# Save as CSV
phones_df.to_csv("data/phones.csv", index=False)


print("60 phone models generated successfully!")
print(phones_df)
