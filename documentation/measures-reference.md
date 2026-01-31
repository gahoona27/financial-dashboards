# DAX Measures Reference

All 59 measures live in the hidden `_Measures` table, organized into 10 display folders. No measures are attached to data tables.

---

## Sales (8 measures)

Measures for analyzing revenue, order volume, and sales activity. All exclude cancelled orders.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Total Revenue | `CALCULATE(SUM(SalesOrderLines[LineTotal]), SalesOrders[Status] <> "Cancelled")` | $#,##0 | Sum of all non-cancelled line totals. Primary revenue metric. |
| Total Orders | `CALCULATE(DISTINCTCOUNT(SalesOrders[OrderID]), SalesOrders[Status] <> "Cancelled")` | #,##0 | Count of distinct non-cancelled orders. |
| Avg Order Value | `DIVIDE([Total Revenue], [Total Orders])` | $#,##0 | Revenue per order. |
| Total Units Sold | `CALCULATE(SUM(SalesOrderLines[Quantity]), SalesOrders[Status] <> "Cancelled")` | #,##0 | Total quantity across all non-cancelled lines. |
| Total Lines | `CALCULATE(COUNTROWS(SalesOrderLines), SalesOrders[Status] <> "Cancelled")` | #,##0 | Number of non-cancelled line items. |
| Avg Lines per Order | `DIVIDE([Total Lines], [Total Orders])` | #,##0.0 | Average line items per order. |
| Cancelled Orders | `CALCULATE(COUNTROWS(SalesOrders), SalesOrders[Status] = "Cancelled")` | #,##0 | Count of cancelled orders. |
| Cancel Rate | `DIVIDE([Cancelled Orders], COUNTROWS(SalesOrders))` | 0.0% | Percentage of all orders that were cancelled. |

---

## Cost & Margin (4 measures)

Measures for cost of goods sold and profitability analysis. COGS uses the `UnitCost` column on SalesOrderLines, which captures inflation-adjusted cost at the time of sale.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Total COGS | `CALCULATE(SUMX(SalesOrderLines, SalesOrderLines[Quantity] * SalesOrderLines[UnitCost]), SalesOrders[Status] <> "Cancelled")` | $#,##0 | Cost of goods sold, computed from line-level unit costs. |
| Gross Profit | `[Total Revenue] - [Total COGS]` | $#,##0 | Revenue minus COGS. |
| Gross Margin % | `DIVIDE([Gross Profit], [Total Revenue])` | 0.0% | Profitability as a percentage of revenue. |
| Avg Unit Margin | `DIVIDE([Gross Profit], [Total Units Sold])` | $#,##0.00 | Average profit per unit sold. |

---

## Year-over-Year (8 measures)

Time intelligence measures using `SAMEPERIODLASTYEAR` against the DateTable. These require a date filter context to work correctly. No data exists before 2023, so prior-year measures return blank for 2023.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| PY Revenue | `CALCULATE([Total Revenue], SAMEPERIODLASTYEAR(DateTable[Date]))` | $#,##0 | Prior year revenue for the same period. |
| Revenue YoY $ | `[Total Revenue] - [PY Revenue]` | $#,##0 | Dollar change from prior year. |
| Revenue YoY % | `DIVIDE([Revenue YoY $], [PY Revenue])` | 0.0% | Percentage change from prior year. |
| PY Gross Margin % | `CALCULATE([Gross Margin %], SAMEPERIODLASTYEAR(DateTable[Date]))` | 0.0% | Prior year margin for comparison. |
| Margin Change pp | `[Gross Margin %] - [PY Gross Margin %]` | 0.0 pp | Margin change in percentage points. Negative = compression. |
| PY Orders | `CALCULATE([Total Orders], SAMEPERIODLASTYEAR(DateTable[Date]))` | #,##0 | Prior year order count. |
| Orders YoY % | `DIVIDE([Total Orders] - [PY Orders], [PY Orders])` | 0.0% | Order volume change from prior year. |
| PY COGS | `CALCULATE([Total COGS], SAMEPERIODLASTYEAR(DateTable[Date]))` | $#,##0 | Prior year COGS for comparison. |

