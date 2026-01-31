# Data Schema Reference

This document defines every table, column, data type, and relationship in the semantic model. Any data source that provides tables matching these schemas will work with the dashboards.

---

## Dimension Tables

Dimension tables contain reference data that changes infrequently. They are the "lookup" tables that fact tables point to.

### Customers

~280 B2B customers across 6 segments.

| Column | Type | Description |
|--------|------|-------------|
| CustomerID | Text | Primary key. Format: `CUST-001` |
| CustomerName | Text | Business name |
| Segment | Text | One of: General Contractors, Specialty Contractors, Retail/Hardware Stores, Facilities Management, Government/Institutional, Small Accounts |
| City | Text | City |
| State | Text | State abbreviation |
| Country | Text | Always "US" in test data |
| PaymentTermsDays | Integer | Standard payment terms (15, 30, 45, or 60) |
| CreditLimit | Decimal | Credit limit in dollars |

**Relationships**: Customers -> SalesOrders (active, via CustomerID), Customers -> PaymentsReceived (inactive, via CustomerID)

---

### Products

~160 SKUs across 6 product categories.

| Column | Type | Description |
|--------|------|-------------|
| ProductID | Text | Primary key. Format: `EL-001`, `PL-001`, `HV-001`, etc. |
| ProductName | Text | Descriptive product name |
| Category | Text | One of: Electrical Supplies, Plumbing Materials, HVAC Components, Safety Equipment, Fasteners & Hardware, Lighting |
| UnitCost | Decimal | Base cost per unit (before inflation) |
| UnitPrice | Decimal | Base selling price per unit (before inflation) |
| Weight | Decimal | Weight in pounds |
| IsActive | Boolean | Whether the product is currently sold |

**Relationships**: Products -> SalesOrderLines, Products -> PurchaseOrderLines, Products -> InventorySnapshots (all via ProductID)

**Note**: UnitCost and UnitPrice in this table are base values. The actual cost/price on transaction lines includes inflation multipliers applied during data generation.

---

### Vendors

45 suppliers across 3 tiers.

| Column | Type | Description |
|--------|------|-------------|
| VendorID | Text | Primary key. Format: `VND-01` |
| VendorName | Text | Vendor/manufacturer name |
| Tier | Text | One of: Strategic, Preferred, Standard |
| PaymentTermsDays | Integer | Standard payment terms (30 or 45) |
| LeadTimeDays | Integer | Average fulfillment lead time |
| EarlyPayDiscount | Decimal | Early payment discount rate (0.02 for 2%, or 0 if none) |
| EarlyPayDays | Integer | Days to pay to receive discount (10) or 0 if no discount |

**Relationships**: Vendors -> PurchaseOrders (active, via VendorID), Vendors -> PaymentsMade (inactive, via VendorID)

**Note**: Only 3 vendors offer early payment discounts (2/10 Net 30).

---

### Warehouses

3 distribution centers in Texas.

| Column | Type | Description |
|--------|------|-------------|
| WarehouseID | Text | Primary key. Format: `DAL-01`, `HOU-01`, `SAT-01` |
| WarehouseName | Text | Full name (e.g., "Dallas Distribution Center") |
| City | Text | City |
| State | Text | State (all TX) |
| Capacity | Integer | Maximum storage units |

**Relationships**: Warehouses -> SalesOrders, Warehouses -> Shipments, Warehouses -> PurchaseOrders, Warehouses -> InventorySnapshots (all via WarehouseID)

**Note**: SAT-01 (San Antonio) opened June 2024. There are zero records referencing SAT-01 before that date.

---

### Carriers

6 freight carriers (5 LTL + 1 local fleet).

| Column | Type | Description |
|--------|------|-------------|
| CarrierID | Text | Primary key. Format: `CR-001` |
| CarrierName | Text | Carrier name |
| ServiceType | Text | "LTL" or "Local" |

**Relationships**: Carriers -> Shipments (via CarrierID)

---

## Fact Tables

Fact tables contain transactional data -- events that happened at a point in time. They are typically large and grow over time.

### SalesOrders

~34,500 sales order headers across 2023-2025.

| Column | Type | Description |
|--------|------|-------------|
| OrderID | Text | Primary key. Format: `SO-2023-00001` |
| OrderDate | Date | Date the order was placed |
| CustomerID | Text | FK -> Customers |
| WarehouseID | Text | FK -> Warehouses (fulfilling warehouse) |
| OrderTotal | Decimal | Sum of all line totals on this order |
| Status | Text | "Closed" (fulfilled) or "Cancelled" (~2% of orders) |

**Relationships**: SalesOrders -> Customers, SalesOrders -> Warehouses, SalesOrders -> DateTable (OrderDate, active). Also referenced by SalesOrderLines, Shipments, and PaymentsReceived.

---

### SalesOrderLines

~150,000 line items across all sales orders.

