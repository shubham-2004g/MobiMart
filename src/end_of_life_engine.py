import pandas as pd


# Load inventory data
inventory_df = pd.read_csv("data/inventory.csv")


# Load phone information
phones_df = pd.read_csv("data/phones.csv")


# Load recent sales data
sales_df = pd.read_csv("data/sales.csv")


# Check that all data loaded correctly
print("Inventory records loaded:", len(inventory_df))
print("Phone models loaded:", len(phones_df))
print("Sales records loaded:", len(sales_df))
# Add phone lifecycle information to inventory
inventory_with_phone = inventory_df.merge(
    phones_df[
        [
            "phone_id",
            "brand",
            "model_name",
            "price",
            "unit_cost",
            "lifecycle_stage",
            "successor_launch_risk"
        ]
    ],
    on="phone_id",
    how="left"
)


# Keep only End-of-Life phone inventory
eol_inventory_df = inventory_with_phone[
    inventory_with_phone["lifecycle_stage"] == "End-of-Life"
].copy()


# Display the result
print("\nEnd-of-Life inventory records:", len(eol_inventory_df))

print("\nEnd-of-Life inventory preview:")
print(
    eol_inventory_df[
        [
            "store_id",
            "phone_id",
            "brand",
            "model_name",
            "current_stock",
            "price",
            "unit_cost",
            "successor_launch_risk"
        ]
    ].head(10)
)
# Convert the sales week column to datetime
sales_df["week"] = pd.to_datetime(sales_df["week"])


# Find the latest sales date
latest_date = sales_df["week"].max()


# Get sales from the last 4 weeks
four_weeks_ago = latest_date - pd.Timedelta(days=28)

recent_sales = sales_df[
    sales_df["week"] >= four_weeks_ago
].copy()


# Calculate recent sales for each store and phone
recent_eol_demand = recent_sales.groupby(
    ["store_id", "phone_id"],
    as_index=False
)["units_sold"].sum()


# Rename units_sold to recent_4_week_sales
recent_eol_demand = recent_eol_demand.rename(
    columns={
        "units_sold": "recent_4_week_sales"
    }
)


# Check the demand data before merging
print("\nRecent demand columns:")
print(recent_eol_demand.columns.tolist())


# Remove old recent demand column if it already exists
if "recent_4_week_sales" in eol_inventory_df.columns:
    eol_inventory_df = eol_inventory_df.drop(
        columns=["recent_4_week_sales"]
    )


# Merge recent demand with End-of-Life inventory
eol_analysis_df = pd.merge(
    eol_inventory_df,
    recent_eol_demand,
    on=["store_id", "phone_id"],
    how="left"
)

# Check columns after merging
print("\nColumns after merge:")
print(eol_analysis_df.columns.tolist())


# Replace missing demand values with 0
eol_analysis_df["recent_4_week_sales"] = (
    eol_analysis_df["recent_4_week_sales"].fillna(0)
)


# Calculate average weekly demand
eol_analysis_df["avg_weekly_demand"] = (
    eol_analysis_df["recent_4_week_sales"] / 4
)


# Display the result
print("\nEnd-of-Life inventory with recent demand:")

print(
    eol_analysis_df[
        [
            "store_id",
            "phone_id",
            "model_name",
            "current_stock",
            "recent_4_week_sales",
            "avg_weekly_demand"
        ]
    ].head(10)
)
# Calculate weeks of stock for End-of-Life inventory
def calculate_weeks_of_stock(row):

    # If there is no demand, stock may become dead stock
    if row["avg_weekly_demand"] == 0:
        return float("inf")

    return round(
        row["current_stock"] / row["avg_weekly_demand"],
        2
    )


# Create the weeks_of_stock column
eol_analysis_df["weeks_of_stock"] = eol_analysis_df.apply(
    calculate_weeks_of_stock,
    axis=1
)


# Show the result
print("\nEnd-of-Life inventory with stock coverage:")

print(
    eol_analysis_df[
        [
            "store_id",
            "phone_id",
            "model_name",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock"
        ]
    ].head(10)
)
# Decide what to do with End-of-Life inventory
def decide_eol_action(row):

    # Very low demand means the stock should be cleared
    if row["avg_weekly_demand"] < 5:
        return "MARKDOWN"

    # Excess stock should be moved to another store
    elif row["weeks_of_stock"] > 4:
        return "TRANSFER"

    # Otherwise, keep the stock at the current store
    else:
        return "HOLD"


# Create the recommended action column
eol_analysis_df["recommended_action"] = eol_analysis_df.apply(
    decide_eol_action,
    axis=1
)


# Show action summary
print("\nEnd-of-Life Action Summary:")
print(
    eol_analysis_df["recommended_action"].value_counts()
)


# Preview the decisions
print("\nEnd-of-Life Decisions:")

print(
    eol_analysis_df[
        [
            "store_id",
            "phone_id",
            "model_name",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock",
            "recommended_action"
        ]
    ].head(15)
)
# Calculate the inventory value of each End-of-Life record
eol_analysis_df["inventory_value"] = (
    eol_analysis_df["current_stock"]
    * eol_analysis_df["unit_cost"]
)


