# Page 5: Cash Flow & AR/AP — Wireframe Specification

## Context

You are building an HTML wireframe of a Power BI financial dashboard page for **Crestline Distribution Group**, a mid-size building materials distributor in Texas. This is the Cash Flow page — tracking working capital, accounts receivable/payable aging, and cash conversion metrics.

The company has ~$78M in annual revenue, pays vendors on 30-45 day terms, and collects from customers on 30-60 day terms. DSO (Days Sales Outstanding) is ~34 days, DPO (Days Payable Outstanding) is ~32 days. Cash Conversion Cycle is ~38 days. Some customers are chronically slow payers, creating bad debt.

## Instructions

1. Read the file `theme.css` in the parent directory (one level up from `specs/`).
2. Build a **single, self-contained HTML file** embedding the full `theme.css` in a `<style>` tag.
3. Use **Chart.js v4** from CDN: `https://cdn.jsdelivr.net/npm/chart.js`
4. Page is exactly **1280px wide** using `dashboard-page` class.
5. Write output to `page5-cashflow.html` in the parent directory.

## Page Structure

### 1. Header Bar
- CSS class: `page-header`
- Left: "Crestline Distribution Group" with subtitle "Financial Dashboards"
- Right: "Data through Dec 2025"

### 2. Navigation Tabs
- CSS class: `page-nav`
- 5 tabs: "Executive Summary", "Sales Analysis", "Freight & Logistics", "Inventory", "Cash Flow" (active)
- Link hrefs: `page1-executive.html`, `page2-sales.html`, `page3-freight.html`, `page4-inventory.html`, `page5-cashflow.html`

### 3. Slicer Row
- CSS class: `slicer-row`
- Two slicers:
  - "YEAR" → "2025"
  - "SEGMENT" → "All"

### 4. KPI Card Row
- CSS class: `kpi-row cols-6`

| # | Label | Value | Trend Text | Trend Class |
|---|-------|-------|-----------|-------------|
| 1 | AR BALANCE | $7.2M | ▲ 5.1% | negative |
| 2 | AP BALANCE | $4.1M | ▲ 3.8% | neutral |
| 3 | NET CASH FLOW | $2.8M | ▲ 12.3% | positive |
| 4 | DSO | 34 days | ▲ 1 day | negative |
| 5 | DPO | 32 days | ▼ 1 day | negative |
| 6 | CASH CYCLE | 38 days | ▲ 2 days | negative |

Note: Higher AR balance is negative (money owed to us). AP balance is neutral. Lower DSO and higher DPO are desired (shorter collection, longer payment).

### 5. Charts — Row 1 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart A (left): "Monthly Cash Inflows vs Outflows"
- Chart.js type: `bar`
- Chart title: "Monthly Cash Inflows vs Outflows"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Two datasets:
  - **Cash Received** (bar, color `#27AE60`, borderRadius 2):
    Data (millions): [5.8, 6.0, 6.2, 6.5, 6.9, 6.6, 7.1, 7.5, 7.2, 6.7, 6.3, 6.4]
  - **Cash Paid** (bar, color `#E74C3C`, borderRadius 2):
    Data (millions): [4.6, 4.8, 5.0, 5.2, 5.5, 5.3, 5.7, 6.0, 5.8, 5.4, 5.1, 5.2]
- Y-axis: ticks formatted "$XM"
- Legend at top

#### Chart B (right): "Cumulative Net Cash Flow"
- Chart.js type: `line` with fill (area chart)
- Chart title: "Cumulative Net Cash Flow"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- One dataset:
  - Label: "Cumulative"
  - Data (millions): [1.2, 2.4, 3.6, 4.9, 6.3, 7.6, 9.0, 10.5, 11.9, 13.2, 14.4, 15.6]
  - borderColor: `#2E86C1`
  - backgroundColor: `rgba(46,134,193,0.12)`
  - fill: true
  - borderWidth: 2.5
  - tension: 0.3
  - pointRadius: 3
  - pointBackgroundColor: `#2E86C1`
- Y-axis: ticks formatted "$XM"
- No legend

### 6. Charts — Row 2 (two charts, equal width)
- CSS class: `chart-row cols-2`