---

## Freight (9 measures)

Measures for shipping cost analysis and delivery performance.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Total Freight Cost | `SUM(Shipments[FreightCost])` | $#,##0 | Total shipping costs. |
| Avg Freight per Shipment | `AVERAGE(Shipments[FreightCost])` | $#,##0 | Average cost per shipment. |
| Freight % of Revenue | `DIVIDE([Total Freight Cost], [Total Revenue])` | 0.0% | Freight as a share of revenue. Key profitability indicator. |
| Total Shipments | `COUNTROWS(Shipments)` | #,##0 | Number of shipments. |
| Total Weight Shipped | `SUM(Shipments[TotalWeight])` | #,##0 lbs | Total pounds shipped. |
| On-Time Deliveries | `CALCULATE(COUNTROWS(Shipments), Shipments[DeliveryDate] <= Shipments[PromisedDate])` | #,##0 | Shipments delivered by the promised date. |
| On-Time Rate | `DIVIDE([On-Time Deliveries], [Total Shipments])` | 0.0% | Percentage of on-time deliveries. |
| Late Deliveries | `CALCULATE(COUNTROWS(Shipments), Shipments[DeliveryDate] > Shipments[PromisedDate])` | #,##0 | Shipments delivered after the promised date. |
| Avg Days Late | `AVERAGEX(FILTER(Shipments, Shipments[DeliveryDate] > Shipments[PromisedDate]), DATEDIFF(Shipments[PromisedDate], Shipments[DeliveryDate], DAY))` | 0.0 | Average days late for late shipments only. |

---

## Inventory (6 measures)

Measures for inventory valuation, efficiency, and risk.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Current Inventory Value | See below | $#,##0 | Total inventory value at the most recent snapshot date in context. |
| Current Inventory Units | See below | #,##0 | Total units on hand at the most recent snapshot. |
| Inventory Turnover | See below | 0.0x | COGS divided by average inventory value across all snapshot dates. Higher = faster-moving inventory. |
| Days of Supply | `DIVIDE(365, [Inventory Turnover])` | 0 | How many days current inventory would last at the current sales rate. |
| Slow-Moving SKUs | See below | #,##0 | Count of distinct products with quantity on hand between 1 and 3 at the latest snapshot. |
| Stockout SKUs | See below | #,##0 | Count of distinct products with zero quantity on hand at the latest snapshot. |

All inventory measures use `USERELATIONSHIP(InventorySnapshots[SnapshotDate], DateTable[Date])` so they respond to year/month filters from the DateTable. Without this, the inactive relationship means DateTable filters would not propagate to inventory data.

**Current Inventory Value** full DAX:
```dax
CALCULATE(
    SUM(InventorySnapshots[TotalValue]),
    LASTDATE(InventorySnapshots[SnapshotDate]),
    USERELATIONSHIP(InventorySnapshots[SnapshotDate], DateTable[Date])
)
```

**Inventory Turnover** full DAX:
```dax
VAR _COGS = [Total COGS]
VAR _AvgInv = CALCULATE(
    AVERAGEX(
        VALUES(InventorySnapshots[SnapshotDate]),
        CALCULATE(SUM(InventorySnapshots[TotalValue]))
    ),
    USERELATIONSHIP(InventorySnapshots[SnapshotDate], DateTable[Date])
)
RETURN DIVIDE(_COGS, _AvgInv)
```

**Slow-Moving SKUs** full DAX:
```dax
VAR _LastDate = CALCULATE(
    MAX(InventorySnapshots[SnapshotDate]),
    USERELATIONSHIP(InventorySnapshots[SnapshotDate], DateTable[Date])
)
RETURN CALCULATE(
    DISTINCTCOUNT(InventorySnapshots[ProductID]),
    InventorySnapshots[SnapshotDate] = _LastDate,
    InventorySnapshots[QuantityOnHand] > 0,
    InventorySnapshots[QuantityOnHand] <= 3
)
```

---

## Cash Flow (7 measures)

