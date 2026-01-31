#!/usr/bin/env python3
"""
Generate V3 visuals for Financial Dashboards Report
- No waterfall charts
- One full-width chart per page (1050px)
- Larger KPI cards (90px tall)
- Better vertical spacing
- Layout: Slicers → Cards → Chart → Table
"""

import hashlib
import json
import os
from pathlib import Path

BASE_PATH = Path("dashboards/FinancialDashboards.Report/definition/pages")
SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.5.0/schema.json"

def make_hash(*parts):
    """Generate 20-char hex hash from input parts."""
    text = "|".join(str(p) for p in parts)
    return hashlib.md5(text.encode()).hexdigest()[:20]

def make_visual(visual_id, visual_type, position, buckets, drill_filter=True):
    """Create a visual container JSON structure."""
    x, y, z, height, width = position
    
    visual = {
        "$schema": SCHEMA,
        "name": visual_id,
        "position": {
            "x": x,
            "y": y,
            "z": z,
            "height": height,
            "width": width
        },
        "visual": {
            "visualType": visual_type,
            "query": {
                "queryState": {
                    "Category": {
                        "projections": buckets.get("Category", [])
                    },
                    "Y": {
                        "projections": buckets.get("Y", [])
                    },
                    "Values": {
                        "projections": buckets.get("Values", [])
                    },
                    "Rows": {
                        "projections": buckets.get("Rows", [])
                    },
                    "Fields": {
                        "projections": buckets.get("Fields", [])
                    }
                }
            },
            "drillFilterOtherVisuals": drill_filter
        }
    }
    
    # Remove empty bucket sections
    for key in ["Category", "Y", "Values", "Rows", "Fields"]:
        if not visual["visual"]["query"]["queryState"][key]["projections"]:
            del visual["visual"]["query"]["queryState"][key]
    
    # Add slicer-specific data objects
    if visual_type == "slicer":
        visual["visual"]["objects"] = {
            "data": [{
                "properties": {
                    "mode": {
                        "expr": {
                            "Literal": {
                                "Value": "'Dropdown'"
                            }
                        }
                    }
                }
            }]
        }
    
    return visual

def write_visual(page_id, visual_id, visual_data):
    """Write visual.json to disk."""
    visual_dir = BASE_PATH / page_id / "visuals" / visual_id
    visual_dir.mkdir(parents=True, exist_ok=True)
    
    visual_file = visual_dir / "visual.json"
    with open(visual_file, 'w', encoding='utf-8') as f:
        json.dump(visual_data, f, indent=2)
    
    return visual_file

def generate_page1():
    """Page 1: Executive Summary - 8 visuals"""
    page_id = "b7db609a9eaf6ac52fc0"
    
    # 1. Year slicer
    vid = make_hash(page_id, "slicer", "Year")
    write_visual(page_id, vid, make_visual(vid, "slicer", (210, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "Year"}}}]
    }))
    
    # 2. YearQuarter slicer
    vid = make_hash(page_id, "slicer", "YearQuarter")
    write_visual(page_id, vid, make_visual(vid, "slicer", (420, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "YearQuarter"}}}]
    }))
    
    # 3. KPI Revenue card
    vid = make_hash(page_id, "card", "KPI Revenue")
    write_visual(page_id, vid, make_visual(vid, "card", (210, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "KPI Revenue"}}}]
    }))
    
    # 4. KPI Margin card
    vid = make_hash(page_id, "card", "KPI Margin")
    write_visual(page_id, vid, make_visual(vid, "card", (475, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "KPI Margin"}}}]
    }))
    
    # 5. Revenue YoY % card
    vid = make_hash(page_id, "card", "Revenue YoY %")
    write_visual(page_id, vid, make_visual(vid, "card", (740, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Revenue YoY %"}}}]
    }))
    
    # 6. CCC card
    vid = make_hash(page_id, "card", "CCC")
    write_visual(page_id, vid, make_visual(vid, "card", (1005, 60, 1000, 90, 255), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "CCC"}}}]
    }))
    
    # 7. Line chart - Total Revenue by Month
    vid = make_hash(page_id, "lineChart", "Revenue by Month")
    write_visual(page_id, vid, make_visual(vid, "lineChart", (210, 165, 0, 260, 1050), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "MonthShort"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 8. Table - Segment details
    vid = make_hash(page_id, "tableEx", "Segment Table")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (210, 440, 0, 270, 1050), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "Segment"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Revenue YoY %"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "On-Time Rate"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "CCC"}}}
        ]
    }))
    
    return 8

