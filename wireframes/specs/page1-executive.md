# Page 1: Executive Summary — Wireframe Specification

## Context

You are building an HTML wireframe of a Power BI financial dashboard page for **Crestline Distribution Group**, a mid-size building materials distributor in Texas. This wireframe will be used as a visual guide to recreate the dashboard in Power BI Desktop.

The company has ~$78M annual revenue (2025), ~27% gross margin, ~12,500 orders/year, and ships via 6 carriers from 3 Texas warehouses.

## Instructions

1. Read the file `theme.css` in the parent directory (one level up from `specs/`).
2. Build a **single, self-contained HTML file** that embeds the full contents of `theme.css` in a `<style>` tag in the `<head>`.
3. Use **Chart.js v4** from CDN: `https://cdn.jsdelivr.net/npm/chart.js`
4. The page should be exactly **1280px wide** (simulating Power BI's canvas). Use the class `dashboard-page` from the theme.
5. Write the output file to `page1-executive.html` in the parent directory (one level up from `specs/`).

## Page Structure (top to bottom)

### 1. Header Bar
- CSS class: `page-header`
- Left: Title "Crestline Distribution Group" with subtitle "Financial Dashboards"
- Right: Text "Data through Dec 2025"

### 2. Navigation Tabs
- CSS class: `page-nav`
- 5 tabs as `<a>` links: "Executive Summary" (active), "Sales Analysis", "Freight & Logistics", "Inventory", "Cash Flow"
- Link hrefs: `page1-executive.html`, `page2-sales.html`, `page3-freight.html`, `page4-inventory.html`, `page5-cashflow.html`
- The "Executive Summary" tab gets class `active`

### 3. Slicer Row
- CSS class: `slicer-row`
- Three slicers (use the `.slicer` class from theme):
  - "YEAR" → "2025"
  - "WAREHOUSE" → "All"
  - "SEGMENT" → "All"
- Each slicer has: `.slicer-label`, `.slicer-value`, and a down-arrow character `▾` in `.slicer-arrow`

### 4. KPI Card Row
- CSS class: `kpi-row cols-6`
- Six KPI cards (use `.kpi-card` class from theme):

| # | Label | Value | Trend Text | Trend Class |
|---|-------|-------|-----------|-------------|
| 1 | REVENUE | $78.2M | ▲ 8.6% YoY | positive |
| 2 | GROSS MARGIN | 27.2% | ▼ 0.6 pp | negative |
| 3 | ORDERS | 12,482 | ▲ 5.9% YoY | positive |
| 4 | FREIGHT % REV | 7.8% | ▲ 0.4 pp | negative |
| 5 | ON-TIME RATE | 82.3% | ▼ 1.2 pp | negative |
| 6 | CASH CYCLE | 38 days | ▲ 2 days | negative |

Note: For "FREIGHT % REV" and "CASH CYCLE", increases are bad, so use `negative` class even though the arrow is up.

### 5. Charts — Row 1 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart A (left): "Monthly Revenue Trend"
- Chart.js type: `line`
- Chart title: "Monthly Revenue Trend" (use `.chart-title`)
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets:
  - **2025** (solid line, color `#2E86C1`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [5.2, 5.6, 6.0, 6.4, 6.8, 6.5, 7.2, 7.8, 7.4, 6.8, 6.2, 6.3]
  - **2024** (dashed line, `borderDash: [5,5]`, color `#ADB5BD`, borderWidth 1.5, tension 0.3, pointRadius 0):
    Data: [4.8, 5.1, 5.5, 5.8, 6.2, 5.9, 6.6, 7.1, 6.8, 6.3, 5.7, 5.8]
- Y-axis: Min 4, Max 9, ticks with callback prepending "$" and appending "M"
- Chart.js options: `plugins.legend.position = 'top'`, `plugins.legend.labels.usePointStyle = true`, `plugins.legend.labels.font.size = 11`, `maintainAspectRatio: false`, `responsive: true`

#### Chart B (right): "Gross Margin % Trend"
- Chart.js type: `line`
- Chart title: "Gross Margin % Trend"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets:
  - **2025** (solid line, color `#E74C3C`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [27.8, 27.5, 27.4, 27.3, 27.0, 27.2, 26.9, 26.8, 27.0, 27.3, 27.5, 27.2]
  - **2024** (dashed line, `borderDash: [5,5]`, color `#ADB5BD`, borderWidth 1.5, tension 0.3, pointRadius 0):
    Data: [28.3, 28.1, 28.0, 27.9, 27.6, 27.8, 27.5, 27.4, 27.6, 27.8, 28.0, 27.8]
- Y-axis: Min 25, Max 30, ticks with callback appending "%"
- Same legend options as Chart A

### 6. Charts — Row 2 (two charts, 60-40 split)
- CSS class: `chart-row split-60-40`

#### Chart C (left, wider): "Revenue by Product Category"
- Chart.js type: `bar` (horizontal — set `indexAxis: 'y'`)
- Chart title: "Revenue by Product Category"
- Labels: ["Electrical Supplies", "Plumbing Materials", "HVAC Components", "Safety Equipment", "Fasteners & Hardware", "Lighting"]
- One dataset:
  - Data (in millions): [18.2, 15.6, 14.1, 12.4, 10.8, 7.1]
  - backgroundColor: `#2E86C1`
  - borderRadius: 3
  - barThickness: 22
- X-axis: ticks with callback prepending "$" and appending "M"
- No legend: `plugins.legend.display = false`

#### Chart D (right, narrower): "Revenue by Customer Segment"
- Chart.js type: `doughnut`
- Chart title: "Revenue by Customer Segment"
- Labels: ["General Contractors", "Specialty Contractors", "Retail/Hardware", "Facilities Mgmt", "Govt/Institutional", "Small Accounts"]
- Data: [25.0, 18.8, 14.1, 10.2, 6.3, 3.8]
- backgroundColor: [`#2E86C1`, `#E74C3C`, `#27AE60`, `#F39C12`, `#8E44AD`, `#E67E22`]
- Options: `cutout: '55%'`, `plugins.legend.position = 'right'`, `plugins.legend.labels.font.size = 10`, `plugins.legend.labels.usePointStyle = true`

## Chart.js Global Defaults (set before creating charts)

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
- [ ] HTML file is self-contained (embedded CSS + CDN Chart.js only)
- [ ] Page width is exactly 1280px (`.dashboard-page` class)
- [ ] All 6 KPI cards render with values, labels, and colored trends
- [ ] All 4 charts render with the sample data provided
- [ ] Navigation tabs link to the other 4 pages
- [ ] The file is written to `page1-executive.html` in the parent directory
