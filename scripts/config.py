"""
Central configuration for Crestline Distribution Group test data generation.
All constants, targets, and entity definitions from company.md encoded here.
"""
import os
from datetime import date

# ── Paths ──────────────────────────────────────────────────────────────────
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA_DIR = os.path.join(BASE_DIR, "data")
SCRIPTS_DIR = os.path.join(BASE_DIR, "scripts")

# ── Random Seed ────────────────────────────────────────────────────────────
SEED = 42

# ── Date Range ─────────────────────────────────────────────────────────────
START_DATE = date(2023, 1, 1)
END_DATE = date(2025, 12, 31)
YEARS = [2023, 2024, 2025]

# ── Revenue & Margin Targets ──────────────────────────────────────────────
REVENUE_TARGETS = {2023: 62_000_000, 2024: 72_000_000, 2025: 78_000_000}
MARGIN_TARGETS = {2023: 0.285, 2024: 0.278, 2025: 0.272}
REVENUE_TOLERANCE = 0.03  # calibration tolerance

# ── Order Volume Targets ──────────────────────────────────────────────────
ORDER_VOLUMES = {2023: 10_200, 2024: 11_800, 2025: 12_500}
AVG_LINES_PER_ORDER = {2023: 4, 2024: 4, 2025: 4.5}
CANCEL_RATE = 0.02  # ~2 % of orders cancelled

# ── Purchase Order Targets ────────────────────────────────────────────────
PO_VOLUMES = {2023: 3_800, 2024: 4_400, 2025: 4_700}
PO_AVG_VALUES = {2023: 11_800, 2024: 11_700, 2025: 12_000}

# ── Inflation Multipliers (cumulative, base year = 2023) ──────────────────
COST_INFLATION = {2023: 1.000, 2024: 1.025, 2025: 1.048}   # ~2.5 %/yr
PRICE_INFLATION = {2023: 1.000, 2024: 1.015, 2025: 1.030}  # 1.5 %/yr
FREIGHT_INFLATION = {2023: 1.000, 2024: 1.080, 2025: 1.166} # 8 %/yr

# ── Seasonality (monthly multipliers, sums to 12.0) ──────────────────────
# Q3 strongest, Q1 weakest  →  Q3 > Q2 > Q4 > Q1
SEASONALITY = {
    1: 0.82, 2: 0.87, 3: 0.92,   # Q1 = 2.61
    4: 0.97, 5: 1.02, 6: 1.07,   # Q2 = 3.06
    7: 1.12, 8: 1.17, 9: 1.14,   # Q3 = 3.43
    10: 1.07, 11: 1.00, 12: 0.83  # Q4 = 2.90
}

# ── Freight Targets ───────────────────────────────────────────────────────
FREIGHT_PCT_OF_REVENUE = {2023: 0.056, 2024: 0.060, 2025: 0.064}

# ── Product Categories ────────────────────────────────────────────────────
PRODUCT_CATEGORIES = {
    "Electrical Supplies": {
        "sku_count": 30,
        "avg_unit_cost": 18, "avg_unit_price": 26,
        "avg_margin": 0.308, "avg_weight": 2.5,
        "trend": "steady",
        "qty_range": (10, 80), "qty_avg": 40,
    },
    "Plumbing Materials": {
        "sku_count": 28,
        "avg_unit_cost": 22, "avg_unit_price": 31,
        "avg_margin": 0.290, "avg_weight": 6.0,
        "trend": "steady",
        "qty_range": (8, 65), "qty_avg": 32,
    },
    "HVAC Components": {
        "sku_count": 24,
        "avg_unit_cost": 85, "avg_unit_price": 118,
        "avg_margin": 0.280, "avg_weight": 12.0,
        "trend": "strong_growth",
        "qty_range": (1, 15), "qty_avg": 6,
    },
    "Safety Equipment": {
        "sku_count": 26,
        "avg_unit_cost": 15, "avg_unit_price": 22,
        "avg_margin": 0.318, "avg_weight": 1.5,
        "trend": "declining",
        "qty_range": (15, 120), "qty_avg": 55,
    },
    "Fasteners & Hardware": {
        "sku_count": 30,
        "avg_unit_cost": 8, "avg_unit_price": 12,
        "avg_margin": 0.333, "avg_weight": 3.0,
        "trend": "steady",
        "qty_range": (30, 250), "qty_avg": 120,
    },
    "Lighting": {
        "sku_count": 22,
        "avg_unit_cost": 35, "avg_unit_price": 48,
        "avg_margin": 0.271, "avg_weight": 4.0,
        "trend": "declining",
        "qty_range": (3, 30), "qty_avg": 14,
    },
}

