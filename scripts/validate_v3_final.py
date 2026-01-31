#!/usr/bin/env python3
"""
Comprehensive validation script for dashboard overhaul v3.
Checks all requirements for pages.json, page.json files, and all 52 visual.json files.
"""

import json
import os
import sys
from pathlib import Path
from typing import List, Dict, Any, Tuple

# Configuration
DASHBOARDS_DIR = Path("dashboards/FinancialDashboards.Report/definition/pages")
PAGES_JSON = DASHBOARDS_DIR / "pages.json"

# Expected page order (8 pages)
EXPECTED_PAGE_ORDER = [
    "b7db609a9eaf6ac52fc0",
    "01afad6dde48d644c3f0",
    "54ea230ae89c26fd37c9",
    "6fe87603fdf3bf55bae8",
    "9293365762792af507af",
    "d4e5f6a7b8c9d0a1b2c3",
    "e5f6a7b8c9d0a1b2c3d4",
    "f6a7b8c9d0a1b2c3d4e5"
]

# Main pages (1-5) - need x >= 210 (sidebar reserved)
MAIN_PAGES = EXPECTED_PAGE_ORDER[:5]

# Drill-through pages (6-8) - need x >= 16 (full width)
DRILLTHROUGH_PAGES = EXPECTED_PAGE_ORDER[5:]

# Valid visual types
VALID_VISUAL_TYPES = {
    "card", "slicer", "lineChart", "clusteredColumnChart", 
    "clusteredBarChart", "columnChart", "tableEx"
}

# Expected schema for visual.json
EXPECTED_SCHEMA = "https://developer.microsoft.com/json-schemas/fabric/item/report/definition/visualContainer/2.5.0/schema.json"

# Canvas bounds
CANVAS_WIDTH = 1280
CANVAS_HEIGHT = 720

# Sidebar margin for main pages
SIDEBAR_MARGIN = 210

# Drill-through margin
DRILLTHROUGH_MARGIN = 16


class ValidationResult:
    """Tracks validation results."""
    def __init__(self):
        self.errors: List[str] = []
        self.warnings: List[str] = []
        self.info: List[str] = []
        self.stats: Dict[str, Any] = {}
    
    def add_error(self, msg: str):
        self.errors.append(f"❌ ERROR: {msg}")
    
    def add_warning(self, msg: str):
        self.warnings.append(f"⚠️  WARNING: {msg}")
    
    def add_info(self, msg: str):
        self.info.append(f"ℹ️  INFO: {msg}")
    
    def has_issues(self) -> bool:
        return len(self.errors) > 0 or len(self.warnings) > 0
    
    def print_report(self):
        print("\n" + "=" * 80)
        print("VALIDATION REPORT")
        print("=" * 80)
        
        if self.info:
            print("\n📋 INFORMATION:")
            for item in self.info:
                print(f"  {item}")
        
        if self.warnings:
            print("\n⚠️  WARNINGS:")
            for item in self.warnings:
                print(f"  {item}")
        
        if self.errors:
            print("\n❌ ERRORS:")
            for item in self.errors:
                print(f"  {item}")
        
        print("\n" + "=" * 80)
        print(f"Summary: {len(self.errors)} errors, {len(self.warnings)} warnings")
        print("=" * 80)


def validate_pages_json(result: ValidationResult) -> List[str]:
    """
    Validate pages.json has exactly 8 page IDs in the correct order.
    Returns the list of page IDs if valid.
    """
    print("\n📁 Checking pages.json...")
    
    if not PAGES_JSON.exists():
        result.add_error(f"pages.json not found at {PAGES_JSON}")
        return []
    
    try:
        with open(PAGES_JSON, 'r', encoding='utf-8') as f:
            data = json.load(f)
    except json.JSONDecodeError as e:
        result.add_error(f"pages.json is not valid JSON: {e}")
        return []
    except Exception as e:
        result.add_error(f"Error reading pages.json: {e}")
        return []
    
    # Check pageOrder exists
    if "pageOrder" not in data:
        result.add_error("pages.json missing 'pageOrder' key")
        return []
    
    page_order = data["pageOrder"]
    
    # Check exactly 8 pages
    if len(page_order) != 8:
        result.add_error(f"pages.json has {len(page_order)} pages, expected exactly 8")
    else:
        result.add_info("pages.json has exactly 8 pages ✓")
    
    # Check correct order
    if page_order != EXPECTED_PAGE_ORDER:
        result.add_error(f"pages.json pageOrder does not match expected order")
        result.add_info(f"  Expected: {EXPECTED_PAGE_ORDER}")
        result.add_info(f"  Actual:   {page_order}")
    else:
        result.add_info("pages.json pageOrder is correct ✓")
    
    result.stats["pages_found"] = len(page_order)
    return page_order


