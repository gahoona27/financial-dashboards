# Adoption Guide

How to replace the test data with your own company's data and use these dashboards in production.

---

## Overview

The dashboards are built to be **data-source agnostic**. The DAX measures, relationships, and report visuals reference generic table and column names -- not anything specific to the test company (Crestline Distribution Group). To adopt this project:

1. Map your data to the expected schema
2. Update the Power Query M expressions to point to your data source
3. Refresh the model
4. (Optional) Adjust parameters and formatting

---

## Step 1: Understand the Required Schema

The model expects 13 data tables with specific column names and types. Your data does not need to come from CSV files -- it can come from any source Power BI supports (SQL database, ERP system, Excel, API, etc.).

See `data-schema.md` for the complete column-by-column reference.

### Minimum Required Tables

Not all 13 tables are needed for basic functionality. Here is the minimum for each dashboard area:

| Dashboard Area | Required Tables |
|---------------|----------------|
| Sales Reporting | Customers, Products, SalesOrders, SalesOrderLines |
| Year-over-Year | Same as Sales + DateTable (auto-generated) |
| Freight Analysis | + Carriers, Shipments, Warehouses |
| Inventory Management | + InventorySnapshots |
| Cash Forecasting | + PaymentsReceived, PaymentsMade |
| Accounts Receivable | + PaymentsReceived |
| Accounts Payable | + Vendors, PurchaseOrders, PaymentsMade |
| Executive Summary | All tables |

If you don't have data for some tables, you can remove those tables and their associated measures without affecting the rest of the model.

### Column Mapping

Your source system will likely have different column names than the schema expects. For example:

| Your ERP Column | Expected Column | Table |
|-----------------|----------------|-------|
| `customer_number` | `CustomerID` | Customers |
| `invoice_date` | `OrderDate` | SalesOrders |
| `part_number` | `ProductID` | Products |
| `ship_to_state` | `DestinationState` | Shipments |

Handle this mapping in the Power Query M step (Step 2).

---

## Step 2: Update Data Source Connections

Each table in the model has a Power Query M expression that loads data. All 13 CSV-sourced tables use a shared **`DataFolderPath` parameter** instead of hardcoded file paths. This is the fastest way to adopt the project with your own CSV files.

### Option A: Just Change the DataFolderPath Parameter (CSV files)

If your data is in CSV files with the same column names:

1. Open `FinancialDashboards.pbip` in Power BI Desktop
2. Go to **Home > Transform data > Edit Parameters**
3. Change `DataFolderPath` from the default value to the folder containing your CSV files (e.g., `C:\Data\MyCompany`)
4. Click **OK**, then **Close & Apply**
5. Refresh the model

That's it — all 13 tables will automatically load from your new folder. The parameter is defined in `definition/expressions/DataFolderPath.tmdl`.

### Option B: Replace M Expressions Entirely (SQL, ERP, API sources)

If your data comes from a non-CSV source, you'll need to rewrite each table's M expression.

#### How to Edit M Expressions

1. Open `FinancialDashboards.pbip` in Power BI Desktop
2. Click **Transform data** in the ribbon (opens Power Query Editor)
3. Select a table in the left panel
4. Click **Advanced Editor** in the ribbon to see the M expression
5. Replace the expression with one that connects to your source

### Current M Expression (Parameterized CSV)

```m
let
    Source = Csv.Document(
        File.Contents(DataFolderPath & "\SalesOrders.csv"),
        [Delimiter=",", Encoding=65001, QuoteStyle=QuoteStyle.None]
    ),
    Headers = Table.PromoteHeaders(Source, [PromoteAllScalars=true]),
    Types = Table.TransformColumnTypes(Headers, {
        {"OrderDate", type date},
        {"OrderTotal", type number}
    })
in
    Types
```

> **Note:** `DataFolderPath` is a Power Query parameter (Text type) defined in `expressions/DataFolderPath.tmdl`. All 13 imported tables reference it, so changing the parameter value updates every table at once.

### Replacement Examples

