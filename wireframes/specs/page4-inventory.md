# Page 4: Inventory Management — Wireframe Specification

## Context

You are building an HTML wireframe of a Power BI financial dashboard page for **Crestline Distribution Group**, a mid-size building materials distributor in Texas. This is the Inventory Management page — tracking stock levels, turnover, and supply chain health.

The company carries ~160 SKUs across 6 product categories in 3 Texas warehouses. Monthly inventory snapshots track quantity on hand and value. Target inventory turnover is 5-6x. Some SKUs are slow-moving (qty <= 3) or stocked out (qty = 0).

## Instructions

1. Read the file `theme.css` in the parent directory (one level up from `specs/`).
2. Build a **single, self-contained HTML file** embedding the full `theme.css` in a `<style>` tag.
3. Use **Chart.js v4** from CDN: `https://cdn.jsdelivr.net/npm/chart.js`
4. Page is exactly **1280px wide** using `dashboard-page` class.
5. Write output to `page4-inventory.html` in the parent directory.

## Page Structure

### 1. Header Bar
- CSS class: `page-header`
- Left: "Crestline Distribution Group" with subtitle "Financial Dashboards"
- Right: "Data through Dec 2025"

### 2. Navigation Tabs
- CSS class: `page-nav`
- 5 tabs: "Executive Summary", "Sales Analysis", "Freight & Logistics", "Inventory" (active), "Cash Flow"
- Link hrefs: `page1-executive.html`, `page2-sales.html`, `page3-freight.html`, `page4-inventory.html`, `page5-cashflow.html`

### 3. Slicer Row
- CSS class: `slicer-row`
- Three slicers:
  - "SNAPSHOT" → "Dec 2025"
  - "CATEGORY" → "All"
  - "WAREHOUSE" → "All"

### 4. KPI Card Row
- CSS class: `kpi-row cols-6`

| # | Label | Value | Trend Text | Trend Class |
|---|-------|-------|-----------|-------------|
| 1 | INVENTORY VALUE | $4.8M | ▲ 3.2% | neutral |
| 2 | UNITS ON HAND | 42,150 | ▲ 1.8% | neutral |
| 3 | TURNOVER | 5.2x | ▼ 0.3x | negative |
| 4 | DAYS OF SUPPLY | 70 days | ▲ 4 days | negative |
| 5 | SLOW-MOVING SKUs | 18 | ▲ 3 SKUs | negative |
| 6 | STOCKOUT SKUs | 5 | ▲ 2 SKUs | negative |

Note: Higher inventory value is neutral (contextual). Lower turnover, more days of supply, and more slow-moving/stockout SKUs are all negative.

### 5. Charts — Row 1 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart A (left): "Inventory Value Over Time"
- Chart.js type: `line` with fill (area chart)
- Chart title: "Inventory Value Over Time"
- X-axis labels (36 months): ["Jan 23", "Apr 23", "Jul 23", "Oct 23", "Jan 24", "Apr 24", "Jul 24", "Oct 24", "Jan 25", "Apr 25", "Jul 25", "Oct 25"]
  - NOTE: Use quarterly labels for readability (12 points, not 36)
- One dataset:
  - Label: "Inventory Value"
  - Data (millions): [3.6, 3.7, 3.5, 3.8, 3.9, 4.0, 3.8, 4.1, 4.3, 4.5, 4.4, 4.8]
  - borderColor: `#2E86C1`
  - backgroundColor: `rgba(46,134,193,0.12)`
  - fill: true
  - borderWidth: 2.5
  - tension: 0.3
  - pointRadius: 3
  - pointBackgroundColor: `#2E86C1`
- Y-axis: Min 3, Max 6, ticks formatted as "$X.XM"
- No legend (single dataset)