def validate_page_folders(result: ValidationResult, page_ids: List[str]) -> List[Path]:
    """
    Validate all page folders exist with valid page.json files.
    Returns list of page directories.
    """
    print("\n📂 Checking page folders...")
    
    valid_pages = []
    
    for page_id in page_ids:
        page_dir = DASHBOARDS_DIR / page_id
        
        if not page_dir.exists():
            result.add_error(f"Page folder missing: {page_id}")
            continue
        
        page_json = page_dir / "page.json"
        
        if not page_json.exists():
            result.add_error(f"page.json missing in folder: {page_id}")
            continue
        
        # Validate page.json is valid JSON
        try:
            with open(page_json, 'r', encoding='utf-8') as f:
                page_data = json.load(f)
            
            # Check name matches folder
            if page_data.get("name") != page_id:
                result.add_error(f"page.json name mismatch in {page_id}: got '{page_data.get('name')}'")
                continue
            
            # Check required fields
            if "width" not in page_data or "height" not in page_data:
                result.add_warning(f"page.json missing width/height in {page_id}")
            
            valid_pages.append(page_dir)
            
        except json.JSONDecodeError as e:
            result.add_error(f"page.json is not valid JSON in {page_id}: {e}")
        except Exception as e:
            result.add_error(f"Error reading page.json in {page_id}: {e}")
    
    result.add_info(f"Found {len(valid_pages)} valid page folders ✓")
    result.stats["valid_pages"] = len(valid_pages)
    return valid_pages


def get_visual_files(page_dir: Path) -> List[Path]:
    """Get all visual.json files for a page."""
    visuals_dir = page_dir / "visuals"
    if not visuals_dir.exists():
        return []
    
    visual_files = []
    for visual_folder in visuals_dir.iterdir():
        if visual_folder.is_dir():
            visual_json = visual_folder / "visual.json"
            if visual_json.exists():
                visual_files.append(visual_json)
    
    return visual_files


def check_overlap(visual1: Dict, visual2: Dict) -> bool:
    """Check if two visuals have overlapping bounding boxes."""
    pos1 = visual1.get("position", {})
    pos2 = visual2.get("position", {})
    
    x1, y1 = pos1.get("x", 0), pos1.get("y", 0)
    w1, h1 = pos1.get("width", 0), pos1.get("height", 0)
    
    x2, y2 = pos2.get("x", 0), pos2.get("y", 0)
    w2, h2 = pos2.get("width", 0), pos2.get("height", 0)
    
    # Check for overlap (non-overlapping conditions inverted)
    # Two rectangles overlap if they don't satisfy any of these:
    # - One is completely to the left of the other
    # - One is completely above the other
    
    no_overlap = (
        x1 + w1 <= x2 or  # v1 left of v2
        x2 + w2 <= x1 or  # v2 left of v1
        y1 + h1 <= y2 or  # v1 above v2
        y2 + h2 <= y1     # v2 above v1
    )
    
    return not no_overlap


