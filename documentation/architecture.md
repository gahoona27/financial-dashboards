# Architecture Overview

This document explains how the Financial Dashboards project is structured, how each component connects, and what you need to understand before modifying or adopting it.

---

## Project Structure

```
financial-dashboards/
|
|-- dashboards/                         # Power BI project (PBIP format)
|   |-- FinancialDashboards.pbip        # Project entry point (open this in Power BI Desktop)
|   |-- FinancialDashboards.Report/     # Visual layer (PBIR enhanced format)
|   |   |-- definition.pbir             # Points report to the semantic model
|   |   +-- definition/                 # Report definitions (JSON)
|   |       |-- report.json             # Report-level settings and theme
|   |       |-- pages/pages.json        # Page order (5 pages)
|   |       +-- pages/<page-id>/        # One folder per page
|   |           |-- page.json           # Page metadata (name, size)
|   |           +-- visuals/<name>/     # One folder per visual
|   |               +-- visual.json     # PBIR visual container definition
|   |
|   +-- FinancialDashboards.SemanticModel/
|       |-- definition.pbism            # Semantic model entry point
|       +-- definition/                 # TMDL files (human-readable model definition)
|           |-- database.tmdl           # Database metadata
|           |-- model.tmdl              # Table references and annotations
|           |-- relationships.tmdl      # All 24 table relationships
|           |-- cultures/en-US.tmdl     # Locale settings
|           |-- expressions/            # Power Query parameters
|           |   +-- DataFolderPath.tmdl # CSV folder path (change this for adoption)
|           +-- tables/                 # One file per table
|               |-- _Measures.tmdl      # All 59 DAX measures
|               |-- DateTable.tmdl      # Calculated date dimension
|               |-- Customers.tmdl      # Customer dimension + M expression
|               |-- Products.tmdl       # Product dimension + M expression
|               |-- ...                 # (13 more table files)
|
|-- data/                               # Generated CSV files (13 files)
|   |-- Customers.csv                   # Dimension: ~280 customers
|   |-- Products.csv                    # Dimension: ~160 products
|   |-- Vendors.csv                     # Dimension: 45 vendors
|   |-- Warehouses.csv                  # Dimension: 3 warehouses
|   |-- Carriers.csv                    # Dimension: 6 carriers
|   |-- SalesOrders.csv                 # Fact: ~34,500 orders
|   |-- SalesOrderLines.csv            # Fact: ~150,000 line items
|   |-- PurchaseOrders.csv              # Fact: ~12,900 POs
|   |-- PurchaseOrderLines.csv          # Fact: ~50,000 PO lines
|   |-- Shipments.csv                   # Fact: ~33,800 shipments
|   |-- PaymentsReceived.csv            # Fact: ~33,000 customer payments
|   |-- PaymentsMade.csv                # Fact: ~12,600 vendor payments
|   +-- InventorySnapshots.csv          # Fact: ~16,000 monthly snapshots
|
|-- scripts/                            # Python data generation pipeline
|   |-- config.py                       # Central configuration (all targets/constants)
|   |-- generate_dimensions.py          # Customers, Products, Vendors, Warehouses, Carriers
|   |-- generate_sales.py              # SalesOrders + SalesOrderLines
|   |-- generate_purchases.py           # PurchaseOrders + PurchaseOrderLines
|   |-- generate_shipments.py           # Shipments
|   |-- generate_payments.py            # PaymentsReceived + PaymentsMade
|   |-- generate_inventory.py           # InventorySnapshots
|   |-- generate_all.py                 # Orchestrator (runs everything in order)
|   +-- validate_data.py               # Post-generation validation (44 checks)
|
|-- wireframes/                        # Dashboard layout prototypes
|   |-- theme.css                      # PBI-compatible design system (colors, typography)
|   |-- page1-executive.html           # Interactive HTML wireframe — Executive Summary
|   |-- page2-sales.html               # Interactive HTML wireframe — Sales Analysis
|   |-- page3-freight.html             # Interactive HTML wireframe — Freight & Logistics
|   |-- page4-inventory.html           # Interactive HTML wireframe — Inventory
|   |-- page5-cashflow.html            # Interactive HTML wireframe — Cash Flow
|   +-- specs/                         # Wireframe build specifications
|
+-- documentation/                      # This folder
    |-- architecture.md                 # (this file) Project structure and design
    |-- data-schema.md                  # Table definitions, columns, relationships
    |-- measures-reference.md           # All 59 DAX measures with explanations
    |-- data-generation.md              # How the Python scripts work
    |-- adoption-guide.md               # How to replace test data with your own
    |-- company.md                      # Test company spec (Crestline Distribution Group)
    |-- project-plan.md                 # Original research and reference material
    +-- mcp-server-setup.md             # MCP server installation and config
```

---

## How the Layers Connect

The project has three independent layers that connect through a shared data schema:

```
[ Python Scripts ]  -->  [ CSV Files ]  -->  [ Power BI Semantic Model ]  -->  [ Dashboard Visuals ]
   (generate)           (intermediate)         (loads & calculates)              (displays)
```

### Layer 1: Data Generation (Python)

The `scripts/` folder contains Python scripts that produce 13 CSV files. These scripts exist only to create realistic test data. A real company would skip this layer entirely and connect Power BI directly to their ERP or database.

The scripts use a central configuration file (`config.py`) that defines all financial targets, entity counts, and behavioral parameters. Every script reads from this config rather than hardcoding values.

Execution order matters because fact tables reference dimension table IDs:

1. `generate_dimensions.py` -- creates dimension CSVs first (Customers, Products, etc.)
2. `generate_sales.py` -- references customer IDs and product IDs
3. `generate_purchases.py` -- references vendor IDs and product IDs
4. `generate_shipments.py` -- references sales order IDs and carrier IDs
5. `generate_payments.py` -- references order/PO IDs and customer/vendor IDs
6. `generate_inventory.py` -- references product IDs and warehouse IDs