# Revenue share by category by year (Story 3: HVAC grows, Lighting declines)
CATEGORY_REVENUE_SHARES = {
    2023: {
        "Electrical Supplies": 0.22, "Plumbing Materials": 0.20,
        "HVAC Components": 0.18,    "Safety Equipment": 0.14,
        "Fasteners & Hardware": 0.14, "Lighting": 0.12,
    },
    2024: {
        "Electrical Supplies": 0.21, "Plumbing Materials": 0.19,
        "HVAC Components": 0.22,    "Safety Equipment": 0.13,
        "Fasteners & Hardware": 0.14, "Lighting": 0.11,
    },
    2025: {
        "Electrical Supplies": 0.20, "Plumbing Materials": 0.19,
        "HVAC Components": 0.25,    "Safety Equipment": 0.12,
        "Fasteners & Hardware": 0.14, "Lighting": 0.10,
    },
}

# ── Customer Segments ─────────────────────────────────────────────────────
CUSTOMER_SEGMENTS = {
    "General Contractors": {
        "count": 45, "revenue_share": 0.35,
        "avg_order": 4_200, "payment_terms": 30,
    },
    "Specialty Contractors": {
        "count": 65, "revenue_share": 0.25,
        "avg_order": 2_800, "payment_terms": 30,
    },
    "Retail/Hardware Stores": {
        "count": 40, "revenue_share": 0.18,
        "avg_order": 3_500, "payment_terms": 45,
    },
    "Facilities Management": {
        "count": 35, "revenue_share": 0.12,
        "avg_order": 1_800, "payment_terms": 30,
    },
    "Government/Institutional": {
        "count": 15, "revenue_share": 0.06,
        "avg_order": 5_500, "payment_terms": 60,
    },
    "Small Accounts": {
        "count": 80, "revenue_share": 0.04,
        "avg_order": 600, "payment_terms": 15,
    },
}
TOTAL_CUSTOMERS = sum(s["count"] for s in CUSTOMER_SEGMENTS.values())  # ~280
SLOW_PAYER_COUNT = 20
TOP_CUSTOMER_REVENUE_SHARE = 0.30  # top 10 = ~30 %

# ── Geographic Mix ────────────────────────────────────────────────────────
STATE_WEIGHTS = {
    "TX": 0.52, "OK": 0.11, "LA": 0.10, "AR": 0.08, "NM": 0.07,
    "MS": 0.03, "AL": 0.03, "TN": 0.03, "GA": 0.03,
}

CITIES_BY_STATE = {
    "TX": [
        "Dallas", "Fort Worth", "Houston", "San Antonio", "Austin",
        "Arlington", "Plano", "Irving", "Frisco", "McKinney",
        "Denton", "Garland", "Grand Prairie", "Mesquite", "Carrollton",
        "Richardson", "Lewisville", "Allen", "Flower Mound", "Midland",
        "Odessa", "Lubbock", "Amarillo", "El Paso", "Beaumont",
        "Corpus Christi", "Waco", "Tyler", "Abilene", "Round Rock",
    ],
    "OK": ["Oklahoma City", "Tulsa", "Norman", "Broken Arrow", "Edmond", "Lawton"],
    "LA": ["New Orleans", "Baton Rouge", "Shreveport", "Lafayette", "Lake Charles", "Monroe"],
    "AR": ["Little Rock", "Fayetteville", "Fort Smith", "Springdale", "Jonesboro"],
    "NM": ["Albuquerque", "Santa Fe", "Las Cruces", "Rio Rancho", "Roswell"],
    "MS": ["Jackson", "Gulfport", "Hattiesburg"],
    "AL": ["Birmingham", "Huntsville", "Mobile"],
    "TN": ["Nashville", "Memphis", "Knoxville"],
    "GA": ["Atlanta", "Savannah", "Augusta"],
}

