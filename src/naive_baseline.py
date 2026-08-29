import pandas as pd


# Load sales data
sales_df = pd.read_csv("data/sales.csv")

# Load phone information
phones_df = pd.read_csv("data/phones.csv")

# Check that the data loaded correctly
print("Sales records loaded:", len(sales_df))
print("Phone models loaded:", len(phones_df))

print("\nSales preview:")
print(sales_df.head())
# Convert the week column to datetime
sales_df["week"] = pd.to_datetime(sales_df["week"])


# Find the latest sales week
latest_date = sales_df["week"].max()

print("\nLatest sales date:", latest_date.strftime("%Y-%m-%d"))


# Calculate the date 4 weeks before the latest date
four_weeks_ago = latest_date - pd.Timedelta(days=28)


# Get only the sales from the last 4 weeks
last_4_weeks_sales = sales_df[
    sales_df["week"] >= four_weeks_ago
].copy()


# Show the number of records
print(
    "\nLast 4 weeks sales records:",
    len(last_4_weeks_sales)
)


# Preview the data
print("\nLast 4 weeks sales preview:")
print(last_4_weeks_sales.head())
# Calculate total units sold for each store and phone
store_phone_sales = (
    last_4_weeks_sales
    .groupby(
        ["store_id", "phone_id"],
        as_index=False
    )["units_sold"]
    .sum()
)


# Rename the sales column for clarity
store_phone_sales = store_phone_sales.rename(
    columns={
        "units_sold": "last_4_week_sales"
    }
)


# Display the result
print("\nStore-phone sales summary:")
print(store_phone_sales.head(10))


# Show total store-phone combinations
print(
    "\nTotal store-phone combinations:",
    len(store_phone_sales)
)
# Calculate total sales across all store-phone combinations
total_recent_sales = store_phone_sales[
    "last_4_week_sales"
].sum()


# Calculate the sales proportion for each store-phone combination
store_phone_sales["sales_proportion"] = (
    store_phone_sales["last_4_week_sales"]
    / total_recent_sales
)


# Display the result
print("\nTotal sales in the last 4 weeks:", total_recent_sales)

print("\nSales proportion preview:")
print(
    store_phone_sales[
        [
            "store_id",
            "phone_id",
            "last_4_week_sales",
            "sales_proportion"
        ]
    ].head(10)
)


# Check that all proportions add up to approximately 1
print(
    "\nTotal sales proportion:",
    round(store_phone_sales["sales_proportion"].sum(), 4)
)
# Set the total number of units available for allocation
total_allocation_units = 10000


# Calculate naive allocation based on sales proportion
store_phone_sales["naive_allocation"] = (
    store_phone_sales["sales_proportion"]
    * total_allocation_units
).round().astype(int)


# Display the result
print("\nNaive Allocation Preview:")

print(
    store_phone_sales[
        [
            "store_id",
            "phone_id",
            "last_4_week_sales",
            "sales_proportion",
            "naive_allocation"
        ]
    ].head(10)
)


# Check total allocated units
print(
    "\nTotal naive allocation units:",
    store_phone_sales["naive_allocation"].sum()
)
# Calculate the difference caused by rounding
allocation_difference = (
    total_allocation_units
    - store_phone_sales["naive_allocation"].sum()
)

print(
    "\nAllocation difference due to rounding:",
    allocation_difference
)


# Add the remaining units to the highest-selling combinations
if allocation_difference > 0:

    top_indexes = (
        store_phone_sales
        .sort_values(
            "sales_proportion",
            ascending=False
        )
        .head(allocation_difference)
        .index
    )

    store_phone_sales.loc[
        top_indexes,
        "naive_allocation"
    ] += 1


# Final check
print(
    "\nFinal total naive allocation units:",
    store_phone_sales["naive_allocation"].sum()
)
# Select the final columns for the naive baseline
naive_baseline_df = store_phone_sales[
    [
        "store_id",
        "phone_id",
        "last_4_week_sales",
        "sales_proportion",
        "naive_allocation"
    ]
].copy()


# Save the naive baseline recommendations
naive_baseline_df.to_csv(
    "data/naive_baseline_allocation.csv",
    index=False
)


print("\nNaive baseline allocation saved successfully!")
print(
    "File created: data/naive_baseline_allocation.csv"
)


# Final preview
print("\nFinal Naive Baseline Preview:")
print(naive_baseline_df.head(10))