# Set the transfer cost per phone
TRANSFER_COST_PER_UNIT = 500


# Calculate transfer cost
eol_analysis_df["transfer_cost"] = 0.0

eol_analysis_df.loc[
    eol_analysis_df["recommended_action"] == "TRANSFER",
    "transfer_cost"
] = (
    eol_analysis_df["current_stock"]
    * TRANSFER_COST_PER_UNIT
)


# Set markdown discount percentage
MARKDOWN_DISCOUNT = 0.20


# Calculate markdown loss
eol_analysis_df["markdown_loss"] = 0.0

markdown_mask = (
    eol_analysis_df["recommended_action"] == "MARKDOWN"
)

eol_analysis_df.loc[
    markdown_mask,
    "markdown_loss"
] = (
    eol_analysis_df.loc[
        markdown_mask,
        "current_stock"
    ]
    *
    eol_analysis_df.loc[
        markdown_mask,
        "price"
    ]
    *
    MARKDOWN_DISCOUNT
)


# Round financial values
eol_analysis_df["inventory_value"] = (
    eol_analysis_df["inventory_value"].round(2)
)

eol_analysis_df["transfer_cost"] = (
    eol_analysis_df["transfer_cost"].round(2)
)

eol_analysis_df["markdown_loss"] = (
    eol_analysis_df["markdown_loss"].round(2)
)


# Show financial summary
print("\nEnd-of-Life Financial Summary")
print("-" * 40)

print(
    f"Total inventory value: ₹{eol_analysis_df['inventory_value'].sum():,.2f}"
)

print(
    f"Total transfer cost: ₹{eol_analysis_df['transfer_cost'].sum():,.2f}"
)

print(
    f"Total markdown loss: ₹{eol_analysis_df['markdown_loss'].sum():,.2f}"
)


# Preview the financial analysis
print("\nEnd-of-Life Financial Analysis:")

print(
    eol_analysis_df[
        [
            "store_id",
            "phone_id",
            "model_name",
            "current_stock",
            "recommended_action",
            "inventory_value",
            "transfer_cost",
            "markdown_loss"
        ]
    ].head(15)
)
# Find the best destination store for TRANSFER decisions

# Create a table showing demand for each phone at each store
store_phone_demand = eol_analysis_df[
    [
        "store_id",
        "phone_id",
        "avg_weekly_demand"
    ]
].copy()


# Create a new column for the destination store
eol_analysis_df["destination_store"] = None


# Loop through every TRANSFER recommendation
transfer_mask = (
    eol_analysis_df["recommended_action"] == "TRANSFER"
)


for index, row in eol_analysis_df[transfer_mask].iterrows():

    phone_id = row["phone_id"]
    source_store = row["store_id"]

    # Find other stores selling the same phone
    possible_destinations = store_phone_demand[
        (
            store_phone_demand["phone_id"] == phone_id
        )
        &
        (
            store_phone_demand["store_id"] != source_store
        )
    ]

    # Find the store with the highest demand
    if not possible_destinations.empty:

        best_destination = possible_destinations.loc[
            possible_destinations["avg_weekly_demand"].idxmax()
        ]

        # Save the destination store
        eol_analysis_df.loc[
            index,
            "destination_store"
        ] = best_destination["store_id"]


# Display transfer recommendations
transfer_recommendations = eol_analysis_df[
    eol_analysis_df["recommended_action"] == "TRANSFER"
]


print("\nTransfer Recommendations:")

print(
    transfer_recommendations[
        [
            "store_id",
            "destination_store",
            "phone_id",
            "model_name",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock"
        ]
    ].head(15)
)


print(
    "\nTotal transfer recommendations:",
    len(transfer_recommendations)
)
# Calculate the number of units to transfer

# Start with 0 transfer units
eol_analysis_df["units_to_transfer"] = 0


# Calculate transfer quantity for TRANSFER recommendations
transfer_mask = (
    eol_analysis_df["recommended_action"] == "TRANSFER"
)


eol_analysis_df.loc[
    transfer_mask,
    "units_to_transfer"
] = (
    eol_analysis_df.loc[
        transfer_mask,
        "current_stock"
    ]
    -
    (
        eol_analysis_df.loc[
            transfer_mask,
            "avg_weekly_demand"
        ]
        * 4
    )
).round()


# Make sure transfer quantity is not negative
eol_analysis_df["units_to_transfer"] = (
    eol_analysis_df["units_to_transfer"]
    .clip(lower=0)
    .astype(int)
)


# Show transfer quantity recommendations
print("\nTransfer Quantity Recommendations:")

print(
    eol_analysis_df[
        eol_analysis_df["recommended_action"] == "TRANSFER"
    ][
        [
            "store_id",
            "destination_store",
            "phone_id",
            "model_name",
            "current_stock",
            "avg_weekly_demand",
            "units_to_transfer"
        ]
    ].head(15)
)


