"""
Generate 5 dimension table CSVs:
  Customers.csv  (~280 rows)
  Vendors.csv    (45 rows)
  Products.csv   (~160 rows)
  Warehouses.csv (3 rows)
  Carriers.csv   (6 rows)
"""
import csv
import os
import random
from config import (
    SEED, DATA_DIR, PRODUCT_CATEGORIES, PRODUCT_NAMES,
    CUSTOMER_SEGMENTS, CUSTOMER_PREFIXES, CUSTOMER_MIDDLES, CUSTOMER_SUFFIXES,
    VENDOR_NAMES, VENDOR_TIERS, VENDORS_WITH_EARLY_PAY, EARLY_PAY_DISCOUNT_PCT,
    EARLY_PAY_DAYS, WAREHOUSES, CARRIERS, STATE_WEIGHTS, CITIES_BY_STATE,
    CREDIT_LIMITS, SLOW_PAYER_COUNT,
)

random.seed(SEED)


def _write_csv(filename: str, rows: list[dict]):
    """Write a list of dicts to CSV."""
    path = os.path.join(DATA_DIR, filename)
    os.makedirs(DATA_DIR, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        writer = csv.DictWriter(f, fieldnames=rows[0].keys())
        writer.writeheader()
        writer.writerows(rows)
    print(f"  {filename}: {len(rows)} rows")


# ══════════════════════════════════════════════════════════════════════════
#  CUSTOMERS
# ══════════════════════════════════════════════════════════════════════════

def _pick_state() -> str:
    states = list(STATE_WEIGHTS.keys())
    weights = list(STATE_WEIGHTS.values())
    return random.choices(states, weights=weights, k=1)[0]


def _pick_city(state: str) -> str:
    return random.choice(CITIES_BY_STATE[state])


def generate_customers() -> list[dict]:
    """Generate ~280 customers across 6 segments."""
    rows = []
    used_names: set[str] = set()
    cust_id = 1

    # Pre-shuffle name components for variety
    prefixes = list(CUSTOMER_PREFIXES)
    middles = list(CUSTOMER_MIDDLES)
    random.shuffle(prefixes)

    for segment, cfg in CUSTOMER_SEGMENTS.items():
        for i in range(cfg["count"]):
            # Generate unique name
            for _ in range(100):
                if segment == "Small Accounts":
                    # Small accounts get simpler names
                    prefix = random.choice(prefixes)
                    suffix = random.choice(CUSTOMER_SUFFIXES)
                    name = f"{prefix} {suffix}"
                else:
                    prefix = random.choice(prefixes)
                    middle = random.choice(middles)
                    suffix = random.choice(CUSTOMER_SUFFIXES)
                    name = f"{prefix} {middle} {suffix}"
                if name not in used_names:
                    used_names.add(name)
                    break

            state = _pick_state()
            city = _pick_city(state)
            credit_lo, credit_hi = CREDIT_LIMITS[segment]
            credit_limit = round(random.uniform(credit_lo, credit_hi), -3)  # round to nearest 1000

            rows.append({
                "CustomerID": f"C-{cust_id:03d}",
                "CustomerName": name,
                "Segment": segment,
                "City": city,
                "State": state,
                "Country": "US",
                "PaymentTermsDays": cfg["payment_terms"],
                "CreditLimit": credit_limit,
            })
            cust_id += 1

    random.shuffle(rows)
    # Re-index after shuffle to avoid segment-sorted IDs
    for idx, row in enumerate(rows, start=1):
        row["CustomerID"] = f"C-{idx:03d}"

    return rows


# ══════════════════════════════════════════════════════════════════════════
#  VENDORS
# ══════════════════════════════════════════════════════════════════════════

def generate_vendors() -> list[dict]:
    """Generate 45 vendors across 3 tiers."""
    rows = []
    name_idx = 0
    early_pay_assigned = 0

    for tier_name, cfg in VENDOR_TIERS.items():
        for i in range(cfg["count"]):
            lead_lo, lead_hi = cfg["lead_time_range"]
            lead_time = random.randint(lead_lo, lead_hi)

            # Assign early payment discounts to first 3 eligible (Preferred/Standard)
            has_early_pay = (
                early_pay_assigned < VENDORS_WITH_EARLY_PAY
                and tier_name in ("Preferred", "Standard")
            )
            if has_early_pay:
                early_pay_assigned += 1

            rows.append({
                "VendorID": f"V-{name_idx + 1:03d}",
                "VendorName": VENDOR_NAMES[name_idx],
                "Tier": tier_name,
                "PaymentTermsDays": cfg["terms_days"],
                "LeadTimeDays": lead_time,
                "EarlyPayDiscount": EARLY_PAY_DISCOUNT_PCT if has_early_pay else 0.0,
                "EarlyPayDays": EARLY_PAY_DAYS if has_early_pay else 0,
            })
            name_idx += 1

    return rows


# ══════════════════════════════════════════════════════════════════════════
#  PRODUCTS
# ══════════════════════════════════════════════════════════════════════════

_CATEGORY_CODE = {
    "Electrical Supplies": "EL",
    "Plumbing Materials": "PL",
    "HVAC Components": "HV",
    "Safety Equipment": "SF",
    "Fasteners & Hardware": "FH",
    "Lighting": "LT",
}

def generate_products() -> list[dict]:
    """Generate ~160 products across 6 categories."""
    rows = []
    for cat_name, cfg in PRODUCT_CATEGORIES.items():
        code = _CATEGORY_CODE[cat_name]
        names = PRODUCT_NAMES[cat_name]
        for i, pname in enumerate(names):
            # Add realistic variance: +/- 30% from category average
            cost_var = random.uniform(0.5, 1.8)
            unit_cost = round(cfg["avg_unit_cost"] * cost_var, 2)
            # Price = cost / (1 - margin) with some variance
            margin_var = cfg["avg_margin"] + random.uniform(-0.05, 0.05)
            margin_var = max(0.10, min(0.45, margin_var))
            unit_price = round(unit_cost / (1 - margin_var), 2)
            weight = round(cfg["avg_weight"] * random.uniform(0.3, 2.5), 1)

            rows.append({
                "ProductID": f"SKU-{code}-{i + 1:03d}",
                "ProductName": pname,
                "Category": cat_name,
                "UnitCost": unit_cost,
                "UnitPrice": unit_price,
                "Weight": weight,
                "IsActive": True,
            })
    return rows


# ══════════════════════════════════════════════════════════════════════════
#  WAREHOUSES
# ══════════════════════════════════════════════════════════════════════════

def generate_warehouses() -> list[dict]:
    return [
        {
            "WarehouseID": w["id"],
            "WarehouseName": w["name"],
            "City": w["city"],
            "State": w["state"],
            "Capacity": w["capacity"],
        }
        for w in WAREHOUSES
    ]


# ══════════════════════════════════════════════════════════════════════════
#  CARRIERS
# ══════════════════════════════════════════════════════════════════════════

def generate_carriers() -> list[dict]:
    return [
        {
            "CarrierID": c["id"],
            "CarrierName": c["name"],
            "ServiceType": c["type"],
        }
        for c in CARRIERS
    ]


# ══════════════════════════════════════════════════════════════════════════
#  MAIN
# ══════════════════════════════════════════════════════════════════════════

def run():
    print("Generating dimension tables...")
    customers = generate_customers()
    vendors = generate_vendors()
    products = generate_products()
    warehouses = generate_warehouses()
    carriers = generate_carriers()

    _write_csv("Customers.csv", customers)
    _write_csv("Vendors.csv", vendors)
    _write_csv("Products.csv", products)
    _write_csv("Warehouses.csv", warehouses)
    _write_csv("Carriers.csv", carriers)

    # Return for use by downstream generators
    return {
        "customers": customers,
        "vendors": vendors,
        "products": products,
        "warehouses": warehouses,
        "carriers": carriers,
    }


if __name__ == "__main__":
    run()