#### Chart C (left): "AR Aging Breakdown"
- Chart.js type: `bar` (stacked)
- Chart title: "Accounts Receivable — Aging Breakdown"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Four datasets (stacked):
  - **Current (0-30)** (color `#27AE60`):
    Data (millions): [3.2, 3.3, 3.4, 3.5, 3.6, 3.5, 3.7, 3.8, 3.7, 3.6, 3.5, 3.4]
  - **31-60 Days** (color `#F39C12`):
    Data (millions): [1.4, 1.5, 1.5, 1.6, 1.6, 1.5, 1.6, 1.7, 1.6, 1.5, 1.5, 1.5]
  - **61-90 Days** (color `#E67E22`):
    Data (millions): [0.8, 0.8, 0.9, 0.9, 0.9, 0.9, 1.0, 1.0, 1.0, 0.9, 0.9, 0.9]
  - **90+ Days** (color `#E74C3C`):
    Data (millions): [1.0, 1.1, 1.1, 1.2, 1.2, 1.3, 1.3, 1.4, 1.4, 1.3, 1.3, 1.4]
- Stacking: `scales.x.stacked = true`, `scales.y.stacked = true`
- Y-axis: ticks "$XM"
- Legend at top, font size 10

#### Chart D (right): "AP Aging Breakdown"
- Chart.js type: `bar` (stacked)
- Chart title: "Accounts Payable — Aging Breakdown"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Four datasets (stacked):
  - **Current (0-30)** (color `#27AE60`):
    Data (millions): [2.0, 2.1, 2.1, 2.2, 2.3, 2.2, 2.4, 2.5, 2.4, 2.3, 2.2, 2.2]
  - **31-60 Days** (color `#F39C12`):
    Data (millions): [0.8, 0.8, 0.9, 0.9, 0.9, 0.9, 1.0, 1.0, 1.0, 0.9, 0.9, 0.9]
  - **61-90 Days** (color `#E67E22`):
    Data (millions): [0.4, 0.4, 0.4, 0.4, 0.5, 0.4, 0.5, 0.5, 0.5, 0.4, 0.4, 0.5]
  - **90+ Days** (color `#E74C3C`):
    Data (millions): [0.3, 0.3, 0.3, 0.4, 0.4, 0.4, 0.4, 0.5, 0.5, 0.4, 0.4, 0.5]
- Same stacking and formatting as Chart C

### 7. Charts — Row 3 (two visuals, 60-40 split)
- CSS class: `chart-row split-60-40`

#### Chart E (left, wider): "DSO / DPO / Cash Conversion Cycle Trend"
- Chart.js type: `line`
- Chart title: "Working Capital Metrics — Monthly Trend"
- X-axis labels: Jan, Feb, Mar, Apr, May, Jun, Jul, Aug, Sep, Oct, Nov, Dec
- Three datasets:
  - **DSO** (solid line, color `#2E86C1`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [33, 33, 34, 34, 35, 34, 34, 35, 35, 34, 34, 34]
  - **DPO** (solid line, color `#27AE60`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [33, 32, 32, 32, 31, 32, 31, 31, 32, 32, 32, 32]
  - **CCC** (solid line, color `#E74C3C`, borderWidth 2.5, tension 0.3, pointRadius 0):
    Data: [36, 37, 37, 38, 38, 38, 39, 39, 38, 38, 38, 38]
- Y-axis: Min 25, Max 45, ticks appending " days"
- Legend at top, usePointStyle true

#### Table F (right, narrower): "Bad Debt Exposure"
- `.chart-card` container with title "Bad Debt & Collection Risk"
- HTML `<table>` with class `table-visual`
- Columns: Metric | Value
- Simple two-column summary table:

| Metric | Value |
|--------|-------|
| Total Bad Debt (90+ unpaid) | $1.42M |
| Bad Debt % of Revenue | 1.8% |
| Avg Days to Pay | 38 days |
| Discount Capture Rate | 62% |
| Discounts Taken YTD | $284K |
| Total Discounts Available | $458K |

- Value column: `.number` class
- "Bad Debt % of Revenue" value: use `.negative` class (red text)
- "Discount Capture Rate" value: use `.negative` class (62% is below ideal)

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
- [ ] 5 charts + 1 summary table rendering
- [ ] Stacked bar charts for AR and AP aging
- [ ] Navigation with "Cash Flow" active
- [ ] Written to `page5-cashflow.html` in parent directory
