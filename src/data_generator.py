import pandas as pd


# Create data for 25 MobiMart stores
stores = [
    # Bangalore - Premium / High-income areas
    {
        "store_id": "S001",
        "store_name": "MobiMart Jayanagar",
        "city": "Bangalore",
        "location_type": "Premium",
        "footfall": "High",
        "income_level": "High"
    },
    {
        "store_id": "S002",
        "store_name": "MobiMart Indiranagar",
        "city": "Bangalore",
        "location_type": "Premium",
        "footfall": "High",
        "income_level": "High"
    },
    {
        "store_id": "S003",
        "store_name": "MobiMart Koramangala",
        "city": "Bangalore",
        "location_type": "Premium",
        "footfall": "High",
        "income_level": "High"
    },
    {
        "store_id": "S004",
        "store_name": "MobiMart Whitefield",
        "city": "Bangalore",
        "location_type": "Premium",
        "footfall": "High",
        "income_level": "High"
    },

    # Bangalore - Mixed / Mid-income areas
    {
        "store_id": "S005",
        "store_name": "MobiMart Malleshwaram",
        "city": "Bangalore",
        "location_type": "Urban",
        "footfall": "Medium",
        "income_level": "Medium"
    },
    {
        "store_id": "S006",
        "store_name": "MobiMart Rajajinagar",
        "city": "Bangalore",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S007",
        "store_name": "MobiMart Electronic City",
        "city": "Bangalore",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S008",
        "store_name": "MobiMart Yelahanka",
        "city": "Bangalore",
        "location_type": "Suburban",
        "footfall": "Medium",
        "income_level": "Medium"
    },

    # Mysore
    {
        "store_id": "S009",
        "store_name": "MobiMart Mysore Central",
        "city": "Mysore",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S010",
        "store_name": "MobiMart Mysore South",
        "city": "Mysore",
        "location_type": "Urban",
        "footfall": "Medium",
        "income_level": "Medium"
    },
    {
        "store_id": "S011",
        "store_name": "MobiMart Mysore East",
        "city": "Mysore",
        "location_type": "Suburban",
        "footfall": "Medium",
        "income_level": "Medium"
    },

    # Hubli
    {
        "store_id": "S012",
        "store_name": "MobiMart Hubli Central",
        "city": "Hubli",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S013",
        "store_name": "MobiMart Hubli North",
        "city": "Hubli",
        "location_type": "Urban",
        "footfall": "Medium",
        "income_level": "Medium"
    },
    {
        "store_id": "S014",
        "store_name": "MobiMart Hubli Market",
        "city": "Hubli",
        "location_type": "Budget",
        "footfall": "High",
        "income_level": "Low"
    },

    # Tumkur
    {
        "store_id": "S015",
        "store_name": "MobiMart Tumkur Central",
        "city": "Tumkur",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S016",
        "store_name": "MobiMart Tumkur Market",
        "city": "Tumkur",
        "location_type": "Budget",
        "footfall": "High",
        "income_level": "Low"
    },
    {
        "store_id": "S017",
        "store_name": "MobiMart Tumkur North",
        "city": "Tumkur",
        "location_type": "Suburban",
        "footfall": "Medium",
        "income_level": "Low"
    },

    # Davangere
    {
        "store_id": "S018",
        "store_name": "MobiMart Davangere Central",
        "city": "Davangere",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S019",
        "store_name": "MobiMart Davangere Market",
        "city": "Davangere",
        "location_type": "Budget",
        "footfall": "High",
        "income_level": "Low"
    },
    {
        "store_id": "S020",
        "store_name": "MobiMart Davangere East",
        "city": "Davangere",
        "location_type": "Budget",
        "footfall": "Medium",
        "income_level": "Low"
    },

    # Other Karnataka cities
    {
        "store_id": "S021",
        "store_name": "MobiMart Mangalore Central",
        "city": "Mangalore",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S022",
        "store_name": "MobiMart Belgaum Central",
        "city": "Belgaum",
        "location_type": "Urban",
        "footfall": "High",
        "income_level": "Medium"
    },
    {
        "store_id": "S023",
        "store_name": "MobiMart Hassan Central",
        "city": "Hassan",
        "location_type": "Urban",
        "footfall": "Medium",
        "income_level": "Medium"
    },
    {
        "store_id": "S024",
        "store_name": "MobiMart Shivamogga Central",
        "city": "Shivamogga",
        "location_type": "Urban",
        "footfall": "Medium",
        "income_level": "Medium"
    },
    {
        "store_id": "S025",
        "store_name": "MobiMart Kolar Market",
        "city": "Kolar",
        "location_type": "Budget",
        "footfall": "High",
        "income_level": "Low"
    }
]


# Convert the store data into a DataFrame
stores_df = pd.DataFrame(stores)




# Add store size based on store profile
store_sizes = []

for store in stores:
    if store["footfall"] == "High" and store["location_type"] in ["Premium", "Urban"]:
        store_sizes.append("Large")
    elif store["footfall"] == "High":
        store_sizes.append("Medium")
    else:
        store_sizes.append("Small")

stores_df["store_size"] = store_sizes


# Add demand multiplier based on store profile
demand_multipliers = []

for store in stores:
    if store["footfall"] == "High" and store["income_level"] == "High":
        demand_multipliers.append(1.30)
    elif store["footfall"] == "High":
        demand_multipliers.append(1.15)
    elif store["income_level"] == "Medium":
        demand_multipliers.append(1.00)
    else:
        demand_multipliers.append(0.80)

stores_df["demand_multiplier"] = demand_multipliers

# Save the data as a CSV file
stores_df.to_csv("data/stores.csv", index=False)

print("25 stores generated successfully!")
print(stores_df)