# MobiMart — Intelligent Inventory Optimization System

MobiMart is a data-driven inventory optimization system designed for a mobile retail chain with multiple stores and smartphone products.

The project analyzes historical sales, inventory levels, product lifecycle stages, and demand patterns to generate smarter replenishment recommendations, manage end-of-life inventory, and compare the proposed smart allocation strategy against a simple naive baseline.

---

## 📌 Project Overview

Managing inventory across multiple retail stores is challenging because different stores have different demand levels, stock positions, and product lifecycle stages.

MobiMart addresses this problem by building a complete inventory decision-support pipeline that:

- Analyzes historical sales data
- Calculates recent product demand
- Identifies low-stock products
- Generates smart replenishment recommendations
- Applies budget constraints
- Identifies End-of-Life inventory
- Recommends HOLD, TRANSFER, or MARKDOWN actions
- Creates transfer recommendations
- Builds a naive allocation baseline
- Compares smart allocation against the naive baseline
- Measures demand coverage and unmet demand
- Generates visual performance reports

---

# 🎯 Project Objectives

The main objectives of MobiMart are:

1. Improve inventory replenishment decisions.
2. Prioritize products with high demand and low stock.
3. Consider product lifecycle stages when allocating inventory.
4. Stay within the available inventory allocation budget.
5. Reduce potential stock shortages.
6. Manage End-of-Life products effectively.
7. Compare the intelligent allocation strategy with a naive baseline.
8. Provide visual insights into system performance.

---

# 🏗️ Project Structure

```text
MobiMart/
│
├── data/
│   ├── stores.csv
│   ├── phones.csv
│   ├── sales.csv
│   ├── inventory.csv
│   ├── replenishment_recommendations.csv
│   ├── final_allocation_recommendations.csv
│   ├── end_of_life_recommendations.csv
│   ├── naive_baseline_allocation.csv
│   ├── allocation_comparison.csv
│   └── performance_comparison.csv
│
├── outputs/
│   ├── overall_demand_coverage.png
│   ├── unmet_demand_comparison.png
│   ├── high_demand_coverage.png
│   ├── end_of_life_actions.png
│   └── replenishment_priority.png
│
├── src/
│   ├── data_generator.py
│   ├── sales_generator.py
│   ├── inventory_generator.py
│   ├── phone_generator.py
│   ├── inventory_analysis.py
│   ├── allocation_engine.py
│   ├── end_of_life_engine.py
│   ├── naive_baseline.py
│   ├── performance_evaluation.py
│   ├── visualization.py
│   └── project_summary.py
│
└── README.md

---

# ⚙️ Technologies Used

- Python
- Pandas
- NumPy
- Matplotlib
- CSV Data Processing
- Data Analysis
- Inventory Optimization
- Demand Analysis

---

# 🔄 System Workflow

The MobiMart system follows this pipeline:

```text
Raw Data
   ↓
Data Generation
   ↓
Sales Analysis
   ↓
Inventory Analysis
   ↓
Smart Allocation Engine
   ↓
Budget-Constrained Allocation
   ↓
End-of-Life Analysis
   ↓
Naive Baseline Allocation
   ↓
Smart vs Naive Performance Evaluation
   ↓
Data Visualization
   ↓
Final Project Summary

---

# 📊 Dataset

The project uses synthetic retail data representing:

- 25 stores
- 60 smartphone models
- 1,500 store-phone inventory combinations
- 52,825 historical sales records
- 12 months of weekly sales data

The dataset contains information about:

- Store IDs
- Phone IDs
- Brands
- Models
- Product prices
- Unit costs
- Lifecycle stages
- Weekly sales
- Current inventory
- Demand patterns

---

# 🧠 Smart Allocation Strategy

The smart allocation engine considers multiple factors before recommending inventory allocation.

The main factors include:

- Current stock level
- Weekly demand
- Recent sales
- Product lifecycle stage
- Demand growth
- Stock coverage
- Product priority
- Available budget

The system generates allocation recommendations for store-phone combinations where replenishment is considered useful.

---

# 💰 Budget-Constrained Allocation

The allocation engine applies a predefined inventory budget to ensure that recommended allocations remain financially feasible.

### Allocation Results

- Total recommendations: **760**
- Total allocation cost: **₹373,075,061.49**
- Maximum budget: **₹400,000,000**
- Remaining budget: **₹26,924,938.51**
- Budget status: **Within Budget**

---

# ♻️ End-of-Life Inventory Management

MobiMart identifies smartphones classified as **End-of-Life** and recommends an appropriate action based on demand and stock coverage.

Possible actions:

| Action | Meaning |
|---|---|
| HOLD | Continue selling existing inventory |
| TRANSFER | Move inventory to another store |
| MARKDOWN | Reduce price to clear inventory |

### End-of-Life Results

- End-of-Life inventory records: **150**
- HOLD: **69**
- TRANSFER: **47**
- MARKDOWN: **34**
- Final transfer units: **326**
- Total inventory value: **₹44,950,013.63**
- Total transfer cost: **₹1,152,500.00**
- Total markdown loss: **₹3,618,757.60**

---

# 📈 Naive Baseline

To evaluate the smart allocation strategy, MobiMart creates a simple naive baseline.

The naive baseline distributes a total of:

**10,000 units**

based on recent sales proportions.

This provides a reference point for measuring whether the smart allocation strategy performs better.

---

# 🆚 Smart vs Naive Performance

The system compares both allocation strategies using recent sales demand.

### Overall Demand Performance

| Metric | Naive | Smart |
|---|---:|---:|
| Total Demand | 114,831 | 114,831 |
| Demand Covered | 10,000 | 24,063 |
| Demand Coverage | 8.71% | 20.96% |
| Unmet Demand | 104,831 | 90,768 |

### Key Result

The smart allocation system improves overall demand coverage from:

**8.71% → 20.96%**

The system also achieves a **13.41% reduction in unmet demand** compared with the naive baseline.

---

# 🔥 High-Demand Performance

The project also evaluates how effectively each allocation strategy serves high-demand store-phone combinations.

### Results

- High-demand combinations: **667**
- High-demand sales: **81,356**
- Naive demand covered: **7,082**
- Smart demand covered: **18,170**

| Metric | Naive | Smart |
|---|---:|---:|
| High-Demand Coverage | 8.70% | 22.33% |

The smart allocation strategy provides better coverage of high-demand inventory.

---



---

# 📊 Visualizations

MobiMart generates visual reports to make the inventory optimization results easier to understand.

The generated charts are stored in the `outputs/` directory.

### Generated Visualizations

#### 1. Overall Demand Coverage

Compares the percentage of total demand covered by the naive baseline and smart allocation systems.

File:

`outputs/overall_demand_coverage.png`

#### 2. Unmet Demand Comparison

Shows the difference in unmet demand between the naive and smart allocation strategies.

File:

`outputs/unmet_demand_comparison.png`

#### 3. High-Demand Coverage

Shows how effectively the two systems cover high-demand store-phone combinations.

File:

`outputs/high_demand_coverage.png`

#### 4. End-of-Life Actions

Shows the number of products recommended for:

- HOLD
- TRANSFER
- MARKDOWN

File:

`outputs/end_of_life_actions.png`

#### 5. Replenishment Priority

Visualizes the priority distribution of smart replenishment recommendations.

File:

`outputs/replenishment_priority.png`

---

# 🚀 How to Run the Project

Make sure Python is installed on your system.

### 1. Open the project folder

Open the `MobiMart` folder in VS Code.

### 2. Install required libraries

Open the VS Code terminal and run:

```bash
pip install pandas numpy matplotlib