def generate_page2():
    """Page 2: Sales & Profitability - 7 visuals"""
    page_id = "01afad6dde48d644c3f0"
    
    # 1. Year slicer
    vid = make_hash(page_id, "slicer", "Year")
    write_visual(page_id, vid, make_visual(vid, "slicer", (210, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "Year"}}}]
    }))
    
    # 2. Segment slicer
    vid = make_hash(page_id, "slicer", "Segment")
    write_visual(page_id, vid, make_visual(vid, "slicer", (420, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "Segment"}}}]
    }))
    
    # 3. Total Revenue card
    vid = make_hash(page_id, "card", "Total Revenue")
    write_visual(page_id, vid, make_visual(vid, "card", (210, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 4. Gross Margin % card
    vid = make_hash(page_id, "card", "Gross Margin %")
    write_visual(page_id, vid, make_visual(vid, "card", (565, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}}]
    }))
    
    # 5. Revenue YoY $ card
    vid = make_hash(page_id, "card", "Revenue YoY $")
    write_visual(page_id, vid, make_visual(vid, "card", (920, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Revenue YoY $"}}}]
    }))
    
    # 6. Bar chart - Revenue by Segment
    vid = make_hash(page_id, "clusteredBarChart", "Revenue by Segment")
    write_visual(page_id, vid, make_visual(vid, "clusteredBarChart", (210, 165, 0, 260, 1050), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "Segment"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 7. Table - Segment metrics
    vid = make_hash(page_id, "tableEx", "Segment Metrics")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (210, 440, 0, 270, 1050), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "Segment"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Orders"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Avg Order Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Revenue YoY %"}}}
        ]
    }))
    
    return 7

def generate_page3():
    """Page 3: Freight & Logistics - 7 visuals"""
    page_id = "54ea230ae89c26fd37c9"
    
    # 1. Year slicer
    vid = make_hash(page_id, "slicer", "Year")
    write_visual(page_id, vid, make_visual(vid, "slicer", (210, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "Year"}}}]
    }))
    
    # 2. Carrier slicer
    vid = make_hash(page_id, "slicer", "CarrierName")
    write_visual(page_id, vid, make_visual(vid, "slicer", (420, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Carriers"}}, "Property": "CarrierName"}}}]
    }))
    
    # 3. Total Freight Cost card
    vid = make_hash(page_id, "card", "Total Freight Cost")
    write_visual(page_id, vid, make_visual(vid, "card", (210, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Freight Cost"}}}]
    }))
    
    # 4. Freight as % of Revenue card
    vid = make_hash(page_id, "card", "Freight as % of Revenue")
    write_visual(page_id, vid, make_visual(vid, "card", (565, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Freight as % of Revenue"}}}]
    }))
    
    # 5. On-Time Rate card
    vid = make_hash(page_id, "card", "On-Time Rate")
    write_visual(page_id, vid, make_visual(vid, "card", (920, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "On-Time Rate"}}}]
    }))
    
    # 6. Bar chart - On-Time Rate by Carrier
    vid = make_hash(page_id, "clusteredBarChart", "On-Time by Carrier")
    write_visual(page_id, vid, make_visual(vid, "clusteredBarChart", (210, 165, 0, 260, 1050), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Carriers"}}, "Property": "CarrierName"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "On-Time Rate"}}}]
    }))
    
    # 7. Table - Carrier metrics
    vid = make_hash(page_id, "tableEx", "Carrier Metrics")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (210, 440, 0, 270, 1050), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Carriers"}}, "Property": "CarrierName"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Shipments"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Freight Cost"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Avg Freight per Shipment"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "On-Time Rate"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Avg Days Late"}}}
        ]
    }))
    
    return 7