def validate_visual(
    visual_path: Path, 
    page_id: str, 
    result: ValidationResult
) -> Tuple[bool, Dict]:
    """
    Validate a single visual.json file.
    Returns (is_valid, visual_data).
    """
    visual_folder_name = visual_path.parent.name
    
    # 3a. Valid JSON
    try:
        with open(visual_path, 'r', encoding='utf-8') as f:
            visual_data = json.load(f)
    except json.JSONDecodeError as e:
        result.add_error(f"[{page_id}/{visual_folder_name}] Invalid JSON: {e}")
        return False, {}
    except Exception as e:
        result.add_error(f"[{page_id}/{visual_folder_name}] Error reading: {e}")
        return False, {}
    
    # 3b. Schema = visualContainer/2.5.0
    schema = visual_data.get("$schema", "")
    if EXPECTED_SCHEMA not in schema:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Invalid schema: {schema}"
        )
    
    # 3c. name matches parent folder name (20-char hex)
    name = visual_data.get("name", "")
    if name != visual_folder_name:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Name mismatch: json='{name}', folder='{visual_folder_name}'"
        )
    
    # Check name is 20-char hex
    if len(name) != 20:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Name length is {len(name)}, expected 20"
        )
    else:
        try:
            int(name, 16)
        except ValueError:
            result.add_error(
                f"[{page_id}/{visual_folder_name}] Name '{name}' is not valid hex"
            )
    
    # 3d. position has x, y, z, height, width (all integers, no tabOrder)
    position = visual_data.get("position", {})
    required_pos_fields = ["x", "y", "z", "height", "width"]
    
    for field in required_pos_fields:
        if field not in position:
            result.add_error(
                f"[{page_id}/{visual_folder_name}] Missing position.{field}"
            )
        elif not isinstance(position[field], int):
            result.add_error(
                f"[{page_id}/{visual_folder_name}] position.{field} is not an integer: {type(position[field]).__name__}"
            )
    
    # Check no tabOrder
    if "tabOrder" in position:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] position contains tabOrder (should be removed)"
        )
    
    # 3f. visual.visualType is valid
    visual_type = visual_data.get("visual", {}).get("visualType", "")
    if visual_type not in VALID_VISUAL_TYPES:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Invalid visualType: '{visual_type}'"
        )
    
    # 3g. visual.query.queryState present
    query = visual_data.get("visual", {}).get("query", {})
    if "queryState" not in query:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Missing visual.query.queryState"
        )
    
    # 3h. drillFilterOtherVisuals = true
    drill_filter = visual_data.get("visual", {}).get("drillFilterOtherVisuals")
    if drill_filter is not True:
        result.add_error(
            f"[{page_id}/{visual_folder_name}] drillFilterOtherVisuals is {drill_filter}, expected true"
        )
    
    # 3i. No filterConfig key
    if "filterConfig" in visual_data.get("visual", {}):
        result.add_error(
            f"[{page_id}/{visual_folder_name}] Contains filterConfig (should be removed)"
        )
    
    # 3j. Slicers have objects.data with Dropdown mode
    if visual_type == "slicer":
        objects = visual_data.get("visual", {}).get("objects", {})
        data_objects = objects.get("data", [])
        
        if not data_objects:
            result.add_error(
                f"[{page_id}/{visual_folder_name}] Slicer missing objects.data"
            )
        else:
            # Check for Dropdown mode
            has_dropdown = False
            for data_obj in data_objects:
                props = data_obj.get("properties", {})
                if "mode" in props:
                    mode_value = props["mode"].get("expr", {}).get("Literal", {}).get("Value", "")
                    if mode_value == "'Dropdown'":
                        has_dropdown = True
                        break
            
            if not has_dropdown:
                result.add_error(
                    f"[{page_id}/{visual_folder_name}] Slicer does not have Dropdown mode"
                )
    
    return True, visual_data


def validate_all_visuals(
    page_dirs: List[Path], 
    result: ValidationResult
) -> Dict[str, List[Dict]]:
    """
    Validate all visuals across all pages.
    Returns dict mapping page_id to list of visual data.
    """
    print("\n🎨 Checking all visuals...")
    
    all_visuals: Dict[str, List[Dict]] = {}
    total_visuals = 0
    
    for page_dir in page_dirs:
        page_id = page_dir.name
        visual_files = get_visual_files(page_dir)
        all_visuals[page_id] = []
        
        for visual_path in visual_files:
            is_valid, visual_data = validate_visual(visual_path, page_id, result)
            if is_valid:
                all_visuals[page_id].append(visual_data)
                total_visuals += 1
    
    result.add_info(f"Found {total_visuals} valid visuals ✓")
    result.stats["total_visuals"] = total_visuals
    
    # Check expected count
    if total_visuals != 52:
        result.add_error(f"Total visuals = {total_visuals}, expected 52")
    
    return all_visuals