# ── Vendor Configuration ──────────────────────────────────────────────────
VENDOR_TIERS = {
    "Strategic": {"count": 8, "purchase_share": 0.55, "terms_days": 45, "lead_time_range": (7, 14)},
    "Preferred": {"count": 15, "purchase_share": 0.30, "terms_days": 30, "lead_time_range": (5, 10)},
    "Standard":  {"count": 22, "purchase_share": 0.15, "terms_days": 30, "lead_time_range": (3, 7)},
}
VENDORS_WITH_EARLY_PAY = 3  # 3 vendors offer 2/10 Net 30
EARLY_PAY_DISCOUNT_PCT = 0.02
EARLY_PAY_DAYS = 10

# Discount capture rate decline (Story 8)
DISCOUNT_CAPTURE_RATE = {2023: 0.72, 2024: 0.61, 2025: 0.48}

# ── Warehouses ────────────────────────────────────────────────────────────
WAREHOUSES = [
    {"id": "DAL-01", "name": "Dallas Distribution Center", "city": "Dallas", "state": "TX",
     "capacity": 50_000, "opened": date(2011, 1, 1)},
    {"id": "HOU-01", "name": "Houston Distribution Center", "city": "Houston", "state": "TX",
     "capacity": 35_000, "opened": date(2016, 1, 1)},
    {"id": "SAT-01", "name": "San Antonio Distribution Center", "city": "San Antonio", "state": "TX",
     "capacity": 25_000, "opened": date(2024, 6, 1)},
]

# Warehouse share targets (steady-state once all open)
WAREHOUSE_SHARES_STEADY = {"DAL-01": 0.48, "HOU-01": 0.32, "SAT-01": 0.20}

def get_warehouse_weights(year: int, month: int) -> dict:
    """Return warehouse selection weights for a given month.
    SAT-01 opens June 2024 and ramps up through late 2024."""
    d = date(year, month, 1)
    sat_open = date(2024, 6, 1)
    if d < sat_open:
        return {"DAL-01": 0.60, "HOU-01": 0.40, "SAT-01": 0.00}
    # Ramp SAT-01 from 5% in June 2024 to 20% by Jan 2025
    months_since_open = (year - 2024) * 12 + month - 6
    if months_since_open <= 0:
        return {"DAL-01": 0.60, "HOU-01": 0.40, "SAT-01": 0.00}
    sat_share = min(0.20, 0.05 + 0.025 * (months_since_open - 1))
    remaining = 1.0 - sat_share
    dal_share = remaining * (0.48 / 0.80)
    hou_share = remaining * (0.32 / 0.80)
    return {"DAL-01": dal_share, "HOU-01": hou_share, "SAT-01": sat_share}

# ── Carriers ──────────────────────────────────────────────────────────────
CARRIERS = [
    {"id": "CR-001", "name": "ABF Freight",     "type": "LTL",   "avg_cost": 285, "on_time": 0.94, "share": 0.28},
    {"id": "CR-002", "name": "Old Dominion",     "type": "LTL",   "avg_cost": 310, "on_time": 0.96, "share": 0.22},
    {"id": "CR-003", "name": "XPO Logistics",    "type": "LTL",   "avg_cost": 265, "on_time": 0.91, "share": 0.18},
    {"id": "CR-004", "name": "FedEx Freight",    "type": "LTL",   "avg_cost": 340, "on_time": 0.95, "share": 0.12},
    {"id": "CR-005", "name": "Estes Express",    "type": "LTL",   "avg_cost": 255, "on_time": 0.89, "share": 0.10},
    {"id": "CR-006", "name": "Company Trucks",   "type": "Local", "avg_cost": 85,  "on_time": 0.98, "share": 0.10},
]

