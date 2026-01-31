# Page 2: Sales Analysis — Wireframe Specification

## Context

You are building an HTML wireframe of a Power BI financial dashboard page for **Crestline Distribution Group**, a mid-size building materials distributor in Texas. This is the Sales Analysis page — a detailed breakdown of sales performance by time, product, customer, and geography.

The company has ~$78M annual revenue (2025), ~12,500 orders/year, average order value ~$6,260, ~150,000 line items, and a ~2% cancellation rate.

## Instructions

1. Read the file `theme.css` in the parent directory (one level up from `specs/`).
2. Build a **single, self-contained HTML file** that embeds the full contents of `theme.css` in a `<style>` tag in the `<head>`.
3. Use **Chart.js v4** from CDN: `https://cdn.jsdelivr.net/npm/chart.js`
4. The page should be exactly **1280px wide**. Use the class `dashboard-page` from the theme.
5. Write the output file to `page2-sales.html` in the parent directory (one level up from `specs/`).

## Page Structure (top to bottom)

### 1. Header Bar
- CSS class: `page-header`
- Left: Title "Crestline Distribution Group" with subtitle "Financial Dashboards"
- Right: Text "Data through Dec 2025"

### 2. Navigation Tabs
- CSS class: `page-nav`
- 5 tabs as `<a>` links: "Executive Summary", "Sales Analysis" (active), "Freight & Logistics", "Inventory", "Cash Flow"
- Link hrefs: `page1-executive.html`, `page2-sales.html`, `page3-freight.html`, `page4-inventory.html`, `page5-cashflow.html`

### 3. Slicer Row
- CSS class: `slicer-row`
- Four slicers:
  - "YEAR" → "2025"
  - "CATEGORY" → "All"
  - "SEGMENT" → "All"
  - "WAREHOUSE" → "All"

### 4. KPI Card Row
- CSS class: `kpi-row cols-6`
- Six KPI cards:

| # | Label | Value | Trend Text | Trend Class |
|---|-------|-------|-----------|-------------|
| 1 | REVENUE | $78.2M | ▲ 8.6% YoY | positive |
| 2 | ORDERS | 12,482 | ▲ 5.9% YoY | positive |
| 3 | AVG ORDER VALUE | $6,264 | ▲ 2.5% | positive |
| 4 | UNITS SOLD | 148,320 | ▲ 4.1% | positive |
| 5 | CANCEL RATE | 2.1% | ▼ 0.2 pp | positive |
| 6 | AVG LINES/ORDER | 4.2 | — flat | neutral |

Note: Cancel rate going DOWN is positive (good).

### 5. Charts — Row 1 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart A (left): "Monthly Revenue — YoY Comparison"
- Chart.js type: `bar`
- Chart title: "Monthly Revenue — YoY Comparison"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets:
  - **2024** (bar, color `#ADB5BD`, borderRadius 2, barPercentage 0.7):
    Data: [4.8, 5.1, 5.5, 5.8, 6.2, 5.9, 6.6, 7.1, 6.8, 6.3, 5.7, 5.8]
  - **2025** (bar, color `#2E86C1`, borderRadius 2, barPercentage 0.7):
    Data: [5.2, 5.6, 6.0, 6.4, 6.8, 6.5, 7.2, 7.8, 7.4, 6.8, 6.2, 6.3]
- Y-axis: ticks with callback prepending "$" and appending "M"
- Legend at top, `usePointStyle: true`, font size 11

#### Chart B (right): "Revenue by Product Category"
- Chart.js type: `bar` (vertical)
- Chart title: "Revenue by Product Category"
- Labels: ["Electrical", "Plumbing", "HVAC", "Safety", "Fasteners", "Lighting"]
- Two datasets:
  - **2024** (bar, color `#ADB5BD`, borderRadius 2):
    Data: [16.8, 14.3, 13.0, 11.4, 9.9, 6.6]
  - **2025** (bar, color `#2E86C1`, borderRadius 2):
    Data: [18.2, 15.6, 14.1, 12.4, 10.8, 7.1]
