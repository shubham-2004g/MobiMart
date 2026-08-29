import pandas as pd


# ============================================================
# MOBIMART - FINAL PROJECT SUMMARY
# ============================================================


# Load all required datasets

stores_df = pd.read_csv("data/stores.csv")

phones_df = pd.read_csv("data/phones.csv")

sales_df = pd.read_csv("data/sales.csv")

inventory_df = pd.read_csv("data/inventory.csv")

replenishment_df = pd.read_csv(
    "data/replenishment_recommendations.csv"
)

allocation_df = pd.read_csv(
    "data/final_allocation_recommendations.csv"
)

eol_df = pd.read_csv(
    "data/end_of_life_recommendations.csv"
)

performance_df = pd.read_csv(
    "data/performance_comparison.csv"
)


# ============================================================
# BASIC DATA SUMMARY
# ============================================================

print("\n")
print("=" * 60)
print("MOBIMART - SMART INVENTORY ALLOCATION SYSTEM")
print("=" * 60)

print("\nDATA SUMMARY")
print("-" * 60)

print("Total Stores:", len(stores_df))

print("Total Phone Models:", len(phones_df))

print("Total Sales Records:", len(sales_df))

print("Total Inventory Records:", len(inventory_df))


# ============================================================
# REPLENISHMENT SUMMARY
# ============================================================

print("\nREPLENISHMENT SUMMARY")
print("-" * 60)

print(
    "Total Replenishment Recommendations:",
    len(replenishment_df)
)

print("\nPriority Distribution:")

print(
    replenishment_df["priority"].value_counts()
)


# ============================================================
# SMART ALLOCATION SUMMARY
# ============================================================

print("\nSMART ALLOCATION SUMMARY")
print("-" * 60)

print(
    "Total Allocation Recommendations:",
    len(allocation_df)
)

print(
    "Total Units Allocated:",
    int(allocation_df["final_replenishment"].sum())
)

print(
    "Total Allocation Cost: ₹{:,.2f}".format(
        allocation_df["allocation_cost"].sum()
    )
)


# ============================================================
# BUDGET ANALYSIS
# ============================================================

MAX_BUDGET = 400000000

total_cost = allocation_df[
    "allocation_cost"
].sum()

remaining_budget = MAX_BUDGET - total_cost

budget_utilization = (
    total_cost / MAX_BUDGET
) * 100


print("\nBUDGET ANALYSIS")
print("-" * 60)

print(
    "Maximum Budget: ₹{:,.2f}".format(
        MAX_BUDGET
    )
)

print(
    "Budget Used: ₹{:,.2f}".format(
        total_cost
    )
)

print(
    "Remaining Budget: ₹{:,.2f}".format(
        remaining_budget
    )
)

print(
    "Budget Utilization: {:.2f}%".format(
        budget_utilization
    )
)


# ============================================================
# END-OF-LIFE SUMMARY
# ============================================================

print("\nEND-OF-LIFE INVENTORY SUMMARY")
print("-" * 60)

print(
    "Total End-of-Life Records:",
    len(eol_df)
)

print("\nRecommended Actions:")

print(
    eol_df["recommended_action"].value_counts()
)


if "final_units_to_transfer" in eol_df.columns:

    print(
        "\nTotal Units Recommended for Transfer:",
        int(
            eol_df[
                "final_units_to_transfer"
            ].sum()
        )
    )


if "markdown_loss" in eol_df.columns:

    print(
        "Total Markdown Loss: ₹{:,.2f}".format(
            eol_df[
                "markdown_loss"
            ].sum()
        )
    )


# ============================================================
# PERFORMANCE SUMMARY
# ============================================================

print("\nPERFORMANCE COMPARISON")
print("-" * 60)


print(performance_df)


# ============================================================
# FINAL PROJECT STATUS
# ============================================================

print("\n")
print("=" * 60)
print("FINAL PROJECT STATUS")
print("=" * 60)

print("""
✓ Data Generation Completed

✓ Demand Analysis Completed

✓ Inventory Analysis Completed

✓ Replenishment Recommendation Engine Completed

✓ Priority Classification Completed

✓ Budget-Aware Allocation Completed

✓ End-of-Life Inventory Management Completed

✓ Stock Transfer Recommendations Completed

✓ Markdown Loss Analysis Completed

✓ Naive Baseline Model Completed

✓ Smart vs Naive Performance Evaluation Completed

✓ Data Visualization Completed
""")

print("=" * 60)

print("\nMobiMart Project Execution Completed Successfully!")
print("=" * 60)