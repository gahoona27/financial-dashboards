# PBIR Visual Creation — Page 1: Executive Summary

## Task

Create PBIR visual.json files for the Executive Summary page of a Power BI dashboard. Each visual lives in its own folder under the page's `visuals/` directory.

## Base Path

All files go under:
```
D:/Projects/financial-dashboards/dashboards/FinancialDashboards.Report/definition/pages/b7db609a9eaf6ac52fc0/visuals/
```

## Instructions

For each visual listed below:
1. Create a folder with the specified name inside the `visuals/` directory
2. Write a `visual.json` file inside that folder with the exact JSON provided

Do NOT modify any existing files. Only create the new folders and visual.json files listed here.

---

## Visual 1: exec_slicer_year

**Folder**: `visuals/exec_slicer_year/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_slicer_year",
  "position": {
    "x": 16,
    "y": 8,
    "z": 1000,
    "width": 200,
    "height": 36,
    "tabOrder": 100
  },
  "visual": {
    "visualType": "slicer",
    "query": {
      "queryState": {
        "Values": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "DateTable" }
                  },
                  "Property": "Year"
                }
              },
              "queryRef": "DateTable.Year",
              "nativeQueryRef": "Year"
            }
          ]
        }
      }
    },
    "objects": {
      "data": [
        {
          "properties": {
            "mode": {
              "expr": {
                "Literal": { "Value": "'Dropdown'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 2: exec_slicer_warehouse

**Folder**: `visuals/exec_slicer_warehouse/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_slicer_warehouse",
  "position": {
    "x": 228,
    "y": 8,
    "z": 1000,
    "width": 200,
    "height": 36,
    "tabOrder": 200
  },
  "visual": {
    "visualType": "slicer",
    "query": {
      "queryState": {
        "Values": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "Warehouses" }
                  },
                  "Property": "WarehouseName"
                }
              },
              "queryRef": "Warehouses.WarehouseName",
              "nativeQueryRef": "WarehouseName"
            }
          ]
        }
      }
    },
    "objects": {
      "data": [
        {
          "properties": {
            "mode": {
              "expr": {
                "Literal": { "Value": "'Dropdown'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 3: exec_slicer_segment

**Folder**: `visuals/exec_slicer_segment/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_slicer_segment",
  "position": {
    "x": 440,
    "y": 8,
    "z": 1000,
    "width": 200,
    "height": 36,
    "tabOrder": 300
  },
  "visual": {
    "visualType": "slicer",
    "query": {
      "queryState": {
        "Values": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "Customers" }
                  },
                  "Property": "Segment"
                }
              },
              "queryRef": "Customers.Segment",
              "nativeQueryRef": "Segment"
            }
          ]
        }
      }
    },
    "objects": {
      "data": [
        {
          "properties": {
            "mode": {
              "expr": {
                "Literal": { "Value": "'Dropdown'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 4: exec_kpi_revenue

**Folder**: `visuals/exec_kpi_revenue/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_revenue",
  "position": {
    "x": 16,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 400
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "KPI Revenue"
                }
              },
              "queryRef": "_Measures.KPI Revenue",
              "nativeQueryRef": "KPI Revenue"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Revenue'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 5: exec_kpi_margin

**Folder**: `visuals/exec_kpi_margin/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_margin",
  "position": {
    "x": 226,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 500
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "KPI Margin"
                }
              },
              "queryRef": "_Measures.KPI Margin",
              "nativeQueryRef": "KPI Margin"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Gross Margin'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 6: exec_kpi_orders

**Folder**: `visuals/exec_kpi_orders/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_orders",
  "position": {
    "x": 436,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 600
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "KPI Orders"
                }
              },
              "queryRef": "_Measures.KPI Orders",
              "nativeQueryRef": "KPI Orders"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Orders'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 7: exec_kpi_freight

**Folder**: `visuals/exec_kpi_freight/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_freight",
  "position": {
    "x": 646,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 700
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "KPI Freight %"
                }
              },
              "queryRef": "_Measures.KPI Freight %",
              "nativeQueryRef": "KPI Freight %"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Freight % Rev'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 8: exec_kpi_ontime

**Folder**: `visuals/exec_kpi_ontime/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_ontime",
  "position": {
    "x": 856,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 800
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "KPI On-Time %"
                }
              },
              "queryRef": "_Measures.KPI On-Time %",
              "nativeQueryRef": "KPI On-Time %"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'On-Time Rate'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 9: exec_kpi_cashcycle

**Folder**: `visuals/exec_kpi_cashcycle/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_kpi_cashcycle",
  "position": {
    "x": 1066,
    "y": 52,
    "z": 0,
    "width": 198,
    "height": 76,
    "tabOrder": 900
  },
  "visual": {
    "visualType": "card",
    "query": {
      "queryState": {
        "Fields": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "CCC"
                }
              },
              "queryRef": "_Measures.CCC",
              "nativeQueryRef": "CCC"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Cash Cycle'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 10: exec_chart_revtrend

**Folder**: `visuals/exec_chart_revtrend/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_chart_revtrend",
  "position": {
    "x": 16,
    "y": 140,
    "z": 0,
    "width": 618,
    "height": 268,
    "tabOrder": 1000
  },
  "visual": {
    "visualType": "lineChart",
    "query": {
      "queryState": {
        "Category": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "DateTable" }
                  },
                  "Property": "MonthShort"
                }
              },
              "queryRef": "DateTable.MonthShort",
              "nativeQueryRef": "MonthShort"
            }
          ]
        },
        "Series": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "DateTable" }
                  },
                  "Property": "Year"
                }
              },
              "queryRef": "DateTable.Year",
              "nativeQueryRef": "Year"
            }
          ]
        },
        "Y": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "Total Revenue"
                }
              },
              "queryRef": "_Measures.Total Revenue",
              "nativeQueryRef": "Total Revenue"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Monthly Revenue Trend'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 11: exec_chart_margintrend