def generate_page4():
    """Page 4: Inventory - 7 visuals"""
    page_id = "6fe87603fdf3bf55bae8"
    
    # 1. Year slicer
    vid = make_hash(page_id, "slicer", "Year")
    write_visual(page_id, vid, make_visual(vid, "slicer", (210, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "Year"}}}]
    }))
    
    # 2. Category slicer
    vid = make_hash(page_id, "slicer", "Category")
    write_visual(page_id, vid, make_visual(vid, "slicer", (420, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "Category"}}}]
    }))
    
    # 3. Current Inventory Value card
    vid = make_hash(page_id, "card", "Current Inventory Value")
    write_visual(page_id, vid, make_visual(vid, "card", (210, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Current Inventory Value"}}}]
    }))
    
    # 4. Inventory Turnover card
    vid = make_hash(page_id, "card", "Inventory Turnover")
    write_visual(page_id, vid, make_visual(vid, "card", (565, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Inventory Turnover"}}}]
    }))
    
    # 5. Days of Supply card
    vid = make_hash(page_id, "card", "Days of Supply")
    write_visual(page_id, vid, make_visual(vid, "card", (920, 60, 1000, 90, 340), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Days of Supply"}}}]
    }))
    
    # 6. Column chart - Inventory Turnover by Category
    vid = make_hash(page_id, "clusteredColumnChart", "Turnover by Category")
    write_visual(page_id, vid, make_visual(vid, "clusteredColumnChart", (210, 165, 0, 260, 1050), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "Category"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Inventory Turnover"}}}]
    }))
    
    # 7. Table - Category inventory
    vid = make_hash(page_id, "tableEx", "Category Inventory")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (210, 440, 0, 270, 1050), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "Category"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Current Inventory Units"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Current Inventory Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Inventory Turnover"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Days of Supply"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Slow-Moving SKUs"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Stockout SKUs"}}}
        ]
    }))
    
    return 7

def generate_page5():
    """Page 5: Cash & Working Capital - 8 visuals"""
    page_id = "9293365762792af507af"
    
    # 1. Year slicer
    vid = make_hash(page_id, "slicer", "Year")
    write_visual(page_id, vid, make_visual(vid, "slicer", (210, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "Year"}}}]
    }))
    
    # 2. YearQuarter slicer
    vid = make_hash(page_id, "slicer", "YearQuarter")
    write_visual(page_id, vid, make_visual(vid, "slicer", (420, 10, 10000, 36, 200), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "YearQuarter"}}}]
    }))
    
    # 3. CCC card
    vid = make_hash(page_id, "card", "CCC")
    write_visual(page_id, vid, make_visual(vid, "card", (210, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "CCC"}}}]
    }))
    
    # 4. DSO card
    vid = make_hash(page_id, "card", "DSO")
    write_visual(page_id, vid, make_visual(vid, "card", (475, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "DSO"}}}]
    }))
    
    # 5. DPO card
    vid = make_hash(page_id, "card", "DPO")
    write_visual(page_id, vid, make_visual(vid, "card", (740, 60, 1000, 90, 250), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "DPO"}}}]
    }))
    
    # 6. Cumulative Cash Flow card
    vid = make_hash(page_id, "card", "Cumulative Cash Flow")
    write_visual(page_id, vid, make_visual(vid, "card", (1005, 60, 1000, 90, 255), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Cumulative Cash Flow"}}}]
    }))
    
    # 7. Line chart - Cumulative Cash Flow by Month
    vid = make_hash(page_id, "lineChart", "Cash Flow by Month")
    write_visual(page_id, vid, make_visual(vid, "lineChart", (210, 165, 0, 260, 1050), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "MonthShort"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Cumulative Cash Flow"}}}]
    }))
    
    # 8. Table - AR by Segment
    vid = make_hash(page_id, "tableEx", "AR by Segment")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (210, 440, 0, 270, 1050), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "Segment"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR Balance"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR Current"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR 31-60 Days"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR 61-90 Days"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR 90+ Days"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "DSO"}}}
        ]
    }))
    
    return 8

def generate_page6():
    """Page 6: Customer Detail DRILL-THROUGH - 5 visuals (full-width)"""
    page_id = "d4e5f6a7b8c9d0a1b2c3"
    
    # 1. Customer slicer (full-width x starts at 16)
    vid = make_hash(page_id, "slicer", "CustomerName")
    write_visual(page_id, vid, make_visual(vid, "slicer", (16, 10, 10000, 36, 300), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "CustomerName"}}}]
    }))
    
    # 2. Total Revenue card
    vid = make_hash(page_id, "card", "Total Revenue")
    write_visual(page_id, vid, make_visual(vid, "card", (16, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 3. Gross Margin % card
    vid = make_hash(page_id, "card", "Gross Margin %")
    write_visual(page_id, vid, make_visual(vid, "card", (330, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}}]
    }))
    
    # 4. Line chart - Revenue by Month (full-width)
    vid = make_hash(page_id, "lineChart", "Revenue by Month")
    write_visual(page_id, vid, make_visual(vid, "lineChart", (16, 165, 0, 240, 1248), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "MonthShort"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 5. Table - Customer details (full-width)
    vid = make_hash(page_id, "tableEx", "Customer Details")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (16, 420, 0, 290, 1248), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Customers"}}, "Property": "CustomerName"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Orders"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Avg Order Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AR Balance"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Revenue YoY %"}}}
        ]
    }))
    
    return 5