- Y-axis: ticks with "$" prefix and "M" suffix
- Legend at top

### 6. Charts — Row 2 (two charts, 60-40 split)
- CSS class: `chart-row split-60-40`

#### Chart C (left, wider): "Top 10 Customers by Revenue"
- Chart.js type: `bar` (horizontal — `indexAxis: 'y'`)
- Chart title: "Top 10 Customers by Revenue"
- Labels (fake but realistic company names): ["Metro Builders Inc", "Summit Construction", "Lone Star Plumbing", "DFW Facilities Group", "Capital Electric Co", "Gulf Coast Contractors", "Hill Country Hardware", "Precision HVAC Supply", "Alliance Building Svcs", "Texas Pro Maintenance"]
- One dataset:
  - Data (in millions): [3.8, 3.2, 2.9, 2.6, 2.4, 2.1, 1.9, 1.7, 1.5, 1.4]
  - backgroundColor: `#2E86C1`
  - borderRadius: 3
  - barThickness: 20
- X-axis: ticks with "$" prefix and "M" suffix
- No legend

#### Chart D (right, narrower): "Revenue by Warehouse"
- Chart.js type: `doughnut`
- Chart title: "Revenue by Warehouse"
- Labels: ["Dallas (DAL-01)", "Houston (HOU-01)", "San Antonio (SAT-01)"]
- Data: [37.5, 25.0, 15.7]
- backgroundColor: [`#2E86C1`, `#27AE60`, `#F39C12`]
- Options: `cutout: '55%'`, legend position right, font size 10, `usePointStyle: true`

### 7. Charts — Row 3 (full width table)
- CSS class: `chart-row full`

#### Table E: "Revenue by Customer Segment"
- Use `.chart-card` container with chart title "Revenue by Customer Segment"
- Inside, use an HTML `<table>` with class `table-visual`
- Columns: Segment | Orders | Revenue | Avg Order | Margin % | YoY %
- Data rows:

| Segment | Orders | Revenue | Avg Order | Margin % | YoY % |
|---------|--------|---------|-----------|----------|-------|
| General Contractors | 3,870 | $25.0M | $6,460 | 26.8% | +9.2% |
| Specialty Contractors | 2,870 | $18.8M | $6,550 | 27.4% | +8.1% |
| Retail/Hardware Stores | 2,120 | $14.1M | $6,650 | 28.2% | +7.5% |
| Facilities Management | 1,620 | $10.2M | $6,300 | 26.5% | +10.3% |
| Govt/Institutional | 1,250 | $6.3M | $5,040 | 25.8% | +6.2% |
| Small Accounts | 752 | $3.8M | $5,050 | 24.9% | +5.8% |

- Revenue column: use `.number` class
- YoY % column: use `.number .positive` class (all positive values get green text)

## Chart.js Global Defaults

```javascript
Chart.defaults.font.family = "'Segoe UI', -apple-system, sans-serif";
Chart.defaults.font.size = 11;
Chart.defaults.color = '#6C757D';
Chart.defaults.plugins.tooltip.backgroundColor = '#2C3E50';
Chart.defaults.plugins.tooltip.titleFont = { size: 12, weight: '600' };
Chart.defaults.plugins.tooltip.bodyFont = { size: 11 };
Chart.defaults.plugins.tooltip.padding = 10;
Chart.defaults.plugins.tooltip.cornerRadius = 4;
Chart.defaults.scale.grid = { color: '#E5E8EC' };
Chart.defaults.scale.border = { display: false };
```

## Final Checklist
- [ ] Self-contained HTML (embedded CSS + CDN Chart.js)
- [ ] 1280px page width
- [ ] 6 KPI cards with values and trends
- [ ] 4 charts + 1 table render correctly
- [ ] Navigation links to all 5 pages
- [ ] Written to `page2-sales.html` in parent directory