`generate_all.py` runs them in this order automatically. `validate_data.py` runs 44 checks after generation.

### Layer 2: Semantic Model (Power BI)

The semantic model is the core of the project. It defines:

- **Tables**: 13 data tables loaded from CSVs via Power Query M expressions, plus 1 calculated DateTable and 1 hidden _Measures table
- **Relationships**: 24 relationships connecting tables via foreign keys (15 active, 9 inactive)
- **Measures**: 59 DAX calculations organized into 10 display folders

The model is stored in TMDL format (Tabular Model Definition Language) under `dashboards/FinancialDashboards.SemanticModel/definition/`. TMDL files are human-readable text files that can be version-controlled with Git.

Each table's TMDL file contains:
- Column definitions (name, data type, format)
- The Power Query M expression that loads data from CSV
- Table annotations and lineage tags

### Layer 3: Report Visuals (Power BI)

The report layer (`dashboards/FinancialDashboards.Report/`) uses the **PBIR (Power BI Enhanced Report) format**, where each visual is a separate JSON file. This makes visuals version-controllable and diff-friendly.

The report contains **5 pages with 71 visuals total**:

| Page | Visuals | Description |
|------|---------|-------------|
| Executive Summary | 13 | KPI cards, revenue/margin trends, category breakdown |
| Sales Analysis | 15 | YoY revenue, top customers, segment table |
| Freight & Logistics | 15 | Freight costs, carrier performance, on-time tracking |
| Inventory | 14 | Stock levels, turnover by category, warehouse distribution |
| Cash Flow | 14 | AR/AP aging, cash inflows/outflows, working capital metrics |

Visual types used: slicer, card, multiRowCard, lineChart, clusteredColumnChart, clusteredBarChart, columnChart, donutChart, tableEx.

Each `visual.json` file binds directly to semantic model measures and columns using `SourceRef.Entity` and `Property` references. No data or business logic lives in the visual layer.

---

## PBIP Format

This project uses PBIP (Power BI Project) format instead of the traditional PBIX binary format. The differences:

| Aspect | PBIX | PBIP |
|--------|------|------|
| Storage | Single binary file | Folder of text files |
| Git tracking | Binary blob, no diffs | Line-by-line diffs |
| Editing | Power BI Desktop only | Text editor + PBI Desktop |
| File extension | `.pbix` | `.pbip` (entry point) |

To open the project, open `FinancialDashboards.pbip` in Power BI Desktop. Do not open individual TMDL files directly.

---

## Data Model Pattern

The model follows a **star schema** pattern:

- **Dimension tables** (5): Customers, Products, Vendors, Warehouses, Carriers
- **Fact tables** (8): SalesOrders, SalesOrderLines, PurchaseOrders, PurchaseOrderLines, Shipments, PaymentsReceived, PaymentsMade, InventorySnapshots
- **Utility tables** (2): DateTable (calculated calendar), _Measures (holds all DAX measures)

Fact tables sit at the center and connect outward to dimension tables through foreign key relationships. The DateTable connects to multiple fact tables but only one relationship can be active at a time (Power BI limitation). The active date relationship is to SalesOrders.OrderDate. Other date columns use `USERELATIONSHIP()` in DAX measures.

See `data-schema.md` for the complete table and relationship reference.
See `measures-reference.md` for all 59 DAX measures.

---

## Key Design Decisions

### Data-Source Agnostic

The dashboards are designed so that any company with the same table schema can plug in their own data. Nothing in the DAX measures or relationships references specific company names, product categories, or other hardcoded values. Filtering is done through slicers on the visual layer, not inside measure definitions.

All 13 CSV-sourced tables reference a shared **`DataFolderPath`** Power Query parameter instead of hardcoded file paths. To adopt the project with CSV files, change this single parameter value (in `expressions/DataFolderPath.tmdl` or via Power BI Desktop's Edit Parameters). For non-CSV sources, replace the M expressions entirely — see `adoption-guide.md`.

### UnitCost on SalesOrderLines

The `SalesOrderLines` table includes a `UnitCost` column that captures the cost at the time of sale (with cost inflation applied). This is not part of a typical ERP export and was added specifically to enable margin analysis at the line level. Without it, COGS would need to be calculated from a separate cost table or assumed from the Products table, which would miss year-over-year cost inflation.

A real company would either:
- Export this column from their ERP (if it tracks landed cost per line)
- Calculate it in Power Query by joining to a cost history table
- Use a simpler approach (multiply Products.UnitCost by quantity, losing inflation tracking)

### Active vs Inactive Relationships

Power BI allows only one active relationship path between any two tables. Since multiple date columns exist across fact tables (OrderDate, ShipDate, PaymentDate, PODate, etc.), only one can be active. The project keeps `SalesOrders.OrderDate -> DateTable.Date` as the active relationship because sales reporting is the primary use case. All other date relationships are inactive and activated via `USERELATIONSHIP()` when needed.

Similarly, PaymentsReceived connects to both SalesOrders (active) and Customers (inactive), since SalesOrders already connects to Customers. PaymentsMade connects to both PurchaseOrders (active) and Vendors (inactive).

### Measures Table

All DAX measures are stored in a hidden `_Measures` table rather than attached to individual data tables. This is a Power BI best practice that:
- Keeps measures organized in one place
- Avoids confusion between columns and measures in the field list
- Makes it easy to find and maintain calculations

Measures are organized into 10 display folders: Sales, Cost & Margin, Year-over-Year, Freight, Inventory, Cash Flow, Accounts Receivable, Accounts Payable, KPI, and Purchasing.
