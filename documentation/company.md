# Company Profile — Test Data Specification

This document defines the fake company used to generate test data. The dashboards themselves are built to be **data-source agnostic** — any company with the same data schema can plug in their own data and the dashboards work.

This file exists solely to drive realistic test data generation. Nothing here is hardcoded into the dashboards.

---

## Test Company

| Detail | Value |
|---|---|
| **Name** | Crestline Distribution Group, LLC |
| **Industry** | Wholesale Distribution — Building & Industrial Supplies |
| **Business Model** | B2B |
| **Location** | Dallas, TX |
| **Data Range** | January 2023 – December 2025 (3 full years) |

---

## Financial Targets

These numbers guide the data generator to produce realistic volumes and values.

### Revenue & Margins

| Year | Revenue | Gross Margin | Growth |
|---|---|---|---|
| 2023 | ~$62M | 28.5% | — |
| 2024 | ~$72M | 27.8% | ~15% |
| 2025 | ~$78M | 27.2% | ~9% |

### Order Volume

| Year | Sales Orders | Avg Order Value | Avg Lines/Order |
|---|---|---|---|
| 2023 | ~10,200 | ~$6,100 | ~4 |
| 2024 | ~11,800 | ~$6,100 | ~4 |
| 2025 | ~12,500 | ~$6,300 | ~4-5 |

### Purchase Orders

| Year | POs | Avg PO Value |
|---|---|---|
| 2023 | ~3,800 | ~$11,800 |
| 2024 | ~4,400 | ~$11,700 |
| 2025 | ~4,700 | ~$12,000 |

---

## Entities

### Product Categories (6)

| Category | SKU Count | Avg Unit Cost | Avg Sell Price | Avg Margin | Avg Weight (lbs) | Trend |
|---|---|---|---|---|---|---|
| Electrical Supplies | 30 | $18 | $26 | 30.8% | 2.5 | Steady |
| Plumbing Materials | 28 | $22 | $31 | 29.0% | 6.0 | Steady |
| HVAC Components | 24 | $85 | $118 | 28.0% | 12.0 | Strong growth |
| Safety Equipment | 26 | $15 | $22 | 31.8% | 1.5 | Declining |
| Fasteners & Hardware | 30 | $8 | $12 | 33.3% | 3.0 | Steady |
| Lighting | 22 | $35 | $48 | 27.1% | 4.0 | Declining |

### Customer Segments (6)

| Segment | Count | % of Revenue | Avg Order | Payment Terms |
|---|---|---|---|---|
| General Contractors | 45 | 35% | $4,200 | Net 30 |
| Specialty Contractors | 65 | 25% | $2,800 | Net 30 |
| Retail/Hardware Stores | 40 | 18% | $3,500 | Net 45 |
| Facilities Management | 35 | 12% | $1,800 | Net 30 |
| Government/Institutional | 15 | 6% | $5,500 | Net 60 |
| Small Accounts | 80 | 4% | $600 | Net 15 / COD |

~280 total customers. Top 10 = ~30% of revenue. ~20 chronically slow payers.

### Geographic Mix

Texas 52%, Oklahoma 11%, Louisiana 10%, Arkansas 8%, New Mexico 7%, Other (MS, AL, TN, GA) 12%.

### Vendors (45)

| Tier | Count | % of Purchases | Terms | Lead Time |
|---|---|---|---|---|
| Strategic | 8 | 55% | Net 45 | 7-14 days |
| Preferred | 15 | 30% | Net 30 | 5-10 days |
| Standard | 22 | 15% | Net 30 | 3-7 days |

3 vendors offer early payment discounts (2/10 Net 30).

### Warehouses (3)

| Code | City | Opened | % of Shipments |
|---|---|---|---|
| DAL-01 | Dallas, TX | 2011 | 48% |
| HOU-01 | Houston, TX | 2016 | 32% |
| SAT-01 | San Antonio, TX | June 2024 | 20% |

SAT-01 has zero activity before June 2024, ramps up through late 2024.

### Freight Carriers (6)

| Carrier | Type | Avg Cost/Shipment | On-Time % | % of Shipments |
|---|---|---|---|---|
| ABF Freight | LTL | $285 | 94% | 28% |
| Old Dominion | LTL | $310 | 96% | 22% |
| XPO Logistics | LTL | $265 | 91% | 18% |
| FedEx Freight | LTL | $340 | 95% | 12% |
| Estes Express | LTL | $255 | 89% | 10% |
| Company Trucks | Local | $85 | 98% | 10% |

Freight costs trending up: 5.6% of revenue (2023) → 6.0% (2024) → 6.4% (2025).

---

## Built-In Data Stories

These are intentional trends baked into the test data. They exist to make the dashboards show something meaningful rather than flat noise.

1. Revenue growing but margins compressing
2. Freight costs rising faster than revenue
3. HVAC is the growth category, Lighting is declining
4. New warehouse opened mid-2024 (step-change in data)
5. Inventory turnover declining (carrying more stock)
6. Cash conversion cycle lengthening (48 → 55 days over 3 years)
7. Bad debt increasing ($142K → $205K)
8. Early payment discounts being missed more often
9. Seasonal pattern — Q3 strongest, Q1 weakest
10. Customer concentration — top 10 = ~30% of revenue

---

## AR/AP Targets

### Accounts Receivable

| Metric | 2023 | 2024 | 2025 |
|---|---|---|---|
| Avg AR Balance | $5.8M | $6.9M | $7.6M |
| DSO | 34 days | 35 days | 35 days |
| Bad Debt | $142K | $178K | $205K |

Typical aging: 52% current, 25% 1-30, 12% 31-60, 7% 61-90, 4% 90+.

### Accounts Payable

| Metric | 2023 | 2024 | 2025 |
|---|---|---|---|
| Avg AP Balance | $4.1M | $4.8M | $5.2M |
| DPO | 32 days | 34 days | 35 days |

### Cash Flow

| Metric | 2023 | 2024 | 2025 |
|---|---|---|---|
| Cash Conversion Cycle | 48 days | 52 days | 55 days |
| Avg Cash Balance | $2.1M | $1.8M | $1.5M |

### Inventory

| Metric | 2023 | 2024 | 2025 |
|---|---|---|---|
| Avg Inventory Value | $8.2M | $9.8M | $10.5M |
| Inventory Turnover | 5.5x | 5.1x | 5.0x |
| Slow-Moving SKUs (90+ days) | 12 | 18 | 22 |
| Stockout Events | 85 | 110 | 95 |
