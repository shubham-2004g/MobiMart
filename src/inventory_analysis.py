import pandas as pd


# Load all required data files
stores_df = pd.read_csv("data/stores.csv")
phones_df = pd.read_csv("data/phones.csv")
sales_df = pd.read_csv("data/sales.csv")
inventory_df = pd.read_csv("data/inventory.csv")


# Check that all data is loaded correctly
print("Stores loaded:", len(stores_df))
print("Phones loaded:", len(phones_df))
print("Sales records loaded:", len(sales_df))
print("Inventory records loaded:", len(inventory_df))
# Convert the week column to datetime
sales_df["week"] = pd.to_datetime(sales_df["week"])


# Find the latest sales date
latest_date = sales_df["week"].max()


# Get sales from the last 4 weeks
four_weeks_ago = latest_date - pd.Timedelta(days=28)

recent_sales = sales_df[
    sales_df["week"] >= four_weeks_ago
]


# Calculate total sales for each store and phone
recent_demand = recent_sales.groupby(
    ["store_id", "phone_id"]
)["units_sold"].sum().reset_index()


# Calculate average weekly demand
recent_demand["avg_weekly_demand"] = (
    recent_demand["units_sold"] / 4
)


# Keep only the required columns
recent_demand = recent_demand[
    ["store_id", "phone_id", "avg_weekly_demand"]
]


# Display the result
print("\nRecent average weekly demand:")
print(recent_demand.head())

print("\nStore-phone demand records:", len(recent_demand))
# Merge recent demand data with current inventory
analysis_df = inventory_df.merge(
    recent_demand,
    on=["store_id", "phone_id"],
    how="left"
)


# Replace missing demand values with 0
analysis_df["avg_weekly_demand"] = (
    analysis_df["avg_weekly_demand"].fillna(0)
)


# Calculate weeks of stock remaining
def calculate_weeks_of_stock(row):

    if row["avg_weekly_demand"] > 0:
        return round(
            row["current_stock"] / row["avg_weekly_demand"],
            2
        )

    else:
        return 0


analysis_df["weeks_of_stock"] = analysis_df.apply(
    calculate_weeks_of_stock,
    axis=1
)


# Display the result
print("\nInventory analysis:")
print(
    analysis_df[
        [
            "store_id",
            "phone_id",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock"
        ]
    ].head()
)
# Classify inventory based on weeks of stock
def classify_stock(weeks_of_stock):

    if weeks_of_stock <= 1:
        return "Critical Stock"

    elif weeks_of_stock <= 2:
        return "Low Stock"

    elif weeks_of_stock <= 6:
        return "Healthy Stock"

    else:
        return "Overstock"


# Create a new stock_status column
analysis_df["stock_status"] = analysis_df[
    "weeks_of_stock"
].apply(classify_stock)


# Display the result
print("\nStock status analysis:")
print(
    analysis_df[
        [
            "store_id",
            "phone_id",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock",
            "stock_status"
        ]
    ].head(10)
)


# Count each stock category
print("\nStock status summary:")
print(analysis_df["stock_status"].value_counts())
# Set the target inventory level to 4 weeks
TARGET_WEEKS_OF_STOCK = 4


# Calculate the target stock level
analysis_df["target_stock"] = (
    analysis_df["avg_weekly_demand"] * TARGET_WEEKS_OF_STOCK
).round()


# Calculate how many units need to be replenished
analysis_df["recommended_replenishment"] = (
    analysis_df["target_stock"] - analysis_df["current_stock"]
)


# Do not recommend negative replenishment
analysis_df["recommended_replenishment"] = (
    analysis_df["recommended_replenishment"].clip(lower=0)
)


# Show only stores that need replenishment
replenishment_df = analysis_df[
    analysis_df["recommended_replenishment"] > 0
].copy()


# Display the first 10 recommendations
print("\nReplenishment recommendations:")
print(
    replenishment_df[
        [
            "store_id",
            "phone_id",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock",
            "stock_status",
            "target_stock",
            "recommended_replenishment"
        ]
    ].head(10)
)