| Column | Type | Description |
|--------|------|-------------|
| LineID | Text | Primary key. Format: `SOL-2023-000001` |
| OrderID | Text | FK -> SalesOrders |
| ProductID | Text | FK -> Products |
| Quantity | Integer | Units ordered |
| UnitPrice | Decimal | Selling price per unit (includes price inflation) |
| UnitCost | Decimal | Cost per unit at time of sale (includes cost inflation) |
| Discount | Decimal | Discount percentage (0.00 to 0.15) |
| LineTotal | Decimal | Quantity * UnitPrice * (1 - Discount) |

**Relationships**: SalesOrderLines -> SalesOrders (via OrderID), SalesOrderLines -> Products (via ProductID)

**Important**: The `UnitCost` column enables margin analysis at the line level. COGS is calculated as `Quantity * UnitCost`. Gross Profit = LineTotal - (Quantity * UnitCost).

---

### PurchaseOrders

~12,900 purchase order headers.

| Column | Type | Description |
|--------|------|-------------|
| POID | Text | Primary key. Format: `PO-2023-00001` |
| PODate | Date | Date the PO was placed |
| VendorID | Text | FK -> Vendors |
| WarehouseID | Text | FK -> Warehouses (receiving warehouse) |
| POTotal | Decimal | Sum of all line totals |
| Status | Text | "Closed" (received) or "Cancelled" |

**Relationships**: PurchaseOrders -> Vendors, PurchaseOrders -> Warehouses, PurchaseOrders -> DateTable (PODate, inactive). Referenced by PurchaseOrderLines and PaymentsMade.

---

### PurchaseOrderLines

~50,000 purchase order line items.

| Column | Type | Description |
|--------|------|-------------|
| LineID | Text | Primary key. Format: `POL-2023-000001` |
| POID | Text | FK -> PurchaseOrders |
| ProductID | Text | FK -> Products |
| Quantity | Integer | Units ordered |
| UnitCost | Decimal | Cost per unit (includes cost inflation) |
| LineTotal | Decimal | Quantity * UnitCost |

**Relationships**: PurchaseOrderLines -> PurchaseOrders (via POID), PurchaseOrderLines -> Products (via ProductID)

---

### Shipments

~33,800 shipments (one per non-cancelled sales order).

| Column | Type | Description |
|--------|------|-------------|
| ShipmentID | Text | Primary key. Format: `SH-2023-00001` |
| OrderID | Text | FK -> SalesOrders |
| CarrierID | Text | FK -> Carriers |
| WarehouseID | Text | FK -> Warehouses (origin) |
| ShipDate | Date | Date shipped |
| DeliveryDate | Date | Date delivered |
| PromisedDate | Date | Promised delivery date |
| FreightCost | Decimal | Shipping cost in dollars |
| TotalWeight | Decimal | Total shipment weight in pounds |
| DestinationState | Text | Delivery state abbreviation |

**Relationships**: Shipments -> SalesOrders (via OrderID), Shipments -> Carriers (via CarrierID), Shipments -> Warehouses (via WarehouseID), Shipments -> DateTable (ShipDate, inactive; DeliveryDate, inactive)

**Note**: On-time delivery is determined by comparing DeliveryDate to PromisedDate.

---

### PaymentsReceived

~33,000 customer payment records.

| Column | Type | Description |
|--------|------|-------------|
| PaymentID | Text | Primary key. Format: `PR-2023-00001` |
| PaymentDate | Date | Date payment was received |
| CustomerID | Text | FK -> Customers |
| OrderID | Text | FK -> SalesOrders (invoice reference) |
| Amount | Decimal | Payment amount |

**Relationships**: PaymentsReceived -> SalesOrders (via OrderID, active), PaymentsReceived -> Customers (via CustomerID, inactive), PaymentsReceived -> DateTable (PaymentDate, inactive)

**Note**: Orders with no matching payment record represent bad debt. Slow-paying customers (~20) have payment dates 15-90 days later than normal.

---

### PaymentsMade

~12,600 vendor payment records.

| Column | Type | Description |
|--------|------|-------------|
| PaymentID | Text | Primary key. Format: `PM-2023-00001` |
| PaymentDate | Date | Date payment was made |
| VendorID | Text | FK -> Vendors |
| POID | Text | FK -> PurchaseOrders (invoice reference) |
| Amount | Decimal | Payment amount |
| DiscountTaken | Decimal | Early payment discount captured (dollars) |

**Relationships**: PaymentsMade -> PurchaseOrders (via POID, active), PaymentsMade -> Vendors (via VendorID, inactive), PaymentsMade -> DateTable (PaymentDate, inactive)

**Note**: DiscountTaken > 0 only for vendors offering early pay discounts (2/10 Net 30) when payment was made within the discount window.

---

### InventorySnapshots

~16,000 monthly end-of-month inventory snapshots.

| Column | Type | Description |
|--------|------|-------------|
| SnapshotDate | Date | End-of-month date |
| ProductID | Text | FK -> Products |
| WarehouseID | Text | FK -> Warehouses |
| QuantityOnHand | Integer | Units in stock |
| UnitCost | Decimal | Cost per unit at time of snapshot |
| TotalValue | Decimal | QuantityOnHand * UnitCost |

**Relationships**: InventorySnapshots -> Products (via ProductID), InventorySnapshots -> Warehouses (via WarehouseID), InventorySnapshots -> DateTable (SnapshotDate, inactive)