**Folder**: `visuals/exec_chart_margintrend/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_chart_margintrend",
  "position": {
    "x": 646,
    "y": 140,
    "z": 0,
    "width": 618,
    "height": 268,
    "tabOrder": 1100
  },
  "visual": {
    "visualType": "lineChart",
    "query": {
      "queryState": {
        "Category": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "DateTable" }
                  },
                  "Property": "MonthShort"
                }
              },
              "queryRef": "DateTable.MonthShort",
              "nativeQueryRef": "MonthShort"
            }
          ]
        },
        "Series": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "DateTable" }
                  },
                  "Property": "Year"
                }
              },
              "queryRef": "DateTable.Year",
              "nativeQueryRef": "Year"
            }
          ]
        },
        "Y": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "Gross Margin %"
                }
              },
              "queryRef": "_Measures.Gross Margin %",
              "nativeQueryRef": "Gross Margin %"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Gross Margin % Trend'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 12: exec_chart_revbycat

**Folder**: `visuals/exec_chart_revbycat/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_chart_revbycat",
  "position": {
    "x": 16,
    "y": 420,
    "z": 0,
    "width": 742,
    "height": 284,
    "tabOrder": 1200
  },
  "visual": {
    "visualType": "clusteredBarChart",
    "query": {
      "queryState": {
        "Category": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "Products" }
                  },
                  "Property": "Category"
                }
              },
              "queryRef": "Products.Category",
              "nativeQueryRef": "Category"
            }
          ]
        },
        "Y": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "Total Revenue"
                }
              },
              "queryRef": "_Measures.Total Revenue",
              "nativeQueryRef": "Total Revenue"
            }
          ]
        }
      },
      "sortDefinition": {
        "sort": [
          {
            "field": {
              "Measure": {
                "Expression": {
                  "SourceRef": { "Entity": "_Measures" }
                },
                "Property": "Total Revenue"
              }
            },
            "direction": "Descending"
          }
        ],
        "isDefaultSort": true
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Revenue by Product Category'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

## Visual 13: exec_chart_revbyseg

**Folder**: `visuals/exec_chart_revbyseg/visual.json`

```json
{
  "$schema": "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.4.0/schema.json",
  "name": "exec_chart_revbyseg",
  "position": {
    "x": 770,
    "y": 420,
    "z": 0,
    "width": 494,
    "height": 284,
    "tabOrder": 1300
  },
  "visual": {
    "visualType": "donutChart",
    "query": {
      "queryState": {
        "Category": {
          "projections": [
            {
              "field": {
                "Column": {
                  "Expression": {
                    "SourceRef": { "Entity": "Customers" }
                  },
                  "Property": "Segment"
                }
              },
              "queryRef": "Customers.Segment",
              "nativeQueryRef": "Segment"
            }
          ]
        },
        "Y": {
          "projections": [
            {
              "field": {
                "Measure": {
                  "Expression": {
                    "SourceRef": { "Entity": "_Measures" }
                  },
                  "Property": "Total Revenue"
                }
              },
              "queryRef": "_Measures.Total Revenue",
              "nativeQueryRef": "Total Revenue"
            }
          ]
        }
      }
    },
    "objects": {
      "general": [
        {
          "properties": {
            "title": {
              "expr": {
                "Literal": { "Value": "'Revenue by Customer Segment'" }
              }
            }
          }
        }
      ]
    },
    "drillFilterOtherVisuals": true
  }
}
```

---

## Summary

Create these 13 folders and files:

| # | Folder Name | Visual Type | Title |
|---|-------------|-------------|-------|
| 1 | exec_slicer_year | slicer | Year |
| 2 | exec_slicer_warehouse | slicer | Warehouse |
| 3 | exec_slicer_segment | slicer | Segment |
| 4 | exec_kpi_revenue | card | Revenue |
| 5 | exec_kpi_margin | card | Gross Margin |
| 6 | exec_kpi_orders | card | Orders |
| 7 | exec_kpi_freight | card | Freight % Rev |
| 8 | exec_kpi_ontime | card | On-Time Rate |
| 9 | exec_kpi_cashcycle | card | Cash Cycle |
| 10 | exec_chart_revtrend | lineChart | Monthly Revenue Trend |
| 11 | exec_chart_margintrend | lineChart | Gross Margin % Trend |
| 12 | exec_chart_revbycat | clusteredBarChart | Revenue by Product Category |
| 13 | exec_chart_revbyseg | donutChart | Revenue by Customer Segment |

Each folder contains exactly one file: `visual.json` with the JSON shown above.
