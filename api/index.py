from flask import Flask
import os
import base64

app = Flask(__name__)


# ------------------------------------------------------------
# PROJECT RESULTS
# ------------------------------------------------------------

NAIVE_COVERAGE = 8.77
SMART_COVERAGE = 20.46

NAIVE_HIGH_DEMAND = 8.77
SMART_HIGH_DEMAND = 20.88

UNMET_REDUCTION = 12.81

SMART_ALLOCATIONS = 754
EOL_RECORDS = 150
TRANSFER_RECORDS = 51
MARKDOWN_RECORDS = 32


# ------------------------------------------------------------
# LOAD IMAGE AS BASE64
# ------------------------------------------------------------

def load_image(filename):
    path = os.path.join(
        os.path.dirname(__file__),
        "..",
        "outputs",
        filename
    )

    try:
        with open(path, "rb") as image_file:
            encoded = base64.b64encode(
                image_file.read()
            ).decode("utf-8")

        return f"data:image/png;base64,{encoded}"

    except Exception:
        return ""


# ------------------------------------------------------------
# DASHBOARD
# ------------------------------------------------------------

@app.route("/")
def home():

    overall_chart = load_image(
        "overall_demand_coverage.png"
    )

    unmet_chart = load_image(
        "unmet_demand_comparison.png"
    )

    high_demand_chart = load_image(
        "high_demand_coverage.png"
    )

    eol_chart = load_image(
        "end_of_life_actions.png"
    )

    priority_chart = load_image(
        "replenishment_priority.png"
    )

    html = f"""
<!DOCTYPE html>

<html>

<head>

<meta charset="UTF-8">

<meta name="viewport"
      content="width=device-width, initial-scale=1.0">

<title>MobiMart Dashboard</title>

<style>

* {{
    box-sizing: border-box;
}}

body {{
    margin: 0;
    font-family: Arial, sans-serif;
    background: #f4f6f8;
    color: #1f2937;
}}

.header {{
    background: #111827;
    color: white;
    padding: 35px 20px;
    text-align: center;
}}

.header h1 {{
    margin: 0;
    font-size: 38px;
}}

.header p {{
    margin-top: 10px;
    font-size: 17px;
    color: #d1d5db;
}}

.container {{
    max-width: 1200px;
    margin: auto;
    padding: 30px 20px;
}}

.cards {{
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(200px, 1fr));
    gap: 20px;
    margin-bottom: 35px;
}}

.card {{
    background: white;
    border-radius: 12px;
    padding: 25px;
    text-align: center;
    box-shadow:
        0 3px 12px rgba(0,0,0,0.08);
}}

.card h3 {{
    margin: 0;
    font-size: 15px;
    color: #6b7280;
}}

.card .value {{
    font-size: 32px;
    font-weight: bold;
    margin-top: 10px;
}}

.section {{
    background: white;
    border-radius: 12px;
    padding: 25px;
    margin-bottom: 25px;
    box-shadow:
        0 3px 12px rgba(0,0,0,0.08);
}}

.section h2 {{
    margin-top: 0;
}}

.chart {{
    width: 100%;
    max-width: 900px;
    display: block;
    margin: 20px auto;
}}

.results {{
    display: grid;
    grid-template-columns:
        repeat(auto-fit, minmax(250px, 1fr));
    gap: 20px;
}}

.result {{
    padding: 20px;
    background: #f9fafb;
    border-radius: 10px;
}}

.result strong {{
    display: block;
    font-size: 25px;
    margin-top: 8px;
}}

.footer {{
    text-align: center;
    padding: 30px;
    color: #6b7280;
}}

.badge {{
    display: inline-block;
    padding: 7px 12px;
    border-radius: 20px;
    background: #e5e7eb;
    margin: 5px;
}}

</style>

</head>


<body>


<div class="header">

    <h1>MobiMart</h1>

    <p>
        Intelligent Inventory Optimization System
        for Mobile Retail
    </p>

</div>


<div class="container">


<!-- KEY METRICS -->

<div class="cards">

    <div class="card">
        <h3>Smart Demand Coverage</h3>
        <div class="value">
            {SMART_COVERAGE}%
        </div>
    </div>

    <div class="card">
        <h3>Naive Demand Coverage</h3>
        <div class="value">
            {NAIVE_COVERAGE}%
        </div>
    </div>

    <div class="card">
        <h3>Unmet Demand Reduction</h3>
        <div class="value">
            {UNMET_REDUCTION}%
        </div>
    </div>

    <div class="card">
        <h3>Smart Allocations</h3>
        <div class="value">
            {SMART_ALLOCATIONS}
        </div>
    </div>

</div>


<!-- PERFORMANCE -->

<div class="section">

    <h2>Smart vs Naive Performance</h2>

    <div class="results">

        <div class="result">
            Naive Demand Coverage
            <strong>{NAIVE_COVERAGE}%</strong>
        </div>

        <div class="result">
            Smart Demand Coverage
            <strong>{SMART_COVERAGE}%</strong>
        </div>

        <div class="result">
            Naive High-Demand Coverage
            <strong>{NAIVE_HIGH_DEMAND}%</strong>
        </div>

        <div class="result">
            Smart High-Demand Coverage
            <strong>{SMART_HIGH_DEMAND}%</strong>
        </div>

    </div>

</div>


<!-- OVERALL DEMAND -->

<div class="section">

    <h2>Overall Demand Coverage</h2>

    <p>
        Comparison of demand coverage between
        the naive baseline and smart allocation system.
    </p>

    <img
        class="chart"
        src="{overall_chart}"
    >

</div>


<!-- UNMET DEMAND -->

<div class="section">

    <h2>Unmet Demand Comparison</h2>

    <p>
        The smart allocation strategy reduces
        unmet demand compared with the naive baseline.
    </p>

    <img
        class="chart"
        src="{unmet_chart}"
    >

</div>


<!-- HIGH DEMAND -->

<div class="section">

    <h2>High-Demand Coverage</h2>

    <p>
        Smart allocation focuses more strongly on
        high-demand store-product combinations.
    </p>

    <img
        class="chart"
        src="{high_demand_chart}"
    >

</div>


<!-- END OF LIFE -->

<div class="section">

    <h2>End-of-Life Inventory Management</h2>

    <div>

        <span class="badge">
            {EOL_RECORDS} EOL Records
        </span>

        <span class="badge">
            {TRANSFER_RECORDS} Transfers
        </span>

        <span class="badge">
            {MARKDOWN_RECORDS} Markdowns
        </span>

    </div>

    <img
        class="chart"
        src="{eol_chart}"
    >

</div>


<!-- REPLENISHMENT -->

<div class="section">

    <h2>Replenishment Priority</h2>

    <p>
        Smart replenishment recommendations prioritize
        inventory based on stock, demand and product lifecycle.
    </p>

    <img
        class="chart"
        src="{priority_chart}"
    >

</div>


<!-- TECHNOLOGIES -->

<div class="section">

    <h2>Technologies</h2>

    <span class="badge">Python</span>
    <span class="badge">Pandas</span>
    <span class="badge">NumPy</span>
    <span class="badge">Matplotlib</span>
    <span class="badge">Flask</span>
    <span class="badge">Vercel</span>

</div>


</div>


<div class="footer">

    MobiMart — Intelligent Inventory Optimization System

</div>


</body>

</html>
"""

    return html


# ------------------------------------------------------------
# HEALTH CHECK
# ------------------------------------------------------------

@app.route("/api/health")
def health():

    return {
        "status": "success",
        "project": "MobiMart"
    }