**Note**: The composite key is (SnapshotDate, ProductID, WarehouseID). QuantityOnHand = 0 represents a stockout event. Snapshots are monthly (end of each month).

---

## DateTable (Calculated)

A DAX-generated calendar dimension covering January 1, 2023 through December 31, 2025.

| Column | Type | Description |
|--------|------|-------------|
| Date | Date | One row per day (1,096 rows total) |
| Year | Integer | 2023, 2024, or 2025 |
| QuarterNumber | Integer | 1-4 |
| YearQuarterNumber | Integer | Sortable format: 20231, 20232, etc. |
| YearQuarter | Text | Display format: "2023-Q1", "2024-Q3", etc. |
| MonthNumber | Integer | 1-12 |
| YearMonthNumber | Integer | Sortable format: 202301, 202412, etc. |
| YearMonth | Text | Display format: "2023-01", "2024-12", etc. |
| MonthName | Text | Full name: "January", "February", etc. |
| MonthShort | Text | Three-letter: "Jan", "Feb", etc. |
| DayOfWeek | Integer | 1 (Monday) through 7 (Sunday) |
| DayName | Text | Full name: "Monday", "Tuesday", etc. |
| IsWeekend | Boolean | TRUE for Saturday/Sunday |
| WeekNumber | Integer | ISO week number |

**Active relationship**: DateTable.Date -> SalesOrders.OrderDate

**Inactive relationships** (activated via USERELATIONSHIP in DAX):
- DateTable.Date -> PurchaseOrders.PODate
- DateTable.Date -> Shipments.ShipDate
- DateTable.Date -> Shipments.DeliveryDate
- DateTable.Date -> PaymentsReceived.PaymentDate
- DateTable.Date -> PaymentsMade.PaymentDate
- DateTable.Date -> InventorySnapshots.SnapshotDate

---

## Relationship Summary

### Active Relationships (15)

| From Table | From Column | To Table | To Column |
|-----------|-------------|----------|-----------|
| SalesOrders | CustomerID | Customers | CustomerID |
| SalesOrders | OrderDate | DateTable | Date |
| SalesOrderLines | OrderID | SalesOrders | OrderID |
| SalesOrderLines | ProductID | Products | ProductID |
| Shipments | OrderID | SalesOrders | OrderID |
| Shipments | CarrierID | Carriers | CarrierID |
| Shipments | WarehouseID | Warehouses | WarehouseID |
| PaymentsReceived | OrderID | SalesOrders | OrderID |
| PurchaseOrders | VendorID | Vendors | VendorID |
| PurchaseOrders | WarehouseID | Warehouses | WarehouseID |
| PurchaseOrderLines | POID | PurchaseOrders | POID |
| PurchaseOrderLines | ProductID | Products | ProductID |
| PaymentsMade | POID | PurchaseOrders | POID |
| InventorySnapshots | ProductID | Products | ProductID |
| InventorySnapshots | WarehouseID | Warehouses | WarehouseID |

### Inactive Relationships (9)

These are activated in DAX using `USERELATIONSHIP()`.

| From Table | From Column | To Table | To Column | Why Inactive |
|-----------|-------------|----------|-----------|--------------|
| PaymentsReceived | CustomerID | Customers | CustomerID | SalesOrders already connects to Customers |
| PaymentsMade | VendorID | Vendors | VendorID | PurchaseOrders already connects to Vendors |
| PurchaseOrders | PODate | DateTable | Date | Only one date relationship can be active |
| Shipments | ShipDate | DateTable | Date | Only one date relationship can be active |
| Shipments | DeliveryDate | DateTable | Date | Only one date relationship can be active |
| PaymentsReceived | PaymentDate | DateTable | Date | Only one date relationship can be active |
| PaymentsMade | PaymentDate | DateTable | Date | Only one date relationship can be active |
| InventorySnapshots | SnapshotDate | DateTable | Date | Only one date relationship can be active |
| Shipments | PromisedDate | LocalDateTable | Date | Auto-generated by Power BI |

---

## Relationship Diagram

```
                                DateTable
                                   |
                            (OrderDate-active)
                            (other dates-inactive)
                                   |
Customers ----(1:M)----> SalesOrders ----(1:M)----> SalesOrderLines <----(M:1)---- Products
   ^                         |    |                                                    |
   |                         |    +---------(1:M)---------> Shipments <---(M:1)--- Carriers
   |                         |                                 |
   |(inactive)               +---------(1:M)--------> PaymentsReceived
   |                                                           |
   +-----------------------------------------------------------+
                                                          (CustomerID)

Vendors ----(1:M)----> PurchaseOrders ----(1:M)----> PurchaseOrderLines <--(M:1)-- Products
   ^                       |    |
   |                       |    +-------(M:1)-------> Warehouses
   |(inactive)             |
   |                       +---------(1:M)--------> PaymentsMade
   +-----------------------------------------------------+
                                                    (VendorID)

Products ----(1:M)----> InventorySnapshots <----(M:1)---- Warehouses
```

All relationships are many-to-one (from fact to dimension), following the star schema pattern.