# ── AR / AP / Cash Targets ────────────────────────────────────────────────
DSO_TARGETS = {2023: 34, 2024: 35, 2025: 35}
DPO_TARGETS = {2023: 32, 2024: 34, 2025: 35}
BAD_DEBT_TARGETS = {2023: 142_000, 2024: 178_000, 2025: 205_000}
CCC_TARGETS = {2023: 48, 2024: 52, 2025: 55}  # informational

# ── Inventory Targets ─────────────────────────────────────────────────────
INVENTORY_TURNOVER = {2023: 5.5, 2024: 5.1, 2025: 5.0}
AVG_INVENTORY_VALUE = {2023: 8_200_000, 2024: 9_800_000, 2025: 10_500_000}
SLOW_MOVING_SKUS = {2023: 12, 2024: 18, 2025: 22}
STOCKOUT_EVENTS = {2023: 85, 2024: 110, 2025: 95}

# ── Discount Configuration ────────────────────────────────────────────────
DISCOUNT_DISTRIBUTION = {
    "none": 0.70,   # 70 % of lines get no discount
    "small": 0.25,  # 25 % get 2-10 % discount
    "large": 0.05,  # 5 % get 10-15 % discount
}
SMALL_DISCOUNT_RANGE = (0.02, 0.10)
LARGE_DISCOUNT_RANGE = (0.10, 0.15)

# ── Slow-Payer / Bad-Debt Configuration ───────────────────────────────────
SLOW_PAYER_EXTRA_DAYS_RANGE = (15, 90)
BAD_DEBT_RATE_OF_SLOW_PAYER_ORDERS = {2023: 0.033, 2024: 0.038, 2025: 0.045}

# ══════════════════════════════════════════════════════════════════════════
#  NAME LISTS  (hardcoded — no faker dependency)
# ══════════════════════════════════════════════════════════════════════════