#### Chart B (right): "Inventory Turnover by Category"
- Chart.js type: `bar` (vertical)
- Chart title: "Inventory Turnover by Category"
- Labels: ["Electrical", "Plumbing", "HVAC", "Safety", "Fasteners", "Lighting"]
- One dataset:
  - Data: [6.1, 5.8, 4.9, 5.3, 4.2, 3.8]
  - backgroundColor: Use conditional colors — bars above 5.0 get `#27AE60`, between 4.0 and 5.0 get `#F39C12`, below 4.0 get `#E74C3C`
  - So: [`#27AE60`, `#27AE60`, `#F39C12`, `#27AE60`, `#F39C12`, `#E74C3C`]
  - borderRadius: 3
- Y-axis: Min 0, Max 8, ticks appending "x"
- No legend
- Add a horizontal annotation line at y=5.0 (use a custom plugin or just draw a dashed line via CSS). If too complex, skip the line and just use the color coding.

### 6. Charts — Row 2 (two charts, 60-40 split)
- CSS class: `chart-row split-60-40`

#### Chart C (left, wider): "Top 10 Products by Inventory Value"
- Chart.js type: `bar` (horizontal — `indexAxis: 'y'`)
- Chart title: "Top 10 Products by Inventory Value"
- Labels (realistic product names): ["Industrial Circuit Breakers", "Copper Pipe 1-inch", "Commercial HVAC Filters", "LED Panel Lights 4ft", "Safety Harness Kits", "PVC Conduit Bundle", "Stainless Steel Bolts", "Emergency Exit Signs", "Wire Nuts Assorted", "Duct Insulation Wrap"]
- One dataset:
  - Data (thousands): [285, 248, 215, 192, 178, 165, 142, 128, 118, 105]
  - backgroundColor: `#2E86C1`
  - borderRadius: 3
  - barThickness: 20
- X-axis: ticks formatted as "$XXXk"
- No legend

#### Chart D (right, narrower): "Inventory by Warehouse"
- Chart.js type: `doughnut`
- Chart title: "Inventory Value by Warehouse"
- Labels: ["Dallas (DAL-01)", "Houston (HOU-01)", "San Antonio (SAT-01)"]
- Data: [2.30, 1.54, 0.96]
- backgroundColor: [`#2E86C1`, `#27AE60`, `#F39C12`]
- Options: `cutout: '55%'`, legend right, font size 10, usePointStyle true

### 7. Charts — Row 3 (full width table)
- CSS class: `chart-row full`

#### Table E: "Inventory Health by Category"
- `.chart-card` container with title "Inventory Health by Category"
- HTML `<table>` with class `table-visual`
- Columns: Category | Units | Value | Turnover | Days of Supply | Slow-Moving | Stockouts

| Category | Units | Value | Turnover | Days of Supply | Slow-Moving | Stockouts |
|----------|-------|-------|----------|----------------|-------------|-----------|
| Electrical Supplies | 9,450 | $1.12M | 6.1x | 60 | 2 | 0 |
| Plumbing Materials | 8,120 | $0.88M | 5.8x | 63 | 3 | 1 |
| HVAC Components | 7,680 | $0.92M | 4.9x | 74 | 4 | 1 |
| Safety Equipment | 6,900 | $0.72M | 5.3x | 69 | 3 | 1 |
| Fasteners & Hardware | 6,200 | $0.68M | 4.2x | 87 | 4 | 1 |
| Lighting | 3,800 | $0.48M | 3.8x | 96 | 2 | 1 |

- Numeric columns: `.number` class
- Turnover: green if >= 5.0, amber/default if 4.0-4.9, red if < 4.0
- Days of Supply: green if <= 65, default if 66-85, red if > 85
- Stockouts: red if > 0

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
- [ ] Self-contained HTML with embedded CSS
- [ ] 1280px page width
- [ ] 6 KPI cards with colored trends
- [ ] 4 charts + 1 table rendering
- [ ] Color-coded conditional formatting on turnover chart and table
- [ ] Navigation with "Inventory" active
- [ ] Written to `page4-inventory.html` in parent directory