**SQL Server:**
```m
let
    Source = Sql.Database("your-server.database.windows.net", "YourDatabase"),
    SalesOrders = Source{[Schema="dbo", Item="SalesOrders"]}[Data],
    Renamed = Table.RenameColumns(SalesOrders, {
        {"invoice_number", "OrderID"},
        {"invoice_date", "OrderDate"},
        {"customer_number", "CustomerID"},
        {"warehouse_code", "WarehouseID"},
        {"total_amount", "OrderTotal"},
        {"order_status", "Status"}
    }),
    Types = Table.TransformColumnTypes(Renamed, {
        {"OrderDate", type date},
        {"OrderTotal", type number}
    })
in
    Types
```

**Excel File:**
```m
let
    Source = Excel.Workbook(File.Contents("C:\Data\SalesData.xlsx"), null, true),
    Sheet = Source{[Item="Orders", Kind="Sheet"]}[Data],
    Headers = Table.PromoteHeaders(Sheet, [PromoteAllScalars=true]),
    Renamed = Table.RenameColumns(Headers, {
        {"Order #", "OrderID"},
        {"Date", "OrderDate"}
    }),
    Types = Table.TransformColumnTypes(Renamed, {
        {"OrderDate", type date},
        {"OrderTotal", type number}
    })
in
    Types
```

**Microsoft Business Central (OData):**
```m
let
    Source = OData.Feed("https://api.businesscentral.dynamics.com/v2.0/your-tenant/your-environment/ODataV4/Company('Your Company')/SalesOrders"),
    Renamed = Table.RenameColumns(Source, {
        {"No", "OrderID"},
        {"Order_Date", "OrderDate"},
        {"Sell_to_Customer_No", "CustomerID"}
    })
in
    Renamed
```

### Key Rules for M Expressions

1. **Final column names must match the schema exactly.** Use `Table.RenameColumns()` to map your source column names to the expected names.

2. **Data types must be correct.** Date columns must be `type date`, not text. Numeric columns must be `type number` or `Int64.Type`. Use `Table.TransformColumnTypes()` at the end of each query.

3. **ID columns must be consistent across tables.** If your `SalesOrders.CustomerID` is `"CUST-001"`, the same value must appear in `Customers.CustomerID`. Mismatches break relationships.

4. **The DateTable does not need a data source.** It is calculated in DAX and auto-generates rows for the date range in your data.

---

## Step 3: Handle the UnitCost Column

The `SalesOrderLines` table includes a `UnitCost` column that most ERP systems don't include on sales line items. This column is critical for margin analysis -- without it, the Total COGS, Gross Profit, and Gross Margin % measures won't work.

### Options

**Option A: Your ERP has cost on sales lines.** Some ERPs (especially those with "landed cost" or "standard cost" features) include the cost on each sales line. Map this column to `UnitCost`.

**Option B: Join to a cost table in Power Query.** If your ERP tracks product costs separately:
```m
let
    SalesLines = ...,  // your sales lines query
    Products = ...,    // your products query with costs
    Merged = Table.NestedJoin(SalesLines, "ProductID", Products, "ProductID", "ProductLookup"),
    Expanded = Table.ExpandTableColumn(Merged, "ProductLookup", {"UnitCost"})
in
    Expanded
```

**Option C: Use the Products table cost directly.** If your product costs don't change over time, the simplest approach is to add a calculated column in Power BI:
```dax
UnitCost = RELATED(Products[UnitCost])
```
This loses year-over-year cost inflation tracking but works for basic margin analysis.

**Option D: Remove margin measures.** If you don't need margin analysis, delete the Total COGS, Gross Profit, Gross Margin %, and Avg Unit Margin measures from the _Measures table. All other measures will continue to work.

---

## Step 4: Update the DateTable Range

The DateTable currently covers January 1, 2023 through December 31, 2025. If your data spans different dates, update the DAX expression:

