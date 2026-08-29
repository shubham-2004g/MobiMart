import pandas as pd


# Load replenishment recommendations
recommendations_df = pd.read_csv(
    "data/replenishment_recommendations.csv"
)


# Load phone information
phones_df = pd.read_csv(
    "data/phones.csv"
)


# Check that the data loaded correctly
print("Replenishment recommendations loaded:", len(recommendations_df))
print("Phone models loaded:", len(phones_df))


# Display the first few recommendations
print("\nRecommendations preview:")
print(recommendations_df.head())
# Add unit cost information to each recommendation
allocation_df = recommendations_df.merge(
    phones_df[
        [
            "phone_id",
            "unit_cost"
        ]
    ],
    on="phone_id",
    how="left"
)


# Calculate the total cost of each recommended allocation
allocation_df["allocation_cost"] = (
    allocation_df["final_replenishment"]
    * allocation_df["unit_cost"]
)


# Round the cost to 2 decimal places
allocation_df["allocation_cost"] = (
    allocation_df["allocation_cost"].round(2)
)


# Check the result
print("\nAllocation cost analysis:")
print(
    allocation_df[
        [
            "store_id",
            "phone_id",
            "final_replenishment",
            "unit_cost",
            "allocation_cost",
            "priority"
        ]
    ].head(10)
)


# Calculate the total cost of all recommendations
total_allocation_cost = allocation_df[
    "allocation_cost"
].sum()


print(
    "\nTotal cost of all recommended allocations: ₹",
    round(total_allocation_cost, 2)
)
# Set the maximum allocation budget
MAX_BUDGET = 400000000


# Calculate remaining budget
remaining_budget = MAX_BUDGET - total_allocation_cost


# Check whether the recommendations are within budget
if total_allocation_cost <= MAX_BUDGET:
    budget_status = "Within Budget"
else:
    budget_status = "Over Budget"


# Display budget analysis
print("\nBudget Analysis")
print("-" * 40)

print(f"Maximum Budget: ₹{MAX_BUDGET:,.2f}")
print(f"Total Allocation Cost: ₹{total_allocation_cost:,.2f}")
print(f"Remaining Budget: ₹{remaining_budget:,.2f}")
print(f"Budget Status: {budget_status}")
# Create a reason for each allocation recommendation
def generate_reason(row):

    reasons = []

    # Stock coverage reason
    if row["weeks_of_stock"] <= 1:
        reasons.append("Very low stock")

    elif row["weeks_of_stock"] <= 2:
        reasons.append("Low stock")

    else:
        reasons.append("Stock below target level")

    # Demand reason
    if row["avg_weekly_demand"] >= 25:
        reasons.append("High weekly demand")

    elif row["avg_weekly_demand"] >= 10:
        reasons.append("Moderate weekly demand")

    else:
        reasons.append("Low weekly demand")

    # Lifecycle reason
    if row["lifecycle_stage"] == "New":
        reasons.append("New product with higher buffer")

    elif row["lifecycle_stage"] == "Growth":
        reasons.append("Growth-stage product")

    elif row["lifecycle_stage"] == "Mature":
        reasons.append("Stable demand product")

    return "; ".join(reasons)


# Add allocation reason
allocation_df["allocation_reason"] = allocation_df.apply(
    generate_reason,
    axis=1
)


# Display recommendations with reasons
print("\nAllocation recommendations with reasons:")

print(
    allocation_df[
        [
            "store_id",
            "phone_id",
            "model_name",
            "current_stock",
            "avg_weekly_demand",
            "weeks_of_stock",
            "final_replenishment",
            "allocation_cost",
            "priority",
            "allocation_reason"
        ]
    ].head(10)
)
# Select columns for the final allocation output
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
    "priority",
    "final_replenishment",
    "unit_cost",
    "allocation_cost",
    "allocation_reason"
]


# Create final allocation DataFrame
final_allocation_df = allocation_df[
    output_columns
].copy()


# Save the final allocation recommendations
final_allocation_df.to_csv(
    "data/final_allocation_recommendations.csv",
    index=False
)


print("\nFinal allocation recommendations saved successfully!")
print(
    "File created: data/final_allocation_recommendations.csv"
)


# Show final summary
print("\nFinal Allocation Summary")
print("-" * 40)
print("Total recommendations:", len(final_allocation_df))
print(f"Total allocation cost: ₹{total_allocation_cost:,.2f}")
print(f"Remaining budget: ₹{remaining_budget:,.2f}")

print("\nFinal output preview:")
print(final_allocation_df.head(10))