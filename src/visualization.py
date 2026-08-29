import pandas as pd
import matplotlib.pyplot as plt
import os


# ============================================================
# CREATE OUTPUT FOLDER
# ============================================================

os.makedirs("outputs", exist_ok=True)


# ============================================================
# LOAD DATA
# ============================================================

performance_df = pd.read_csv(
    "data/performance_comparison.csv"
)

eol_df = pd.read_csv(
    "data/end_of_life_recommendations.csv"
)

replenishment_df = pd.read_csv(
    "data/replenishment_recommendations.csv"
)


print("Performance records loaded:", len(performance_df))
print("End-of-Life records loaded:", len(eol_df))
print("Replenishment records loaded:", len(replenishment_df))


# ============================================================
# CALCULATE PERFORMANCE METRICS
# ============================================================

total_demand = performance_df[
    "last_4_week_sales"
].sum()


naive_demand_covered = performance_df[
    "naive_demand_covered"
].sum()


smart_demand_covered = performance_df[
    "smart_demand_covered"
].sum()


naive_unmet_demand = performance_df[
    "naive_unmet_demand"
].sum()


smart_unmet_demand = performance_df[
    "smart_unmet_demand"
].sum()


# Calculate demand coverage percentages
naive_coverage = (
    naive_demand_covered / total_demand
) * 100


smart_coverage = (
    smart_demand_covered / total_demand
) * 100


# ============================================================
# CHART 1: OVERALL DEMAND COVERAGE
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    ["Naive System", "Smart System"],
    [naive_coverage, smart_coverage]
)

plt.title("Overall Demand Coverage Comparison")
plt.ylabel("Demand Coverage (%)")

plt.savefig(
    "outputs/overall_demand_coverage.png",
    bbox_inches="tight"
)

plt.close()


print(
    "Chart created: outputs/overall_demand_coverage.png"
)


# ============================================================
# CHART 2: UNMET DEMAND COMPARISON
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    ["Naive System", "Smart System"],
    [naive_unmet_demand, smart_unmet_demand]
)

plt.title("Unmet Demand Comparison")
plt.ylabel("Units")

plt.savefig(
    "outputs/unmet_demand_comparison.png",
    bbox_inches="tight"
)

plt.close()


print(
    "Chart created: outputs/unmet_demand_comparison.png"
)


# ============================================================
# HIGH-DEMAND ANALYSIS
# ============================================================

average_demand = performance_df[
    "last_4_week_sales"
].mean()


high_demand_df = performance_df[
    performance_df["last_4_week_sales"]
    > average_demand
].copy()


total_high_demand = high_demand_df[
    "last_4_week_sales"
].sum()


naive_high_demand_covered = high_demand_df[
    "naive_demand_covered"
].sum()


smart_high_demand_covered = high_demand_df[
    "smart_demand_covered"
].sum()


naive_high_coverage = (
    naive_high_demand_covered
    / total_high_demand
) * 100


smart_high_coverage = (
    smart_high_demand_covered
    / total_high_demand
) * 100


# ============================================================
# CHART 3: HIGH-DEMAND COVERAGE
# ============================================================

plt.figure(figsize=(8, 5))

plt.bar(
    ["Naive System", "Smart System"],
    [
        naive_high_coverage,
        smart_high_coverage
    ]
)

plt.title("High-Demand Coverage Comparison")
plt.ylabel("Demand Coverage (%)")

plt.savefig(
    "outputs/high_demand_coverage.png",
    bbox_inches="tight"
)

plt.close()


print(
    "Chart created: outputs/high_demand_coverage.png"
)


# ============================================================
# CHART 4: END-OF-LIFE ACTION DISTRIBUTION
# ============================================================

eol_action_counts = eol_df[
    "recommended_action"
].value_counts()


plt.figure(figsize=(8, 5))

plt.bar(
    eol_action_counts.index,
    eol_action_counts.values
)

plt.title("End-of-Life Inventory Actions")
plt.xlabel("Recommended Action")
plt.ylabel("Number of Records")

plt.savefig(
    "outputs/end_of_life_actions.png",
    bbox_inches="tight"
)

plt.close()


print(
    "Chart created: outputs/end_of_life_actions.png"
)


# ============================================================
# CHART 5: REPLENISHMENT PRIORITY DISTRIBUTION
# ============================================================

priority_counts = replenishment_df[
    "priority"
].value_counts()


plt.figure(figsize=(8, 5))

plt.bar(
    priority_counts.index,
    priority_counts.values
)

plt.title("Replenishment Priority Distribution")
plt.xlabel("Priority")
plt.ylabel("Number of Recommendations")

plt.savefig(
    "outputs/replenishment_priority.png",
    bbox_inches="tight"
)

plt.close()


print(
    "Chart created: outputs/replenishment_priority.png"
)


# ============================================================
# FINAL SUMMARY
# ============================================================

print("\nVISUALIZATION SUMMARY")
print("================================================")

print(
    f"Naive Overall Demand Coverage: "
    f"{naive_coverage:.2f}%"
)

print(
    f"Smart Overall Demand Coverage: "
    f"{smart_coverage:.2f}%"
)

print(
    f"Naive High-Demand Coverage: "
    f"{naive_high_coverage:.2f}%"
)

print(
    f"Smart High-Demand Coverage: "
    f"{smart_high_coverage:.2f}%"
)

print(
    "\nAll charts generated successfully!"
)

print(
    "Check the outputs folder."
)