# ── Product Names by Category ─────────────────────────────────────────────
PRODUCT_NAMES = {
    "Electrical Supplies": [
        "20A Circuit Breaker", "15A GFCI Outlet", "12/2 Romex Wire 250ft",
        "14/2 Romex Wire 250ft", "10/3 Wire 100ft", "200A Main Panel",
        "100A Sub Panel", "3/4in EMT Conduit 10ft", "1in EMT Conduit 10ft",
        "Weatherproof Junction Box", "Single Gang Box", "Double Gang Box",
        "Wire Nuts Assorted 100pk", "20A Toggle Switch", "3-Way Switch",
        "Dimmer Switch LED", "Outlet Tester Pro", "Wire Stripper Set",
        "30A Disconnect Switch", "Cable Clamp 3/4in", "Panel Cover Plate",
        "Grounding Rod 8ft", "Wire Staples 100pk", "Electrical Tape 10pk",
        "20A AFCI Breaker", "PVC Conduit Body", "50A Range Outlet",
        "Wire Pull Lubricant 1gal", "Conduit Bender 3/4in", "THHN Wire 500ft",
    ],
    "Plumbing Materials": [
        "1/2in Copper Pipe 10ft", "3/4in Copper Pipe 10ft", "1/2in PEX Tubing 100ft",
        "3/4in PEX Tubing 100ft", "2in PVC Pipe 10ft", "4in PVC Pipe 10ft",
        "Ball Valve 3/4in", "Gate Valve 1/2in", "SharkBite Coupling 1/2in",
        "PEX Crimp Ring 100pk", "P-Trap 1-1/2in", "Wax Ring Toilet Seal",
        "Pipe Thread Tape 10pk", "Copper Fitting Kit", "Supply Line 16in",
        "Pipe Cutter 1/2-1in", "PVC Cement 16oz", "Pipe Dope 8oz",
        "Water Heater Connector Kit", "Expansion Tank 2gal",
        "Hose Bib Frost-Free", "Pipe Insulation 3/4in 6ft",
        "Sump Pump 1/3HP", "Drain Snake 25ft", "ABS Pipe 3in 10ft",
        "Closet Flange PVC", "Dielectric Union 3/4in", "Pressure Relief Valve",
    ],
    "HVAC Components": [
        "5-Ton Condenser Unit", "3-Ton Condenser Unit", "Air Handler 3-Ton",
        "Variable Speed Blower Motor", "Compressor Scroll 5-Ton",
        "Evaporator Coil 3-Ton", "TXV Expansion Valve",
        "Programmable Thermostat", "Smart Thermostat WiFi",
        "Return Air Grille 20x20", "Supply Register 12x6",
        "Flex Duct 6in 25ft", "Rigid Duct 8in 5ft",
        "R-410A Refrigerant 25lb", "R-22 Refrigerant 30lb",
        "Filter Drier 3/8in", "Copper Line Set 25ft",
        "Duct Tape Commercial Grade", "HVAC Contactor 40A",
        "Capacitor Run 45/5 MFD", "Mini Split 12K BTU",
        "Condensate Pump", "UV Air Purifier", "Duct Sealant Mastic 1gal",
    ],
    "Safety Equipment": [
        "Hard Hat Type II", "Safety Glasses Clear", "Safety Glasses Tinted",
        "High-Vis Vest Class 2", "High-Vis Vest Class 3",
        "Leather Work Gloves", "Nitrile Gloves 100pk", "Ear Plugs 200pk",
        "Earmuffs NRR 25", "Dust Mask N95 20pk", "Half-Face Respirator",
        "Full-Face Respirator", "Safety Harness 3-Ring", "Lanyard 6ft Shock",
        "Self-Retracting Lifeline", "First Aid Kit 50-Person",
        "Fire Extinguisher 5lb", "Safety Cone 28in", "Caution Tape 1000ft",
        "Lockout Tagout Kit", "Safety Sign Pack", "Face Shield Clear",
        "Knee Pads Professional", "Steel Toe Insoles",
        "Emergency Eye Wash Station", "Arc Flash Face Shield",
    ],
    "Fasteners & Hardware": [
        "Hex Bolt 1/2x3 100pk", "Hex Bolt 3/8x2 100pk",
        "Lag Bolt 3/8x4 50pk", "Carriage Bolt 3/8x3 50pk",
        "Machine Screw 1/4-20 100pk", "Self-Tapping Screw 100pk",
        "Drywall Screw No6 1lb", "Concrete Anchor 3/8 50pk",
        "Toggle Bolt 1/4 25pk", "Flat Washer 3/8 100pk",
        "Lock Washer 3/8 100pk", "Hex Nut 3/8-16 100pk",
        "Nylon Lock Nut 100pk", "Threaded Rod 3/8 36in",
        "All-Thread 1/2 36in", "Beam Clamp 3/8",
        "Unistrut Channel 10ft", "Unistrut Fitting Pack",
        "Spring Nut 3/8 25pk", "Hanger Bolt 3/8x4 25pk",
        "Anchor Bolt J-Type 50pk", "Stainless Bolt Assortment",
        "Rivet Kit 1/8 500pk", "Cable Tie 12in 100pk",
        "Cable Tie 8in 1000pk", "Pipe Strap 3/4 100pk",
        "Clevis Hanger 1in 25pk", "Turnbuckle 3/8",
        "Eye Bolt 3/8x4 25pk", "U-Bolt 2in 25pk",
    ],
    "Lighting": [
        "LED Troffer 2x4 40W", "LED Troffer 2x2 30W",
        "LED High Bay 200W", "LED Flood Light 150W",
        "LED Wall Pack 80W", "LED Retrofit Kit 4in",
        "LED Retrofit Kit 6in", "T8 LED Tube 4ft 4pk",
        "Emergency Light Combo", "Exit Sign LED Red",
        "Parking Lot Light 300W", "LED Strip 16ft Roll",
        "Motion Sensor Switch", "Photocell Sensor",
        "Ballast T8 4-Lamp", "Track Light Head LED",
        "Under Cabinet LED 24in", "Vapor Tight LED 4ft",
        "LED Corn Bulb 54W", "Dimming Driver 0-10V",
        "Occupancy Sensor", "LED Panel Light 1x4",
    ],
}