# Show total units to transfer
total_units_to_transfer = eol_analysis_df[
    "units_to_transfer"
].sum()

print(
    "\nTotal units recommended for transfer:",
    total_units_to_transfer
)
# Improve transfer quantity by checking destination store capacity

# Create a copy of inventory data for destination lookup
destination_inventory = inventory_df[
    [
        "store_id",
        "phone_id",
        "current_stock"
    ]
].copy()


# Rename columns so they are clear after merging
destination_inventory = destination_inventory.rename(
    columns={
        "store_id": "destination_store",
        "current_stock": "destination_current_stock"
    }
)


# Merge destination inventory information
eol_analysis_df = eol_analysis_df.merge(
    destination_inventory,
    on=[
        "destination_store",
        "phone_id"
    ],
    how="left"
)


# Create destination demand information
destination_demand = eol_analysis_df[
    [
        "store_id",
        "phone_id",
        "avg_weekly_demand"
    ]
].copy()


# Rename columns for destination store
destination_demand = destination_demand.rename(
    columns={
        "store_id": "destination_store",
        "avg_weekly_demand": "destination_weekly_demand"
    }
)


# Merge destination demand
eol_analysis_df = eol_analysis_df.merge(
    destination_demand,
    on=[
        "destination_store",
        "phone_id"
    ],
    how="left"
)


# Replace missing values with 0
eol_analysis_df["destination_current_stock"] = (
    eol_analysis_df["destination_current_stock"].fillna(0)
)

eol_analysis_df["destination_weekly_demand"] = (
    eol_analysis_df["destination_weekly_demand"].fillna(0)
)


# Calculate target stock for destination
eol_analysis_df["destination_target_stock"] = (
    eol_analysis_df["destination_weekly_demand"] * 4
)


# Calculate how many units the destination needs
eol_analysis_df["destination_stock_need"] = (
    eol_analysis_df["destination_target_stock"]
    - eol_analysis_df["destination_current_stock"]
).clip(lower=0)


# Calculate the final realistic transfer quantity
eol_analysis_df["final_units_to_transfer"] = 0


transfer_mask = (
    eol_analysis_df["recommended_action"] == "TRANSFER"
)


eol_analysis_df.loc[
    transfer_mask,
    "final_units_to_transfer"
] = eol_analysis_df.loc[
    transfer_mask,
    [
        "units_to_transfer",
        "destination_stock_need"
    ]
].min(axis=1).round()


# Convert to integer
eol_analysis_df["final_units_to_transfer"] = (
    eol_analysis_df["final_units_to_transfer"]
    .astype(int)
)


# Show improved transfer recommendations
print("\nFinal Transfer Recommendations:")

print(
    eol_analysis_df[
        eol_analysis_df["recommended_action"] == "TRANSFER"
    ][
        [
            "store_id",
            "destination_store",
            "phone_id",
            "current_stock",
            "avg_weekly_demand",
            "units_to_transfer",
            "destination_current_stock",
            "destination_weekly_demand",
            "destination_stock_need",
            "final_units_to_transfer"
        ]
    ].head(15)
)


# Show final transfer total
print(
    "\nFinal units recommended for transfer:",
    eol_analysis_df["final_units_to_transfer"].sum()
)
# Prepare the final End-of-Life recommendation output

final_eol_output = eol_analysis_df[
    [
        "store_id",
        "destination_store",
        "phone_id",
        "brand",
        "model_name",
        "current_stock",
        "avg_weekly_demand",
        "weeks_of_stock",
        "recommended_action",
        "units_to_transfer",
        "final_units_to_transfer",
        "inventory_value",
        "transfer_cost",
        "markdown_loss"
    ]
].copy()


# Rename store_id to source_store for better clarity
final_eol_output = final_eol_output.rename(
    columns={
        "store_id": "source_store"
    }
)


# Save the final End-of-Life recommendations
final_eol_output.to_csv(
    "data/end_of_life_recommendations.csv",
    index=False
)


print("\nFinal End-of-Life recommendations saved successfully!")
print(
    "File created: data/end_of_life_recommendations.csv"
)


# Display final summary
print("\nEnd-of-Life Final Summary")
print("-" * 40)

print(
    "Total End-of-Life records:",
    len(final_eol_output)
)

print(
    "\nAction Summary:"
)

print(
    final_eol_output["recommended_action"].value_counts()
)

print(
    "\nTotal units to transfer:",
    final_eol_output["final_units_to_transfer"].sum()
)

print(
    f"\nTotal inventory value: "
    f"₹{final_eol_output['inventory_value'].sum():,.2f}"
)

print(
    f"Total transfer cost: "
    f"₹{final_eol_output['transfer_cost'].sum():,.2f}"
)

print(
    f"Total markdown loss: "
    f"₹{final_eol_output['markdown_loss'].sum():,.2f}"
)


# Preview final output
print("\nFinal End-of-Life Output Preview:")

print(
    final_eol_output.head(10)
)