def validate_layout_constraints(
    all_visuals: Dict[str, List[Dict]], 
    result: ValidationResult
):
    """
    Validate layout constraints:
    4. Main pages (1-5): all visuals have x >= 210 (sidebar reserved)
    5. Drill-through pages (6-8): all visuals have x >= 16 (full width)
    6. No visual extends beyond canvas bounds (x+width <= 1280, y+height <= 720)
    """
    print("\n📐 Checking layout constraints...")
    
    for page_id, visuals in all_visuals.items():
        for visual in visuals:
            name = visual.get("name", "unknown")
            pos = visual.get("position", {})
            x = pos.get("x", 0)
            y = pos.get("y", 0)
            width = pos.get("width", 0)
            height = pos.get("height", 0)
            
            # Check 4 & 5: Sidebar margins
            if page_id in MAIN_PAGES:
                if x < SIDEBAR_MARGIN:
                    result.add_error(
                        f"[{page_id}/{name}] Main page visual has x={x}, must be >= {SIDEBAR_MARGIN} (sidebar)"
                    )
            elif page_id in DRILLTHROUGH_PAGES:
                if x < DRILLTHROUGH_MARGIN:
                    result.add_error(
                        f"[{page_id}/{name}] Drill-through visual has x={x}, must be >= {DRILLTHROUGH_MARGIN}"
                    )
            
            # Check 6: Canvas bounds
            right_edge = x + width
            bottom_edge = y + height
            
            if right_edge > CANVAS_WIDTH:
                result.add_error(
                    f"[{page_id}/{name}] Visual extends beyond canvas right edge: x+width={right_edge} > {CANVAS_WIDTH}"
                )
            
            if bottom_edge > CANVAS_HEIGHT:
                result.add_error(
                    f"[{page_id}/{name}] Visual extends beyond canvas bottom: y+height={bottom_edge} > {CANVAS_HEIGHT}"
                )


def validate_no_overlaps(
    all_visuals: Dict[str, List[Dict]], 
    result: ValidationResult
):
    """
    Check 3e: No overlapping visuals on the same page.
    """
    print("\n🔍 Checking for overlapping visuals...")
    
    for page_id, visuals in all_visuals.items():
        # Compare each pair of visuals
        for i, visual1 in enumerate(visuals):
            for visual2 in visuals[i+1:]:
                if check_overlap(visual1, visual2):
                    name1 = visual1.get("name", "unknown")
                    name2 = visual2.get("name", "unknown")
                    pos1 = visual1.get("position", {})
                    pos2 = visual2.get("position", {})
                    
                    result.add_error(
                        f"[{page_id}] Overlapping visuals: {name1} (x={pos1.get('x')},y={pos1.get('y')},w={pos1.get('width')},h={pos1.get('height')}) "
                        f"and {name2} (x={pos2.get('x')},y={pos2.get('y')},w={pos2.get('width')},h={pos2.get('height')})"
                    )


def main():
    """Main validation entry point."""
    print("=" * 80)
    print("DASHBOARD OVERHAUL V3 - FINAL VALIDATION")
    print("=" * 80)
    
    result = ValidationResult()
    
    # 1. Validate pages.json
    page_ids = validate_pages_json(result)
    
    if not page_ids:
        result.print_report()
        sys.exit(1)
    
    # 2. Validate page folders
    page_dirs = validate_page_folders(result, page_ids)
    
    if not page_dirs:
        result.print_report()
        sys.exit(1)
    
    # 3. Validate all visuals
    all_visuals = validate_all_visuals(page_dirs, result)
    
    # 3e. Check for overlapping visuals
    validate_no_overlaps(all_visuals, result)
    
    # 4, 5, 6. Validate layout constraints
    validate_layout_constraints(all_visuals, result)
    
    # Print final report
    result.print_report()
    
    # Exit with appropriate code
    if result.errors:
        print("\n❌ VALIDATION FAILED - Issues found!")
        sys.exit(1)
    elif result.warnings:
        print("\n⚠️  VALIDATION PASSED with warnings")
        sys.exit(0)
    else:
        print("\n✅ VALIDATION PASSED - All checks successful!")
        sys.exit(0)


if __name__ == "__main__":
    main()