# ── Customer Name Components ──────────────────────────────────────────────
CUSTOMER_PREFIXES = [
    "Lone Star", "Summit", "Gulf Coast", "Pioneer", "Southwest",
    "Horizon", "Alliance", "Pinnacle", "Atlas", "Metro",
    "Crossroads", "Heritage", "Ironwood", "Keystone", "Liberty",
    "Maverick", "Northstar", "Patriot", "Redstone", "Silver Creek",
    "Bluebonnet", "Brazos", "Capitol", "Delta", "Eagle",
    "Frontier", "Golden", "Highland", "Imperial", "Jade",
    "Keller", "Lakeside", "Mission", "Noble", "Oakridge",
    "Pacific", "Quantum", "Ranger", "Sentinel", "Trinity",
    "United", "Vanguard", "Western", "Apex", "Benchmark",
    "Cypress", "Diamond", "Emerald", "Falcon", "Granite",
    "Harbor", "Infinity", "Junction", "Kingston", "Legacy",
    "Magnolia", "Nexus", "Orion", "Premier", "Ridge",
    "Skyline", "Titan", "Upland", "Vista", "Zenith",
    "Archer", "Bison", "Canyon", "Drake", "Elm",
    "Fox", "Grove", "Hawk", "Ivy", "Jasper",
    "Knox", "Lark", "Mesa", "North", "Oak",
    "Pine", "Quail", "Rio", "Stone", "Teal",
]

CUSTOMER_MIDDLES = [
    "Construction", "Builders", "Mechanical", "Electric", "Plumbing",
    "Building", "Commercial", "Industrial", "Property", "Facility",
    "Contracting", "Development", "Engineering", "Maintenance", "Renovations",
    "Remodeling", "Home", "Trade", "Pro", "Technical",
    "General", "Structural", "Design", "Project", "Site",
]

CUSTOMER_SUFFIXES = [
    "Inc", "LLC", "Co", "Corp", "Group", "Services", "Solutions",
    "Partners", "Enterprises", "Associates", "Supply", "Company",
]

# ── Vendor Names ──────────────────────────────────────────────────────────
VENDOR_NAMES = [
    # Strategic (8)
    "Eaton Corporation", "Hubbell Incorporated", "Daikin Industries",
    "Carrier Global", "Trane Technologies", "Johnson Controls",
    "Schneider Electric", "Emerson Electric",
    # Preferred (15)
    "Honeywell Building Solutions", "3M Safety Division", "Parker Hannifin",
    "Watts Water Technologies", "Charlotte Pipe", "Mueller Water Products",
    "ABB Electrification", "Legrand North America", "Acuity Brands",
    "Signify Americas", "Cooper Lighting Solutions", "RAB Lighting",
    "Milwaukee Tool Industrial", "Hilti Corporation", "Simpson Strong-Tie",
    # Standard (22)
    "ITW Commercial Construction", "Stanley Engineered Fastening",
    "Fastenal Supply", "MSC Industrial Supply", "Grainger Direct",
    "Rexel USA", "WESCO International", "Anixter International",
    "HD Supply Industrial", "Ferguson Enterprises", "Graybar Electric",
    "McNaughton-McKay", "Turtle and Hughes", "Border States Electric",
    "Crescent Electric Supply", "Elliott Electric Supply",
    "Rexnord Corporation", "Pentair Water Solutions", "Rheem Manufacturing",
    "Noritz America", "Navien Inc", "Bradford White",
]

# ── Credit Limit Ranges by Segment ────────────────────────────────────────
CREDIT_LIMITS = {
    "General Contractors":      (50_000, 250_000),
    "Specialty Contractors":    (25_000, 150_000),
    "Retail/Hardware Stores":   (30_000, 200_000),
    "Facilities Management":    (15_000, 100_000),
    "Government/Institutional": (75_000, 500_000),
    "Small Accounts":           (2_000, 15_000),
}
