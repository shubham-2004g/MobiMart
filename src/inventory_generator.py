import pandas as pd
import random


# Make the generated data reproducible
random.seed(42)


# Read existing data
stores_df = pd.read_csv("data/stores.csv")
phones_df = pd.read_csv("data/phones.csv")
sales_df = pd.read_csv("data/sales.csv")


# Check that the data was loaded correctly
print("Stores loaded:", len(stores_df))
print("Phones loaded:", len(phones_df))
print("Sales records loaded:", len(sales_df))
# Create an empty list to store inventory records
inventory = []


# Get the most recent sales week
latest_week = sales_df["week"].max()


# Get the latest 4 weeks of sales
sales_df["week"] = pd.to_datetime(sales_df["week"])

latest_date = sales_df["week"].max()
four_weeks_ago = latest_date - pd.Timedelta(days=28)

recent_sales = sales_df[
    sales_df["week"] >= four_weeks_ago
]


# Calculate recent demand for each store and phone
recent_demand = recent_sales.groupby(
    ["store_id", "phone_id"]
)["units_sold"].sum().reset_index()

recent_demand.rename(
    columns={"units_sold": "recent_4_week_sales"},
    inplace=True
)


# Create inventory for every store and phone
for _, store in stores_df.iterrows():

    for _, phone in phones_df.iterrows():

        # Find recent sales for this store and phone
        demand_row = recent_demand[
            (recent_demand["store_id"] == store["store_id"]) &
            (recent_demand["phone_id"] == phone["phone_id"])
        ]

        # If there is sales history, use it
        if not demand_row.empty:
            recent_4_week_sales = demand_row[
                "recent_4_week_sales"
            ].iloc[0]

        else:
            recent_4_week_sales = 0


        # Generate current stock based on recent demand
        if recent_4_week_sales > 0:

            current_stock = round(
                recent_4_week_sales * random.uniform(0.3, 1.5)
            )

        else:
            # Some newly launched phones may have no recent sales
            current_stock = random.randint(0, 5)


        # Make sure stock is not negative
        current_stock = max(0, current_stock)


        # Add inventory record
        inventory.append({
            "store_id": store["store_id"],
            "phone_id": phone["phone_id"],
            "current_stock": current_stock,
            "recent_4_week_sales": recent_4_week_sales
        })


# Convert inventory into a DataFrame
inventory_df = pd.DataFrame(inventory)


# Display the first few records
print("\nInventory data generated!")
print(inventory_df.head())

print("\nTotal inventory records:", len(inventory_df))
# Save inventory data as a CSV file
inventory_df.to_csv("data/inventory.csv", index=False)

print("\nInventory data saved successfully as data/inventory.csv")