# Show the total number of recommendations
print(
    "\nTotal replenishment recommendations:",
    len(replenishment_df)
)
# Add phone lifecycle information to the analysis
analysis_df = analysis_df.merge(
    phones_df[
        [
            "phone_id",
            "brand",
            "model_name",
            "category",
            "lifecycle_stage",
            "successor_launch_risk"
        ]
    ],
    on="phone_id",
    how="left"
)


# Check that phone information was added
print("\nAnalysis with phone information:")
print(
    analysis_df[
        [
            "store_id",
            "phone_id",
            "brand",
            "model_name",
            "category",
            "lifecycle_stage",
            "weeks_of_stock",
            "stock_status"
        ]
    ].head()
)
# Create lifecycle-based replenishment recommendations

def adjust_replenishment(row):

    # For End-of-Life phones, avoid adding new stock
    if row["lifecycle_stage"] == "End-of-Life":
        return 0

    # For Mature phones, keep the normal recommendation
    elif row["lifecycle_stage"] == "Mature":
        return row["recommended_replenishment"]

    # For Growth phones, slightly increase replenishment
    elif row["lifecycle_stage"] == "Growth":
        return round(row["recommended_replenishment"] * 1.10)

    # For New phones, keep a slightly higher buffer
    elif row["lifecycle_stage"] == "New":
        return round(row["recommended_replenishment"] * 1.20)

    return row["recommended_replenishment"]


# Apply the lifecycle adjustment
analysis_df["final_replenishment"] = analysis_df.apply(
    adjust_replenishment,
    axis=1
)


# Create the final recommendation list
final_replenishment_df = analysis_df[
    analysis_df["final_replenishment"] > 0
].copy()


# Display the final recommendations
print("\nFinal replenishment recommendations:")
print(
    final_replenishment_df[
        [
            "store_id",
            "phone_id",
            "brand",
            "model_name",
            "lifecycle_stage",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock",
            "stock_status",
            "recommended_replenishment",
            "final_replenishment"
        ]
    ].head(10)
)


# Show total final recommendations
print(
    "\nTotal final replenishment recommendations:",
    len(final_replenishment_df)
)
# Assign priority to each replenishment recommendation
def assign_priority(row):

    if row["weeks_of_stock"] <= 1:
        return "Critical"

    elif row["weeks_of_stock"] <= 2:
        return "High"

    else:
        return "Medium"


# Add the priority column
final_replenishment_df["priority"] = final_replenishment_df.apply(
    assign_priority,
    axis=1
)


# Display priority summary
print("\nPriority summary:")
print(final_replenishment_df["priority"].value_counts())


# Display the first 10 priority recommendations
print("\nReplenishment recommendations with priority:")
print(
    final_replenishment_df[
        [
            "store_id",
            "phone_id",
            "brand",
            "model_name",
            "lifecycle_stage",
            "weeks_of_stock",
            "final_replenishment",
            "priority"
        ]
    ].head(10)
)
# Select the final columns for the recommendation file
output_columns = [
    "store_id",
    "phone_id",
    "brand",
    "model_name",
    "category",
    "lifecycle_stage",
    "current_stock",
    "avg_weekly_demand",
    "weeks_of_stock",
    "stock_status",
    "final_replenishment",
    "priority"
]

# Create the final output DataFrame
final_output_df = final_replenishment_df[output_columns].copy()


# Sort recommendations by priority
priority_order = {
    "Critical": 1,
    "High": 2,
    "Medium": 3
}

final_output_df["priority_order"] = (
    final_output_df["priority"].map(priority_order)
)

final_output_df = final_output_df.sort_values(
    by="priority_order"
)

# Remove the helper column
final_output_df = final_output_df.drop(
    columns=["priority_order"]
)


# Save the final recommendations
final_output_df.to_csv(
    "data/replenishment_recommendations.csv",
    index=False
)


print("\nFinal recommendations saved successfully!")
print(
    "File created: data/replenishment_recommendations.csv"
)

print("\nFinal output preview:")
print(final_output_df.head(10))