1. In Power BI Desktop, go to the model view
2. Select the DateTable
3. Find the partition source (or use the MCP server's `table_operations`)
4. Update the `CALENDAR(DATE(2023,1,1), DATE(2025,12,31))` to your date range

Alternatively, make it dynamic:
```dax
ADDCOLUMNS(
    CALENDAR(
        MIN(SalesOrders[OrderDate]),
        MAX(SalesOrders[OrderDate])
    ),
    "Year", YEAR([Date]),
    ... // rest of the columns unchanged
)
```

---

## Step 5: Handle Missing Tables

If your company doesn't have data for some tables:

### Removing a Table Safely

1. Delete any measures that reference the table (check `measures-reference.md` for dependencies)
2. Delete the relationships involving the table (in the model view or via MCP)
3. Delete the table itself
4. Test that remaining measures still work

### Common Scenarios

**No purchase order data:**
Remove PurchaseOrders, PurchaseOrderLines, PaymentsMade, and the Vendors table. Delete all AP measures, DPO, and CCC. The Purchasing display folder can be removed entirely.

**No shipment data:**
Remove Shipments and the Carriers table. Delete all Freight measures. Sales and financial measures still work.

**No inventory data:**
Remove InventorySnapshots. Delete all Inventory measures (Turnover, Days of Supply, Slow-Moving, Stockout). This also means CCC (Cash Conversion Cycle) won't work since it depends on Days of Supply.

**No payment data:**
Remove PaymentsReceived and PaymentsMade. Delete all AR/AP measures, Cash Flow measures, DSO, DPO, CCC. Revenue and margin measures still work.

---

## Step 6: Refresh and Validate

1. After updating all M expressions, click **Close & Apply** in Power Query Editor
2. If prompted for credentials (SQL Server, OData, etc.), enter them
3. Wait for the data to refresh
4. Check the model view to verify relationships are intact (no broken lines)
5. Add a simple card visual with `Total Revenue` to verify the measure works
6. Check a few more measures across different folders

### Common Errors

| Error | Cause | Fix |
|-------|-------|-----|
| "Column not found" | M expression output doesn't have expected column name | Add `Table.RenameColumns()` in M expression |
| "Relationship requires unique values" | Dimension table has duplicate IDs | Add deduplication step in M: `Table.Distinct(table, {"IDColumn"})` |
| "Circular dependency" | Two measures reference each other | Check measure dependencies in `measures-reference.md` |
| Blank measures | No data in the filtered context | Verify date range, check DateTable coverage |
| Wrong totals | Data type mismatch (text stored as number) | Fix `Table.TransformColumnTypes()` in M expression |

---

## Step 7: Customize (Optional)

### Status Values

The model filters on `SalesOrders[Status] = "Cancelled"` and `PurchaseOrders[Status] = "Cancelled"`. If your ERP uses different status values (e.g., "Void", "Deleted"), update the DAX measures that reference Status:

- Total Revenue
- Total Orders
- Total COGS
- Total Units Sold
- Total Lines
- Cancelled Orders
- All AR Balance / aging measures
- All AP Balance / aging measures
- DSO, DPO
- Total Purchase Orders
- Total PO Value

### Aging Buckets

The AR and AP aging measures use hardcoded day ranges (0-30, 31-60, 61-90, 90+). To change the buckets, edit the DAX for each aging measure. For example, to use 0-15, 16-30, 31-60, 60+ buckets, change the `_DaysOut` comparisons in each measure.

### Currency Formatting

All monetary measures use `$#,##0` format. To change the currency symbol, update the format string on each measure (e.g., change `$` to `EUR ` or `GBP `).

### Fiscal Year

The DateTable uses calendar year (January-December). If your company uses a fiscal year starting in a different month, modify the Year, Quarter, and Month columns in the DateTable DAX to account for the offset.

---

## What Stays, What Changes

| Component | Stays As-Is | Needs Updating |
|-----------|-------------|----------------|
| Table relationships | Yes (if column names match) | Only if you remove tables |
| DAX measures | Yes (they reference column names, not values) | Only if status values differ |
| DateTable | Structure stays | Date range may need updating |
| M expressions | No -- these must be rewritten | Point to your data source |
| Report visuals | Yes | Cosmetic changes only (titles, colors) |
| Display folders | Yes | Optional reorganization |