def generate_page7():
    """Page 7: Product Detail DRILL-THROUGH - 5 visuals (full-width)"""
    page_id = "e5f6a7b8c9d0a1b2c3d4"
    
    # 1. Product slicer
    vid = make_hash(page_id, "slicer", "ProductName")
    write_visual(page_id, vid, make_visual(vid, "slicer", (16, 10, 10000, 36, 300), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "ProductName"}}}]
    }))
    
    # 2. Total Revenue card
    vid = make_hash(page_id, "card", "Total Revenue")
    write_visual(page_id, vid, make_visual(vid, "card", (16, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 3. Inventory Turnover card
    vid = make_hash(page_id, "card", "Inventory Turnover")
    write_visual(page_id, vid, make_visual(vid, "card", (330, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Inventory Turnover"}}}]
    }))
    
    # 4. Bar chart - Revenue by Product (full-width)
    vid = make_hash(page_id, "clusteredBarChart", "Revenue by Product")
    write_visual(page_id, vid, make_visual(vid, "clusteredBarChart", (16, 165, 0, 240, 1248), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "ProductName"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}}]
    }))
    
    # 5. Table - Product details (full-width)
    vid = make_hash(page_id, "tableEx", "Product Details")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (16, 420, 0, 290, 1248), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Products"}}, "Property": "ProductName"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Revenue"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Units Sold"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Gross Margin %"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Current Inventory Units"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Current Inventory Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Inventory Turnover"}}}
        ]
    }))
    
    return 5

def generate_page8():
    """Page 8: Vendor & Purchasing DRILL-THROUGH - 5 visuals (full-width)"""
    page_id = "f6a7b8c9d0a1b2c3d4e5"
    
    # 1. Vendor slicer
    vid = make_hash(page_id, "slicer", "VendorName")
    write_visual(page_id, vid, make_visual(vid, "slicer", (16, 10, 10000, 36, 300), {
        "Values": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Vendors"}}, "Property": "VendorName"}}}]
    }))
    
    # 2. Total PO Value card
    vid = make_hash(page_id, "card", "Total PO Value")
    write_visual(page_id, vid, make_visual(vid, "card", (16, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total PO Value"}}}]
    }))
    
    # 3. Discount Capture Rate card
    vid = make_hash(page_id, "card", "Discount Capture Rate")
    write_visual(page_id, vid, make_visual(vid, "card", (330, 60, 1000, 90, 300), {
        "Fields": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Discount Capture Rate"}}}]
    }))
    
    # 4. Column chart - PO Value by Quarter (full-width)
    vid = make_hash(page_id, "clusteredColumnChart", "PO by Quarter")
    write_visual(page_id, vid, make_visual(vid, "clusteredColumnChart", (16, 165, 0, 240, 1248), {
        "Category": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "DateTable"}}, "Property": "YearQuarter"}}}],
        "Y": [{"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total PO Value"}}}]
    }))
    
    # 5. Table - Vendor details (full-width)
    vid = make_hash(page_id, "tableEx", "Vendor Details")
    write_visual(page_id, vid, make_visual(vid, "tableEx", (16, 420, 0, 290, 1248), {
        "Rows": [{"field": {"Column": {"Expression": {"SourceRef": {"Entity": "Vendors"}}, "Property": "VendorName"}}}],
        "Values": [
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total Purchase Orders"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Total PO Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Avg PO Value"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "AP Balance"}}},
            {"field": {"Measure": {"Expression": {"SourceRef": {"Entity": "_Measures"}}, "Property": "Discount Capture Rate"}}}
        ]
    }))
    
    return 5

def main():
    """Generate all 52 visuals across 8 pages."""
    counts = {}
    
    counts["Page 1: Executive Summary"] = generate_page1()
    counts["Page 2: Sales & Profitability"] = generate_page2()
    counts["Page 3: Freight & Logistics"] = generate_page3()
    counts["Page 4: Inventory"] = generate_page4()
    counts["Page 5: Cash & Working Capital"] = generate_page5()
    counts["Page 6: Customer Detail"] = generate_page6()
    counts["Page 7: Product Detail"] = generate_page7()
    counts["Page 8: Vendor & Purchasing"] = generate_page8()
    
    total = sum(counts.values())
    
    print("=" * 60)
    print("V3 VISUAL GENERATION COMPLETE")
    print("=" * 60)
    for page, count in counts.items():
        print(f"  {page}: {count} visuals")
    print("-" * 60)
    print(f"  TOTAL: {total} visuals generated")
    print("=" * 60)
    
    return total

if __name__ == "__main__":
    main()
