# Page 3: Freight & Logistics — Wireframe Specification

## Context

You are building an HTML wireframe of a Power BI financial dashboard page for **Crestline Distribution Group**, a mid-size building materials distributor in Texas. This is the Freight & Logistics page — analyzing shipping costs, carrier performance, and delivery reliability.

The company ships ~33,800 orders/year via 6 carriers (5 LTL carriers + company trucks) from 3 Texas warehouses (Dallas, Houston, San Antonio). Freight costs ~7.8% of revenue (~$6.1M/year). On-time delivery rate is ~82%.

## Instructions

1. Read the file `theme.css` in the parent directory (one level up from `specs/`).
2. Build a **single, self-contained HTML file** embedding the full `theme.css` in a `<style>` tag.
3. Use **Chart.js v4** from CDN: `https://cdn.jsdelivr.net/npm/chart.js`
4. Page is exactly **1280px wide** using `dashboard-page` class.
5. Write output to `page3-freight.html` in the parent directory.

## Page Structure

### 1. Header Bar
- CSS class: `page-header`
- Left: "Crestline Distribution Group" with subtitle "Financial Dashboards"
- Right: "Data through Dec 2025"

### 2. Navigation Tabs
- CSS class: `page-nav`
- 5 tabs: "Executive Summary", "Sales Analysis", "Freight & Logistics" (active), "Inventory", "Cash Flow"
- Link hrefs: `page1-executive.html`, `page2-sales.html`, `page3-freight.html`, `page4-inventory.html`, `page5-cashflow.html`

### 3. Slicer Row
- CSS class: `slicer-row`
- Four slicers:
  - "YEAR" → "2025"
  - "CARRIER" → "All"
  - "WAREHOUSE" → "All"
  - "DESTINATION" → "All States"

### 4. KPI Card Row
- CSS class: `kpi-row cols-6`

| # | Label | Value | Trend Text | Trend Class |
|---|-------|-------|-----------|-------------|
| 1 | FREIGHT COST | $6.10M | ▲ 12.1% YoY | negative |
| 2 | FREIGHT % REV | 7.8% | ▲ 0.4 pp | negative |
| 3 | AVG COST/SHIP | $181 | ▲ 6.8% | negative |
| 4 | ON-TIME RATE | 82.3% | ▼ 1.2 pp | negative |
| 5 | TOTAL SHIPMENTS | 33,742 | ▲ 5.2% | positive |
| 6 | AVG DAYS LATE | 2.4 | ▲ 0.3 days | negative |

Note: For freight metrics, increases in cost/lateness are negative (bad). More shipments is positive.

### 5. Charts — Row 1 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart A (left): "Monthly Freight Cost"
- Chart.js type: `bar`
- Chart title: "Monthly Freight Cost"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- One dataset:
  - Label: "2025"
  - Data (thousands): [420, 440, 480, 510, 540, 520, 570, 620, 590, 540, 490, 500]
  - backgroundColor: `#E74C3C`
  - borderRadius: 2
- Y-axis: ticks with callback: `'$' + value/1000 + 'K'` — wait, the values are already in thousands, so format as `'$' + value + 'K'`
- Add a second dataset as a line overlay:
  - Label: "2024"
  - type: `line`
  - Data (thousands): [370, 390, 425, 450, 480, 460, 505, 550, 525, 480, 435, 445]
  - borderColor: `#ADB5BD`
  - borderDash: [5,5]
  - borderWidth: 1.5
  - tension: 0.3
  - pointRadius: 0
  - fill: false
- Legend at top

#### Chart B (right): "Freight Cost by Carrier"
- Chart.js type: `bar` (horizontal — `indexAxis: 'y'`)
- Chart title: "Freight Cost by Carrier"
- Labels: ["XPO Logistics", "Old Dominion", "FedEx Freight", "ABF Freight", "Estes Express", "Company Trucks"]
- One dataset:
  - Data (millions): [1.52, 1.38, 1.22, 0.95, 0.68, 0.35]
  - backgroundColor: [`#2E86C1`, `#E74C3C`, `#27AE60`, `#F39C12`, `#8E44AD`, `#E67E22`]
  - borderRadius: 3
  - barThickness: 22
- X-axis: ticks formatted as "$X.XM"
- No legend

### 6. Charts — Row 2 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart C (left): "On-Time vs Late Deliveries by Month"
- Chart.js type: `bar` (stacked)
- Chart title: "On-Time vs Late Deliveries by Month"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets (stacked):
  - **On-Time** (color `#27AE60`, borderRadius on top only):
    Data: [2280, 2340, 2380, 2310, 2390, 2350, 2420, 2460, 2400, 2370, 2320, 2290]
  - **Late** (color `#E74C3C`):
    Data: [520, 490, 480, 510, 500, 490, 530, 540, 520, 510, 490, 480]
- Stacking: set `scales.x.stacked = true` and `scales.y.stacked = true`
- Y-axis: plain number format
- Legend at top

#### Chart D (right): "Freight as % of Revenue — Trend"
- Chart.js type: `line`
- Chart title: "Freight as % of Revenue — Trend"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets:
  - **2025** (solid line, color `#E74C3C`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [8.1, 7.9, 8.0, 8.0, 7.9, 8.0, 7.9, 7.9, 8.0, 7.9, 7.9, 7.9]
  - **2024** (dashed, color `#ADB5BD`, borderDash [5,5], borderWidth 1.5, tension 0.3, pointRadius 0):
    Data: [7.6, 7.5, 7.6, 7.5, 7.5, 7.5, 7.5, 7.5, 7.5, 7.5, 7.4, 7.4]
- Y-axis: Min 6.5, Max 9.0, ticks appending "%"
- Legend at top

### 7. Charts — Row 3 (full width table)
- CSS class: `chart-row full`

#### Table E: "Carrier Performance Summary"
- `.chart-card` container with title "Carrier Performance Summary"
- HTML `<table>` with class `table-visual`
- Columns: Carrier | Shipments | Freight Cost | Avg Cost | On-Time % | Avg Days Late

| Carrier | Shipments | Freight Cost | Avg Cost | On-Time % | Avg Days Late |
|---------|-----------|-------------|----------|-----------|---------------|
| XPO Logistics | 8,210 | $1.52M | $185 | 80.1% | 2.6 |
| Old Dominion | 7,480 | $1.38M | $184 | 84.2% | 2.1 |
| FedEx Freight | 6,720 | $1.22M | $182 | 83.5% | 2.2 |
| ABF Freight | 5,180 | $0.95M | $183 | 81.8% | 2.5 |
| Estes Express | 3,650 | $0.68M | $186 | 79.6% | 2.8 |
| Company Trucks | 2,502 | $0.35M | $140 | 91.2% | 1.1 |

- Numeric columns: `.number` class
- On-Time %: color green (`.positive`) if >= 85%, red (`.negative`) if < 80%, default otherwise
- Company Trucks On-Time: green. Estes Express On-Time: red.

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
- [ ] 4 charts + 1 table rendering correctly
- [ ] Navigation with "Freight & Logistics" active
- [ ] Written to `page3-freight.html` in parent directory
