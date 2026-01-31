# Financial Dashboards — Power BI Portfolio Project

A complete FP&A dashboard suite built for **Crestline Distribution Group**, a fictional mid-size building materials distributor in Texas. Designed as a portfolio piece demonstrating end-to-end Power BI development: data modeling, DAX measures, report design, and adoption-ready architecture.

Built to be **data-source agnostic** — any company can swap in their own data without modifying measures, relationships, or visuals.

<!-- ![Dashboard Preview](screenshots/executive-summary.png) -->

---

## Dashboard Pages

| Page | Purpose | Key Visuals |
|------|---------|-------------|
| **Executive Summary** | High-level KPIs across all business areas | Revenue, margin, orders, freight %, on-time rate, cash cycle |
| **Sales Analysis** | Revenue breakdown by time, product, customer, geography | YoY comparison, top customers, segment table |
| **Freight & Logistics** | Shipping costs and carrier performance | Freight trends, carrier ranking, on-time vs late |
| **Inventory** | Stock levels, turnover, and supply chain health | Value over time, turnover by category, stockout tracking |
| **Cash Flow** | Working capital, AR/AP aging, cash conversion | Inflow/outflow trends, aging breakdowns, DSO/DPO/CCC |

---

## Quick Start

1. **Open** `dashboards/FinancialDashboards.pbip` in Power BI Desktop
2. **Enable PBIR** if not already: File > Options > Preview features > "Power BI enhanced report format (PBIR)"
3. **Refresh** the data (Home > Refresh)
4. All 5 pages should render with the included sample data

### Adopting with Your Own Data

The fastest path — if your data is in CSV files with matching column names:

1. Put your CSV files in a folder
2. In Power BI Desktop: **Home > Transform data > Edit Parameters**
3. Change `DataFolderPath` to your folder path
4. Click **Close & Apply** and refresh

All 13 tables update automatically. See [adoption-guide.md](documentation/adoption-guide.md) for SQL, ERP, and API source instructions.

---

## Semantic Model

| Component | Count |
|-----------|-------|
| Dimension tables | 5 (Customers, Products, Vendors, Warehouses, Carriers) |
| Fact tables | 8 (SalesOrders, SalesOrderLines, PurchaseOrders, PurchaseOrderLines, Shipments, PaymentsReceived, PaymentsMade, InventorySnapshots) |
| Calculated tables | 1 (DateTable — Jan 2023 to Dec 2025) |
| DAX measures | 59 across 10 display folders |
| Relationships | 24 (15 active, 9 inactive for role-playing dates) |
| Report visuals | 71 across 5 pages |

Star schema design with a role-playing DateTable. Active relationship on `SalesOrders.OrderDate`; inactive relationships activated via `USERELATIONSHIP()` for ShipDate, PaymentDate, PODate, and SnapshotDate.

---

## Project Structure

```
financial-dashboards/
|-- dashboards/                         # Power BI project (PBIP format)
|   |-- FinancialDashboards.pbip        # Open this in Power BI Desktop
|   |-- FinancialDashboards.Report/     # PBIR visual layer (71 visual.json files)
|   +-- FinancialDashboards.SemanticModel/
|       +-- definition/
|           |-- model.tmdl              # Table references and annotations
|           |-- relationships.tmdl      # All 24 relationships
|           |-- expressions/            # Power Query parameters
|           |   +-- DataFolderPath.tmdl # CSV folder path (change this to adopt)
|           +-- tables/                 # TMDL files (one per table + measures)
|
|-- data/                               # 13 generated CSV files (~300K+ rows total)
|-- scripts/                            # Python data generation pipeline
|-- wireframes/                         # HTML/CSS dashboard prototypes (Chart.js)
+-- documentation/                      # Architecture, schema, measures, adoption guide
```

---

## DataFolderPath Parameter

All CSV-sourced tables use a shared Power Query parameter instead of hardcoded paths:

```m
-- Before (hardcoded):
File.Contents("D:\Projects\financial-dashboards\data\SalesOrders.csv")

-- After (parameterized):
File.Contents(DataFolderPath & "\SalesOrders.csv")
```

Defined in `expressions/DataFolderPath.tmdl`. Change the default value to point to any folder containing the 13 CSV files. This is the single change needed for CSV-based adoption.

---

## Tech Stack

- **Power BI Desktop** — report authoring and semantic model
- **PBIP format** — folder-based project structure for version control
- **PBIR** — enhanced report format (each visual is a separate JSON file)
- **TMDL** — human-readable Tabular Model Definition Language
- **DAX** — 59 measures for calculations and KPIs
- **Power Query M** — parameterized data loading from CSV
- **Python** — synthetic data generation pipeline (pandas, numpy, faker)
- **Chart.js** — interactive HTML wireframes for layout prototyping

---

## Documentation

| Document | Description |
|----------|-------------|
| [architecture.md](documentation/architecture.md) | Project structure, layer connections, design decisions |
| [data-schema.md](documentation/data-schema.md) | All tables, columns, data types, relationships |
| [measures-reference.md](documentation/measures-reference.md) | All 59 DAX measures with formulas and explanations |
| [adoption-guide.md](documentation/adoption-guide.md) | Step-by-step guide to replacing data with your own |
| [data-generation.md](documentation/data-generation.md) | How the Python scripts generate test data |
| [company.md](documentation/company.md) | Crestline Distribution Group — fictional company spec |

---

## Requirements

- Power BI Desktop (January 2025 or later recommended)
- PBIR preview feature enabled (File > Options > Preview features)
- Python 3.10+ (only if regenerating test data)