Measures for cash movement, working capital, and the cash conversion cycle. Cash measures use `USERELATIONSHIP` to activate the inactive date relationships on payment tables.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Cash Received | `CALCULATE(SUM(PaymentsReceived[Amount]), USERELATIONSHIP(PaymentsReceived[PaymentDate], DateTable[Date]))` | $#,##0 | Cash collected from customers, aligned to payment date. |
| Cash Paid | `CALCULATE(SUM(PaymentsMade[Amount]), USERELATIONSHIP(PaymentsMade[PaymentDate], DateTable[Date]))` | $#,##0 | Cash paid to vendors, aligned to payment date. |
| Net Cash Flow | `[Cash Received] - [Cash Paid]` | $#,##0 | Net cash movement for the period. |
| Cumulative Cash Flow | See below | $#,##0 | Running total of net cash flow from the beginning through the current date. |
| DSO | See below | 0 | Days Sales Outstanding. Average days to collect payment. |
| DPO | See below | 0 | Days Payable Outstanding. Average days to pay vendors. |
| CCC | `[DSO] + [Days of Supply] - [DPO]` | 0 | Cash Conversion Cycle. Total days between paying for inventory and collecting cash from selling it. |

**DSO** full DAX (captures OrderID in a variable to avoid cross-table filter expressions):
```dax
VAR _ARBalance = SUMX(
    FILTER(ALL(SalesOrders), SalesOrders[Status] <> "Cancelled"),
    VAR _OrderTotal = SalesOrders[OrderTotal]
    VAR _OID = SalesOrders[OrderID]
    VAR _Paid = CALCULATE(SUM(PaymentsReceived[Amount]),
                PaymentsReceived[OrderID] = _OID)
    RETURN IF(_OrderTotal > _Paid, _OrderTotal - _Paid, 0)
)
VAR _DailyRevenue = DIVIDE([Total Revenue], 365)
RETURN DIVIDE(_ARBalance, _DailyRevenue)
```

**DPO** follows the same pattern using PurchaseOrders and PaymentsMade (with `_PID` variable for POID).

---

## Accounts Receivable (7 measures)

Measures for tracking money owed by customers. Aging is based on days since the order date.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| AR Balance | See below | $#,##0 | Total outstanding receivables: order total minus payments received, for all non-cancelled orders. |
| AR Current | Same pattern, `_DaysOut <= 30` | $#,##0 | AR aged 0-30 days. |
| AR 31-60 Days | Same pattern, `_DaysOut > 30 && <= 60` | $#,##0 | AR aged 31-60 days. |
| AR 61-90 Days | Same pattern, `_DaysOut > 60 && <= 90` | $#,##0 | AR aged 61-90 days. |
| AR 90+ Days | Same pattern, `_DaysOut > 90` | $#,##0 | AR aged over 90 days. High risk. |
| Avg Days to Pay | `AVERAGEX(PaymentsReceived, DATEDIFF(LOOKUPVALUE(SalesOrders[OrderDate], SalesOrders[OrderID], PaymentsReceived[OrderID]), PaymentsReceived[PaymentDate], DAY))` | 0 | Average days between order date and payment date. |
| Bad Debt | See below | $#,##0 | Total value of orders 90+ days old with zero payment received. |

**AR Balance** pattern (all aging measures follow this structure). Note: the OrderID is captured in a variable (`_OID`) before being used in CALCULATE to avoid cross-table filter expressions, which fail in SUMMARIZECOLUMNS contexts:
```dax
VAR _MaxDate = MAX(DateTable[Date])
RETURN SUMX(
    FILTER(ALL(SalesOrders),
        SalesOrders[Status] <> "Cancelled" && SalesOrders[OrderDate] <= _MaxDate),
    VAR _Owed = SalesOrders[OrderTotal]
    VAR _OID = SalesOrders[OrderID]
    VAR _Paid = CALCULATE(SUM(PaymentsReceived[Amount]), REMOVEFILTERS(),
                PaymentsReceived[OrderID] = _OID,
                PaymentsReceived[PaymentDate] <= _MaxDate)
    RETURN MAX(_Owed - _Paid, 0)
)
```

---

## Accounts Payable (7 measures)

