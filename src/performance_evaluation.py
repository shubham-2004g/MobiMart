import pandas as pd


# ============================================================
# LOAD DATA
# ============================================================

# Load naive baseline allocation
naive_df = pd.read_csv(
    "data/naive_baseline_allocation.csv"
)


# Load smart allocation recommendations
smart_df = pd.read_csv(
    "data/final_allocation_recommendations.csv"
)


# Load inventory data
inventory_df = pd.read_csv(
    "data/inventory.csv"
)


# Load phone information
phones_df = pd.read_csv(
    "data/phones.csv"
)


# ============================================================
# CHECK DATA
# ============================================================

print("Naive baseline records:", len(naive_df))
print("Smart allocation records:", len(smart_df))
print("Inventory records:", len(inventory_df))
print("Phone models:", len(phones_df))


# ============================================================
# DISPLAY SMART ALLOCATION COLUMNS
# ============================================================

print("\nSmart Allocation Columns:")
print(smart_df.columns.tolist())


# ============================================================
# PREVIEW SMART ALLOCATION DATA
# ============================================================

print("\nSmart Allocation Preview:")
print(smart_df.head())


# ============================================================
# CREATE SMART ALLOCATION DATASET
# ============================================================

# Your file uses final_replenishment as the allocation quantity
smart_allocation = smart_df[
    [
        "store_id",
        "phone_id",
        "final_replenishment"
    ]
].copy()


# Rename the column for easier comparison
smart_allocation = smart_allocation.rename(
    columns={
        "final_replenishment": "smart_allocation"
    }
)


# ============================================================
# CREATE COMMON COMPARISON DATASET
# ============================================================

# Start with all 1500 store-phone combinations
comparison_df = naive_df[
    [
        "store_id",
        "phone_id",
        "last_4_week_sales",
        "naive_allocation"
    ]
].copy()


# Merge smart allocation
comparison_df = comparison_df.merge(
    smart_allocation,
    on=[
        "store_id",
        "phone_id"
    ],
    how="left"
)


# Store-phone combinations without a smart recommendation
# receive an allocation of 0
comparison_df["smart_allocation"] = (
    comparison_df["smart_allocation"]
    .fillna(0)
)


# Convert allocation columns to integers
comparison_df["naive_allocation"] = (
    comparison_df["naive_allocation"]
    .astype(int)
)


comparison_df["smart_allocation"] = (
    comparison_df["smart_allocation"]
    .astype(int)
)


# ============================================================
# PREVIEW COMPARISON DATA
# ============================================================

print("\nComparison Dataset Preview:")

print(
    comparison_df.head(10)
)


# ============================================================
# COMPARISON SUMMARY
# ============================================================

print("\nComparison Summary")
print("----------------------------------------")

print(
    "Total store-phone combinations:",
    len(comparison_df)
)


print(
    "Total naive allocation:",
    comparison_df["naive_allocation"].sum()
)


print(
    "Total smart allocation:",
    comparison_df["smart_allocation"].sum()
)


# ============================================================
# SAVE COMPARISON DATA
# ============================================================

comparison_df.to_csv(
    "data/allocation_comparison.csv",
    index=False
)


print(
    "\nComparison data saved successfully!"
)

print(
    "File created: data/allocation_comparison.csv"
)
# ============================================================
# PERFORMANCE METRICS
# ============================================================

# Calculate demand that can be covered by naive allocation
comparison_df["naive_demand_covered"] = comparison_df[
    ["naive_allocation", "last_4_week_sales"]
].min(axis=1)


# Calculate demand that can be covered by smart allocation
comparison_df["smart_demand_covered"] = comparison_df[
    ["smart_allocation", "last_4_week_sales"]
].min(axis=1)


# Calculate unmet demand
comparison_df["naive_unmet_demand"] = (
    comparison_df["last_4_week_sales"]
    - comparison_df["naive_demand_covered"]
)


