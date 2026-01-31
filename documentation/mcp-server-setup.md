# Power BI Modeling MCP Server — Setup Guide

How the Power BI Modeling MCP server was installed and how to connect it to Claude Code.

---

## What This Server Does

The Power BI Modeling MCP Server is an official Microsoft tool that lets AI agents interact with Power BI data models. It can create, modify, and manage tables, columns, measures (DAX formulas), and relationships. It connects to a running instance of Power BI Desktop on your machine.

- **Source:** https://github.com/microsoft/powerbi-modeling-mcp
- **Version installed:** 0.2.3 (January 9, 2026)
- **Status:** Public Preview

---

## Prerequisites

- **Power BI Desktop** — must be installed and running with a file open for the MCP server to connect to.
- **Claude Code** — configured as the MCP client.

No Node.js or Python required. The server is a standalone Windows executable.

---

## Installation (Already Done)

The server was installed by downloading the VS Code extension package from the Visual Studio Marketplace, decompressing it (the marketplace serves it gzip-compressed), and extracting the contents.

### Files Location

```
C:\MCPServers\PowerBIModelingMCP\
└── extension\
    └── server\
        ├── powerbi-modeling-mcp.exe    ← the server executable
        ├── AnalysisServices.AppSettings.json
        ├── msalruntime.dll
        ├── msasxpress.dll
        └── Resources\
```

### Download Source

The VSIX package was downloaded from:
```
https://marketplace.visualstudio.com/_apis/public/gallery/publishers/analysis-services/vsextensions/powerbi-modeling-mcp/0.2.3/vspackage?targetPlatform=win32-x64
```

The file arrived as gzip-compressed data (not a standard zip). It was decompressed with `gzip -d`, then extracted with `Expand-Archive`.

---

## Claude Code Configuration

The MCP server was added to `C:\Users\Kleej\.claude.json` under the `mcpServers` key:

```json
"powerbi-modeling-mcp": {
  "command": "C:\\MCPServers\\PowerBIModelingMCP\\extension\\server\\powerbi-modeling-mcp.exe",
  "args": [
    "--start",
    "--skip-confirmation"
  ]
}
```

### Command-Line Flags

| Flag | What It Does |
|---|---|
| `--start` | Launches the MCP server (required) |
| `--skip-confirmation` | Auto-approves write operations without prompting. Safe for development/portfolio work. Remove this flag if working with production data. |
| `--readonly` | Prevents any write operations. Useful for inspecting a model without risk. |
| `--readwrite` | Explicitly enables read and write (this is the default when using `--start`). |
| `--compatibility=full` | Enables Analysis Services database support in addition to Power BI. Not needed for this project. |

---

## How to Connect to a Power BI File

After Claude Code restarts and picks up the MCP server config:

1. **Open Power BI Desktop** with a file (new blank file or existing .pbix).
2. **In Claude Code**, ask the AI to connect. Example prompts:
   - "Connect to 'Financial Dashboards' in Power BI Desktop"
   - "Connect to the open Power BI Desktop file"
3. The MCP server will locate the running Power BI Desktop instance and establish a connection.

### Connection Types

| Target | How to Connect |
|---|---|
| Power BI Desktop (local file) | "Connect to '[File Name]' in Power BI Desktop" |
| Fabric Workspace (cloud) | "Connect to semantic model '[Name]' in Fabric Workspace '[Workspace]'" — requires authentication and a Fabric license |
| PBIP folder (local project) | "Open semantic model from PBIP folder '[Path]'" |

For this project, we're using **Power BI Desktop** with local files.

---

## What the MCP Server Can Do

Once connected, the AI can:

- **Create tables** — define new tables in the data model
- **Create columns** — add columns to tables with data types
- **Create measures** — write DAX formulas (calculated metrics like Total Revenue, YoY Growth, etc.)
- **Create relationships** — link tables together (e.g., Sales connects to Customers via CustomerID)
- **Modify any of the above** — rename, change formulas, update data types
- **Bulk operations** — apply changes to many objects at once
- **Read model metadata** — inspect the current state of the model

## What the MCP Server Cannot Do

- Create or modify **visual elements** (charts, graphs, cards, maps)
- Set **formatting** (colors, fonts, sizes, positions)
- Create **report pages** or **dashboard layouts**
- Add **slicers/filters** to the report canvas
- Import data from files (data loading is done through Power BI Desktop's own import)

---

## Troubleshooting

### "No Power BI Desktop instance found"
Power BI Desktop must be open with a file loaded. A blank "Get Started" screen isn't enough — you need to either open an existing file or create a new blank report.

### MCP server not appearing in Claude Code
Restart Claude Code after editing `.claude.json`. The MCP config is read at startup.

### Server crashes or errors
Check that the executable path is correct and that no other process is locking the files in `C:\MCPServers\PowerBIModelingMCP\`.

---

## Updating the Server

To update to a newer version:

1. Check the current version on the [VS Marketplace page](https://marketplace.visualstudio.com/items?itemName=analysis-services.powerbi-modeling-mcp)
2. Download the new VSIX using the same URL pattern, replacing the version number
3. Extract over the existing files in `C:\MCPServers\PowerBIModelingMCP\`
4. Restart Claude Code