Measures for tracking money owed to vendors. Same aging pattern as AR but using PurchaseOrders and PaymentsMade. The POID is captured in a `_PID` variable before use in CALCULATE (same cross-table fix as AR measures).

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| AP Balance | Same pattern as AR Balance (using PurchaseOrders/PaymentsMade) | $#,##0 | Total outstanding payables. |
| AP Current | `_DaysOut <= 30` | $#,##0 | AP aged 0-30 days. |
| AP 31-60 Days | `_DaysOut > 30 && <= 60` | $#,##0 | AP aged 31-60 days. |
| AP 61-90 Days | `_DaysOut > 60 && <= 90` | $#,##0 | AP aged 61-90 days. |
| AP 90+ Days | `_DaysOut > 90` | $#,##0 | AP aged over 90 days. |
| Total Discounts Taken | `SUM(PaymentsMade[DiscountTaken])` | $#,##0 | Total early payment discounts captured. |
| Discount Capture Rate | See below | 0% | Percentage of available early payment discounts that were actually captured. |

**Discount Capture Rate** full DAX:
```dax
VAR _DiscountsTaken = SUM(PaymentsMade[DiscountTaken])
VAR _EarlyPayVendors = CALCULATETABLE(
    VALUES(Vendors[VendorID]),
    Vendors[EarlyPayDiscount] > 0
)
VAR _EligiblePOTotal = CALCULATE(
    SUM(PurchaseOrders[POTotal]),
    PurchaseOrders[Status] <> "Cancelled",
    TREATAS(_EarlyPayVendors, PurchaseOrders[VendorID])
)
VAR _PotentialDiscount = _EligiblePOTotal * 0.02
RETURN DIVIDE(_DiscountsTaken, _PotentialDiscount)
```

---

## KPI (5 measures)

Executive summary card measures with compact formatting. These are wrappers around existing measures with different format strings.

| Measure | References | Format | Description |
|---------|-----------|--------|-------------|
| KPI Revenue | `[Total Revenue]` | $#,##0,,"M" | Revenue displayed in millions (e.g., "$62M"). |
| KPI Margin | `[Gross Margin %]` | 0.0% | Same as Gross Margin %. |
| KPI Orders | `[Total Orders]` | #,##0 | Same as Total Orders. |
| KPI Freight % | `[Freight % of Revenue]` | 0.0% | Same as Freight % of Revenue. |
| KPI On-Time % | `[On-Time Rate]` | 0.0% | Same as On-Time Rate. |

---

## Purchasing (3 measures)

Measures for purchase order analysis.

| Measure | DAX | Format | Description |
|---------|-----|--------|-------------|
| Total Purchase Orders | `CALCULATE(COUNTROWS(PurchaseOrders), PurchaseOrders[Status] <> "Cancelled")` | #,##0 | Count of non-cancelled POs. |
| Total PO Value | `CALCULATE(SUM(PurchaseOrders[POTotal]), PurchaseOrders[Status] <> "Cancelled")` | $#,##0 | Total value of non-cancelled POs. |
| Avg PO Value | `DIVIDE([Total PO Value], [Total Purchase Orders])` | $#,##0 | Average PO value. |

---

## Measure Dependencies

Some measures reference other measures. Here is the dependency chain:

```
Total Revenue
  |-- Avg Order Value (needs Total Orders)
  |-- Gross Profit (needs Total COGS)
  |     |-- Gross Margin % (needs Total Revenue)
  |     |-- Avg Unit Margin (needs Total Units Sold)
  |-- Freight % of Revenue (needs Total Freight Cost)
  |-- Revenue YoY $ (needs PY Revenue)
  |     |-- Revenue YoY %
  |-- DSO (needs Total Revenue)

Total COGS
  |-- Inventory Turnover
  |     |-- Days of Supply
  |           |-- CCC (needs DSO, DPO)

Total Orders
  |-- Orders YoY % (needs PY Orders)

Net Cash Flow = Cash Received - Cash Paid
  |-- Cumulative Cash Flow
```

KPI measures are terminal -- they only reference one measure each and nothing references them.