comparison_df["smart_unmet_demand"] = (
    comparison_df["last_4_week_sales"]
    - comparison_df["smart_demand_covered"]
)


# ============================================================
# CALCULATE TOTAL PERFORMANCE
# ============================================================

total_demand = comparison_df[
    "last_4_week_sales"
].sum()


total_naive_covered = comparison_df[
    "naive_demand_covered"
].sum()


total_smart_covered = comparison_df[
    "smart_demand_covered"
].sum()


total_naive_unmet = comparison_df[
    "naive_unmet_demand"
].sum()


total_smart_unmet = comparison_df[
    "smart_unmet_demand"
].sum()


# ============================================================
# CALCULATE PERCENTAGES
# ============================================================

naive_coverage_percentage = (
    total_naive_covered / total_demand
) * 100


smart_coverage_percentage = (
    total_smart_covered / total_demand
) * 100


unmet_demand_reduction = (
    (
        total_naive_unmet
        - total_smart_unmet
    )
    / total_naive_unmet
) * 100


# ============================================================
# PERFORMANCE SUMMARY
# ============================================================

print("\n")
print("PERFORMANCE EVALUATION")
print("================================================")

print("\nTotal Demand:", total_demand)

print(
    "Naive Demand Covered:",
    total_naive_covered
)

print(
    "Smart Demand Covered:",
    total_smart_covered
)


print(
    "\nNaive Demand Coverage: "
    f"{naive_coverage_percentage:.2f}%"
)


print(
    "Smart Demand Coverage: "
    f"{smart_coverage_percentage:.2f}%"
)


print(
    "\nNaive Unmet Demand:",
    total_naive_unmet
)


print(
    "Smart Unmet Demand:",
    total_smart_unmet
)


print(
    "\nUnmet Demand Reduction: "
    f"{unmet_demand_reduction:.2f}%"
)


# ============================================================
# HIGH DEMAND PRODUCT ANALYSIS
# ============================================================

# Calculate the average demand
average_demand = comparison_df[
    "last_4_week_sales"
].mean()


# Select store-phone combinations with above-average demand
high_demand_df = comparison_df[
    comparison_df["last_4_week_sales"] > average_demand
].copy()


# Calculate total demand for high-demand combinations
total_high_demand = high_demand_df[
    "last_4_week_sales"
].sum()


# Calculate demand covered by naive allocation
total_naive_high_demand_covered = high_demand_df[
    "naive_demand_covered"
].sum()


# Calculate demand covered by smart allocation
total_smart_high_demand_covered = high_demand_df[
    "smart_demand_covered"
].sum()


# Calculate coverage percentage for naive system
naive_high_demand_percentage = (
    total_naive_high_demand_covered
    / total_high_demand
) * 100


# Calculate coverage percentage for smart system
smart_high_demand_percentage = (
    total_smart_high_demand_covered
    / total_high_demand
) * 100


# ============================================================
# HIGH DEMAND PERFORMANCE SUMMARY
# ============================================================

print("\nHIGH DEMAND COVERAGE")
print("================================================")

print(
    "\nTotal High-Demand Combinations:",
    len(high_demand_df)
)


print(
    "Total High-Demand Sales:",
    total_high_demand
)


print(
    "\nNaive Demand Covered:",
    total_naive_high_demand_covered
)


print(
    "Smart Demand Covered:",
    total_smart_high_demand_covered
)


print(
    "\nNaive High-Demand Coverage: "
    f"{naive_high_demand_percentage:.2f}%"
)


print(
    "Smart High-Demand Coverage: "
    f"{smart_high_demand_percentage:.2f}%"
)

# ============================================================
# SAVE FINAL PERFORMANCE RESULTS
# ============================================================

comparison_df.to_csv(
    "data/performance_comparison.csv",
    index=False
)


print("\nPerformance comparison saved successfully!")

print(
    "File created: data/performance_comparison.csv"
)